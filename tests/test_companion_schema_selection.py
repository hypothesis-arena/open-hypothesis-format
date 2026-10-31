"""Explicit context-specific envelope schemas; entirely invented retained fixtures."""
import json
from pathlib import Path

from jsonschema import Draft202012Validator
import pytest

from tests.companions.fixtures import envelope_schema
from tools.companions.codec import raw_digest
from tools.companions.context import Context, REGISTRY_PATH
from tools.public_inputs import InputProfile, PUBLIC_PROFILE

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / 'tests/companions/fixtures'


def load(path):
    return json.loads(path.read_bytes())


def test_retained_context_schema_admits_saved_original():
    schema = load(ROOT / 'schema/companion-envelope-1.schema.json')
    assert not list(Draft202012Validator(schema).iter_errors(load(FIXTURES / 'envelope.json')))


def test_successor_context_schema_admits_saved_successor():
    schema = envelope_schema()
    assert not list(Draft202012Validator(schema).iter_errors(load(FIXTURES / 'envelope-4.json')))


def test_context_explicitly_selects_exact_schema_bytes():
    raw = (ROOT / REGISTRY_PATH).read_bytes()
    assert raw_digest(raw) == Context.from_repo().identity['registry_sha256']
    record = json.loads(raw)['envelope_schema']
    assert record['path'] == 'schema/companion-envelope-4.schema.json'
    supplied = (ROOT / record['path']).read_bytes()
    assert (raw_digest(supplied), len(supplied)) == (record['sha256'], record['bytes'])
    Draft202012Validator.check_schema(json.loads(supplied))


@pytest.mark.parametrize('schema_name,envelope_name,expected', [
    ('companion-envelope-1.schema.json', 'envelope-2.json', {'commit'}),
    ('companion-envelope-2.schema.json', 'envelope.json', {'commit'}),
    ('companion-envelope-1.schema.json', 'envelope-4.json', {'commit', 'release'}),
    ('companion-envelope-2.schema.json', 'envelope-4.json', {'commit', 'release'}),
    ('companion-envelope-4.schema.json', 'envelope.json', {'commit', 'release'}),
    ('companion-envelope-4.schema.json', 'envelope-2.json', {'commit', 'release'}),
])
def test_wrong_context_refuses_at_the_commit_constraint(schema_name, envelope_name, expected):
    schema = load(ROOT / 'schema' / schema_name)
    errors = list(Draft202012Validator(schema).iter_errors(load(FIXTURES / envelope_name)))
    assert len(errors) == len(expected)
    assert all(error.validator == 'const' for error in errors)
    assert {tuple(error.absolute_path) for error in errors} == {('validation_context', key) for key in expected}


def test_successor_preserves_the_envelope_wire_shape():
    original = load(ROOT / 'schema/companion-envelope-1.schema.json')
    successor = envelope_schema()
    successor['$id'] = original['$id']
    successor['title'] = original['title']
    successor['properties']['validation_context']['properties']['release']['const'] = original[
        'properties']['validation_context']['properties']['release']['const']
    successor['properties']['validation_context']['properties']['commit']['const'] = original[
        'properties']['validation_context']['properties']['commit']['const']
    assert json.dumps(successor, sort_keys=True) == json.dumps(original, sort_keys=True)


def public_selection():
    inputs = InputProfile(ROOT, PUBLIC_PROFILE)
    raw = inputs.read(REGISTRY_PATH)
    registry = json.loads(raw)
    record = registry['envelope_schema']
    supplied = inputs.read(record['path'])
    assert (raw_digest(supplied), len(supplied)) == (record['sha256'], record['bytes'])
    identity = {'release': registry['release'], 'commit': registry['commit'],
                'registry_sha256': raw_digest(raw),
                'sources': {k: r['sha256'] for k, r in registry['source_files'].items()}}
    envelope = load(FIXTURES / 'envelope-4.json')
    envelope['validation_context'] = identity
    return inputs, json.loads(supplied), envelope


def test_public_context_selects_its_exact_schema_derivative():
    inputs, schema, envelope = public_selection()
    Draft202012Validator.check_schema(schema)
    assert not list(Draft202012Validator(schema).iter_errors(envelope))
    original = envelope_schema()
    original['properties']['validation_context']['properties']['release']['const'] = 'public-inputs@1'
    original['properties']['validation_context']['properties']['commit']['const'] = None
    assert json.dumps(schema, sort_keys=True) == json.dumps(original, sort_keys=True)
    entry = inputs.artifacts['schema/companion-envelope-4.schema.json']
    assert entry['origin']['source_sha256'] == raw_digest((ROOT / entry['origin']['source_path']).read_bytes())
    assert entry['origin']['replacements'].keys() == {
        '/properties/validation_context/properties/release/const',
        '/properties/validation_context/properties/commit/const'}


@pytest.mark.parametrize('wrong_schema', ['private', 'public'])
def test_public_and_private_contexts_cannot_substitute_for_each_other(wrong_schema):
    _, public_schema, public_envelope = public_selection()
    if wrong_schema == 'private':
        schema, envelope = envelope_schema(), public_envelope
    else:
        schema, envelope = public_schema, load(FIXTURES / 'envelope-4.json')
    errors = list(Draft202012Validator(schema).iter_errors(envelope))
    assert {tuple(e.absolute_path) for e in errors} == {
        ('validation_context', 'release'), ('validation_context', 'commit')}
    assert all(e.validator == 'const' for e in errors)


def test_retained_second_context_keeps_its_saved_positive():
    schema = load(ROOT / 'schema/companion-envelope-2.schema.json')
    assert not list(Draft202012Validator(schema).iter_errors(load(FIXTURES / 'envelope-2.json')))


def test_new_context_cannot_use_retained_schema_with_consistently_rehashed_pin():
    registry = load(ROOT / REGISTRY_PATH)
    assert registry['envelope_schema']['path'] == 'schema/companion-envelope-4.schema.json'
    retained = load(ROOT / 'schema/companion-envelope-2.schema.json')
    current = load(FIXTURES / 'envelope-4.json')
    found = list(Draft202012Validator(retained).iter_errors(current))
    assert {tuple(error.absolute_path) for error in found} == {('validation_context', 'release'), ('validation_context', 'commit')}
    assert all(error.validator == 'const' for error in found)
