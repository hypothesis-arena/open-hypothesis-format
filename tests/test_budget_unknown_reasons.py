"""Invented accounting declarations; no production telemetry or card migration."""
import copy
import json
from pathlib import Path

from jsonschema import Draft202012Validator
import pytest

from tools.strict_dates import format_checker

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / 'schema/hypothesis-1.schema.json').read_text())
VALIDATOR = Draft202012Validator(SCHEMA, format_checker=format_checker())
COUNTERS = ('model_calls', 'http_requests', 'input_tokens', 'output_tokens')
REASONS = ('producer_runtime_does_not_expose', 'partial_count', 'counter_failed',
           'count_origin_unestablished', 'not_applicable_no_language_model')


def card(release='1.4.1'):
    result = json.loads((ROOT / 'tests/fixtures/fictional/native-profile-1.4/card.json').read_text())
    result['added']['by']['model'] = 'invented-language-model'
    result['added']['budget'] = dict.fromkeys(COUNTERS, 1)
    if release is None:
        result['added']['by'].pop('standard_release', None)
    else:
        result['added']['by']['standard_release'] = {'version': release}
    return result


def errors(raw, schema=SCHEMA):
    return list(Draft202012Validator(schema, format_checker=format_checker()).iter_errors(raw))


def unknown(raw, key, reason='producer_runtime_does_not_expose'):
    budget = raw['added']['budget']
    budget[key] = None
    budget.setdefault('unknown_reasons', {})[key] = reason
    return raw


@pytest.mark.parametrize('key', COUNTERS)
@pytest.mark.parametrize('value,admitted', [(0, True), (1, True), (1.0, True), (-1, False),
                                         (True, False), ('1', False), (1.5, False),
                                         ([], False), ({}, False)])
def test_known_counter_types_and_zero(key, value, admitted):
    raw = card()
    raw['added']['budget'][key] = value
    assert (not errors(raw)) is admitted


@pytest.mark.parametrize('key', COUNTERS)
@pytest.mark.parametrize('reason', REASONS[:-1])
def test_null_with_each_closed_unknown_reason(key, reason):
    raw = unknown(card(), key, reason)
    assert not errors(raw)
    assert raw['added']['budget'][key] is None
    assert raw['added']['budget']['unknown_reasons'][key] == reason


@pytest.mark.parametrize('key', COUNTERS)
def test_null_requires_its_own_reason(key):
    raw = card()
    raw['added']['budget'][key] = None
    found = errors(raw)
    assert any(e.validator == 'required' and 'unknown_reasons' in e.message for e in found)
    # A reason for another field cannot satisfy this field's obligation.
    other = next(k for k in COUNTERS if k != key)
    unknown(raw, other, 'partial_count')
    assert any(e.validator == 'required' and key in e.message for e in errors(raw))


@pytest.mark.parametrize('key', COUNTERS)
def test_known_value_refuses_a_reason_even_if_other_field_is_unknown(key):
    raw = card()
    unknown(raw, next(k for k in COUNTERS if k != key))
    raw['added']['budget']['unknown_reasons'][key] = 'partial_count'
    assert errors(raw)


@pytest.mark.parametrize('reason', ['', 'unknown', 'not_counted', None, 1, True, [], {}])
def test_reason_vocabulary_and_type_are_closed(reason):
    assert errors(unknown(card(), 'http_requests', reason))


@pytest.mark.parametrize('value', [{}, None, [], 'partial_count',
                                  {'extra': 'partial_count'},
                                  {'http_requests': 'partial_count', 'extra': 'partial_count'}])
def test_reason_container_is_closed_and_nonempty(value):
    raw = card()
    raw['added']['budget']['http_requests'] = None
    raw['added']['budget']['unknown_reasons'] = value
    assert errors(raw)


def test_all_unknowns_and_mixed_known_unknown_do_not_invent_zero():
    raw = card()
    for key in COUNTERS:
        unknown(raw, key, 'partial_count')
    assert not errors(raw)
    assert set(raw['added']['budget']['unknown_reasons']) == set(COUNTERS)
    assert all(raw['added']['budget'][key] is None for key in COUNTERS)
    del raw['added']['budget']['unknown_reasons']['model_calls']
    raw['added']['budget']['model_calls'] = 0
    assert not errors(raw)
    # A partial subtotal has no admission as a total plus a partial-count reason.
    raw['added']['budget']['unknown_reasons']['model_calls'] = 'partial_count'
    assert errors(raw)


@pytest.mark.parametrize('key', COUNTERS)
@pytest.mark.parametrize('model', ['none', 'invented-language-model'])
def test_token_inapplicability_is_distinct_from_unknown(key, model):
    raw = unknown(card(), key, 'not_applicable_no_language_model')
    raw['added']['by']['model'] = model
    raw['added']['budget']['model_calls'] = 0
    if key == 'model_calls':
        raw['added']['budget'][key] = None
    assert (not errors(raw)) is (key in COUNTERS[2:] and model == 'none')


def test_inapplicable_tokens_require_known_zero_model_calls():
    raw = unknown(card(), 'input_tokens', 'not_applicable_no_language_model')
    raw['added']['by']['model'] = 'none'
    assert errors(raw)
    raw['added']['budget']['model_calls'] = 0
    assert not errors(raw)
    unknown(raw, 'model_calls', 'producer_runtime_does_not_expose')
    assert errors(raw)


@pytest.mark.parametrize('release', [None, '1.4.0'])
@pytest.mark.parametrize('key', COUNTERS)
def test_retained_1_4_rules_never_infer_new_rule_from_tool_version(release, key):
    raw = card(release)
    assert not errors(raw)
    raw['added']['budget'][key] = None
    assert (not errors(raw)) is (key in COUNTERS[2:])
    raw['added']['budget']['unknown_reasons'] = {key: 'partial_count'}
    assert errors(raw)


@pytest.mark.parametrize('release', ['1.4.1', '1.4.2', '1.4.10'])
def test_schema_selects_positive_patch_releases(release):
    # Whether the tool knows this release remains the release checker's duty.
    assert not errors(unknown(card(release), 'model_calls', 'partial_count'))


@pytest.mark.parametrize('release', ['1.3.1', '1.5.1', '01.4.1', '1.04.1', '1.4.01',
                                    '1.4', '1.4.1\n', '', None, 1, True])
def test_missing_or_malformed_selector_cannot_admit_new_budget(release):
    assert errors(unknown(card(release), 'model_calls', 'partial_count'))


def test_old_formats_keep_original_budget_shape():
    # Compare exact scoped budget constraints, avoiding unrelated format rules.
    from tests.test_ohf_1_4 import legacy_invented
    for version in ['1.0', '1.1', '1.2', '1.3']:
        raw = legacy_invented(version)
        assert not errors(raw)
        for key in COUNTERS:
            changed = copy.deepcopy(raw)
            changed['added']['budget'][key] = None
            assert (not errors(changed)) is (key in COUNTERS[2:])
            changed['added']['budget']['unknown_reasons'] = {key: 'partial_count'}
            assert errors(changed)


def test_accounting_contract_has_complete_partial_writer_and_import_boundaries():
    text = (ROOT / 'spec/README.md').read_text()
    for statement in (
        'The totals cover the complete production of the card, including retries and all contributing production steps.',
        'A count of one converter run is partial when other contributing work is not covered.',
        'A builder never writes fixed literal defaults or guessed totals.',
        'If a complete counter is available, the writer supplies its integer result.',
        'Zero means a complete count of zero; it never stands for an unknown or partial total.',
        'The checker verifies the declaration shape, not whether a producer could count or whether its counter covered the complete work.',
        'When importing an existing record, the retained evidence does not establish a counted total for the complete producing scope.',
    ):
        assert statement in text


def test_release_checker_admits_known_patch_and_refuses_unknown_future_patch():
    from tools.check_refs import check_release
    selected = card('1.4.1')
    found = []
    check_release(selected, found)
    assert not found
    future = card('1.4.99')
    assert not errors(unknown(future, 'model_calls', 'partial_count'))
    check_release(future, found)
    assert {e['code'] for e in found} == {'REF_RELEASE_UNKNOWN'}
    wrong_minor = card('1.3.1')
    found = []
    check_release(wrong_minor, found)
    assert {e['code'] for e in found} == {'REF_RELEASE_VERSION'}


@pytest.mark.parametrize('key', COUNTERS)
def test_all_four_totals_remain_required(key):
    raw = card()
    del raw['added']['budget'][key]
    found = errors(raw)
    assert any(e.validator == 'required' and key in e.message for e in found)


def test_converter_metadata_recipe_is_scoped_to_the_selected_accounting_rules():
    text = (ROOT / 'spec/README.md').read_text()
    for statement in (
        'Under the retained accounting rules, without the explicit 1.4.1 selector, an added zone written without a language model uses',
        'With the explicit 1.4.1 selector, `added.by.model` `"none"` describes only the added-zone converter and does not determine any whole-card total.',
        'Earlier language-model work must be included in the totals; incomplete totals are null with the applicable reason.',
        'A null token count may use `not_applicable_no_language_model` only when no language model was used anywhere in the complete card-producing scope,',
    ):
        assert statement in text
    assert ('When the added zone was written without a language model, '
            '`added.by.model` is `"none"`, `added.budget.model_calls` is 0') not in text


@pytest.mark.parametrize('release', [None, '1.4.0'])
def test_retained_no_model_converter_convention_is_schema_valid(release):
    raw = card(release)
    raw['added']['by']['model'] = 'none'
    raw['added']['budget'] = {'model_calls': 0, 'http_requests': 1,
                              'input_tokens': None, 'output_tokens': None}
    assert not errors(raw)
    assert 'unknown_reasons' not in raw['added']['budget']


def test_no_model_converter_allows_earlier_whole_card_language_model_work():
    # An invented declaration; schema admission does not establish the count's truth.
    raw = card('1.4.1')
    raw['added']['by']['model'] = 'none'
    raw['added']['budget'] = {'model_calls': 7, 'http_requests': 3,
                              'input_tokens': 11, 'output_tokens': 13}
    assert not errors(raw)
    assert raw['added']['budget']['model_calls'] == 7
    assert (raw['added']['budget']['input_tokens'],
            raw['added']['budget']['output_tokens']) == (11, 13)


def test_no_model_converter_does_not_turn_partial_whole_card_counts_into_zero():
    raw = card('1.4.1')
    raw['added']['by']['model'] = 'none'
    for key in ('model_calls', 'input_tokens', 'output_tokens'):
        unknown(raw, key, 'partial_count')
    assert not errors(raw)
    assert all(raw['added']['budget'][key] is None
               for key in ('model_calls', 'input_tokens', 'output_tokens'))
    assert set(raw['added']['budget']['unknown_reasons'].values()) == {'partial_count'}

@pytest.mark.parametrize('key', COUNTERS)
def test_unlisted_estimated_reason_refuses_at_every_total(key):
    raw = unknown(card(), key, 'estimated')
    found = errors(raw)
    assert any(e.validator == 'enum'
               and list(e.absolute_path) == ['added', 'budget', 'unknown_reasons', key]
               for e in found)


def test_budget_reason_enum_matches_both_normative_tables():
    import re

    text = (ROOT / 'spec/README.md').read_text()
    accounting = text.split('## Budget accounting\n', 1)[1].split('\n## ', 1)[0]
    table = re.findall(r'^\|\s*`([^`]+)`\s*\|', accounting, re.M)
    types = (ROOT / 'spec/serialized-types.md').read_text()
    entry = types.split('## Type `type:$defs/BudgetNullReason`\n', 1)[1].split('\n## ', 1)[0]
    forms = re.findall(r'\benum (\[[^\n]+?\])\.', entry)
    assert len(forms) == 1
    serialized = json.loads(forms[0])
    schema = SCHEMA['$defs']['BudgetNullReason']['enum']
    assert table and len(table) == len(set(table))
    assert len(schema) == len(set(schema))
    assert len(serialized) == len(set(serialized))
    assert set(schema) == set(table) == set(serialized)


def test_known_totals_require_empty_reason_object_to_be_omitted():
    raw = card('1.4.1')
    assert not errors(raw)
    raw['added']['budget']['unknown_reasons'] = {}
    found = errors(raw)
    assert any(e.validator == 'minProperties'
               and list(e.absolute_path) == ['added', 'budget', 'unknown_reasons']
               for e in found)
