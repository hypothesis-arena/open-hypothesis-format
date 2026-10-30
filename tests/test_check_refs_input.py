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


@pytest.mark.parametrize('contents', ['null', '[]', 'true', '{', '{"x":1,"x":2}', '{"x": NaN}'])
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
                                   {'taxa': [{'id': []}]}])
def test_cli_wrong_taxon_container_refuses(tmp_path, monkeypatch, capsys, value):
    path = tmp_path / 'taxa.json'
    path.write_text(json.dumps(value))
    monkeypatch.setattr(sys, 'argv', ['check_refs', '--taxa', str(path), str(FIXTURE)])
    assert check_refs.main() == 1
    captured = capsys.readouterr()
    assert not captured.err
    result = json.loads(captured.out)
    assert result['valid'] is False and result['errors'][0]['path'] == '/taxa'


def test_unrelated_programming_errors_are_not_swallowed(monkeypatch):
    def broken(*args, **kwargs):
        raise RuntimeError('programming fault')
    monkeypatch.setattr(check_refs, '_check_admitted', broken)
    with pytest.raises(RuntimeError, match='programming fault'):
        check_refs.check(card())
