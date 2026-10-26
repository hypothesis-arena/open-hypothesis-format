"""Bounded coverage and distinct result axes, using only invented fixtures."""
import copy
import inspect
import json

import pytest

from tools.companions import coverage
from tools.companions.api import evaluate, verify_report
from tools.companions.bindings import make_binding
from tools.companions.codec import canonical, parse
from tools.companions.envelope import PROFILE, artifact
from tools.companions.errors import ContractError
from tests.companions.fixtures import bundle, card, context, evidence, report, wrap


def run(env, artifacts, ctx):
    return evaluate(canonical(env), artifacts, ctx, required_profile=PROFILE)['components'][0]


def rows(env):
    return env['components'][0]['payload']['records']


def test_98_invented_gaps_cannot_be_deleted_into_coverage_success():
    c = card()
    missing = ['core.context[]', 'provenance.model', 'provenance.translation']
    direct = [r['catalogue_path'] for r in context().source('mapping')['mappings']
              if r['coverage'] == 'direct' and r['catalogue_path'] not in missing]
    c['added']['gaps'] = [{'path': p, 'disposition': 'not_supplied', 'reason': 'Invented gap assertion',
                         'query_ids': [], 'inspected_artifacts': []} for p in (missing + direct)[:98]]
    assert len(c['added']['gaps']) == 98
    before, artifacts, ctx = bundle(c)
    assert run(before, artifacts, ctx)['coverage']['record_accounting'] == 'ALL_RECORDED'
    after = copy.deepcopy(c)
    after['added']['gaps'] = []
    fresh, changed_artifacts, _ = bundle(after)
    # A consumer that drops missing dispositions along with gaps cannot hide obligations.
    fresh['components'][0]['payload']['records'] = [r for r in rows(fresh) if r['state'] == 'present']
    result = run(fresh, changed_artifacts, ctx)
    assert result['structural_shape']['schema_valid'], result['structural_shape']
    assert result['coverage']['record_accounting'] == 'UNCOVERED_OR_INVALID'
    assert len(result['coverage']['uncovered']) == 3
    from tools import check_refs
    assert check_refs.check(c)['completeness']['computed'] == 'comparable'
    assert check_refs.check(after)['completeness']['computed'] == 'comparable'
    with pytest.raises(ContractError):
        evaluate(canonical(before), changed_artifacts, ctx, required_profile=PROFILE)
    assert len(c['added']['gaps']) == 98 and result['scientific_status'] == 'NOT_ASSESSED'


@pytest.mark.parametrize('kind,profile', [('association', 'none'), ('mechanism', 'none'),
                                        ('intervention_effect', 'none'),
                                        ('intervention_effect', 'ohf:intervention-pharmacology@1')])
def test_explicit_distinct_type_profile_positive_controls(kind, profile):
    c = card(kind, profile)
    r = report(c)
    assert r['applicability']['supported'] and r['structural_shape']['schema_valid'], r
    assert r['coverage']['record_accounting'] == 'ALL_RECORDED'
    entries = coverage.expected_requirements(parse(json.dumps(c).encode()), 'card', context())['expected']
    paths = {e['path'] for e in entries}
    assert ('mechanism.summary' in paths) == (kind == 'mechanism')
    assert ('profile.harm' in paths) == (profile != 'none')
    assert len(paths) < 20 and r['coverage']['outside_policy_subset_count'] == 204


def test_descriptive_claim_has_no_mechanism_penalty_or_irrelevant_obligations():
    r = report(card())
    assert not any(x.startswith(('step_', 'mechanism_', 'pharm_')) for x in r['coverage']['dispositions'])
    assert r['coverage']['record_accounting'] == 'ALL_RECORDED'


@pytest.mark.parametrize('mutation', ['missing', 'duplicate', 'contradictory', 'extra', 'stale_binding', 'stale_selection', 'stale_snapshot'])
def test_missing_contradictory_extra_or_stale_coverage_cannot_succeed(mutation):
    env, artifacts, ctx = bundle()
    payload = env['components'][0]['payload']
    if mutation == 'missing':
        rows(env).pop()
    elif mutation == 'duplicate':
        rows(env).append(copy.deepcopy(rows(env)[0]))
    elif mutation == 'contradictory':
        rows(env)[0]['state'] = 'unknown'
    elif mutation == 'extra':
        row = copy.deepcopy(rows(env)[0]); row['requirement_id'] = 'extra'; rows(env).append(row)
    elif mutation == 'stale_binding':
        rows(env)[0]['binding_sha256'] = 'sha256:' + '0' * 64
    elif mutation == 'stale_selection':
        payload['selection']['version'] = '1.1'
    else:
        payload['snapshot_sha256'] = 'sha256:' + '0' * 64
    r = run(env, artifacts, ctx)
    assert r['coverage']['record_accounting'] != 'ALL_RECORDED'
    assert r['coverage']['issues'] or r['coverage']['uncovered']


@pytest.mark.parametrize('state,inspection', [('unknown', 'not_claimed'), ('not_supplied', 'not_claimed'),
    ('unavailable', 'access_unavailable'), ('unprocessed', 'not_processed'),
    ('processing_incomplete', 'partial_processing'), ('searched_not_found', 'bounded_search'),
    ('source_absence', 'bounded_source_inspected'), ('converter_loss', 'conversion_audit')])
def test_missing_information_dispositions_are_distinct_supplied_assertions(state, inspection):
    env, artifacts, ctx = bundle()
    row = next(r for r in rows(env) if r['path'] == 'core.context[]')
    row.update(state=state, inspection=inspection)
    if state == 'searched_not_found':
        row['query_ids'] = ['invented-bounded-search']
    if state == 'converter_loss':
        row['upstream_ref'] = evidence()[0]
    r = run(env, artifacts, ctx)
    assert r['coverage']['record_accounting'] == 'ALL_RECORDED'
    assert r['coverage']['dispositions'][row['requirement_id']] == state
    assert r['rationale_truth'] == 'ASSERTED_NOT_VERIFIED'


@pytest.mark.parametrize('state', ['searched_not_found', 'source_absence', 'converter_loss', 'unavailable', 'unprocessed', 'processing_incomplete'])
def test_not_found_absence_converter_and_processing_need_distinct_grounding(state):
    env, artifacts, ctx = bundle()
    next(r for r in rows(env) if r['path'] == 'core.context[]')['state'] = state
    assert run(env, artifacts, ctx)['coverage']['record_accounting'] == 'UNCOVERED_OR_INVALID'


def test_explicit_justified_na_is_review_required_and_not_inferred_from_missing():
    c = card()
    c['author']['layers']['provenance']['author_type'] = {'value': 'human', 'locator': 'Invented authorship declaration'}
    env, artifacts, ctx = bundle(c)
    row = next(r for r in rows(env) if r['path'] == 'provenance.model')
    row.update(state='not_applicable', scope_ref='/author/layers/provenance/author_type',
               na_rule='source_verified_human_author', assertion='source_asserts_human_authorship')
    r = run(env, artifacts, ctx)
    assert r['structural_shape']['schema_valid'], r['structural_shape']
    assert r['coverage']['asserted_NA'] == r['coverage']['NA_review_required'] == [row['requirement_id']]
    assert r['coverage']['expected_count'] == r['coverage']['applicable_denominator'] + 1
    assert r['coverage']['required_values_status'] == 'UNRESOLVED_OR_REVIEW_REQUIRED'
    assert r['whole_card_acceptance']['admitted_acceptances'] == 0


def test_na_cannot_shrink_required_scope_due_to_absence_or_budget():
    env, artifacts, ctx = bundle()
    row = next(r for r in rows(env) if r['path'] == 'core.context[]')
    row.update(state='not_applicable', na_rule='budget_exhausted', scope_ref='/added/budget', assertion='budget depleted')
    r = run(env, artifacts, ctx)
    assert r['coverage']['asserted_NA'] == [] and row['requirement_id'] in r['coverage']['uncovered']


@pytest.mark.parametrize('mutation', ['aging', 'version', 'no_kind', 'contradictory', 'missing_profile'])
def test_unsupported_unknown_selection_is_unscorable_not_empty_complete(mutation):
    c = card()
    if mutation == 'aging': c['added']['layers']['profile']['domain'] = ['ohf:aging@1']
    elif mutation == 'version': c['standard_version'] = '1.5'
    elif mutation == 'no_kind': c['added']['layers']['core'].pop('kind')
    elif mutation == 'missing_profile': c['added']['layers']['profile'] = {}
    else: c['author']['layers']['core']['kind'] = {'value': 'mechanism', 'locator': 'Invented disagreement'}
    r = report(c)
    assert not r['applicability']['supported'] and r['coverage']['record_accounting'] == 'UNSCORABLE'


def test_unsupported_field_is_not_not_supplied_or_silent_na():
    env, artifacts, ctx = bundle()
    row = copy.deepcopy(rows(env)[0]); row.update(requirement_id='external', path='identity.question_refs[]', state='not_supplied')
    rows(env).append(row)
    r = run(env, artifacts, ctx)
    assert any(i['code'] == 'UNSUPPORTED_FIELD' for i in r['coverage']['issues'])
    assert r['coverage']['asserted_NA'] == []


@pytest.mark.parametrize('operation', ['complete', 'partial', 'unscorable', 'failed', 'not_started'])
def test_operation_is_separate_from_invalid_shape_and_science(operation):
    c = card(); c['id'] = 9
    r = report(c, operation)
    assert not r['structural_shape']['schema_valid'] and r['coverage']['record_accounting'] == 'UNSCORABLE'
    assert r['operation']['reported_status'] == operation and r['scientific_status'] == 'NOT_ASSESSED'


def test_zero_ent_and_legacy_full_or_refetched_match_never_admit_support():
    c = card(); c['added']['completeness']['level'] = 'full'
    env, artifacts, ctx = bundle(c)
    r = run(env, artifacts, ctx)
    assert r['entailment_support']['card_record_count'] == 0
    assert r['source_verification']['status'] == 'RECORDED_UNVERIFIED'
    assert r['legacy_completeness']['declared'] == 'full'
    for k in ('entailment_refs', 'whole_card_refs'):
        env['components'][0]['payload']['claims'][k] = evidence()
    r = run(env, artifacts, ctx)
    assert r['entailment_support']['status'] == 'RECORDED_UNVERIFIED'
    assert r['entailment_support']['admitted_support_records'] == r['whole_card_acceptance']['admitted_acceptances'] == 0


def test_policy_cannot_be_reduced_to_hide_obligations():
    env, artifacts, ctx = bundle()
    env['components'][0]['policy_id'] = 'ohf-applicability-policy/smaller'
    with pytest.raises(ContractError, match='POLICY'):
        run(env, artifacts, ctx)


def test_dynamic_steps_and_predictions_keep_empty_parent_obligations():
    c = card('mechanism')
    c['added']['layers']['mechanism'] = {}
    env, artifacts, ctx = bundle(c)
    entries = coverage.expected_requirements(parse(artifacts['card']), 'card', ctx)['expected']
    assert len([e for e in entries if e['rule'].startswith('step_')]) == 3
    assert all(e['instance'] == '$empty' for e in entries if e['rule'].startswith('step_'))
    env['components'][0]['payload']['records'] = [r for r in rows(env) if not r['requirement_id'].startswith('step_')]
    assert len([x for x in run(env, artifacts, ctx)['coverage']['uncovered'] if x.startswith('step_')]) == 3


def test_diagnostics_are_deterministic_and_do_not_mutate_inputs():
    env, artifacts, ctx = bundle(); before = copy.deepcopy((env, artifacts))
    first = run(env, artifacts, ctx)
    second = run({k: env[k] for k in reversed(list(env))}, artifacts, ctx)
    assert canonical(first) == canonical(second) and (env, artifacts) == before


@pytest.mark.parametrize('where,value', [('author', None), ('author', []), ('added_layers', None),
                                       ('core', []), ('integrity', None), ('completeness', None), ('profile_domain', [{}])])
def test_invalid_nested_card_is_diagnostic_and_preserves_operation(where, value):
    c = card()
    if where == 'author': c['author'] = value
    elif where == 'added_layers': c['added']['layers'] = value
    elif where == 'core': c['added']['layers']['core'] = value
    elif where == 'profile_domain': c['added']['layers']['profile']['domain'] = value
    else: c['added'][where] = value
    r = report(c)
    assert not r['structural_shape']['schema_valid'] and r['operation']['reported_status'] == 'complete'


def test_multiple_prediction_instances_need_separate_bound_dispositions():
    c = card('intervention_effect')
    second = copy.deepcopy(c['added']['layers']['predictions'][0]); second['id'] = 'p_invented_second'
    c['added']['layers']['predictions'].append(second)
    env, artifacts, ctx = bundle(c)
    targets = [r for r in rows(env) if r['path'] == 'predictions[].horizon']
    assert len(targets) == 2
    rows(env).remove(targets[1]); result = run(env, artifacts, ctx)
    assert result['structural_shape']['schema_valid']
    assert targets[1]['requirement_id'] in result['coverage']['uncovered']
    assert targets[0]['requirement_id'] in result['coverage']['dispositions']


def test_wildcard_gap_does_not_auto_supply_new_instance_dispositions():
    c = card('intervention_effect')
    c['added']['layers']['predictions'][0].pop('horizon')
    c['added']['gaps'] = [{'path': 'predictions[].horizon', 'disposition': 'not_supplied',
                         'reason': 'Invented wildcard assertion, not a per-instance row',
                         'query_ids': [], 'inspected_artifacts': []}]
    env, artifacts, ctx = bundle(c)
    env['components'][0]['payload']['records'] = [r for r in rows(env) if r['path'] != 'predictions[].horizon']
    assert any(x.startswith('effect_horizon@') for x in run(env, artifacts, ctx)['coverage']['uncovered'])


def test_explicit_empty_ent_is_invalid_without_science_or_operation_upgrade():
    c = card(); c['added']['integrity'] = {'entailment': []}
    r = report(c)
    assert not r['structural_shape']['schema_valid']
    assert r['entailment_support']['card_record_count'] == 0 and r['operation']['reported_status'] == 'complete'


def test_valid_documented_matrix_does_not_force_completion_or_default_it():
    r = report(card(), 'partial')
    assert r['structural_shape']['schema_valid'] and r['coverage']['record_accounting'] == 'ALL_RECORDED'
    assert r['operation']['reported_status'] == 'partial'
    assert inspect.signature(coverage.empty_component).parameters['operation'].default is inspect.Parameter.empty
    env, artifacts, ctx = bundle(); del env['components'][0]['payload']['operation']
    with pytest.raises(ContractError): run(env, artifacts, ctx)


@pytest.mark.parametrize('version', ['1.1', '1.3', '1.4'])
def test_supported_versions_keep_own_shape_rules_and_no_semantic_upgrade(version):
    c = card(version=version)
    r = report(c)
    assert r['applicability']['supported'] and r['structural_shape']['schema_valid'], r
    assert r['entailment_support']['admitted_support_records'] == 0
    c['added']['budget']['model_calls'] = -1
    r = report(c)
    assert r['structural_shape']['schema_valid'] == (version != '1.4')


def test_refreshing_header_does_not_rebind_old_missing_disposition():
    c = card(); env, _, _ = bundle(c)
    old = copy.deepcopy(next(r for r in rows(env) if r['path'] == 'core.context[]'))
    c['added']['layers']['core']['scope']['value'] = 'A different invented scope'
    fresh, artifacts, ctx = bundle(c)
    fresh['components'][0]['payload']['records'] = [old if r['path'] == old['path'] else r for r in rows(fresh)]
    r = run(fresh, artifacts, ctx)
    assert any(i['code'] == 'INVALID_DISPOSITION' and i['requirement_id'] == old['requirement_id'] for i in r['coverage']['issues'])


@pytest.mark.parametrize('value', [0, False, 'unknown'])
def test_supplied_presence_is_not_schema_validity_or_semantic_adequacy(value):
    c = card(); c['added']['layers']['core']['scope']['value'] = value
    r = report(c)
    assert r['coverage']['dispositions']['scope@$aggregate'] == 'present'
    assert r['structural_shape']['schema_valid'] == (type(value) is str)


@pytest.mark.parametrize('path', ['predictions', 'mechanism_steps'])
def test_numeric_object_is_not_an_array_or_a_drop_in_obligations(path):
    c = card('intervention_effect' if path == 'predictions' else 'mechanism')
    if path == 'predictions': c['added']['layers']['predictions'] = {'0': c['added']['layers']['predictions'][0]}
    else: c['added']['layers']['mechanism']['steps'] = {'0': c['added']['layers']['mechanism']['steps'][0]}
    r = report(c)
    assert not r['structural_shape']['schema_valid']
    assert any(i['code'] == 'INVALID_SELECTED_CONTAINER' for i in r['coverage']['issues'])
    assert r['coverage']['expected_count'] > 7


def assessment_bundle(c=None):
    env, artifacts, ctx = bundle(c)
    doc = parse(artifacts['card']); pointer = '/added/layers/evidence/lines/0'
    binding = make_binding(doc, 'card', 'record', pointer, 'evidence.lines[].risk_of_bias', pointer)
    env['bindings'].append(binding); comp = env['components'][0]; comp['binding_ids'].append(binding['id'])
    declaration = json.loads(artifacts['declarations'])['declaration']
    assertion = {'kind': 'risk_of_bias_review', 'state': 'not_assessed', 'assessor': declaration['assessor'],
                 'role': 'companion_assessor', 'line_binding': binding['id'], 'scope': declaration['scope'],
                 'interval': declaration['interval'],
                 'declaration_ref': {'artifact': 'declarations', 'selector': '/declaration'},
                 'operation_ref': {'artifact': 'declarations', 'selector': '/operation'}}
    comp['payload']['assessment_assertions'] = [assertion]
    return env, artifacts, ctx


@pytest.mark.parametrize('mutation', [None, 'source_party', 'assessor', 'missing_scope', 'interval', 'line', 'source_option', 'missing_operation'])
def test_named_companion_nonassessment_requires_its_declaration_and_operation(mutation):
    env, artifacts, ctx = assessment_bundle()
    assertion = env['components'][0]['payload']['assessment_assertions'][0]
    if mutation == 'source_party': assertion['role'] = 'study_authors'
    elif mutation == 'assessor': assertion['assessor'] = 'someone else'
    elif mutation == 'missing_scope': assertion['scope'] = ''
    elif mutation == 'interval': assertion['interval']['end'] = '2025-01-01T00:00:00Z'
    elif mutation == 'line': assertion['line_binding'] = 'unbound'
    elif mutation == 'source_option': assertion['kind'] = 'source_nonassessment_statement'
    elif mutation == 'missing_operation': assertion['operation_ref']['selector'] = '/missing'
    if mutation:
        with pytest.raises(ContractError): run(env, artifacts, ctx)
    else:
        r = run(env, artifacts, ctx)
        assert r['assessment_assertions'][0]['truth'] == 'SUPPLIED_UNVERIFIED'
        assert not r['assessment_assertions'][0]['card_assessment_changed']
        assert r['entailment_support']['admitted_support_records'] == 0
        assert set(coverage.STATES) == {'present', 'unknown', 'unavailable', 'unprocessed', 'processing_incomplete',
                                       'searched_not_found', 'source_absence', 'converter_loss', 'not_supplied', 'not_applicable'}


def test_assessment_report_stales_on_raw_declaration_change():
    env, artifacts, ctx = assessment_bundle()
    saved = evaluate(canonical(env), artifacts, ctx, required_profile=PROFILE)
    declarations = json.loads(artifacts['declarations'])
    declarations['declaration']['declaration'] = 'A changed explicit declaration'
    changed = json.dumps(declarations).encode(); artifacts['declarations'] = changed
    env['artifacts'][1] = artifact('declarations', 'declaration', changed)
    with pytest.raises(ContractError, match='STALE'):
        verify_report(canonical(saved), canonical(env), artifacts, ctx, required_profile=PROFILE)


# The six supplied descriptor stimuli. A generic-line control is outside the
# member-specific assessment contract; its risk-member positive is tested below.
ASSESSMENT_BINDING_CASES = [
    ('positive', 'evidence.lines[]', None, 'record', None, False),
    ('wrong_logical_field', 'predictions[].intervention.dose', None, 'record', None, False),
    ('nonexistent_instance', 'evidence.lines[]', '/added/layers/evidence/lines/999', 'record', None, False),
    ('wrong_kind', 'evidence.lines[]', None, 'value', None, False),
    ('wrong_object', 'evidence.lines[]', None, 'record', '/added/layers/predictions/0', False),
    ('stale_binding_id', 'predictions[].dose', None, 'record', None, True),
]


def replace_assessment_binding(env, artifacts, logical, instance=None, kind='record', pointer=None, stale=False):
    old = env['bindings'][-1]
    pointer = pointer or old['pointer']
    instance = instance or pointer
    replacement = make_binding(parse(artifacts['card']), 'card', kind, pointer, logical, instance)
    if stale:
        replacement['id'] = old['id']
    env['bindings'][-1] = replacement
    component = env['components'][0]
    component['binding_ids'][-1] = replacement['id']
    component['payload']['assessment_assertions'][0]['line_binding'] = replacement['id']


@pytest.mark.parametrize('label,logical,instance,kind,pointer,stale', ASSESSMENT_BINDING_CASES,
                         ids=[c[0] for c in ASSESSMENT_BINDING_CASES])
def test_supplied_assessment_binding_cases_refuse_wrong_member_or_instance(label, logical, instance, kind, pointer, stale):
    env, artifacts, ctx = assessment_bundle()
    replace_assessment_binding(env, artifacts, logical, instance, kind, pointer, stale)
    with pytest.raises(ContractError):
        evaluate(canonical(env), artifacts, ctx, required_profile=PROFILE)


@pytest.mark.parametrize('label,logical,instance,kind,pointer,stale', [
    ('positive', 'evidence.lines[].risk_of_bias', None, 'record', None, False),
    ('wrong_logical_field', 'predictions[].intervention.dose', None, 'record', None, False),
    ('nonexistent_instance', 'evidence.lines[].risk_of_bias', '/added/layers/evidence/lines/999', 'record', None, False),
    ('wrong_kind', 'evidence.lines[].risk_of_bias', None, 'value', None, False),
    ('wrong_object', 'evidence.lines[].risk_of_bias', None, 'record', '/added/layers/predictions/0', False),
    ('stale_binding_id', 'predictions[].dose', None, 'record', None, True),
])
def test_risk_member_binding_checks_each_axis_and_retains_roundtrip(label, logical, instance, kind, pointer, stale):
    env, artifacts, ctx = assessment_bundle()
    replace_assessment_binding(env, artifacts, logical, instance, kind, pointer, stale)
    if label != 'positive':
        with pytest.raises(ContractError):
            evaluate(canonical(env), artifacts, ctx, required_profile=PROFILE)
    else:
        report = evaluate(canonical(env), artifacts, ctx, required_profile=PROFILE)
        assert verify_report(canonical(report), canonical(env), artifacts, ctx, required_profile=PROFILE)
        result = report['components'][0]
        assert result['assessment_assertions'][0]['truth'] == 'SUPPLIED_UNVERIFIED'
        assert result['entailment_support']['admitted_support_records'] == 0


def test_assessment_rejects_another_existing_instance():
    c = card()
    c['added']['layers']['evidence']['lines'].append({'id': 'l_invented_second'})
    env, artifacts, ctx = assessment_bundle(c)
    replace_assessment_binding(env, artifacts, 'evidence.lines[].risk_of_bias',
                               '/added/layers/evidence/lines/1')
    with pytest.raises(ContractError, match='COMPANION_ASSESSMENT'):
        evaluate(canonical(env), artifacts, ctx, required_profile=PROFILE)


def test_assessment_accepts_exact_second_line_instance():
    c = card()
    c['added']['layers']['evidence']['lines'].append({'id': 'l_invented_second'})
    env, artifacts, ctx = assessment_bundle(c)
    pointer = '/added/layers/evidence/lines/1'
    replace_assessment_binding(env, artifacts, 'evidence.lines[].risk_of_bias', pointer, pointer=pointer)
    report = evaluate(canonical(env), artifacts, ctx, required_profile=PROFILE)
    assert verify_report(canonical(report), canonical(env), artifacts, ctx, required_profile=PROFILE)
