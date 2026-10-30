"""Schema, CLI, current card rules and shared role boundaries; invented inputs only."""
import copy
import json
from pathlib import Path
import subprocess
import sys

from jsonschema import Draft202012Validator
import pytest

from tools.companions.api import evaluate, verify_report
from tools.companions.codec import canonical, parse
from tools.companions import coverage
from tools.companions.envelope import PROFILE
from tools.companions.errors import ContractError
from tests.companions.fixtures import bundle, bundle_bytes, card, context, evidence

ROOT = Path(__file__).resolve().parents[2]


def result(env, artifacts, ctx):
    return evaluate(canonical(env), artifacts, ctx, required_profile=PROFILE)['components'][0]


def test_envelope_schema_checks_positive_and_missing_operation():
    schema = json.loads((ROOT / 'schema/companion-envelope-1.schema.json').read_bytes())
    Draft202012Validator.check_schema(schema)
    env, artifacts, ctx = bundle()
    assert not list(Draft202012Validator(schema).iter_errors(env))
    del env['components'][0]['payload']['operation']
    assert list(Draft202012Validator(schema).iter_errors(env))
    with pytest.raises(ContractError): result(env, artifacts, ctx)


def test_saved_fixture_uses_exact_disk_bytes_and_complete_diagnostic():
    fixture = ROOT / 'tests/companions/fixtures'
    artifacts = {k: (fixture / (k + '.json')).read_bytes() for k in ('card', 'declarations')}
    wire = (fixture / 'envelope-2.json').read_bytes()
    assert verify_report((fixture / 'report-2.json').read_bytes(), wire, artifacts, context(), required_profile=PROFILE)
    inventory = json.loads((fixture / 'size-inventory.json').read_bytes())
    layout = next(r for r in inventory['layouts'] if r['id'] == 'invented-coverage')
    assert layout['distinct_retained_bytes'] == sum(len(x) for x in artifacts.values())


def test_empty_component_requires_explicit_operation_argument():
    _, artifacts, ctx = bundle()
    with pytest.raises(TypeError, match='operation'):
        coverage.empty_component(parse(artifacts['card']), 'card', ctx, provenance=evidence()[0])


def test_patch_release_is_bound_to_card_metadata_and_never_guessed():
    env, artifacts, ctx = bundle()
    assert env['artifacts'][0]['release'] is None
    env['artifacts'][0]['release'] = '1.4.0'
    with pytest.raises(ContractError, match='CARD_VERSION'):
        result(env, artifacts, ctx)
    c = card()
    c['added']['by']['standard_release'] = {'version': '1.4.0'}
    env, artifacts, ctx = bundle(c)
    assert env['artifacts'][0]['release'] == '1.4.0'
    assert result(env, artifacts, ctx)['structural_shape']['schema_valid']
    env['artifacts'][0]['release'] = '1.3.1'
    with pytest.raises(ContractError, match='CARD_VERSION'):
        result(env, artifacts, ctx)


@pytest.mark.parametrize('literal,valid', [('0', True), ('1', True), ('1.0', True), ('-1', False),
                                         ('true', False), ('null', False), ('1.5', False),
                                         ('1.0000000000000001', False)])
def test_no_model_zero_and_exact_card_numeric_rules_are_preserved(literal, valid):
    c = card(); wire = json.dumps(c).encode().replace(b'"model_calls": 0', b'"model_calls": ' + literal.encode())
    env, artifacts, ctx = bundle_bytes(wire)
    r = result(env, artifacts, ctx)
    assert r['structural_shape']['schema_valid'] == valid
    assert artifacts['card'] == wire  # no counter normalization or unknown->zero
    assert r['entailment_support']['admitted_support_records'] == 0


def test_translation_na_remains_scoped_and_asserted():
    env, artifacts, ctx = bundle()
    row = next(r for r in env['components'][0]['payload']['records'] if r['path'] == 'provenance.translation')
    row.update(state='not_applicable', scope_ref='/author/source/language',
               na_rule='no_translation_with_original_language', assertion='no_translation_performed')
    r = result(env, artifacts, ctx)
    assert row['requirement_id'] in r['coverage']['NA_review_required']
    assert r['coverage']['expected_count'] == r['coverage']['applicable_denominator'] + 1
    row['assertion'] = 'unknown_whether_translated'
    assert result(env, artifacts, ctx)['coverage']['asserted_NA'] == []


@pytest.mark.parametrize('pointer', ['', None, 'not-a-pointer', '/author/source/language/00'])
def test_na_requires_nonroot_resolving_scope(pointer):
    env, artifacts, ctx = bundle()
    row = next(r for r in env['components'][0]['payload']['records'] if r['path'] == 'provenance.translation')
    row.update(state='not_applicable', scope_ref=pointer,
               na_rule='no_translation_with_original_language', assertion='no_translation_performed')
    r = result(env, artifacts, ctx)
    assert r['coverage']['asserted_NA'] == []
    assert row['requirement_id'] in r['coverage']['uncovered']


def test_nominal_concentration_adds_no_coverage_obligation_or_dose_credit():
    c = card('intervention_effect', 'ohf:intervention-pharmacology@1')
    before, _, ctx = bundle(c)
    c['added']['layers']['predictions'][0]['intervention']['nominal_concentration'] = {'value': '10 mg/L', 'src': 'invented'}
    after, artifacts, _ = bundle(c)
    r = result(after, artifacts, ctx)
    assert r['structural_shape']['schema_valid']
    assert len(after['components'][0]['payload']['records']) == len(before['components'][0]['payload']['records'])
    assert not any('nominal_concentration' in row['path'] for row in after['components'][0]['payload']['records'])
    row = copy.deepcopy(after['components'][0]['payload']['records'][0])
    row.update(requirement_id='concentration-as-dose', path='predictions[].intervention.nominal_concentration')
    after['components'][0]['payload']['records'].append(row)
    assert any(i['code'] == 'EXTRA_COVERAGE' for i in result(after, artifacts, ctx)['coverage']['issues'])


@pytest.mark.parametrize('profile', ['ohf-domain-intervention-selection/1', 'ohf-quantity-annotation/2',
                                    'ohf-data-dependence/2', 'ohf-execution-provenance/2'])
def test_other_companion_roles_are_unsupported_without_denominator_union(profile):
    env, artifacts, ctx = bundle()
    env['components'][0]['profile'] = profile
    with pytest.raises(ContractError, match='PROFILE_UNSUPPORTED'):
        result(env, artifacts, ctx)


def test_cli_check_pack_import_and_structured_refusal(tmp_path):
    env, artifacts, ctx = bundle()
    wire = tmp_path / 'envelope-2.json'; wire.write_bytes(canonical(env))
    args = []
    for ident, raw in artifacts.items():
        file = tmp_path / (ident + '.json'); file.write_bytes(raw)
        args += ['--artifact', ident + '=' + str(file)]
    base = [sys.executable, '-B', str(ROOT / 'tools/check_companions.py'), '--require', PROFILE]
    checked = subprocess.run(base + ['check', str(wire)] + args, capture_output=True, timeout=10)
    assert checked.returncode == 0, checked.stderr
    assert json.loads(checked.stdout)['components'][0]['operation']['truth'] == 'SUPPLIED_UNVERIFIED'
    packed = subprocess.run(base + ['pack', str(wire), str(tmp_path / 'bundle')] + args, capture_output=True, timeout=10)
    assert packed.returncode == 0, packed.stderr
    restored = subprocess.run(base + ['check-bundle', str(tmp_path / 'bundle')], capture_output=True, timeout=10)
    assert restored.returncode == 0 and checked.stdout == packed.stdout == restored.stdout
    bad = subprocess.run(base + ['check', str(wire)], capture_output=True, timeout=10)
    assert bad.returncode == 2
    assert json.loads(bad.stderr)['error']['code'] == 'COMPANION_ARTIFACT_REQUIRED'
