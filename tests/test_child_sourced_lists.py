"""Invented 1.4.2 source-mode controls; source support is not assessed here."""
import copy
import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator

from tools import check_ledger as ledger, check_refs, check_completeness
from tools.content_hash import content_hash
from tools.strict_dates import format_checker
from tests.test_ledger_source_units import supplied

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ('uncertainties', 'alternative_explanations', 'opens', 'explains')
SCHEMA = json.loads((ROOT / 'schema/hypothesis-1.schema.json').read_bytes())


def card(kind='uncertainties', release='1.4.2', parent=False):
    raw = json.loads((ROOT / 'tests/fixtures/fictional/native-profile-1.4/card.json').read_bytes())
    _, wrapper, pointer = supplied(kind, child_src='p1')
    for i, record in enumerate(wrapper['value']):
        record['src'] = 'p' + str(i + 1)
        if 'atom_refs' in record:
            record['atom_refs'] = ['a_main']
    if parent:
        wrapper['src'] = 'p3'
    else:
        del wrapper['src']
    raw['added']['budget'] = dict.fromkeys(('model_calls', 'http_requests', 'input_tokens', 'output_tokens'), 0)
    raw['added']['layers']['core'][kind] = wrapper
    if release is None:
        raw['added']['by'].pop('standard_release', None)
    else:
        raw['added']['by']['standard_release'] = {'version': release}
    return raw, wrapper, pointer


def errors(raw):
    return list(Draft202012Validator(SCHEMA, format_checker=format_checker()).iter_errors(raw))


def own_items(raw, pointer):
    return [item for item in ledger.value_items(raw) if item['pointer'].startswith(pointer)]


# D01: explicit selection, including no vacuous activation through missing context.
@pytest.mark.parametrize('kind', FIELDS)
@pytest.mark.parametrize('release,admitted', [(None, False), ('1.4.0', False), ('1.4.1', False),
    ('1.4.2', True), ('1.4.99', False), ('1.5.0', False), ('01.4.2', False)])
def test_d01_explicit_release_matrix(kind, release, admitted):
    raw, _, _ = card(kind, release)
    assert (not errors(raw)) is admitted
    assert (not ledger.source_mode_errors(raw)) is admitted
    if not admitted:
        assert ledger.source_mode_errors(raw)[0]['code'] == 'REF_SOURCE_MODE'
    else:
        assert check_refs.input_errors(raw) == []


@pytest.mark.parametrize('kind', FIELDS)
@pytest.mark.parametrize('bad', [None, '', ' ', 1, True, [], {}, 'missing-source'])
def test_d02_every_child_needs_a_valid_resolved_source(kind, bad):
    raw, wrapper, pointer = card(kind)
    assert not errors(raw) and not ledger.source_mode_errors(raw)
    wrapper['value'][1]['src'] = bad
    found = ledger.source_mode_errors(raw)
    assert found and found[0]['code'] == 'REF_SOURCE_MODE'
    assert not check_refs.check(raw)['valid']
    with pytest.raises(ledger.SourceModeError) as exc:
        ledger.value_items(raw)
    assert exc.value.code == 'REF_SOURCE_MODE' and exc.value.path.startswith(pointer)


@pytest.mark.parametrize('kind', FIELDS)
def test_d02_missing_one_child_source_is_not_inherited(kind):
    raw, wrapper, _ = card(kind)
    del wrapper['value'][1]['src']
    assert errors(raw) and ledger.source_mode_errors(raw)


@pytest.mark.parametrize('kind', FIELDS)
@pytest.mark.parametrize('bad', [[], {}, None, True, 1, 'records', {'0': {}}])
def test_d03_nonempty_array_is_not_a_vacuous_or_coercible_condition(kind, bad):
    raw, wrapper, _ = card(kind)
    wrapper['value'] = bad
    assert errors(raw) and ledger.source_mode_errors(raw)


@pytest.mark.parametrize('kind', FIELDS)
@pytest.mark.parametrize('bad', [None, '', ' ', [], 1, True])
def test_d03_invalid_present_parent_is_never_absence(kind, bad):
    raw, wrapper, _ = card(kind)
    wrapper['src'] = bad
    assert errors(raw)
    assert not check_refs.check(raw)['valid']


@pytest.mark.parametrize('kind', FIELDS)
def test_d04_child_only_has_no_parent_assessment_or_extra_member(kind):
    raw, wrapper, _ = card(kind)
    assert not errors(raw)
    for key, value in [('assessment', {}), ('source_mode', 'children'), ('other', None)]:
        wrapper[key] = value
        assert errors(raw) and ledger.source_mode_errors(raw)
        del wrapper[key]
    assert not errors(raw)


@pytest.mark.parametrize('kind', FIELDS)
def test_d05_parent_claim_is_complete_even_when_every_child_is_sourced(kind):
    raw, wrapper, pointer = card(kind, parent=True)
    before = copy.deepcopy(raw)
    items = own_items(raw, pointer)
    assert [item['pointer'] for item in items] == [pointer, pointer + '/value/0', pointer + '/value/1']
    assert items[0]['value'] == wrapper['value']
    assert items[0]['src'] == 'p3'
    assert [item['src'] for item in items[1:]] == ['p1', 'p2']
    assert raw == before


@pytest.mark.parametrize('kind', FIELDS)
def test_d06_no_parent_item_or_active_parent_verdict(kind):
    raw, _, pointer = card(kind)
    items = own_items(raw, pointer)
    assert [item['pointer'] for item in items] == [pointer + '/value/0', pointer + '/value/1']
    record = copy.deepcopy(raw['added']['integrity']['entailment'][0])
    record.update(pointer=pointer, basis='src')
    raw['added']['integrity']['entailment'] = [record]
    raw['content_hash'] = content_hash(raw)
    led = ledger.new_ledger(raw)
    found = ledger.check(raw, led)
    assert any(pointer + ' (src): record for a value that is not sourced' in row for row in found)
    raw['added']['integrity']['entailment'] = []
    found = ledger.check(raw, ledger.new_ledger(raw))
    assert any(pointer + '/value/1 (src): no entailment record' in row for row in found)


@pytest.mark.parametrize('kind', FIELDS)
def test_d07_logical_paths_and_reference_names_survive_value_only_wrapper(kind):
    raw, wrapper, pointer = card(kind)
    assert ledger.logical_path(raw, pointer + '/value/0') == 'core.' + kind + '[]'
    assert ledger._resolve(raw, pointer + '/value/0') == wrapper['value'][0]
    assert ledger._resolve(raw, pointer + '/0') == wrapper['value'][0]
    nodes = list(check_refs.zone_nodes(raw, 'added'))
    assert any(logical == 'core.' + kind + '[].id' and node == wrapper['value'][0]['id']
               for logical, _, node in nodes)
    if kind == 'alternative_explanations':
        assert ledger._records(raw['added']['layers'], 'alternative') == wrapper['value']
    assert ledger._value({'value': ['unrelated']}) == {'value': ['unrelated']}


@pytest.mark.parametrize('reader', [ledger.value_items, ledger.sourced,
    lambda raw: list(check_refs.zone_nodes(raw, 'added')),
    lambda raw: ledger.logical_path(raw, '/added/layers/core/uncertainties/value/0'),
    lambda raw: ledger._resolve(raw, '/added/layers/core/uncertainties/0')])
@pytest.mark.parametrize('release', [None, '1.4.1', '1.4.99'])
def test_d08_direct_readers_refuse_without_eligible_context(reader, release):
    raw, _, _ = card(release=release)
    with pytest.raises(ValueError) as exc:
        reader(raw)
    assert exc.value.code == 'REF_SOURCE_MODE'
    assert exc.value.errors[0]['path'] == '/added/layers/core/uncertainties'


def test_d09_parent_history_and_whole_card_identity_are_not_erased():
    old, _, pointer = card(parent=True)
    new = copy.deepcopy(old)
    del new['added']['layers']['core']['uncertainties']['src']
    assert content_hash(new) != content_hash(old)
    history = {pointer + '|src': [{'value_sha256': 'sha256:' + '1' * 64,
        'passage_sha256': 'sha256:' + '2' * 64, 'checked_at': '2026-01-01T00:00:00Z', 'verdict': 'no'}]}
    led = ledger.new_ledger(old, copy.deepcopy(history))
    before = copy.deepcopy(led)
    new['added']['integrity']['entailment'] = []
    assert ledger.summary(new, led) == ([], 1, 1)
    assert led == before and led['entries'][pointer + '|src'][0]['verdict'] == 'no'


def test_d10_reuse_requires_exact_value_and_passage_not_pointer():
    raw, wrapper, pointer = card()
    first = own_items(raw, pointer)[0]
    history = [{'value_sha256': ledger.value_sha256(first['value']),
                'passage_sha256': ledger.passage_sha256('passage A'),
                'verdict': 'no', 'checked_at': '2026-01-01T00:00:00Z'}]
    assert ledger.active(history, ledger.value_sha256(first['value']), ledger.passage_sha256('passage A')) == history
    changed = copy.deepcopy(first['value']); changed['question'] = 'Different invented question.'
    assert not ledger.active(history, ledger.value_sha256(changed), ledger.passage_sha256('passage A'))
    assert not ledger.active(history, ledger.value_sha256(first['value']), ledger.passage_sha256('passage B'))
    wrapper['value'].reverse()
    assert own_items(raw, pointer)[0]['value'] != first['value']


@pytest.mark.parametrize('kind', FIELDS)
@pytest.mark.parametrize('version', ['1.0', '1.1', '1.2', '1.3', '1.4'])
def test_d11_retained_source_forms_keep_the_same_payload_and_roster(kind, version):
    raw, wrapper, pointer = supplied(kind, version=version)
    items = ledger.value_items(raw)
    assert [item['pointer'] for item in items] == [pointer, pointer + '/value/0']
    assert items[0]['value'] == wrapper['value']
    del wrapper['src']
    with pytest.raises(ledger.SourceModeError):
        ledger.value_items(raw)


def test_d12_structural_completeness_does_not_become_list_exhaustiveness():
    raw, _, _ = card(parent=True)
    before = check_completeness.check(raw, [], [], [], [])
    del raw['added']['layers']['core']['uncertainties']['src']
    assert check_completeness.check(raw, [], [], [], []) == before
    assert all('uncertaint' not in key and 'exhaust' not in key
               for rows in check_completeness.CONDITIONS.values() for key, _ in rows)


def test_d13_no_coverage_contract_is_inferred_from_child_checks():
    text = (ROOT / 'spec/README.md').read_text().split('## Child-sourced core lists\n', 1)[1]
    assert 'Neither the list check nor all element checks prove' in text
    assert 'a source-scope inventory or coverage contract is separate and is not defined by this release' in text
    assert 'source_mode' not in SCHEMA['$defs']['added:core.uncertainties[]:children']['properties']


# D14/D15/D16: Standard owns the roster and closed definition. Actual E
# conformance and both exact pair executions are required in the coordinated E PR.
@pytest.mark.parametrize('kind', FIELDS)
def test_d14_ordinary_item_contract_has_no_synthetic_or_filtered_parent(kind):
    raw, wrapper, pointer = card(kind)
    expected = [{'pointer': pointer + '/value/' + str(i), 'basis': 'src', 'src': row['src'],
                 'value': {k: v for k, v in row.items() if k != 'src'}}
                for i, row in enumerate(wrapper['value'])]
    assert own_items(raw, pointer) == expected
    wrapper['src'] = 'p3'
    assert own_items(raw, pointer) == [{'pointer': pointer, 'basis': 'src', 'src': 'p3',
                                     'value': wrapper['value']}] + expected


def test_d15_native_supported_shape_does_not_activate_the_four_lists():
    d = json.loads((ROOT / 'spec/renderer-profiles/native-relational-4.json').read_bytes())
    assert d['epoch'] == 2 and d['standard_release'] == '1.4.2'
    assert d['supported_shape']['core'] == ['statement', 'scope', 'kind', 'atoms']
    assert not set(FIELDS) & set(d['supported_shape']['core'])


def test_d16_successor_definition_resolves_actual_source_pins():
    import hashlib
    d = json.loads((ROOT / 'spec/renderer-profiles/native-relational-4.json').read_bytes())
    for path, pin in d['dependencies'].items():
        assert pin == 'sha256:' + hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
    assert json.loads((ROOT / 'spec/renderer-profiles/native-relational-3.json').read_bytes())['standard_release'] == '1.4.1'


def test_d17_old_and_new_context_schemas_refuse_cross_selection():
    from tools.companions.context import Context, REGISTRY_PATH
    from tests.companions.fixtures import envelope_schema
    assert REGISTRY_PATH == 'spec/companion-policies/context-4.json'
    old = json.loads((ROOT / 'schema/companion-envelope-3.schema.json').read_bytes())
    new = envelope_schema()
    fixture = ROOT / 'tests/companions/fixtures'
    old_env = json.loads((fixture / 'envelope-3.json').read_bytes())
    new_env = json.loads((fixture / 'envelope-4.json').read_bytes())
    for schema, good, bad in [(old, old_env, new_env), (new, new_env, old_env)]:
        assert not list(Draft202012Validator(schema).iter_errors(good))
        found = list(Draft202012Validator(schema).iter_errors(bad))
        assert found and all(e.validator == 'const' for e in found)
    assert Context.from_repo().identity['release'] == '1.4.2'


def test_d18_concrete_applicability_and_source_contracts_are_checked():
    from tools.check_spec_coverage import check_root
    check_root(ROOT)
    text = (ROOT / 'spec/serialized-types.md').read_text()
    for name in FIELDS:
        assert 'type:$defs/added:core.' + name + '[]:children' in text
    assert 'every record with its own valid resolved source' in text


@pytest.mark.parametrize('kind', FIELDS)
def test_full_reference_checker_accepts_the_new_mode_with_each_record_bound(kind):
    raw, _, pointer = card(kind)
    template = copy.deepcopy(raw['added']['integrity']['entailment'][0])
    for item in own_items(raw, pointer):
        record = copy.deepcopy(template)
        record.update(pointer=item['pointer'], basis='src')
        raw['added']['integrity']['entailment'].append(record)
    result = check_refs.check(raw)
    assert result['valid'], result['errors']


def test_alternative_target_id_and_pointer_have_the_same_source_bound_referent():
    raw, wrapper, pointer = card('alternative_explanations')
    by_id = ledger.target_statement(raw, {'target_ref': 'a1'})
    by_pointer = ledger.target_statement(raw, {'target_ref': {'kind': 'card', 'pointer': pointer + '/value/0'}})
    assert by_id['targets']['added']['record'] == by_pointer['targets']['added']['record']
    assert by_id['targets']['added']['record']['claim_or_ref'] == wrapper['value'][0]['claim_or_ref']


@pytest.mark.parametrize('release', ['1.4.99', '1.5.0'])
def test_full_admission_refuses_unknown_release_even_with_a_sourced_parent(release):
    raw, _, _ = card(release=release, parent=True)
    assert not errors(raw)
    result = check_refs.check(raw)
    assert not result['valid'] and any(row['code'] in ('REF_RELEASE_UNKNOWN','REF_RELEASE_VERSION') for row in result['errors'])


@pytest.mark.parametrize('release', [None, '1.4.1', '1.4.99'])
def test_ledger_check_and_cli_refuse_an_ineligible_mode_before_loading_passages(release, tmp_path, capsys):
    raw, _, _ = card(release=release)
    found = ledger.check(raw, ledger.new_ledger(raw))
    assert found and found[0].startswith('REF_SOURCE_MODE: /added/layers/core/uncertainties:')
    path = tmp_path / 'invented-card.json'
    path.write_text(json.dumps(raw))
    assert ledger.main([str(path), str(tmp_path / 'absent-ledger.json'), str(tmp_path / 'no-source-workdir')]) == 1
    result = json.loads(capsys.readouterr().out)
    assert result['valid'] is False and result['errors'][0]['code'] == 'REF_SOURCE_MODE'


# S2: direct readers need the format gate even when a caller omits full admission.
NON_14_FORMATS = ('1.0', '1.1', '1.2', '1.3', '1.5', None, True, 1.4)


@pytest.mark.parametrize('kind', FIELDS)
@pytest.mark.parametrize('version', NON_14_FORMATS)
def test_direct_source_mode_errors_require_format_14_as_well_as_release(kind, version):
    raw, _, pointer = card(kind, '1.4.2')
    raw['standard_version'] = version
    found = ledger.source_mode_errors(raw)
    assert found and {row['code'] for row in found} == {'REF_SOURCE_MODE'}
    assert {row['path'] for row in found} == {pointer}


@pytest.mark.parametrize('reader', ['sourced', 'resolve', 'logical_path', 'target_statement'])
@pytest.mark.parametrize('kind', FIELDS)
@pytest.mark.parametrize('version', NON_14_FORMATS)
def test_each_direct_ledger_reader_requires_format_14(kind, version, reader):
    raw, _, pointer = card(kind, '1.4.2')
    raw['standard_version'] = version
    calls = {
        'sourced': lambda: ledger.sourced(raw),
        'resolve': lambda: ledger._resolve(raw, pointer + '/value/0'),
        'logical_path': lambda: ledger.logical_path(raw, pointer + '/value/0'),
        'target_statement': lambda: ledger.target_statement(raw, {'target_ref': 'a_main'}),
    }
    try:
        value = calls[reader]()
    except ledger.SourceModeError as error:
        assert error.code == 'REF_SOURCE_MODE' and error.path == pointer
        assert error.errors and all(row['code'] == 'REF_SOURCE_MODE' for row in error.errors)
    except Exception as error:
        pytest.fail('Expected structured REF_SOURCE_MODE, got ' + type(error).__name__)
    else:
        pytest.fail('Expected REF_SOURCE_MODE before direct reader dispatch; got ' + repr(value))


@pytest.mark.parametrize('kind', FIELDS)
@pytest.mark.parametrize('version', NON_14_FORMATS)
def test_direct_ledger_check_requires_format_14_before_hash_and_history(kind, version):
    raw, _, pointer = card(kind, '1.4.2')
    raw['standard_version'] = version
    try:
        found = ledger.check(raw, ledger.new_ledger(raw))
    except Exception as error:
        pytest.fail('Expected REF_SOURCE_MODE before ledger checks, got ' + type(error).__name__)
    assert len(found) == 1
    assert found[0].startswith('REF_SOURCE_MODE: ' + pointer + ':')


@pytest.mark.parametrize('kind', FIELDS)
@pytest.mark.parametrize('version', NON_14_FORMATS)
def test_ledger_cli_requires_format_14_before_ledger_loading(kind, version, tmp_path, capsys):
    raw, _, pointer = card(kind, '1.4.2')
    raw['standard_version'] = version
    source = tmp_path / 'invented-card.json'
    source.write_text(json.dumps(raw))
    ledger_path = tmp_path / 'invented-ledger.json'
    ledger_path.write_text(json.dumps(ledger.new_ledger(raw)))
    try:
        result = ledger.main([str(source), str(ledger_path)])
    except Exception as error:
        pytest.fail('Expected structured CLI REF_SOURCE_MODE, got ' + type(error).__name__)
    text = capsys.readouterr().out
    assert result == 1 and text.startswith('{'), 'Expected structured JSON source-mode refusal: ' + text
    report = json.loads(text)
    assert report['valid'] is False and len(report['errors']) == 1
    assert report['errors'][0]['code'] == 'REF_SOURCE_MODE'
    assert report['errors'][0]['path'] == pointer


@pytest.mark.parametrize('reader', ['sourced', 'resolve', 'logical_path', 'target_statement', 'check'])
@pytest.mark.parametrize('kind', FIELDS)
def test_valid_14_direct_reader_control_keeps_child_only_mode(kind, reader):
    raw, wrapper, pointer = card(kind, '1.4.2')
    assert ledger.source_mode_errors(raw) == []
    if reader == 'sourced':
        nodes = dict(ledger.sourced(raw))
        assert pointer not in nodes and nodes[pointer + '/value/0'] == wrapper['value'][0]
    elif reader == 'resolve':
        assert ledger._resolve(raw, pointer + '/value/0') == wrapper['value'][0]
    elif reader == 'logical_path':
        assert ledger.logical_path(raw, pointer + '/value/0') == 'core.' + kind + '[]'
    elif reader == 'target_statement':
        assert ledger.target_statement(raw, {'target_ref': 'a_main'})['kind'] == 'atom'
    else:
        assert not any('REF_SOURCE_MODE' in row for row in ledger.check(raw, ledger.new_ledger(raw)))


# S7: this helper recognizes a closed structural form; it does not admit a card.
@pytest.mark.parametrize('kind', FIELDS)
@pytest.mark.parametrize('extra', ['assessment', 'other'])
def test_direct_child_list_classifier_requires_exact_value_only_members(kind, extra):
    raw, wrapper, pointer = card(kind)
    assert ledger._child_list_value(pointer, wrapper)
    modified = copy.deepcopy(wrapper)
    modified[extra] = {}
    assert not ledger._child_list_value(pointer, modified)
    assert not ledger._child_list_value(pointer.replace('/added/', '/author/'), wrapper)
    assert not ledger._child_list_value('/added/layers/core/atoms', wrapper)


def test_alternative_record_reader_preserves_author_locator_wrapper_and_rejects_normalising_extra_members():
    raw, wrapper, _ = card('alternative_explanations')
    plain_records = copy.deepcopy(wrapper['value'])
    for row in plain_records:
        row.pop('src')
    # Valid author alternatives keep the value+locator wrapper. _records receives layers.
    author_wrapper = {'value': plain_records, 'locator': 'Invented author passage locator.'}
    fragment = SCHEMA['$defs']['author:core.alternative_explanations[]']
    assert not list(Draft202012Validator({'$defs': SCHEMA['$defs'], **fragment}).iter_errors(author_wrapper))
    author_layers = {'core': {'alternative_explanations': author_wrapper}}
    assert ledger._records(author_layers, 'alternative') is plain_records
    assert ledger._records(raw['added']['layers'], 'alternative') is wrapper['value']
    unsupported = {'value': copy.deepcopy(plain_records), 'other': {}}
    other_layers = {'core': {'alternative_explanations': unsupported}}
    # Do not coerce a schema-invalid value-plus-extra object into a supported array.
    assert ledger._records(other_layers, 'alternative') is unsupported


# S8: source-less recognition belongs only to the added-zone walker.
@pytest.mark.parametrize('kind', ['uncertainties', 'alternative_explanations'])
def test_author_value_only_wrapper_is_not_projected_into_a_valid_identifier_namespace(kind):
    raw, wrapper, _ = card(kind)
    rows = copy.deepcopy(wrapper['value'])
    for i, row in enumerate(rows):
        row['id'] = 'unsupported_author_' + str(i)
        row.pop('src')
    raw['author']['layers']['core'][kind] = {'value': rows}
    logical = 'core.' + kind
    nodes = list(check_refs.walk(raw['author']['layers']['core'][kind], logical, 'author.' + logical))
    assert not any(path == logical + '[].id' for path, _, _ in nodes)
    found = check_refs.identifiers(raw, [])
    namespace = 'uncertainty' if kind == 'uncertainties' else 'alternative'
    assert not {'unsupported_author_0', 'unsupported_author_1'} & found[namespace]


@pytest.mark.parametrize('kind', FIELDS)
@pytest.mark.parametrize('shape', ['author_value_only', 'added_extra_member'])
def test_schema_refused_source_shapes_never_dispatch_to_reference_helpers(kind, shape, monkeypatch):
    raw, wrapper, _ = card(kind)
    if shape == 'author_value_only':
        raw['author']['layers']['core'][kind] = {'value': copy.deepcopy(wrapper['value'])}
        path = '/author/layers/core/' + kind
    else:
        wrapper['other'] = {}
        path = '/added/layers/core/' + kind
        assert ledger.source_mode_errors(raw)[0]['code'] == 'REF_SOURCE_MODE'
    assert errors(raw)
    def forbidden(*args, **kwargs):
        pytest.fail('Schema-refused input reached a reference/identifier helper')
    monkeypatch.setattr(check_refs, 'identifiers', forbidden)
    monkeypatch.setattr(check_refs, 'check_references', forbidden)
    result = check_refs.check(raw)
    assert result['valid'] is False
    assert all(row['code'] == 'REF_INPUT_SCHEMA' for row in result['errors'])
    assert any(row['path'].startswith(path) for row in result['errors'])
