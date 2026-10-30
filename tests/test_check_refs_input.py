"""Malformed card inputs refuse at admission, before reference helpers inspect them."""
import ast
import copy
import json
from pathlib import Path
import sys

import pytest

from tools import check_refs
from tools.strict_json import load

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / 'tests/fixtures/fictional/fx_eight.json'


def card():
    return copy.deepcopy(load(FIXTURE))


def refused(document, prefix='/'):
    result = check_refs.check(document)
    assert result['valid'] is False
    assert result['errors']
    assert all(row['code'] == 'REF_INPUT_SCHEMA' for row in result['errors'])
    assert any(row['path'].startswith(prefix) for row in result['errors'])
    assert all(isinstance(row['message'], str) and row['message'] for row in result['errors'])
    assert result['completeness'] is None
    assert not result['comparable']
    return result


@pytest.mark.parametrize('value', [None, [], 'card', 1, True])
def test_wrong_root_refuses(value):
    refused(value)


@pytest.mark.parametrize('value', [None, [], 'verification', 1, True, {}])
def test_source_verification_null_wrong_type_and_missing_status(value):
    document = card()
    document['added']['source_verification'] = value
    refused(document, '/added/source_verification')


def test_source_verification_missing_sha256_refuses():
    document = card()
    document['added']['source_verification'] = {'status': 'refetched_match'}
    refused(document, '/added/source_verification')


@pytest.mark.parametrize('path', [
    ('added',), ('author',), ('added', 'by'), ('added', 'integrity'),
    ('added', 'integrity', 'entailment'), ('added', 'integrity', 'entailment', 0),
    ('added', 'integrity', 'entailment', 0, 'checker'),
    ('added', 'integrity', 'entailment', 0, 'checker', 'name'),
    ('added', 'integrity', 'entailment', 0, 'pointer'),
    ('added', 'integrity', 'entailment', 0, 'basis'),
    ('added', 'sources'), ('added', 'layers'), ('author', 'layers'),
    ('added', 'layers', 'core'), ('added', 'layers', 'core', 'atoms'),
    ('added', 'layers', 'core', 'atoms', 0),
])
@pytest.mark.parametrize('operation', ['null', 'wrong_type', 'missing'])
def test_nested_input_classes_refuse(path, operation):
    document = card()
    parent = document
    for token in path[:-1]:
        parent = parent[token]
    key = path[-1]
    if operation == 'missing':
        # Only required object members are tested by this explicit set. Array
        # removal would be a different, potentially valid scientific record.
        if isinstance(parent, list):
            parent[key] = {}
        else:
            del parent[key]
    else:
        parent[key] = None if operation == 'null' else 42
    if operation == 'missing' and path == ('added', 'integrity'):
        assert check_refs.check(document)['valid']  # Optional record, not malformed.
    elif operation == 'missing' and path == ('added', 'layers', 'core', 'atoms'):
        result = check_refs.check(document)
        assert result['valid'] is False
        assert {'REF_UNKNOWN_ID', 'REF_UNRESOLVED'} <= {row['code'] for row in result['errors']}
    else:
        refused(document)


def test_wrong_array_container_with_numeric_keys_refuses():
    document = card()
    rows = document['added']['integrity']['entailment']
    document['added']['integrity']['entailment'] = {str(i): row for i, row in enumerate(rows)}
    refused(document, '/added/integrity/entailment')


def test_admission_dominates_all_card_subscript_helpers():
    """A public entry cannot dispatch to the subscript pipeline before admission.

    This checks control flow, not a source digest or a list of today's subscript
    line numbers. New semantic helpers remain downstream of the same boundary.
    """
    module = ast.parse(Path(check_refs.__file__).read_text())
    functions = {node.name: node for node in module.body if isinstance(node, ast.FunctionDef)}
    entry = functions['check']
    assert not any(isinstance(node, ast.Subscript) for node in ast.walk(entry))
    assign, guard, dispatch = entry.body
    assert isinstance(assign, ast.Assign)
    assert isinstance(assign.value, ast.Call) and assign.value.func.id == 'input_errors'
    assert assign.targets[0].id == 'errors' and assign.value.args[0].id == 'card'
    assert isinstance(guard, ast.If) and guard.test.id == 'errors' and not guard.orelse
    assert len(guard.body) == 1 and isinstance(guard.body[0], ast.Return)
    assert guard.body[0].value.func.id == 'refusal'
    assert guard.body[0].value.args[0].id == 'errors'
    assert isinstance(dispatch, ast.Return) and dispatch.value.func.id == '_check_admitted'
    assert dispatch.value.args[0].id == 'card'
    uses = [(name, node) for name, function in functions.items() for node in ast.walk(function)
            if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load)
            and node.id == '_check_admitted']
    assert [name for name, _ in uses] == ['check']
    assert all(not isinstance(node, ast.Attribute) or node.attr != '_check_admitted'
               for node in ast.walk(module))
    # The CLI likewise calls the admitted public entry, never a semantic helper.
    semantic = {name for name, function in functions.items()
                if name != 'check' and any(arg.arg == 'card' for arg in function.args.args)}
    main_calls = {node.func.id for node in ast.walk(functions['main'])
                  if isinstance(node, ast.Call) and isinstance(node.func, ast.Name)}
    assert 'check' in main_calls and not main_calls.intersection(semantic)


def test_schema_invalid_mutations_at_every_populated_container_refuse():
    """Systematically exercise containers beyond the originally crashing record."""
    original = card()
    paths = []

    def visit(value, path):
        if isinstance(value, (dict, list)):
            paths.append(path)
            for key, member in (value.items() if isinstance(value, dict) else enumerate(value)):
                visit(member, (*path, key))

    visit(original, ())
    counts = {'null': 0, 'wrong_container': 0, 'missing_key': 0}
    for path in paths:
        for kind in counts:
            document = copy.deepcopy(original)
            if not path:
                if kind == 'missing_key':
                    continue
                document = None if kind == 'null' else []
            else:
                parent = document
                for token in path[:-1]:
                    parent = parent[token]
                key = path[-1]
                if kind == 'missing_key':
                    if not isinstance(parent, dict):
                        continue
                    del parent[key]
                else:
                    parent[key] = None if kind == 'null' else 42
            # Optional members and explicitly nullable branches remain valid;
            # they are not relabelled malformed by this regression oracle.
            if not check_refs.input_errors(document):
                # Schema-admitted optional/null branches must also stay safe.
                result = check_refs.check(document)
                assert isinstance(result['valid'], bool)
                continue
            refused(document)
            counts[kind] += 1
    assert all(count >= 20 for count in counts.values()), counts


def test_valid_positive_and_semantic_refusal_remain_distinct():
    document = card()
    assert check_refs.check(document)['valid']
    document['added']['source_verification']['status'] = 'refetched_match'
    document['added']['source_verification']['sha256'] = 'sha256:' + '0' * 64
    result = check_refs.check(document)
    assert result['valid'] is False
    assert 'REF_SOURCE_MISMATCH' in {error['code'] for error in result['errors']}
    assert 'REF_INPUT_SCHEMA' not in {error['code'] for error in result['errors']}


@pytest.mark.parametrize('contents', ['null', '[]', 'true', '{', '{"x":1,"x":2}', '{"x": NaN}',
                                      '1e5000', '9' * 4400],
                         ids=['null', 'array', 'bool', 'syntax', 'duplicate', 'nonfinite',
                              'overflow_float', 'oversized_json_integer'])
def test_cli_bad_input_refuses_without_traceback_and_continues(tmp_path, monkeypatch, capsys, contents):
    bad = tmp_path / 'bad.json'
    bad.write_text(contents)
    monkeypatch.setattr(sys, 'argv', ['check_refs', str(bad), str(FIXTURE)])
    assert check_refs.main() == 1
    captured = capsys.readouterr()
    assert not captured.err
    results = [json.loads(line) for line in captured.out.splitlines()]
    assert len(results) == 2
    assert results[0]['valid'] is False and results[0]['errors'][0]['path'] == '/'
    assert results[1]['valid'] is True
    assert 'Traceback' not in captured.out


def test_cli_bad_utf8_and_missing_file_refuse(tmp_path, monkeypatch, capsys):
    bad = tmp_path / 'bad.json'
    bad.write_bytes(b'\xff')
    monkeypatch.setattr(sys, 'argv', ['check_refs', str(bad), str(tmp_path / 'missing.json')])
    assert check_refs.main() == 1
    captured = capsys.readouterr()
    results = [json.loads(line) for line in captured.out.splitlines()]
    assert len(results) == 2 and not captured.err
    assert all(not row['valid'] and row['errors'][0]['code'] == 'REF_INPUT_READ' for row in results)


@pytest.mark.parametrize('value', [None, {}, {'taxa': None}, {'taxa': [None]}, {'taxa': [{}]},
                                   {'taxa': [{'id': []}]},
                                   {'taxa': [{'id': 'fixture-taxon', 'proximity': 1}]}],
                         ids=['root_null', 'missing_rows', 'null_rows', 'null_row',
                              'missing_id', 'wrong_id', 'numeric_proximity'])
def test_cli_wrong_taxon_container_refuses(tmp_path, monkeypatch, capsys, value):
    path = tmp_path / 'taxa.json'
    path.write_text(json.dumps(value))
    monkeypatch.setattr(sys, 'argv', ['check_refs', '--taxa', str(path), str(FIXTURE)])
    assert check_refs.main() == 1
    captured = capsys.readouterr()
    assert not captured.err
    result = json.loads(captured.out)
    assert result['valid'] is False and result['errors'][0]['path'] == '/taxa'
    assert result['errors'][0]['code'] == 'REF_INPUT_TAXA'


def test_unrelated_programming_errors_are_not_swallowed(monkeypatch):
    def broken(*args, **kwargs):
        raise RuntimeError('programming fault')
    monkeypatch.setattr(check_refs, '_check_admitted', broken)
    with pytest.raises(RuntimeError, match='programming fault'):
        check_refs.check(card())


@pytest.mark.parametrize('token', ['not-an-index', '²', '9' * 4400, 'equal_to_length'],
                         ids=['ordinary_unresolved', 'unicode_digit', 'oversized_decimal', 'equal_to_length'])
def test_schema_valid_unresolvable_array_pointer_refuses(token):
    document = card()
    if token == 'equal_to_length':
        token = str(len(document['added']['layers']['core']['atoms']))
    document['added']['integrity']['entailment'][0]['pointer'] = '/added/layers/core/atoms/' + token
    assert not check_refs.input_errors(document)
    before_limit = sys.get_int_max_str_digits()
    result = check_refs.check(document)
    assert result['valid'] is False
    assert 'REF_UNRESOLVED' in {row['code'] for row in result['errors']}
    assert 'REF_INPUT_SCHEMA' not in {row['code'] for row in result['errors']}
    assert all(row['path'] and row['message'] for row in result['errors'])
    assert sys.get_int_max_str_digits() == before_limit


@pytest.mark.parametrize('token', ['not-an-index', '²', '9' * 4400, 'equal_to_length'],
                         ids=['ordinary_unresolved', 'unicode_digit', 'oversized_decimal', 'equal_to_length'])
def test_cli_bad_array_pointer_refuses_and_continues(tmp_path, monkeypatch, capsys, token):
    document = card()
    if token == 'equal_to_length':
        token = str(len(document['added']['layers']['core']['atoms']))
    document['added']['integrity']['entailment'][0]['pointer'] = '/added/layers/core/atoms/' + token
    assert not check_refs.input_errors(document)
    path = tmp_path / 'bad-pointer.json'
    path.write_text(json.dumps(document))
    monkeypatch.setattr(sys, 'argv', ['check_refs', str(path), str(FIXTURE)])
    assert check_refs.main() == 1
    captured = capsys.readouterr()
    assert not captured.err and 'Traceback' not in captured.out
    rows = [json.loads(line) for line in captured.out.splitlines()]
    assert [row['valid'] for row in rows] == [False, True]
    assert 'REF_UNRESOLVED' in {row['code'] for row in rows[0]['errors']}


@pytest.mark.parametrize('token', ['²', '9' * 4400, 'not-an-index', '2'],
                         ids=['unicode_digit', 'oversized_decimal', 'ordinary_unresolved', 'out_of_range'])
def test_array_resolver_rejects_bad_or_out_of_range_index(token):
    from tools.check_gaps import resolve_pointer
    with pytest.raises(KeyError):
        resolve_pointer({'items': ['first']}, '/items/' + token)


def test_array_resolver_keeps_valid_indices_and_literal_dictionary_keys():
    from tools.check_gaps import resolve_pointer
    assert resolve_pointer({'items': ['first']}, '/items/0') == 'first'
    assert resolve_pointer({'items': ['first', 'second']}, '/items/01') == 'second'
    assert resolve_pointer({'items': ['first']}, '/items/٠') == 'first'
    for token in ['²', '9' * 4400]:
        assert resolve_pointer({'items': {token: 'literal'}}, '/items/' + token) == 'literal'


def test_unrelated_programming_value_error_is_not_swallowed(monkeypatch):
    def broken(*args, **kwargs):
        raise ValueError('programming fault')
    monkeypatch.setattr(check_refs, '_check_admitted', broken)
    with pytest.raises(ValueError, match='programming fault'):
        check_refs.check(card())


@pytest.mark.parametrize('patch', ['999', '9' * 4400], ids=['ordinary_unknown', 'oversized_unknown'])
def test_schema_valid_unknown_release_refuses_without_crashing(patch, tmp_path, monkeypatch, capsys):
    import hashlib
    fixture = ROOT / 'tests/fixtures/fictional/native-profile-1.4/card.json'
    document = copy.deepcopy(load(fixture))
    licences_path = ROOT / 'vocabularies/licence-refs-1.json'
    document['author']['source']['license'] = load(licences_path)['licence_refs'][0]['id']
    document['vocabularies']['licence_refs'] = {
        'id': 'ohf:licence-refs@1',
        'sha256': 'sha256:' + hashlib.sha256(licences_path.read_bytes()).hexdigest()}
    # Start from a schema-valid selected-accounting case, then change only
    # the release to the unknown patch tested by the semantic refusal.
    document['added']['by']['standard_release'] = {'version': '1.4.1'}
    document['added']['budget']['unknown_reasons'] = {
        'input_tokens': 'not_applicable_no_language_model',
        'output_tokens': 'not_applicable_no_language_model'}
    assert not check_refs.input_errors(document)
    document['added']['by']['standard_release'] = {'version': '1.4.' + patch}
    assert not check_refs.input_errors(document)
    before_limit = sys.get_int_max_str_digits()
    result = check_refs.check(document)
    assert result['valid'] is False
    assert 'REF_RELEASE_UNKNOWN' in {row['code'] for row in result['errors']}
    assert 'REF_INPUT_SCHEMA' not in {row['code'] for row in result['errors']}
    path = tmp_path / 'unknown-release.json'
    path.write_text(json.dumps(document))
    monkeypatch.setattr(sys, 'argv', ['check_refs', str(path), str(fixture)])
    assert check_refs.main() == 1
    captured = capsys.readouterr()
    assert not captured.err and 'Traceback' not in captured.out
    rows = [json.loads(line) for line in captured.out.splitlines()]
    assert [row['valid'] for row in rows] == [False, True]
    assert 'REF_RELEASE_UNKNOWN' in {row['code'] for row in rows[0]['errors']}
    assert sys.get_int_max_str_digits() == before_limit


@pytest.mark.parametrize('older,newer', [
    ('0.9.9', '0.9.10'), ('1.9.0', '1.10.0'), ('9.0.0', '10.0.0'),
    ('1.4.1', '1.4.' + '9' * 4400),
], ids=['patch_boundary', 'minor_boundary', 'major_boundary', 'oversized_patch'])
def test_release_component_order_is_numeric_without_integer_conversion(older, newer):
    assert check_refs.release_tuple(older) < check_refs.release_tuple(newer)


def test_release_comparison_rejects_non_decimal_programming_input():
    with pytest.raises(ValueError, match='Release components'):
        check_refs.release_tuple('1.x.0')


@pytest.mark.parametrize('version', ['01.4.0', '1.04.0', '1.4.01'])
def test_leading_zero_release_components_refuse_before_comparison(version):
    document = copy.deepcopy(load(ROOT / 'tests/fixtures/fictional/native-profile-1.4/card.json'))
    document['added']['by']['standard_release'] = {'version': version}
    refused(document, '/added/by/standard_release/version')


def test_internal_release_keys_normalize_leading_zeros():
    # Card admission forbids these spellings; internal comparison remains
    # numerically equivalent to the old int-based helper on decimal components.
    assert check_refs.release_tuple('01.04.009') == check_refs.release_tuple('1.4.9')
    assert check_refs.release_tuple('01.04.009') < check_refs.release_tuple('1.4.10')


def test_cli_refusal_for_escaped_surrogate_is_utf8_encodable(tmp_path, monkeypatch, capsys):
    document = card()
    document['added']['integrity']['entailment'][0]['pointer'] = '/added/layers/core/atoms/' + chr(0xD800)
    assert not check_refs.input_errors(document)
    path = tmp_path / 'escaped-surrogate.json'
    path.write_text(json.dumps(document, ensure_ascii=True), encoding='utf-8')
    monkeypatch.setattr(sys, 'argv', ['check_refs', str(path), str(FIXTURE)])
    assert check_refs.main() == 1
    captured = capsys.readouterr()
    assert not captured.err and 'Traceback' not in captured.out
    captured.out.encode('utf-8', errors='strict')
    rows = [json.loads(line) for line in captured.out.splitlines()]
    assert [row['valid'] for row in rows] == [False, True]
    assert 'REF_UNRESOLVED' in {row['code'] for row in rows[0]['errors']}


def test_deep_in_memory_value_refuses_with_input_nesting():
    def nested():
        value = {}
        node = value
        for _ in range(512):
            node['nested'] = {}
            node = node['nested']
        return value
    document = card()
    # Distinct, equal nested values exercise the schema's uniqueItems comparison,
    # which recurses in Python; a single invalid scalar may only be abbreviated.
    document['added']['completeness']['layers_present'] = [nested(), nested()]
    result = check_refs.check(document)
    assert result['valid'] is False
    assert result['errors'][0]['code'] == 'REF_INPUT_NESTING'
    assert result['errors'][0]['path'] == '/'
    assert result['errors'][0]['message']


def test_cli_deep_json_refuses_with_input_nesting_and_continues(tmp_path, monkeypatch, capsys):
    nested = '{"nested":' * 512 + '{}' + '}' * 512
    document = card()
    document['added']['completeness']['layers_present'] = ['NESTED_A', 'NESTED_B']
    text = json.dumps(document).replace('"NESTED_A"', nested).replace('"NESTED_B"', nested)
    path = tmp_path / 'deep.json'
    path.write_text(text)
    # This depth is admitted by strict_json; failure occurs during schema traversal.
    load(path)
    monkeypatch.setattr(sys, 'argv', ['check_refs', str(path), str(FIXTURE)])
    assert check_refs.main() == 1
    captured = capsys.readouterr()
    assert not captured.err and 'Traceback' not in captured.out
    rows = [json.loads(line) for line in captured.out.splitlines()]
    assert [row['valid'] for row in rows] == [False, True]
    assert rows[0]['errors'][0]['code'] == 'REF_INPUT_NESTING'


def test_schema_error_path_escapes_dynamic_dictionary_keys():
    from tools.check_gaps import resolve_pointer
    document = card()
    document['added']['sources']['source/with~tilde'] = None
    path = '/added/sources/source~1with~0tilde'
    result = refused(document, path)
    assert any(row['path'] == path for row in result['errors'])
    assert resolve_pointer(document, path) is None


def test_each_admission_call_reads_current_schema_bytes(tmp_path, monkeypatch):
    schema_path = tmp_path / 'schema/hypothesis-1.schema.json'
    schema_path.parent.mkdir()
    raw = (ROOT / 'schema/hypothesis-1.schema.json').read_bytes()
    schema_path.write_bytes(raw)
    monkeypatch.setattr(check_refs, 'ROOT', tmp_path)
    document = card()
    assert not check_refs.input_errors(document)
    schema = json.loads(raw)
    schema['required'].append('must_supply_in_this_test')
    schema_path.write_text(json.dumps(schema))
    errors = check_refs.input_errors(document)
    assert errors
    assert all(row['code'] == 'REF_INPUT_SCHEMA' for row in errors)
    assert any('must_supply_in_this_test' in row['message'] for row in errors)


def requires_chain(count, cycle=False):
    document = copy.deepcopy(load(ROOT / 'tests/fixtures/fictional/native-profile-1.4/card.json'))
    atoms = document['added']['layers']['core']['atoms']
    template = copy.deepcopy(atoms[0])
    source = next(iter(document['added']['sources']))
    if count:
        atoms[0]['requires'] = {'value': ['a_chain_0'], 'src': source}
    for i in range(count):
        node = copy.deepcopy(template)
        node['id'] = 'a_chain_' + str(i)
        if i + 1 < count or cycle:
            target = 'a_chain_' + str(i + 1 if i + 1 < count else 0)
            node['requires'] = {'value': [target], 'src': source}
        atoms.append(node)
    return document


@pytest.mark.parametrize('count', [0, 8, 1100, 5000])
def test_flat_requires_chain_completes_without_recursion(count):
    result = check_refs.check(requires_chain(count))
    assert result['valid'], result['errors']
    assert not result['errors']


def test_long_requires_cycle_gives_one_exact_cycle_error():
    result = check_refs.check(requires_chain(1100, cycle=True))
    expected = 'requires forms a cycle: ' + ' -> '.join(
        ['a_chain_' + str(i) for i in range(1100)] + ['a_chain_0'])
    assert not result['valid']
    assert result['errors'] == [{'code': 'REF_ATOM_LINK', 'path': 'added.core.atoms',
                                 'message': expected}]


@pytest.mark.parametrize('cycle', [False, True])
def test_cli_long_requires_graph_checks_the_following_valid_file(tmp_path, monkeypatch, capsys, cycle):
    path = tmp_path / 'requires-graph.json'
    path.write_text(json.dumps(requires_chain(1100, cycle=cycle)))
    load(path)  # The JSON structure is shallow even though the graph is long.
    monkeypatch.setattr(sys, 'argv', ['check_refs', str(path), str(FIXTURE)])
    assert check_refs.main() == int(cycle)
    captured = capsys.readouterr()
    assert not captured.err and 'Traceback' not in captured.out
    results = [json.loads(line) for line in captured.out.splitlines()]
    assert [row['valid'] for row in results] == [not cycle, True]
    if cycle:
        assert [row['code'] for row in results[0]['errors']] == ['REF_ATOM_LINK']
    else:
        assert not results[0]['errors']


@pytest.mark.parametrize('atoms,expected', [([{'id': 'a1', 'requires': {'value': ['a2']}, 'contradicts': {'value': []}}, {'id': 'a2', 'requires': {'value': []}, 'contradicts': {'value': []}}, {'id': 'a3', 'requires': {'value': []}, 'contradicts': {'value': []}}], []), ([{'id': 'a1', 'requires': {'value': ['a1']}, 'contradicts': {'value': []}}], [{'code': 'REF_ATOM_LINK', 'path': 'added.core.atoms[0].requires', 'message': 'An atom cannot require itself'}]), ([{'id': 'a1', 'requires': {'value': []}, 'contradicts': {'value': ['a1']}}], [{'code': 'REF_ATOM_LINK', 'path': 'added.core.atoms[0].contradicts', 'message': 'An atom cannot contradict itself'}]), ([{'id': 'a1', 'requires': {'value': ['a2']}, 'contradicts': {'value': []}}, {'id': 'a2', 'requires': {'value': ['a3']}, 'contradicts': {'value': []}}, {'id': 'a3', 'requires': {'value': ['a1']}, 'contradicts': {'value': []}}], [{'code': 'REF_ATOM_LINK', 'path': 'added.core.atoms', 'message': 'requires forms a cycle: a1 -> a2 -> a3 -> a1'}]), ([{'id': 'a1', 'requires': {'value': ['a2', 'a3']}, 'contradicts': {'value': []}}, {'id': 'a2', 'requires': {'value': ['a1', 'a3']}, 'contradicts': {'value': []}}, {'id': 'a3', 'requires': {'value': ['a1']}, 'contradicts': {'value': []}}], [{'code': 'REF_ATOM_LINK', 'path': 'added.core.atoms', 'message': 'requires forms a cycle: a1 -> a2 -> a1'}, {'code': 'REF_ATOM_LINK', 'path': 'added.core.atoms', 'message': 'requires forms a cycle: a1 -> a2 -> a3 -> a1'}]), ([{'id': 'a1', 'requires': {'value': ['a2', 'a3']}, 'contradicts': {'value': []}}, {'id': 'a2', 'requires': {'value': ['a3']}, 'contradicts': {'value': []}}, {'id': 'a3', 'requires': {'value': []}, 'contradicts': {'value': []}}], []), ([{'id': 'a1', 'requires': {'value': ['a2']}, 'contradicts': {'value': []}}, {'id': 'a2', 'requires': {'value': ['a1']}, 'contradicts': {'value': []}}, {'id': 'a3', 'requires': {'value': ['a4']}, 'contradicts': {'value': []}}, {'id': 'a4', 'requires': {'value': ['a3']}, 'contradicts': {'value': []}}], [{'code': 'REF_ATOM_LINK', 'path': 'added.core.atoms', 'message': 'requires forms a cycle: a1 -> a2 -> a1'}, {'code': 'REF_ATOM_LINK', 'path': 'added.core.atoms', 'message': 'requires forms a cycle: a3 -> a4 -> a3'}]), ([{'id': 'a1', 'requires': {'value': ['missing']}, 'contradicts': {'value': []}}], [])],
                         ids=['valid', 'requires_itself', 'contradicts_itself', 'requires_cycle', 'two_back_edges', 'shared_dag', 'disconnected_cycles', 'unknown_reference'])
def test_requires_diagnostics_match_the_previous_bounded_cycle_cases(atoms, expected):
    errors = []
    check_refs.check_atom_links({'added': {'layers': {'core': {'atoms': atoms}}}}, errors)
    assert json.dumps(errors, ensure_ascii=True, separators=(',', ':')) == json.dumps(
        expected, ensure_ascii=True, separators=(',', ':'))


def test_cli_parser_recursion_refuses_and_continues(tmp_path, monkeypatch, capsys):
    path = tmp_path / 'parser-depth.json'
    path.write_text('[' * 10000 + '0' + ']' * 10000)
    monkeypatch.setattr(sys, 'argv', ['check_refs', str(path), str(FIXTURE)])
    assert check_refs.main() == 1
    captured = capsys.readouterr()
    assert not captured.err and 'Traceback' not in captured.out
    results = [json.loads(line) for line in captured.out.splitlines()]
    assert [row['valid'] for row in results] == [False, True]
    assert results[0]['errors'][0]['code'] == 'REF_INPUT_READ'


def test_last_array_index_remains_resolvable_in_api_and_cli(tmp_path, monkeypatch, capsys):
    document = card()
    last = len(document['added']['layers']['core']['atoms']) - 1
    document['added']['integrity']['entailment'][0]['pointer'] = (
        '/added/layers/core/atoms/' + str(last) + '/statement')
    assert not check_refs.input_errors(document)
    assert check_refs.check(document)['valid']
    path = tmp_path / 'last-array-index.json'
    path.write_text(json.dumps(document))
    monkeypatch.setattr(sys, 'argv', ['check_refs', str(path), str(FIXTURE)])
    assert check_refs.main() == 0
    captured = capsys.readouterr()
    assert not captured.err and 'Traceback' not in captured.out
    rows = [json.loads(line) for line in captured.out.splitlines()]
    assert [row['valid'] for row in rows] == [True, True]


@pytest.mark.parametrize('edges', [
    {'a': ['b', 'c'], 'b': [], 'c': ['a']},
    {'a': ['b', 'c'], 'b': ['d'], 'd': [], 'c': ['a']},
], ids=['finished_branch', 'deeper_finished_branch'])
def test_requires_cycle_trail_excludes_finished_branches(edges):
    document = copy.deepcopy(load(ROOT / 'tests/fixtures/fictional/native-profile-1.4/card.json'))
    atoms = document['added']['layers']['core']['atoms']
    template = copy.deepcopy(atoms[0])
    source = next(iter(document['added']['sources']))
    for ident, targets in edges.items():
        node = copy.deepcopy(template)
        node['id'] = ident
        if targets:
            node['requires'] = {'value': targets, 'src': source}
        else:
            node.pop('requires', None)
        atoms.append(node)
    expected = [{'code': 'REF_ATOM_LINK', 'path': 'added.core.atoms',
                 'message': 'requires forms a cycle: a -> c -> a'}]
    assert not check_refs.input_errors(document)
    errors = []
    check_refs.check_atom_links(document, errors)
    assert errors == expected
    result = check_refs.check(document)
    assert result['valid'] is False
    assert result['errors'] == expected
