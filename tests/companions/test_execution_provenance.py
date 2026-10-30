"""Execution-provenance adoption: all 29 original test names, adapted to actual shared API."""
import copy
import json
from decimal import Decimal
from pathlib import Path
import sys

import pytest
from jsonschema import Draft202012Validator
from tools.companions import api as companion, codec, execution
from tools.companions.errors import ContractError
from tests.companions.execution_fixtures import (
    envelope, observation, unknown_with_phase, raw_unavailable, complete_zero, retry_fixture,
    execution_bundle)

HERE = Path(__file__).resolve().parent / 'fixtures'


class SharedExecutionAPI:
    """Test spelling adapters only; every semantic case runs the selected shared evaluator."""
    UNITS, ATTEMPT_UNITS, ContractError = execution.UNITS, execution.ATTEMPT_UNITS, ContractError

    @staticmethod
    def validate(payload):
        # Validate the supplied selected binding before fixture conversion, not a guessed label.
        execution.validate(payload)
        env, artifacts, ctx = execution_bundle(payload)
        return companion.evaluate(codec.canonical(env), artifacts, ctx, required_profile=execution.PROFILE)

    @staticmethod
    def canonical(payload):
        SharedExecutionAPI.validate(payload)
        return codec.canonical(payload)

    @staticmethod
    def loads(data):
        result = codec.loads(data.encode() if type(data) is str else data)
        SharedExecutionAPI.validate(result)
        return result

    @staticmethod
    def digest(payload):
        return codec.raw_digest(SharedExecutionAPI.canonical(payload))

    @staticmethod
    def audit_report(payload):
        return SharedExecutionAPI.validate(payload)['components'][0]['audited_accounting']

    @staticmethod
    def assert_append_only(before, after):
        execution.assert_append_only(before, after)
        b, ba, ctx = execution_bundle(before)
        a, aa, _ = execution_bundle(after)
        companion.assert_execution_continuation(codec.canonical(b), ba, codec.canonical(a), aa, ctx)


api = SharedExecutionAPI


def rejects(value):
    with pytest.raises(api.ContractError):
        api.validate(value)


@pytest.mark.parametrize('unit', api.UNITS)
@pytest.mark.parametrize('value,valid', [(0, True), (8, True), (Decimal('1.0'), True), (-1, False),
                                       (True, False), (False, False), (1.5, False), (None, False)])
def test_known_count_domain_per_unit(unit, value, valid):
    e = envelope(); e['observations'] = [observation(unit, value)]
    if valid:
        api.validate(e)
        assert api.loads(api.canonical(e))['observations'][0]['value'] == value
    else:
        rejects(e)


def test_phase_six_gets_does_not_become_unknown_historical_whole_cost():
    e = unknown_with_phase()
    encoded = api.canonical(e); restored = api.loads(encoded)
    assert restored['observations'][0]['value'] is None
    assert restored['observations'][0]['state'] == 'unknown'
    assert restored['observations'][1]['value'] == 6
    assert not api.audit_report(restored)['accounting_complete']
    assert encoded == api.canonical(restored)


@pytest.mark.parametrize('mutation', ['zero', 'missing', 'wrong_basis', 'empty_reason', 'empty_provenance'])
def test_unknown_is_explicit_null_and_reasoned_not_default_zero(mutation):
    e = unknown_with_phase(); o = e['observations'][0]
    if mutation == 'zero': o['value'] = 0
    elif mutation == 'missing': del o['value']
    elif mutation == 'wrong_basis': o['basis'] = 'measured'
    elif mutation == 'empty_reason': o['reason'] = ''
    else: o['provenance_refs'] = []
    rejects(e)


def test_absent_observation_is_distinct_from_explicit_unknown():
    absent = envelope(); explicit = unknown_with_phase()
    api.validate(absent)
    assert api.digest(absent) != api.digest(explicit)
    assert not api.audit_report(absent)['accounting_complete']
    bad = envelope(); bad['observations'] = None; rejects(bad)


def test_derived_phase_lower_bound_is_partial_not_whole_total():
    e = envelope(); phase = observation(value=6, phase='search')
    whole = observation(value=6, state='partial', basis='derived')
    whole['inputs'] = [phase['id']]; e['observations'] = [phase, whole]
    api.validate(e)
    assert not api.audit_report(e)['accounting_complete']
    for key, value in [('state', 'known'), ('value', 5), ('unit', 'provider_generation')]:
        bad = copy.deepcopy(e); bad['observations'][1][key] = value; rejects(bad)


@pytest.mark.parametrize('whole', [0, 5])
def test_known_whole_cannot_be_less_than_observed_phase(whole):
    e = unknown_with_phase(); e['observations'][0] = observation(value=whole)
    rejects(e)


def test_no_implicit_phase_sum_or_unit_conversion():
    e = unknown_with_phase(); e['observations'].append(observation('provider_generation', 2, phase='extract'))
    api.validate(e)
    assert e['observations'][0]['value'] is None
    bad = copy.deepcopy(e); bad['observations'][2]['unit'] = 'native_log_row'; rejects(bad)
    # One logical task with two provider attempts is not two logical tasks or HTTPs.
    retries = retry_fixture(); api.validate(retries)
    assert retries['observations'][0]['value'] == 1
    assert retries['observations'][1]['value'] == 2
    assert retries['observations'][3]['value'] is None


@pytest.mark.parametrize('mutation', ['forgot_timeout', 'duplicate_id', 'cycle', 'cross_unit', 'cross_task'])
def test_retry_and_failure_cannot_reset_or_launder_attempt_counts(mutation):
    e = retry_fixture()
    if mutation == 'forgot_timeout': e['observations'][1]['value'] = 1
    elif mutation == 'duplicate_id': e['run']['attempts'][1]['id'] = 'attempt1'
    elif mutation == 'cycle': e['run']['attempts'][0].update(kind='retry', retry_of='attempt2')
    elif mutation == 'cross_unit': e['run']['attempts'][1]['unit'] = 'application_http'
    else: e['run']['attempts'][1]['logical_task_id'] = 'other-task'
    rejects(e)


@pytest.mark.parametrize('mutation', ['declared', 'partial', 'unknown', 'phase_only', 'inventory', 'unfinished'])
def test_portable_shape_does_not_imply_audited_execution_completeness(mutation):
    e = complete_zero(); assert api.audit_report(e)['accounting_complete']
    assert api.audit_report(e)['resource_admission'] == 'NOT_EVALUATED'
    if mutation == 'declared': e['observations'][0]['basis'] = 'declared'
    elif mutation == 'partial': e['observations'][0]['state'] = 'partial'
    elif mutation == 'unknown': e['observations'][0].update(state='unknown', value=None, basis='unavailable')
    elif mutation == 'phase_only': e['observations'][0]['scope']['phase'] = 'search'
    elif mutation == 'inventory': e['run']['attempt_coverage'] = 'partial'
    else: e['run']['outcome'] = 'in_progress'
    api.validate(e)
    assert not api.audit_report(e)['accounting_complete']


def test_failed_run_can_have_complete_accounting_without_success_or_admission():
    e = complete_zero(); e['run']['outcome'] = 'failed'
    report = api.audit_report(e)
    assert report['accounting_complete'] and report['run_outcome'] == 'failed'
    assert report['resource_admission'] == 'NOT_EVALUATED'
    e['complete'] = True; rejects(e)


@pytest.mark.parametrize('mutation', ['duplicate_scope', 'conflict_scope', 'alias_anchor', 'duplicate_source_id',
                                       'missing_anchor', 'missing_ref', 'run_mismatch', 'schema_extra'])
def test_ambiguous_conflicting_or_unbound_assertions_refuse(mutation):
    e = unknown_with_phase()
    if mutation in ('duplicate_scope', 'conflict_scope'):
        other = copy.deepcopy(e['observations'][1]); other['id'] = 'other'
        if mutation == 'conflict_scope': other['value'] = 12
        e['observations'].append(other)
    elif mutation == 'alias_anchor':
        source = copy.deepcopy(e['provenance'][0]); source['id'] = 'alias'; e['provenance'].append(source)
    elif mutation == 'duplicate_source_id': e['provenance'].append(copy.deepcopy(e['provenance'][0]))
    elif mutation == 'missing_anchor': e['provenance'][0]['artifact_sha256'] = 'mutable-name'
    elif mutation == 'missing_ref': e['observations'][0]['provenance_refs'] = ['absent']
    elif mutation == 'run_mismatch': e['observations'][0]['scope']['run_id'] = 'another-run'
    else: e['observations'][0]['complete'] = True
    rejects(e)


def test_strict_json_duplicate_nonfinite_and_precision_controls():
    e = envelope(); e['observations'] = [observation(value=1)]
    data = api.canonical(e).decode()
    restored = api.loads(data.replace('"value":1', '"value":1.0'))
    assert restored['observations'][0]['value'] == Decimal('1.0')
    assert api.validate(restored)['components'][0]['portable_observations']['observations'][0]['value'] == 1
    assert api.canonical(restored) != api.canonical(e)  # Shared codec preserves decimal kind.
    for value in ('1.0000000000000001', 'NaN', 'Infinity', '-Infinity'):
        with pytest.raises(api.ContractError): api.loads(data.replace('"value":1', '"value":' + value))
    with pytest.raises(api.ContractError): api.loads(data.replace('"value":1', '"value":1,"value":2'))


def test_raw_fragment_and_old_validation_results_are_not_rewritten_or_certified():
    pins = json.loads((HERE/'execution-schema-controls.json').read_text())
    old = pins['budget_fragments']['1.1.4']['schema_sha256']
    e = raw_unavailable(old); before = copy.deepcopy(e['raw_sources'])
    restored = api.loads(api.canonical(e))
    assert restored['raw_sources'] == before
    assert restored['raw_sources'][0]['old_validation'][0]['result'] == 'INVALID'
    assert restored['observations'][0]['value'] is None
    assert not api.audit_report(restored)['accounting_complete']
    bad = copy.deepcopy(e); bad['raw_sources'][0]['counter_fragment'] = '{}'; rejects(bad)
    changed = copy.deepcopy(e); changed['raw_sources'][0]['old_validation'][0].update(result='VALID', errors=[])
    api.validate(changed)  # Assertions can lie: digest is identity, not proof of source truth.
    with pytest.raises(api.ContractError): api.assert_append_only(e, changed)


@pytest.mark.parametrize('version', ['1.1.4', '1.3.1', 'accepted-numeric-candidate'])
def test_pinned_old_schema_results_remain_unchanged_and_closed(version):
    pins = json.loads((HERE/'execution-schema-controls.json').read_text())
    validator = Draft202012Validator(pins['budget_fragments'][version]['budget'])
    defaults = dict(model_calls=0, http_requests=0, input_tokens=None, output_tokens=None)
    assert not list(validator.iter_errors(defaults))
    unavailable = dict.fromkeys(defaults, None)
    assert list(validator.iter_errors(unavailable))
    assert list(validator.iter_errors({**defaults, 'availability': 'unknown'}))
    negative = {**defaults, 'model_calls': -1}
    assert bool(list(validator.iter_errors(negative))) == (version == 'accepted-numeric-candidate')
    e = envelope(); e['observations'] = [observation(value=0, basis='declared')]
    api.validate(e); assert not api.audit_report(e)['accounting_complete']
    assert defaults == dict(model_calls=0, http_requests=0, input_tokens=None, output_tokens=None)


@pytest.mark.parametrize('mutation', ['zero_reset', 'known_to_unknown', 'drop_raw', 'alter_pin', 'drop_attempt', 'rewrite_final'])
def test_append_only_refuses_reset_reclassification_and_loss_of_original_evidence(mutation):
    before = retry_fixture()
    before['raw_sources'] = raw_unavailable('sha256:'+'3'*64)['raw_sources']
    after = copy.deepcopy(before)
    if mutation == 'zero_reset': after['observations'][1]['value'] = 0
    elif mutation == 'known_to_unknown': after['observations'][1].update(state='unknown', value=None, basis='unavailable')
    elif mutation == 'drop_raw': after['raw_sources'] = []
    elif mutation == 'alter_pin': after['card_binding'] = 'new-association'
    elif mutation == 'drop_attempt': after['run']['attempts'] = []
    else: after['run']['outcome'] = 'completed'
    with pytest.raises(api.ContractError): api.assert_append_only(before, after)


def test_append_only_allows_new_disjoint_unit_without_reinterpreting_unknown():
    before = unknown_with_phase(); after = copy.deepcopy(before)
    after['observations'].append(observation('input_token', 8, phase='extract'))
    api.assert_append_only(before, after)
    assert after['observations'][0] == before['observations'][0]
    assert not api.audit_report(after)['accounting_complete']


def test_conflicting_old_validation_assertions_for_same_schema_refuse():
    e = raw_unavailable('sha256:'+'3'*64)
    result = copy.deepcopy(e['raw_sources'][0]['old_validation'][0])
    result.update(result='VALID', errors=[])
    e['raw_sources'][0]['old_validation'].append(result)
    rejects(e)


def test_completed_complete_inventory_cannot_silently_grow_after_seal():
    before = retry_fixture(); after = copy.deepcopy(before)
    attempt = copy.deepcopy(after['run']['attempts'][1]); attempt.update(id='attempt3', retry_of='attempt2')
    after['run']['attempts'].append(attempt)
    # Make the snapshot internally valid without relabelling old provider observations.
    after['observations'][1]['value'] = 3
    api.validate(after)
    with pytest.raises(api.ContractError): api.assert_append_only(before, after)


def test_checked_in_invented_examples_are_valid_and_report_their_actual_limits():
    examples = json.loads((HERE/'execution-cases.json').read_bytes())
    for case in examples:
        item = api.loads(json.dumps(case['envelope']))
        assert api.audit_report(item)['accounting_complete'] == case['accounting_complete']
        assert api.audit_report(item)['resource_admission'] == 'NOT_EVALUATED'
        assert api.canonical(api.loads(api.canonical(item))) == api.canonical(item)


@pytest.mark.parametrize('unit', api.ATTEMPT_UNITS)
def test_complete_attempt_inventory_cannot_omit_an_asserted_known_attempt(unit):
    e = retry_fixture()
    for attempt in e['run']['attempts']:
        attempt['unit'] = unit
    e['observations'][1].update(unit=unit, value=3)
    if unit in ('native_process', 'application_http'):
        e['observations'] = e['observations'][:2]
    rejects(e)


def logical_inventory(task_ids, logical_total=None, units=None, phases=None):
    e = complete_zero()
    for i, task_id in enumerate(task_ids):
        e['run']['attempts'].append({
            'id': 'logical-attempt' + str(i), 'logical_task_id': task_id,
            'unit': units[i] if units else 'provider_generation',
            'phase': phases[i] if phases else 'extract', 'kind': 'initial',
            'retry_of': None, 'outcome': 'failed', 'provenance_refs': ['invented-anchor']})
    for o in e['observations']:
        if o['unit'] in api.ATTEMPT_UNITS:
            o['value'] = sum(a['unit'] == o['unit'] for a in e['run']['attempts'])
        elif o['unit'] == 'logical_task':
            o['value'] = len(set(task_ids)) if logical_total is None else logical_total
    return e


@pytest.mark.parametrize('case', ['whole_zero', 'whole_under_two', 'phase_zero'])
def test_known_logical_task_total_cannot_contradict_inventoried_identities(case):
    if case == 'whole_under_two':
        e = logical_inventory(['task1', 'task2'], logical_total=1)
    else:
        e = logical_inventory(['task1'], logical_total=0 if case == 'whole_zero' else 1)
    if case == 'phase_zero':
        e['observations'].append(observation('logical_task', 0, phase='extract'))
    rejects(e)


def test_logical_identity_floor_deduplicates_retries_units_and_overlapping_phases():
    one = logical_inventory(['task1', 'task1'], logical_total=1)
    one['run']['attempts'][1].update(kind='retry', retry_of='logical-attempt0')
    assert api.audit_report(one)['accounting_complete']
    cross_unit = logical_inventory(['task1', 'task1'], logical_total=1,
                                   units=['provider_generation', 'application_http'])
    assert api.audit_report(cross_unit)['accounting_complete']
    cross_phase = logical_inventory(['task1', 'task1'], logical_total=1,
                                    phases=['search', 'extract'])
    cross_phase['observations'].extend([observation('logical_task', 1, phase=p)
                                       for p in ('search', 'extract')])
    assert api.audit_report(cross_phase)['accounting_complete']
    assert api.audit_report(logical_inventory(['task1', 'task2']))['accounting_complete']


@pytest.mark.parametrize('coverage', ['complete', 'partial', 'unknown'])
def test_task_identity_floor_never_infers_an_exact_logical_inventory(coverage):
    e = logical_inventory(['task1'], logical_total=2)
    e['run']['attempt_coverage'] = coverage
    api.validate(e)  # A task without a typed attempt can exist: no equality inference.
    e['observations'][0]['value'] = 0
    rejects(e)  # A smaller exact count still contradicts the identity already present.


@pytest.mark.parametrize('literal', ['1e5000', '1' * 5000], ids=['compact-exponent', '5000-digit-integer'])
def test_unsupported_numeric_representation_refuses_with_contract_error_before_acceptance(literal):
    e = envelope(); e['observations'] = [observation(value=1)]
    data = api.canonical(e).decode().replace('"value":1', '"value":' + literal)
    with pytest.raises(api.ContractError):
        api.loads(data)


@pytest.mark.parametrize('state', ['known', 'partial'])
def test_numeric_wire_boundary_is_consistent_across_all_pure_apis(state):
    limit = 2**53 - 1
    e = envelope(); e['observations'] = [observation(value=limit, state=state)]
    api.validate(e)
    assert api.canonical(api.loads(api.canonical(e))) == api.canonical(e)
    assert api.digest(api.loads(api.canonical(e))) == api.digest(e)
    for value in (limit + 1, float(limit + 1)):
        e['observations'][0]['value'] = value
        for method in (api.validate, api.canonical, api.digest):
            with pytest.raises(api.ContractError):
                method(e)
        with pytest.raises(api.ContractError):
            api.loads(json.dumps(e))


@pytest.mark.parametrize('surrogate', ['\ud800', '\udfff'])
def test_invalid_unicode_scalars_refuse_consistently_instead_of_later_encoding_failure(surrogate):
    e = envelope(); e['observations'] = [observation()]
    e['observations'][0]['reason'] = surrogate
    for method in (api.validate, api.canonical, api.digest):
        with pytest.raises(api.ContractError):
            method(e)
    with pytest.raises(api.ContractError):
        api.loads(json.dumps(e, ensure_ascii=True))


def test_near_bound_multibyte_utf8_and_exact_integral_decimal_roundtrip():
    e = envelope(); e['observations'] = [observation(value=2**53 - 1)]
    e['observations'][0]['reason'] = '😀' * (65536 // 4)
    data = json.dumps(e, ensure_ascii=True).replace('"value": 9007199254740991', '"value": 9007199254740991.0')
    result = api.loads(data)
    assert api.canonical(api.loads(api.canonical(result))) == api.canonical(result)
    assert api.validate(result)['components'][0]['portable_observations'] == api.validate(e)['components'][0]['portable_observations']
    assert api.digest(result) != api.digest(e)  # Original decimal kind stays bound.
    bad = copy.deepcopy(e); bad['observations'][0]['reason'] += 'x'
    for method in (api.validate, api.canonical, api.digest):
        with pytest.raises(api.ContractError):
            method(bad)


def test_parser_limits_do_not_change_global_integer_guards_or_mask_programming_faults():
    before = sys.get_int_max_str_digits()
    with pytest.raises(api.ContractError):
        api.loads('{"bad":' + '1' * 5000 + '}')
    with pytest.raises(api.ContractError):
        api.loads('[' * 1100 + '0' + ']' * 1100)
    assert sys.get_int_max_str_digits() == before


def test_unexpected_parser_programming_fault_is_not_masked(monkeypatch):
    def broken_parser(*args, **kwargs):
        raise RuntimeError('invented programming fault')
    monkeypatch.setattr(codec, 'parse', broken_parser)
    with pytest.raises(RuntimeError, match='programming fault'):
        api.loads('{}')


def selected(payload=None, c=None):
    env, artifacts, ctx = execution_bundle(payload, c)
    return env, artifacts, ctx, companion.evaluate(codec.canonical(env), artifacts, ctx,
                                                 required_profile=execution.PROFILE)


def test_no_model_legacy_zero_unknown_and_independent_measured_zero_are_distinct():
    from tests.companions.fixtures import card
    c = card()
    assert c['added']['by']['model'] == 'none'
    assert c['added']['budget']['model_calls'] == 0
    assert c['added']['budget']['input_tokens'] is None
    no_observation = selected(envelope(), c)[3]['components'][0]
    unknown = envelope(); unknown['observations'] = [observation('provider_generation', None, 'unknown', 'unavailable')]
    unavailable = selected(unknown, c)[3]['components'][0]
    measured = envelope(); measured['observations'] = [observation('provider_generation', 0)]
    env, artifacts, ctx, known = selected(measured, c)
    assert no_observation['portable_observations']['observations'] == []
    assert unavailable['portable_observations']['observations'][0]['value'] is None
    assert known['components'][0]['portable_observations']['observations'][0]['value'] == 0
    assert known['components'][0]['portable_observations']['observations'][0]['basis'] == 'measured'
    assert codec.raw_digest(artifacts['card']) == env['artifacts'][0]['sha256']
    for report in (no_observation, unavailable, known['components'][0]):
        assert report['structural_shape']['schema_valid']
        assert not report['audited_accounting']['accounting_complete']
        assert report['source_truth'] == 'ASSERTED_NOT_VERIFIED'


@pytest.mark.parametrize('version', ['1.2', '1.3', '1.4'])
@pytest.mark.parametrize('value,valid14', [(0, True), (1, True), (Decimal('1.0'), True),
                                          (-1, False), (None, False), (True, False), ('1', False)])
def test_selected_card_conditional_minima_and_own_version_controls(version, value, valid14):
    from tests.companions.fixtures import card
    c = card(version=version); c['added']['budget']['model_calls'] = value
    env, artifacts, ctx, report = selected(unknown_with_phase(), c)
    expected = valid14 if version == '1.4' else type(value) in (int, Decimal)
    assert report['components'][0]['structural_shape']['schema_valid'] == expected
    assert report['components'][0]['portable_observations']['observations'][0]['value'] is None
    assert codec.loads(artifacts['card'])['added']['budget']['model_calls'] == value


@pytest.mark.parametrize('literal,valid', [('1', True), ('true', False), ('1.0', True), ('"1"', False),
                                         ('1.0000000000000001', False)])
def test_exact_wire_count_types_only_normalize_profile_count_result(literal, valid):
    e = envelope(); e['observations'] = [observation(value=1)]
    env, artifacts, ctx = execution_bundle(e)
    wire = codec.canonical(env).replace(b'"value":1', b'"value":' + literal.encode())
    if not valid:
        with pytest.raises(ContractError):
            companion.evaluate(wire, artifacts, ctx, required_profile=execution.PROFILE)
    else:
        result = companion.evaluate(wire, artifacts, ctx, required_profile=execution.PROFILE)
        value = result['components'][0]['portable_observations']['observations'][0]['value']
        assert type(value) is int and value == 1
        assert literal.encode() in wire
        assert companion.verify_report(codec.canonical(result), wire, artifacts, ctx,
                                       required_profile=execution.PROFILE)


@pytest.mark.parametrize('alias', [True, Decimal('1.0'), '1'])
@pytest.mark.parametrize('target', ['count', 'flag'])
def test_saved_execution_report_refuses_json_type_aliases(alias, target):
    e = complete_zero(); e['observations'][0]['value'] = 1
    env, artifacts, ctx, report = selected(e)
    bad = copy.deepcopy(report)
    if target == 'count': bad['components'][0]['portable_observations']['observations'][0]['value'] = alias
    else: bad['components'][0]['audited_accounting']['accounting_complete'] = 1 if alias is True else alias
    with pytest.raises(ContractError, match='STALE_DIAGNOSTIC'):
        companion.verify_report(codec.canonical(bad), codec.canonical(env), artifacts, ctx,
                                required_profile=execution.PROFILE)


@pytest.mark.parametrize('pointer,logical,instance', [('/added/budget', '$card', '$card'),
                                                     ('', 'budget.model_calls', '$card'),
                                                     ('', '$card', 'other')])
def test_execution_requires_exact_complete_card_binding(pointer, logical, instance):
    from tools.companions.bindings import make_binding
    env, artifacts, ctx = execution_bundle()
    binding = make_binding(codec.parse(artifacts['card']), 'card', 'record', pointer, logical, instance)
    env['bindings'] = [binding]; env['components'][0]['binding_ids'] = [binding['id']]
    env['components'][0]['payload']['card_binding'] = binding['id']
    with pytest.raises(ContractError, match='complete actual card'):
        companion.evaluate(codec.canonical(env), artifacts, ctx, required_profile=execution.PROFILE)


def test_selected_execution_hash_only_or_missing_card_bytes_refuse():
    env, artifacts, ctx = execution_bundle()
    del artifacts['card']
    with pytest.raises(ContractError, match='ARTIFACT_REQUIRED'):
        companion.evaluate(codec.canonical(env), artifacts, ctx, required_profile=execution.PROFILE)


@pytest.mark.parametrize('field', ['policy_sha256', 'policy_id', 'profile'])
def test_execution_policy_and_proposal_header_cannot_be_relabelled(field):
    env, artifacts, ctx = execution_bundle()
    env['components'][0][field] = 'sha256:'+'0'*64 if field=='policy_sha256' else 'ohf-execution-provenance/proposed-1'
    with pytest.raises(ContractError):
        companion.evaluate(codec.canonical(env), artifacts, ctx, required_profile=execution.PROFILE)


@pytest.mark.parametrize('value', [1, True, Decimal('1.0'), '1'])
def test_typed_metadata_cannot_be_coerced_into_string_or_list(value):
    env, artifacts, ctx = execution_bundle()
    env['components'][0]['payload']['run']['id'] = value
    if type(value) is str:
        companion.evaluate(codec.canonical(env), artifacts, ctx, required_profile=execution.PROFILE)
    else:
        with pytest.raises(ContractError):
            companion.evaluate(codec.canonical(env), artifacts, ctx, required_profile=execution.PROFILE)
    env, artifacts, ctx = execution_bundle()
    env['components'][0]['payload']['run']['attempts'] = value
    with pytest.raises(ContractError):
        companion.evaluate(codec.canonical(env), artifacts, ctx, required_profile=execution.PROFILE)


def test_execution_roundtrip_retains_original_bytes_unknown_and_old_invalid_history(tmp_path):
    from tools.companions.retention import export_bundle, import_bundle
    env, artifacts, ctx = execution_bundle(raw_unavailable('sha256:'+'3'*64))
    export_bundle(tmp_path/'export', codec.canonical(env), artifacts, ctx, required_profile=execution.PROFILE)
    wire, recovered, report = import_bundle(tmp_path/'export', ctx, required_profile=execution.PROFILE)
    assert recovered == artifacts
    payload = codec.loads(wire)['components'][0]['payload']
    assert payload['raw_sources'] == env['components'][0]['payload']['raw_sources']
    assert payload['raw_sources'][0]['old_validation'][0]['result'] == 'INVALID'
    assert companion.verify_report(report, wire, recovered, ctx, required_profile=execution.PROFILE)


def test_execution_and_coverage_keep_their_denominators_and_results_separate():
    from tests.companions.fixtures import bundle
    env, artifacts, ctx = bundle()
    before = companion.evaluate(codec.canonical(env), artifacts, ctx, required_profile='ohf-applicability-coverage/1')
    other, _, _ = execution_bundle(complete_zero(), card_wire=artifacts['card'])
    assert other['artifacts'][0]['sha256'] == env['artifacts'][0]['sha256']
    env['bindings'] += other['bindings']; env['components'] += other['components']
    # The execution declaration references the already supplied actual declaration artifact.
    result = companion.evaluate(codec.canonical(env), artifacts, ctx, required_profile=execution.PROFILE)
    assert result['components'][0] == before['components'][0]
    assert result['components'][1]['audited_accounting']['accounting_complete']
    assert result['components'][0]['entailment_support']['admitted_support_records'] == 0


def test_execution_schema_positive_and_wrong_json_count_types():
    root = Path(__file__).resolve().parents[2]
    from tests.companions.fixtures import envelope_schema
    schema = envelope_schema()
    env, _, _ = execution_bundle(complete_zero())
    assert not list(Draft202012Validator(schema).iter_errors(env))
    env['components'][0]['payload']['observations'][0]['value'] = True
    assert list(Draft202012Validator(schema).iter_errors(env))


@pytest.mark.parametrize('value', [True, Decimal('1.0'), '1'])
def test_continuation_retains_original_numeric_kind_and_raw_source_history(value):
    e = envelope(); e['observations'] = [observation(value=1)]
    before, ba, ctx = execution_bundle(e)
    after = copy.deepcopy(before); after['components'][0]['payload']['observations'][0]['value'] = value
    with pytest.raises(ContractError):
        companion.assert_execution_continuation(codec.canonical(before), ba, codec.canonical(after), ba, ctx)


def test_applicable_coverage_does_not_substitute_for_requested_execution():
    from tests.companions.fixtures import bundle
    env, artifacts, ctx = bundle()
    with pytest.raises(ContractError, match='REQUESTED_COMPANION_MISSING'):
        companion.evaluate(codec.canonical(env), artifacts, ctx, required_profile=execution.PROFILE)


def test_bool_count_weakening_is_killed_by_typed_count_oracle():
    from tests.companions.test_mutations import variant, refusal_oracle
    bad = envelope(); bad['observations'] = [observation(value=True)]
    refusal_oracle(lambda: execution.validate(bad), 'COMPANION_EXECUTION')
    mutant = variant(execution, 'type(value) is int and', 'isinstance(value, int) and')
    with pytest.raises(AssertionError, match='required refusal'):
        refusal_oracle(lambda: mutant.validate(bad), 'COMPANION_EXECUTION')


def test_logical_floor_removal_is_killed_by_inventory_oracle():
    from tests.companions.test_mutations import variant, refusal_oracle
    bad = logical_inventory(['one', 'two'], logical_total=1)
    refusal_oracle(lambda: execution.validate(bad), 'COMPANION_EXECUTION')
    mutant = variant(execution, "observation['value'] >= len(logical_ids[scope['phase']])", 'True')
    with pytest.raises(AssertionError, match='required refusal'):
        refusal_oracle(lambda: mutant.validate(bad), 'COMPANION_EXECUTION')


def test_audit_measured_basis_removal_is_killed_by_separate_result_oracle():
    from tests.companions.test_mutations import variant
    e = complete_zero(); e['observations'][0]['basis'] = 'declared'
    def oracle(function):
        assert not function(e)['accounting_complete'], 'unmeasured promoted'
    oracle(execution.audit_report)
    mutant = variant(execution, " or observation['basis'] != 'measured'", '')
    with pytest.raises(AssertionError, match='unmeasured promoted'):
        oracle(mutant.audit_report)


def test_type_insensitive_continuation_is_killed_by_raw_kind_oracle():
    from tests.companions.test_mutations import variant, refusal_oracle
    old = envelope(); old['observations'] = [observation(value=1)]
    new = copy.deepcopy(old); new['observations'][0]['value'] = Decimal('1.0')
    refusal_oracle(lambda: execution.assert_append_only(old, new), 'COMPANION_EXECUTION')
    mutant = variant(execution, 'canonical(current[key][:len(previous[key])]) == canonical(previous[key])',
                     'current[key][:len(previous[key])] == previous[key]')
    with pytest.raises(AssertionError, match='required refusal'):
        refusal_oracle(lambda: mutant.assert_append_only(old, new), 'COMPANION_EXECUTION')


def test_provenance_alias_ids_for_identical_immutable_bytes_refuse():
    env, artifacts, ctx = execution_bundle()
    alias = copy.deepcopy(env['artifacts'][1]); alias['id'] = 'alias'
    env['artifacts'].append(alias); artifacts['alias'] = artifacts['declarations']
    source = copy.deepcopy(env['components'][0]['payload']['provenance'][0])
    source.update(id='other-anchor', artifact='alias')
    env['components'][0]['payload']['provenance'].append(source)
    with pytest.raises(ContractError, match='duplicate immutable provenance'):
        companion.evaluate(codec.canonical(env), artifacts, ctx, required_profile=execution.PROFILE)


def test_saved_execution_fixture_verifies_and_retains_card_and_declaration_bytes():
    wire = (HERE/'execution-envelope-2.json').read_bytes()
    artifacts = {'card':(HERE/'card.json').read_bytes(),
                 'declarations':(HERE/'execution-declarations.json').read_bytes()}
    from tests.companions.fixtures import context
    assert companion.verify_report((HERE/'execution-report-2.json').read_bytes(), wire, artifacts,
                                   context(), required_profile=execution.PROFILE)
    for ident, raw in artifacts.items():
        assert companion.source_bytes((HERE/'execution-report-2.json').read_bytes(), wire, artifacts,
                                      context(), required_profile=execution.PROFILE, artifact_id=ident) == raw
