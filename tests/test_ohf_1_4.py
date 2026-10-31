"""Format1.4 regressions with invented software data only; no source/scientific calls."""
import hashlib
import json
from pathlib import Path

import pytest
from tools import check_gaps, check_refs
from tools.content_hash import content_hash
from tools.validate import validation_errors
from tools.strict_dates import format_checker
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / 'schema/hypothesis-1.schema.json').read_text())
FIXTURE = ROOT / 'tests/fixtures/fictional/native-profile-1.4/card.json'
VALIDATOR = Draft202012Validator(SCHEMA, format_checker=format_checker())


def card():
    return json.loads(FIXTURE.read_text())


def legacy_invented(version):
    # Existing synthetic software fixture, never an actual scientific card.
    raw = json.loads((ROOT / 'tests/fixtures/fictional/fx_nine.json').read_text())
    raw['standard_version'] = version
    if version != '1.0':
        b = (ROOT / 'vocabularies/terms-1.json').read_bytes()
        raw['vocabularies']['terms'] = {'id': 'ohf:terms@1', 'sha256': 'sha256:' + hashlib.sha256(b).hexdigest()}
    if version not in ('1.0', '1.1'):
        raw['added']['layers']['profile']['domain'] = ['none']
    return raw


def codes(result, kind='errors'):
    return {e['code'] for e in result[kind]}


def test_release_and_explicit_versions():
    assert (ROOT / 'VERSION').read_text() == '1.4.2\n'
    assert SCHEMA['properties']['standard_version']['enum'] == ['1.0','1.1','1.2','1.3','1.4']
    c = card(); assert not validation_errors(SCHEMA,c)
    assert c['content_hash'] == content_hash(c)
    assert check_refs.check(c)['valid']
    assert check_gaps.check(c, *[json.loads((ROOT / p).read_text()) for p in [
        'spec/gap-path-policy.json','spec/field-catalogue.json','spec/mapping.json']])['valid']


@pytest.mark.parametrize('version',['1.0','1.1','1.2','1.3','1.4'])
@pytest.mark.parametrize('counter',['model_calls','http_requests','input_tokens','output_tokens'])
@pytest.mark.parametrize('value',[0,1,1.0,-1,1.5,True])
def test_full_schema_budget_dispatch_preserves_old_rules(version,counter,value):
    raw=legacy_invented(version); assert not list(VALIDATOR.iter_errors(raw))
    raw['added']['budget'][counter]=value
    expected=not isinstance(value,bool) and value != 1.5 and (version!='1.4' or value>=0)
    assert (not list(VALIDATOR.iter_errors(raw))) is expected


@pytest.mark.parametrize('counter',['input_tokens','output_tokens'])
def test_token_unknowns_remain_null(counter):
    raw=card();raw['added']['budget'][counter]=None
    assert not validation_errors(SCHEMA,raw)


@pytest.mark.parametrize('counter',['model_calls','http_requests'])
def test_unavailable_required_counters_are_not_backfilled_or_relaxed(counter):
    raw=card();raw['added']['budget'][counter]=None
    assert validation_errors(SCHEMA,raw)
    assert raw['added']['budget'][counter] is None


@pytest.mark.parametrize('version',['1.5','2.0','1.4.0',None])
def test_unknown_format_selectors_still_refuse(version):
    raw=card();raw['standard_version']=version
    assert validation_errors(SCHEMA,raw)


def test_release_metadata_minor_known_and_current():
    raw=card();errors=[];check_refs.check_release(raw,errors)
    assert not errors
    raw['added']['by']['standard_release']={'version':'1.3.1'};errors=[]
    check_refs.check_release(raw,errors);assert 'REF_RELEASE_VERSION' in {e['code'] for e in errors}
    raw['added']['by']['standard_release']={'version':'1.4.99'};errors=[]
    check_refs.check_release(raw,errors);assert 'REF_RELEASE_UNKNOWN' in {e['code'] for e in errors}


@pytest.mark.parametrize('version,strict',[('1.2',False),('1.3',True),('1.4',True)])
def test_licence_strictness_is_not_downgraded(version,strict):
    raw=card();raw['standard_version']=version;raw['author']['source']['license']='LicenseRef-invented-unknown'
    errors=[];warnings=[];check_refs.check_licence(raw,errors,warnings)
    assert ('REF_LICENCE_REF_UNKNOWN' in {e['code'] for e in errors}) is strict
    assert ('REF_LICENCE_REF_UNKNOWN' in {e['code'] for e in warnings}) is (not strict)


def test_licence_ref_schema_dependency_applies_to_1_4():
    raw=card();raw['author']['source']['license']='LicenseRef-CC-BY-version-not-stated'
    assert validation_errors(SCHEMA,raw) # Missing required licence vocabulary pin.
    b=(ROOT/'vocabularies/licence-refs-1.json').read_bytes()
    raw['vocabularies']['licence_refs']={'id':'ohf:licence-refs@1','sha256':'sha256:'+hashlib.sha256(b).hexdigest()}
    assert not validation_errors(SCHEMA,raw)


def test_quote_and_closed_term_rules_apply_to_1_4():
    raw=card();line=raw['added']['layers']['evidence']['lines'][0]
    line['quote']='An invented result increased by 20%.'
    errors=[];warnings=[];check_refs.check_quotes(raw,errors,warnings)
    assert 'REF_ESTIMATE_IN_QUOTE' in {e['code'] for e in errors}
    line['endpoint_kind'].pop('term');assert validation_errors(SCHEMA,raw)
    line['endpoint_kind']['term']='invented-unknown-term';assert validation_errors(SCHEMA,raw)


def test_name_duplicate_and_proximity_rules_apply_to_1_4():
    raw=card();raw['added']['layers']['core']['names']=[{'value':'Fictional Name','src':'p1'},{'value':' fictional  name ','src':'p1'}]
    errors=[];check_refs.check_names(raw,errors)
    assert 'REF_NAME_DUPLICATE' in {e['code'] for e in errors}
    terms=json.loads((ROOT/'vocabularies/terms-1.json').read_text())
    taxon=next(row for row in terms['taxa'] if row['proximity'] not in (None,'human'))
    line=raw['added']['layers']['evidence']['lines'][0]
    line['system']={'taxon_id':{'value':taxon['id'],'src':'p3'}}
    line['human_proximity']={'value':'invalid-rung','src':'p3'}
    errors=[];warnings=[];check_refs.check_proximity(raw,errors,warnings)
    assert 'REF_PROXIMITY_MISMATCH' in {e['code'] for e in errors}


def test_predicate_clause_extends_without_weakening_vocabulary():
    clause=next(c['then']['allOf'] for c in SCHEMA['allOf'] if c.get('if',{}).get('properties',{}).get('standard_version')=={'enum':['1.2','1.3','1.4']})
    value=next(c for c in clause if 'atoms' in str(c) and 'enum' in str(c))
    value=value['properties']['added']['properties']['layers']['properties']['core']['properties']['atoms']['items']['properties']['triple']['properties']['value']['properties']
    predicates=json.loads((ROOT/'vocabularies/predicates-1.json').read_text())
    assert value['relation']['properties']['id']['enum']==[p['id'] for p in predicates['predicates']]
    assert value['qualifiers']['items']['properties']['type']['enum']==[q['id'] for q in predicates['qualifier_slots']]


@pytest.mark.parametrize('version,release',[('1.2','1.2.0'),('1.3','1.3.1')])
def test_schema_valid_legacy_card_with_released_style_direction_ledger(version,release):
    from tests.test_target_projection import released_style_history
    from tools import check_ledger
    raw=card();raw['standard_version']=version
    if version=='1.3':
        raw['added']['by']['standard_release']={'version':release}
    else:
        raw['added']['by'].pop('standard_release',None)
    history,expected=released_style_history(raw)
    assert not validation_errors(SCHEMA,raw)
    assert check_refs.check(raw)['valid']
    assert check_ledger.check(raw,history)==[]
    direction=next(i for i in check_ledger.value_items(raw) if i['pointer'].endswith('/direction') and '/evidence/' in i['pointer'])
    assert direction['value']==expected
    assert 'target_sha256' not in history['entries'][check_ledger.key_of(direction)][0]
