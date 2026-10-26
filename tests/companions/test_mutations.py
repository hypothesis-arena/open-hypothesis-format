"""Distinguishing oracles on in-memory code copies; no source file is modified."""
import copy
import json
from pathlib import Path
from types import SimpleNamespace

import pytest

from tools.companions import api, codec, coverage, envelope, retention
from tools.companions.envelope import PROFILE
from tools.companions.errors import ContractError
from tests.companions.fixtures import bundle, card, context, report


def variant(module, before, after):
    source = Path(module.__file__).read_text()
    assert source.count(before) == 1
    namespace = {'__name__': module.__name__, '__package__': module.__package__, '__file__': module.__file__}
    exec(compile(source.replace(before, after), '<memory mutant>', 'exec'), namespace)
    return SimpleNamespace(**namespace)


def refusal_oracle(operation, code):
    try:
        operation()
    except ContractError as error:
        assert error.code == code
        return
    raise AssertionError('required refusal was lost')


def test_raw_artifact_digest_removal_is_killed(monkeypatch):
    env, artifacts, ctx = bundle()
    artifacts['card'] = artifacts['card'].replace(b'"http_requests": 0', b'"http_requests": 1')
    operation = lambda: api.evaluate(codec.canonical(env), artifacts, ctx, required_profile=PROFILE)
    refusal_oracle(operation, 'COMPANION_ARTIFACT')
    mutant = variant(envelope, "and raw_digest(raw) == record['sha256']", 'and True')
    monkeypatch.setattr(api, 'validate', mutant.validate)
    with pytest.raises(AssertionError, match='required refusal'):
        refusal_oracle(operation, 'COMPANION_ARTIFACT')


def test_type_insensitive_report_equality_is_killed():
    env, artifacts, ctx = bundle(); wire = codec.canonical(env)
    result = api.evaluate(wire, artifacts, ctx, required_profile=PROFILE)
    result['components'][0]['entailment_support']['admitted_support_records'] = False
    raw = codec.canonical(result)
    refusal_oracle(lambda: api.verify_report(raw, wire, artifacts, ctx, required_profile=PROFILE), 'STALE_DIAGNOSTIC')
    mutant = variant(api, 'canonical(loads(report_bytes)) == canonical(expected)', 'loads(report_bytes) == expected')
    with pytest.raises(AssertionError, match='required refusal'):
        refusal_oracle(lambda: mutant.verify_report(raw, wire, artifacts, ctx, required_profile=PROFILE), 'STALE_DIAGNOSTIC')


def test_empty_parent_requirement_removal_is_killed():
    c = card('mechanism'); c['added']['layers']['mechanism'] = {}
    doc = codec.parse(json.dumps(c).encode())
    def oracle(function):
        rows = function(doc, 'card', context())['expected']
        assert len([r for r in rows if r['rule'].startswith('step_')]) == 3, 'empty-parent obligations lost'
    oracle(coverage.expected_requirements)
    mutant = variant(coverage, "instances = [('$empty', containers, False)]", 'instances = []')
    with pytest.raises(AssertionError, match='empty-parent'):
        oracle(mutant.expected_requirements)


def test_exact_policy_digest_removal_is_killed(monkeypatch):
    env, artifacts, ctx = bundle()
    env['components'][0]['policy_sha256'] = 'sha256:' + '0' * 64
    operation = lambda: api.evaluate(codec.canonical(env), artifacts, ctx, required_profile=PROFILE)
    refusal_oracle(operation, 'COMPANION_POLICY')
    mutant = variant(envelope, "and component['policy_sha256'] == context.policy_digest(component['profile'])", 'and True')
    monkeypatch.setattr(api, 'validate', mutant.validate)
    with pytest.raises(AssertionError, match='required refusal'):
        refusal_oracle(operation, 'COMPANION_POLICY')


def test_operation_completion_rewrite_is_killed(monkeypatch):
    def oracle():
        assert report(operation='partial')['operation']['reported_status'] == 'partial', 'operation rewritten'
    oracle()
    mutant = variant(coverage, "'operation': {**payload['operation'], 'truth': 'SUPPLIED_UNVERIFIED'}",
                     "'operation': {**payload['operation'], 'reported_status': 'complete', 'truth': 'SUPPLIED_UNVERIFIED'}")
    monkeypatch.setattr(coverage, 'evaluate', mutant.evaluate)
    with pytest.raises(AssertionError, match='operation rewritten'):
        oracle()


def test_output_byte_preflight_weakening_is_killed():
    value = ['x' * 65536] * 16
    refusal_oracle(lambda: codec.canonical(value), 'COMPANION_LIMIT_EXCEEDED')
    mutant = variant(codec, 'BYTE_CAP = 1048576', 'BYTE_CAP = 2097152')
    with pytest.raises(AssertionError, match='required refusal'):
        refusal_oracle(lambda: mutant.canonical(value), 'COMPANION_LIMIT_EXCEEDED')


def test_export_inventory_member_removal_is_killed(tmp_path):
    env, artifacts, ctx = bundle(); destination = tmp_path / 'bundle'
    retention.export_bundle(destination, codec.canonical(env), artifacts, ctx, required_profile=PROFILE)
    (destination / 'unclaimed').write_bytes(b'invented extra file')
    operation = lambda: retention.import_bundle(destination, ctx, required_profile=PROFILE)
    refusal_oracle(operation, 'COMPANION_EXPORT_INVENTORY')
    mutant = variant(retention, "actual == set(inventory) | {'manifest.json'} and directories == {'objects'}",
                     "directories == {'objects'}")
    with pytest.raises(AssertionError, match='required refusal'):
        refusal_oracle(lambda: mutant.import_bundle(destination, ctx, required_profile=PROFILE), 'COMPANION_EXPORT_INVENTORY')


def test_full_report_binding_removal_is_killed():
    env, artifacts, ctx = bundle(); wire = codec.canonical(env)
    raw = b'{}'
    refusal_oracle(lambda: api.verify_report(raw, wire, artifacts, ctx, required_profile=PROFILE), 'STALE_DIAGNOSTIC')
    mutant = variant(api, 'canonical(loads(report_bytes)) == canonical(expected)', 'True')
    with pytest.raises(AssertionError, match='required refusal'):
        refusal_oracle(lambda: mutant.verify_report(raw, wire, artifacts, ctx, required_profile=PROFILE), 'STALE_DIAGNOSTIC')
