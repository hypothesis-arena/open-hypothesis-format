"""Separate sourced core records retain their own passage and the full parent value."""
import copy
import json
from pathlib import Path

from jsonschema import Draft202012Validator
import pytest

from tools import check_ledger

ROOT = Path(__file__).resolve().parents[1]


def supplied(kind, *, child_src='inner', version='1.4'):
    if kind == 'uncertainties':
        records = [{'id': 'u1', 'question': 'Does invented condition A apply?'},
                   {'id': 'u2', 'question': 'Does invented condition B apply?'}]
    elif kind == 'alternative_explanations':
        records = [{'id': 'a1', 'claim_or_ref': {'kind': 'literal', 'text': 'Invented alternative A.'}},
                   {'id': 'a2', 'claim_or_ref': {'kind': 'literal', 'text': 'Invented alternative B.'}}]
    elif kind == 'opens':
        records = [{'id': 'o1', 'new_question': 'Invented new question A.',
                    'why_not_askable_today': 'Invented method unavailable.', 'atom_refs': ['atom_a']},
                   {'id': 'o2', 'new_question': 'Invented new question B.',
                    'why_not_askable_today': 'Invented method unavailable.', 'atom_refs': ['atom_b']}]
    else:
        assert kind == 'explains'
        records = [{'id': 'x1', 'observation': 'Invented observation A.',
                    'status': 'unexplained', 'mode': 'direct', 'atom_refs': ['atom_a']},
                   {'id': 'x2', 'observation': 'Invented observation B.',
                    'status': 'unexplained', 'mode': 'direct', 'atom_refs': ['atom_b']}]
    if child_src is not None:
        records[0]['src'] = child_src
    wrapper = {'value': records, 'src': 'outer'}
    schema = json.loads((ROOT / 'schema/hypothesis-1.schema.json').read_bytes())
    fragment = schema['$defs']['added:core.' + kind + '[]']
    assert not list(Draft202012Validator({'$defs': schema['$defs'], **fragment}).iter_errors(wrapper))
    card = {'standard_version': version, 'added': {'layers': {'core': {kind: wrapper}}}}
    return card, wrapper, '/added/layers/core/' + kind


@pytest.mark.parametrize('kind', ['uncertainties', 'alternative_explanations', 'opens', 'explains'])
@pytest.mark.parametrize('version', ['1.1', '1.2', '1.3', '1.4'])
def test_own_source_record_is_a_separate_item_with_its_own_passage(kind, version):
    card, wrapper, parent = supplied(kind, version=version)
    before = copy.deepcopy(card)
    items = {row['pointer']: row for row in check_ledger.value_items(card)}
    child = parent + '/value/0'
    assert set(items) == {parent, child}
    assert items[parent]['src'] == 'outer'
    assert items[parent]['value'] == wrapper['value']  # never a filtered/empty substitute
    assert items[child]['src'] == 'inner'
    assert items[child]['value'] == {k: v for k, v in wrapper['value'][0].items() if k != 'src'}
    passages = {'outer': 'Invented outer passage.', 'inner': 'Different invented inner passage.'}
    assert passages[items[parent]['src']] != passages[items[child]['src']]
    assert card == before


@pytest.mark.parametrize('kind', ['uncertainties', 'alternative_explanations', 'opens', 'explains'])
def test_an_explicit_same_source_is_still_a_separate_record(kind):
    card, wrapper, parent = supplied(kind, child_src='outer')
    items = {row['pointer']: row for row in check_ledger.value_items(card)}
    assert set(items) == {parent, parent + '/value/0'}
    assert all(row['src'] == 'outer' for row in items.values())
    assert items[parent]['value'] == wrapper['value']


@pytest.mark.parametrize('kind', ['uncertainties', 'alternative_explanations', 'opens', 'explains'])
def test_a_record_without_its_own_source_remains_in_the_complete_parent(kind):
    card, wrapper, parent = supplied(kind, child_src=None)
    assert check_ledger.value_items(card) == [
        {'pointer': parent, 'basis': 'src', 'value': wrapper['value'], 'src': 'outer'}]


def test_evidence_line_is_not_mistaken_for_a_whole_record_source_unit():
    card = {'standard_version': '1.4', 'added': {'layers': {'evidence': {'lines': [
        {'src': 'line-source', 'quote': 'Invented quotation only.'}]}}}}
    assert check_ledger.value_items(card) == []


def test_excluded_record_uses_the_same_plain_record_source_rule():
    record = {'id': 'e1', 'target_ref': 'invented_target', 'reason': 'type_mismatch',
              'quote': 'Invented excluded source quotation.', 'src': 'excluded-source',
              'record': 'invented bibliographic record'}
    schema = json.loads((ROOT / 'schema/hypothesis-1.schema.json').read_bytes())
    fragment = schema['properties']['added']['properties']['layers']['properties']['evidence'][
        'properties']['excluded']['items']
    assert not list(Draft202012Validator({'$defs': schema['$defs'], **fragment}).iter_errors(record))
    card = {'standard_version': '1.4', 'added': {'layers': {'evidence': {'excluded': [record]}}}}
    assert check_ledger.value_items(card) == [{'pointer': '/added/layers/evidence/excluded/0',
        'basis': 'src', 'src': 'excluded-source',
        'value': {k: v for k, v in record.items() if k != 'src'}}]


def test_record_source_units_cover_the_reference_checkers_typed_element_set():
    from tools.check_refs import ELEMENT_SOURCED

    samples = [path.replace('*', '0') for path in ELEMENT_SOURCED]
    assert len(samples) == 5
    assert all(check_ledger._own_source_record(pointer, {'src': 'invented'}) for pointer in samples)
    assert not check_ledger._own_source_record('/added/layers/evidence/lines/0', {'src': 'invented'})


@pytest.mark.parametrize('kind', ['uncertainties', 'alternative_explanations', 'opens', 'explains'])
def test_src_presence_is_not_a_truthiness_filter(kind):
    # Passage-reference validity belongs to the reference checker; enumeration
    # must not silently discard a source member admitted by this record shape.
    card, wrapper, parent = supplied(kind)
    # Empty src is schema-invalid. Enumeration retains the member; it does not
    # claim reference validity or silently turn this input into inheritance.
    wrapper['value'][0]['src'] = ''
    schema = json.loads((ROOT / 'schema/hypothesis-1.schema.json').read_bytes())
    fragment = schema['$defs']['added:core.' + kind + '[]']
    assert list(Draft202012Validator({'$defs': schema['$defs'], **fragment}).iter_errors(wrapper))
    items = {row['pointer']: row for row in check_ledger.value_items(card)}
    assert set(items) == {parent, parent + '/value/0'}
    assert items[parent + '/value/0']['src'] == ''
    assert items[parent]['value'] == wrapper['value']

@pytest.mark.parametrize('pointer', [
    '/added/layers/core/uncertainties/value/0',
    '/added/layers/core/alternative_explanations/value/0',
    '/added/layers/core/opens/value/0',
    '/added/layers/core/explains/value/0',
    '/added/layers/evidence/excluded/0',
])
@pytest.mark.parametrize('node', [{}, {'value': 'Invented unsourced value.'}])
def test_direct_record_source_classification_requires_its_own_src(pointer, node):
    # Production callers supply src before this predicate; pin its direct API too.
    assert not check_ledger._own_source_record(pointer, node)
    assert check_ledger._own_source_record(pointer, {**node, 'src': 'invented-source'})
