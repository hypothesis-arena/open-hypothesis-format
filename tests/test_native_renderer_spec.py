"""Profile SPEC/data checks with standard tools only; no producer/native implementation."""
import hashlib
import json
from pathlib import Path

import pytest
from tools import check_ledger as ledger
from tools.content_hash import content_hash
from tools.validate import validation_errors

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'tests/fixtures/fictional/native-profile-1.4'
SCHEMA=json.loads((ROOT/'schema/hypothesis-1.schema.json').read_text())
SELECTOR_SCHEMA=json.loads((ROOT/'schema/native-renderer-selector-1.schema.json').read_text())
DEFINITION=json.loads((ROOT/'spec/renderer-profiles/native-relational-4.json').read_text())


def load(name):
    return json.loads((DATA/name).read_text())


def test_definition_pins_are_exact_and_acyclic():
    assert DEFINITION['id']=='ohf-native-relational@1' and DEFINITION['epoch']==2
    assert DEFINITION['standard_version']=='1.4' and DEFINITION['standard_release']=='1.4.2'
    assert 'definition_sha256' not in DEFINITION
    for path,expected in DEFINITION['dependencies'].items():
        assert path in {'schema/hypothesis-1.schema.json','schema/native-renderer-selector-1.schema.json','spec/field-catalogue.json','tools/check_ledger.py','tools/validate.py','tools/strict_dates.py','tools/strict_json.py','tools/content_hash.py','requirements.txt'}
        assert 'sha256:'+hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==expected
    selector=load('selector-4.json')
    assert not validation_errors(SELECTOR_SCHEMA,selector)
    assert type(selector['epoch']) is int
    assert selector['definition_sha256']==ledger.value_sha256(DEFINITION)


@pytest.mark.parametrize('edit',[
    lambda s:s.pop('epoch'),lambda s:s.update(epoch=None),lambda s:s.update(epoch=True),
    lambda s:s.update(epoch=1),lambda s:s.update(epoch=3),lambda s:s.update(id='unknown'),
    lambda s:s.update(extra='notallowed'),lambda s:s.update(definition_sha256='invalid'),
])
def test_selector_schema_refuses_wrong_shapes(edit):
    s=load('selector-4.json');edit(s)
    assert validation_errors(SELECTOR_SCHEMA,s)


def test_selector_schema_numeric_shape_is_not_native_strict_identity():
    s=load('selector-4.json');s['epoch']=2.0
    assert not validation_errors(SELECTOR_SCHEMA,s)  # JSON Schema mathematical integer.
    assert type(s['epoch']) is not int  # Exact consumer identity is separate, not native conformance here.


def test_fictional_card_full_schema_and_content_identity():
    c=load('card.json');assert not validation_errors(SCHEMA,c)
    assert c['content_hash']==content_hash(c)
    assert c['identity']['lifecycle']=='fixture'
    assert c['author']['source']['kind']=='synthetic_software_fixture'
    assert c['added']['source_verification']['status']=='not_refetchable'
    assert {r['verdict'] for r in c['added']['integrity']['entailment']}=={'no'}


def test_nonempty_item_roster_and_card_conditions():
    c=load('card.json');items=ledger.value_items(c)
    assert len(items)==16 and len({ledger.key_of(i) for i in items})==16
    assert not any('derives_from_atom_refs' in i['pointer'] for i in items)
    atom=c['added']['layers']['core']['atoms'][0]['id']
    assert c['added']['layers']['predictions'][0]['derives_from_atom_refs']['value']==[atom]
    assert c['added']['layers']['evidence']['lines'][0]['target_ref']==c['added']['layers']['predictions'][0]['id']
    catalogue=json.loads((ROOT/'spec/field-catalogue.json').read_text())
    assert set(DEFINITION['passage_fields']) <= {r['path'] for r in catalogue['fields']}
    assert DEFINITION['card_conditions']==['predictions[].derives_from_atom_refs[]','evidence.lines[].target_ref']


def test_bare_reader_labelled_native_complete_value_negative():
    c=load('card.json');negative=load('native-ledger-negative.json')
    assert negative['fixture']['scientific_evidence'] is False
    assert negative['fixture']['actual_checker_invocations']==0
    expected={f'/added/layers/evidence/lines/0/{field}|src' for field in ['direction','indirectness','sample_size','endpoint_kind']}
    assert set(negative['fixture']['expected_mismatch_keys'])==expected
    errors=ledger.check(c,negative)
    assert len(errors)==4 and {e.split(':',1)[0] for e in errors}==expected
    assert all(': the value differs from the value that was checked' in e for e in errors)
    # Data consistency only: equal projection digests do not equal complete-value digests.
    standard={ledger.key_of(i):i for i in ledger.value_items(c)}
    assert set(negative['entries'])==set(standard)
    for key,value in negative['native_complete_values'].items():
        assert key in expected
        assert negative['entries'][key][0]['value_sha256']==ledger.value_sha256(value)
        assert value != standard[key]['value']
    direction=negative['native_complete_values']['/added/layers/evidence/lines/0/direction|src']
    assert direction['target_statement']==standard['/added/layers/evidence/lines/0/direction|src']['value']['target_statement']
    assert negative['entries']['/added/layers/evidence/lines/0/direction|src'][0]['target_sha256']==ledger.value_sha256(direction['target_statement'])
    assert len(direction['line_quote'])>0


def test_arbitrary_invalid_card_or_extra_error_is_not_the_labelled_negative():
    c=load('card.json');negative=load('native-ledger-negative.json')
    c['added']['budget']['model_calls']=-1
    assert validation_errors(SCHEMA,c)
    c=load('card.json');negative['card_id']='h_wrong'
    errors=ledger.check(c,negative)
    assert len(errors)!=4 or not all(': the value differs from the value that was checked' in e for e in errors)



def test_bare_reader_standard_value_control_on_same_invented_records():
    # Artificial standard-encoding control only; this is not a native-history migration API.
    c=load('card.json');standard_control=load('native-ledger-negative.json')
    for item in ledger.value_items(c):
        for record in standard_control['entries'][ledger.key_of(item)]:
            record['value_sha256']=ledger.value_sha256(item['value'])
    assert ledger.check(c,standard_control)==[]


def test_schema_valid_format_1_4_missing_direction_binding_refuses():
    c=load('card.json');history=load('native-ledger-negative.json')
    for item in ledger.value_items(c):
        for entry in history['entries'][ledger.key_of(item)]:
            entry['value_sha256']=ledger.value_sha256(item['value'])
    assert not validation_errors(SCHEMA,c) and ledger.check(c,history)==[]
    key='/added/layers/evidence/lines/0/direction|src'
    history['entries'][key][0].pop('target_projection')
    history['entries'][key][0].pop('target_sha256')
    errors=ledger.check(c,history)
    assert len(errors)==1 and errors[0].startswith(key+': target projection binding is missing or stale')
