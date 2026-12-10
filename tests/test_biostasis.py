"""OHF 1.5 profile controls and independent mutations."""
from pathlib import Path

import pytest

from tools import check_card_ledger as check_ledger
from tools import check_card_gaps as check_gaps
from tools import check_card_refs as check_refs
from tools.content_hash import content_hash
from tools.strict_json import load

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = load(ROOT / 'schema/hypothesis-1.5.schema.json')
PIN_SCHEMAS = SCHEMA['properties']['vocabularies']['properties']
PROFILE = '/added/layers/profile'
STUDY = PROFILE + '/biostasis/studies/0'
ARM = STUDY + '/arms/0'
STAGE = ARM + '/stages/0'
PERFUSION = STAGE + '/perfusion'
OUTCOME = ARM + '/outcomes/0'
QUANTITY = OUTCOME + '/quantity'
COMPARISON = STUDY + '/comparisons/0'
BIO = 'ohf:biostasis@1'
AGING = 'ohf:aging@1'
POLICY, CATALOGUE, MAPPING = [load(ROOT / 'spec' / name) for name in
                               ('gap-path-policy-1.5.json','field-catalogue-1.5.json','mapping-1.5.json')]


def pin(name, version=None):
    p = PIN_SCHEMAS[name]
    if version is not None:
        p = p['anyOf'][version - 1]
    return {key: value['const'] for key, value in p['properties'].items()}


def sourced(value, src='abstract'):
    return {'value': value, 'src': src}


def term(ident, **members):
    return sourced({'id': ident, **members})


def datum(number, unit='1', src='abstract'):
    return sourced({'number': number, 'unit': unit}, src)


def estimate(number, unit='1'):
    return {'estimate': datum(number, unit)}


def interval(low, high, unit='1'):
    return {'qualifier': sourced('range'), 'bounds': {'lower': datum(low, unit), 'upper': datum(high, unit)}}


def derived(number, unit, *inputs):
    return {'value': {'number': number, 'unit': unit},
            'derivation': {'formula': 'result calculated from the stated input', 'inputs': list(inputs)}}


def ref(pointer):
    return {'kind': 'card', 'pointer': pointer}


def old_card():
    return load(ROOT / 'examples/cards/muller-child-sourced.json')


def plain():
    card = old_card()
    card['standard_version'] = '1.5'
    card['added']['by']['standard_release'] = {'version': '1.5.0'}
    return card


def bio():
    card = plain()
    card['vocabularies'].update(profiles=pin('profiles', 3), biostasis=pin('biostasis'))
    data = card['added']['layers']['profile']
    data['domain'] = [BIO]
    card['added']['sources'].update({key: {**card['added']['sources']['abstract'], 'locator': key}
                                   for key in ('quote_src','parameter_src','number_src','ci_src')})
    data['biostasis'] = {'studies': [{
        'id': 'study', 'evidence_line_refs': [card['added']['layers']['evidence']['lines'][0]['id']],
        'arms': [{'id': 'treatment',
                  'n': datum(4), 'specimen': {'kind': term('organ'), 'term': sourced('UBERON:0002107'),
                                             'taxon': sourced('NCBITaxon:9606'), 'mass': estimate(1, 'kg')},
                  'stages': [{'id': 'perfusion', 'phase': term('perfusion'), 'method': term('d_hope'),
                              'oxygenation': term('oxygenated'), 'purpose': [term('preservation')],
                              'perfusion': {'duration': estimate(48, 'h'), 'waveform': term('continuous'),
                                  'schedule': term('single_session'), 'fio2': estimate(.5),
                                  'hematocrit': estimate(40, '%'), 'perfusate_volume': estimate(1, 'L'),
                                  'parameters':[{'name': {'id': 'peep'}, 'site': 'airway', 'role': {'id':'setpoint'},
                                                 'src':'parameter_src', 'quantity': {'estimate': datum(1, 'kPa', 'number_src')}},
                                                {'name': {'id': 'dialysis'}, 'src':'abstract'}]}},
                             {'id': 'reperfusion', 'phase': term('reperfusion')}],
                  'outcomes': [{'type': term('function'), 'measure': sourced('Fictional marker'),
                                'stage_ref': 'perfusion', 'assessment_time': estimate(4, 'h'),
                                'assessment_time_origin': term('perfusion_start'),
                                'quantity': estimate(0), 'n_measured': datum(4), 'n_event': datum(0),
                                'event_direction': sourced('neutral')}]},
                 {'id': 'control', 'stages': [{'id': 'storage', 'phase': term('storage')}]}],
        'comparisons': [{'id': 'pair', 'arm_ref':'treatment', 'reference_arm_ref':'control',
                         'measure':sourced('Fictional marker'),
                         'statistics':[{'measure':sourced('difference'), 'p':estimate(.2)}]}]
    }]}
    return card


def node(card, path):
    return check_gaps.resolve_pointer(card, path)


def change(card, path, value):
    parent, key = path.rsplit('/',1)
    record = node(card, parent)
    if isinstance(record, list):
        key = int(key)
    if value is REMOVE:
        del record[key]
    else:
        record[key] = value


REMOVE = object()


def gap(path, disposition='not_supplied'):
    return {'path':path, 'disposition':disposition, 'reason':'Fixture gap',
            'query_ids':[], 'inspected_artifacts':[]}


def gaps(card):
    return check_gaps.check(card, POLICY, CATALOGUE, MAPPING)


def assert_valid(card):
    result = check_refs.check(card)
    assert result['valid'], result['errors']
    result = gaps(card)
    assert result['valid'], result['errors']


@pytest.mark.parametrize('which', ['old','plain1','plain2','plain-pharmacology1','plain-pharmacology2',
                                  'aging','bio','bio-author','both'])
def test_profile_matrix(which):
    card = old_card() if which == 'old' else (plain() if which.startswith('plain') or which == 'aging' else bio())
    profile = card['added']['layers']['profile']
    if which in ('plain2','plain-pharmacology2','aging'):
        card['vocabularies']['profiles'] = pin('profiles',2)
    if which.startswith('plain-pharmacology'):
        profile['domain'] = ['ohf:intervention-pharmacology@1']
        card['facets']['intervention_type'] = 'drug'
    if which in ('aging','both'):
        profile['domain'] = [AGING] if which == 'aging' else [AGING,BIO]
        card['vocabularies']['hallmarks'] = pin('hallmarks')
        atom = card['added']['layers']['core']['atoms'][0]['id']
        profile['aging_hallmarks'] = sourced([{'hallmark':'deregulated_nutrient_sensing','atom_refs':[atom]}])
    if which in ('aging','both','bio-author'):
        card['author']['layers']['profile']['domain'] = list(reversed(profile['domain']))
    assert_valid(card)
    assert not any(warning['code'] == 'REF_PROFILE_REDUNDANT' for warning in check_refs.check(card)['warnings'])


@pytest.mark.parametrize('version', [1,2])
def test_known_gap_requires_selected_profile(version):
    path = 'profile.biostasis.studies[]'
    c = plain()
    c['vocabularies']['profiles'] = pin('profiles',version)
    c['added']['gaps'].append(gap(path))
    assert check_refs.check(c)['valid']
    assert ('GAP_PROFILE_FIELD',path) in {(e['code'],e['path']) for e in gaps(c)['errors']}
    selected = bio()
    del node(selected, PROFILE + '/biostasis')['studies']
    selected['added']['gaps'].append(gap(path))
    assert_valid(selected)


def test_selected_gap_on_optional_stage_member():
    card = bio()
    card['added']['gaps'].append(gap('profile.biostasis.studies[0].arms[0].stages[0].perfusion.active_duration'))
    assert_valid(card)


@pytest.mark.parametrize('path,value,code,at', [
    (PROFILE+'/domain', [BIO, 'none'],'REF_INPUT_SCHEMA', PROFILE+'/domain'),
    (PROFILE+'/domain', ['ohf:unknown@1'],'REF_INPUT_SCHEMA', PROFILE+'/domain'),
    ('/vocabularies/biostasis', REMOVE, 'REF_INPUT_SCHEMA', '/vocabularies'),
    ('/vocabularies/biostasis/sha256','sha256:'+'1'*64,'REF_INPUT_SCHEMA','/vocabularies/biostasis/sha256'),
    ('/vocabularies/profiles/sha256','sha256:'+'1'*64,'REF_INPUT_SCHEMA','/vocabularies/profiles'),
    ('/vocabularies/profiles',pin('profiles',2),'REF_INPUT_SCHEMA','/vocabularies/profiles/id'),
    (QUANTITY+'/estimate/src',REMOVE,'REF_INPUT_SCHEMA',QUANTITY+'/estimate'),
    (QUANTITY+'/estimate/src','unknown','REF_SOURCE_UNKNOWN','added.profile.biostasis.studies[0].arms[0].outcomes[0].quantity.estimate'),
    (QUANTITY+'/estimate/value/number','0','REF_INPUT_SCHEMA',QUANTITY+'/estimate/value/number'),
    (QUANTITY+'/estimate/value/unit',REMOVE,'REF_INPUT_SCHEMA',QUANTITY+'/estimate/value'),
    (OUTCOME+'/assessment_time/estimate/value/unit','kg','REF_BIOSTASIS_UNIT',OUTCOME+'/assessment_time/estimate/value/unit'),
    (OUTCOME+'/assessment_time/estimate/value/unit','NO_SUCH_UNIT','REF_BIOSTASIS_UNIT',OUTCOME+'/assessment_time/estimate/value/unit'),
    (OUTCOME+'/stage_ref','storage','REF_BIOSTASIS_STAGE_REF',OUTCOME+'/stage_ref'),
    (OUTCOME+'/stage_ref','missing','REF_BIOSTASIS_STAGE_REF',OUTCOME+'/stage_ref'),
    (OUTCOME+'/n_event/value/number',-1,'REF_INPUT_SCHEMA',OUTCOME+'/n_event/value/number'),
    (OUTCOME+'/n_measured/value/number',0,'REF_INPUT_SCHEMA',OUTCOME+'/n_measured/value/number'),
    (OUTCOME+'/event_direction',REMOVE,'REF_INPUT_SCHEMA',OUTCOME),
    (OUTCOME+'/event_direction/value','unknown','REF_INPUT_SCHEMA',OUTCOME+'/event_direction/value'),
    (PERFUSION+'/duration/estimate/value/number',-1,'REF_BIOSTASIS_TIME',PERFUSION+'/duration/estimate/value/number'),
    (PERFUSION+'/fio2/estimate/value/number',1.1,'REF_BIOSTASIS_FIO2',PERFUSION+'/fio2/estimate/value/number'),
    (PERFUSION+'/hematocrit/estimate/value/number',120,'REF_BIOSTASIS_FRACTION',PERFUSION+'/hematocrit/estimate/value/number'),
    (PERFUSION+'/perfusate_volume/estimate/value/unit','h','REF_BIOSTASIS_UNIT',PERFUSION+'/perfusate_volume/estimate/value/unit'),
    (PERFUSION+'/parameters/0/src',REMOVE,'REF_INPUT_SCHEMA',PERFUSION+'/parameters/0'),
    (PERFUSION+'/parameters/0/quantity',REMOVE,'REF_INPUT_SCHEMA',PERFUSION+'/parameters/0'),
    (PERFUSION+'/parameters/0/quantity/estimate/value/unit','L','REF_BIOSTASIS_UNIT',PERFUSION+'/parameters/0/quantity/estimate/value/unit'),
    (PERFUSION+'/parameters/0/name/id','flow','REF_BIOSTASIS_PARAMETER_DUPLICATE',PERFUSION+'/parameters/0/name/id'),
    (PERFUSION+'/parameters/0/name/id','missing','REF_INPUT_SCHEMA',PERFUSION+'/parameters/0/name/id'),
    (PERFUSION+'/waveform/value/id','unknown','REF_INPUT_SCHEMA',PERFUSION+'/waveform/value/id'),
    (PERFUSION+'/schedule/value/id','unknown','REF_INPUT_SCHEMA',PERFUSION+'/schedule/value/id'),
    (STAGE+'/oxygenation', term('other'),'REF_INPUT_SCHEMA',STAGE+'/oxygenation/value'),
    (STAGE+'/oxygenation/src',REMOVE,'REF_INPUT_SCHEMA',STAGE+'/oxygenation'),
    (STAGE+'/oxygenation/value/id','unknown','REF_INPUT_SCHEMA',STAGE+'/oxygenation/value/id'),
    (STAGE+'/purpose/0/value/id','unknown','REF_INPUT_SCHEMA',STAGE+'/purpose/0/value/id'),
    (STAGE+'/method/value/id','unknown','REF_INPUT_SCHEMA',STAGE+'/method/value/id'),
    (OUTCOME+'/type/value/id','unknown','REF_INPUT_SCHEMA',OUTCOME+'/type/value/id'),
    (COMPARISON+'/arm_ref','missing','REF_BIOSTASIS_ARM_REF',COMPARISON+'/arm_ref'),
    (COMPARISON+'/reference_arm_ref','missing','REF_BIOSTASIS_ARM_REF',COMPARISON+'/reference_arm_ref'),
    (STUDY+'/arms/1/id','treatment','REF_BIOSTASIS_DUPLICATE_ID',STUDY+'/arms/1/id'),
    (STUDY+'/evidence_line_refs/0','missing','REF_BIOSTASIS_EVIDENCE_REF',STUDY+'/evidence_line_refs/0'),
])
def test_independent_mutations(path,value,code,at):
    card = bio()
    assert_valid(card)
    change(card,path,value)
    result = check_refs.check(card)
    assert (code,at) in {(item['code'],item['path']) for item in result['errors']}, result['errors']


@pytest.mark.parametrize('extra', [{'estimate':datum(.5)}, {'bounds':{'upper':datum(.05)}},
    {'uncertainty':{'kind':sourced('ci'),'lower':datum(.01),'upper':datum(.04)}}])
def test_ns_needs_only_qualifier_and_wording(extra):
    card = bio()
    p = {'qualifier':sourced('not_significant'),'as_printed':sourced('NS')}
    pointer = COMPARISON+'/statistics/0/p'
    change(card,pointer,p)
    assert_valid(card)
    p.update(extra)
    assert ('REF_INPUT_SCHEMA',pointer) in {(e['code'],e['path']) for e in check_refs.check(card)['errors']}


@pytest.mark.parametrize('side,bad', [('lower',-.1),('upper',1.1)])
def test_p_threshold_bound_value(side,bad):
    card = bio()
    pointer = COMPARISON+'/statistics/0/p'
    p = {'qualifier':sourced(side),'bounds':{side:datum(.05)},'as_printed':sourced('*')}
    change(card,pointer,p)
    assert_valid(card)
    p['bounds'][side]['value']['number'] = bad
    assert ('REF_BIOSTASIS_PVALUE',pointer+f'/bounds/{side}/value/number') in {
        (e['code'],e['path']) for e in check_refs.check(card)['errors']}


def test_ledger_projects_passages_without_duplicate_quantity():
    card = bio()
    quote = 'Synthetic source reports an input of 4.'
    c = derived(4, '1', {'src':'quote_src','quote':quote})
    change(card, QUANTITY+'/estimate', c)
    assert_valid(card)
    citation = QUANTITY+'/estimate/derivation/inputs/0'
    parameter = PERFUSION+'/parameters/0'
    relevant = {item['pointer']:item for item in check_ledger.value_items(card)
                if item['pointer'] == citation or item['pointer'].startswith(parameter)}
    expected = [(citation,'quote_src',quote), (parameter,'parameter_src',
                 {'name':{'id':'peep'},'site':'airway','role':{'id':'setpoint'}}),
                (parameter+'/quantity/estimate','number_src',{'number':1,'unit':'kPa'})]
    assert relevant == {p:{'pointer':p,'basis':'src','src':s,'value':value} for p,s,value in expected}


def test_derivation_pointer_requires_sourced_scientific_number():
    card = bio()
    p = QUANTITY+'/estimate'
    change(card,p,derived(1,'1',ref(ARM+'/specimen/mass/estimate/value/number')))
    assert_valid(card)
    change(card,p+'/derivation/inputs/0/pointer','/version')
    assert ('REF_BIOSTASIS_DERIVATION_REF',p+'/derivation/inputs/0/pointer') in {
        (e['code'],e['path']) for e in check_refs.check(card)['errors']}


def test_a_derived_value_is_populated_for_gaps():
    card = bio()
    change(card,QUANTITY+'/estimate',derived(4,'1',{'src':'quote_src','quote':'Reported input'}))
    assert_valid(card)
    path = 'profile.biostasis.studies[0].arms[0].outcomes[0].quantity.estimate'
    searched = gap(path,'searched_not_found')
    searched['query_ids'] = ['search']
    searched['inspected_artifacts'] = [
        {'kind':'artifact','sha256':'sha256:'+'1'*64,'json_pointer':'/body/results/0'}
    ]
    card['added']['gaps'].append(searched)
    assert ('GAP_PATH_POPULATED',path) in {(e['code'],e['path']) for e in gaps(card)['errors']}


def test_early_format_fixture_is_unchanged():
    card = old_card()
    assert content_hash(card) == card['content_hash']
    assert_valid(card)


POINT = ARM + '/series/0/points/0'
STATISTIC = COMPARISON + '/statistics/0'
ISCHEMIA = ARM + '/specimen/ischemia/0'
UNCERTAINTY = QUANTITY + '/uncertainty'
STD_ERROR = {'kind': sourced('sem'), 'amount': datum(.5)}
STD_DEV = {'kind': sourced('sd'), 'amount': datum(.5)}
STAT_RANGE = {'kind': sourced('range'), 'lower': datum(.1), 'upper': datum(.3)}
CONFIDENCE = {**STAT_RANGE, 'kind': sourced('ci'), 'level': datum(95, '%')}
IQR = {**STAT_RANGE, 'kind': sourced('iqr')}
DIGITIZED = {**interval(0, 1), 'digitization': {'axis_precision': datum(1)}}


def expanded():
    card = bio()
    arm = node(card, ARM)
    arm['role'] = term('experimental')
    arm['model'] = {'vascular_anastomosis': sourced(True), 'recipient_taxon': sourced('NCBITaxon:9606')}
    arm['specimen'].update(ischemia=[{'type': term('functional_warm'), 'duration': estimate(1, 'h'),
                                      'start_event': sourced('A published event')}])
    stage = node(card, STAGE)
    stage['thermal'] = {'water_state': term('glass'), 'temperature_role': term('setpoint'),
                        'duration_below_tg': estimate(2, 'h')}
    stage['environment'] = sourced('ex_vivo')
    p = stage['perfusion']
    p.update(active_duration=estimate(1, 'd'), po2=estimate(100, 'mm[Hg]'),
             access={'configuration': term('dual_inlet'),
                     'inlets': [{'site': sourced('UBERON:0001193'), 'waveform': term('pulsatile'),
                                 'control': term('pressure_controlled')},
                                {'site': sourced('UBERON:0001639'), 'waveform': term('continuous'),
                                 'control': term('flow_controlled')}],
                     'outlets': [{'kind': term('vascular_return')}, {'kind': term('bile')}]},
             perfusate={'components': [{'role': term('oxygen_carrier'), 'name': sourced('an oxygen carrier')}]},
             management=[term('recirculating'), term('replacement')],
             device={'build': term('commercial'), 'product': sourced('liver_assist')},
             circuit={'oxygenator': term('membrane'), 'reservoir': term('closed')},
             flow=[{'role': term('setpoint'), 'quantity': estimate(1, 'mL/min')}],
             pressure=[{'role': term('measured'), 'quantity': estimate(1, 'kPa')}])
    arm['series'] = [
        {'type': term('ph'), 'indicator': sourced('pH'), 'subject': sourced('organ'),
         'aggregation': sourced('individual'), 'points': [
             {'stage_ref': 'perfusion', 'time_origin': term('perfusion_start'),
              'elapsed': estimate(0, 'h'), 'quantity': estimate(7, '[pH]')},
             {'stage_ref': 'perfusion', 'time_origin': term('perfusion_start'),
              'elapsed': interval(0, 5, 'h'), 'quantity': {**estimate(7, '[pH]'), 'n': datum(1)}}]},
        {'type': term('lactate'), 'indicator': sourced('lactate'), 'subject': sourced('recipient'),
         'aggregation': sourced('aggregate'), 'points': [
             {'stage_ref': 'reperfusion', 'time_origin': term('reperfusion'), 'elapsed': estimate(4, 'h'),
              'quantity': {**interval(0, 1, 'mmol/L'), 'summary_statistic': sourced('median'),
                           'digitization': {'axis_precision': datum(1, 'mmol/L')},
                           'uncertainty': {'kind': sourced('ci'), 'lower': datum(.1, 'mmol/L', 'ci_src'),
                                           'upper': datum(.5, 'mmol/L', 'ci_src'), 'level': datum(95, '%')}}}]}]
    study = node(card, STUDY)
    study['viability_criteria'] = [{'id': 'first', 'name': sourced('Published criteria')},
                                   {'id': 'second', 'name': sourced('Different criteria')}]
    for met in (True, False):
        arm['outcomes'].append({'type': term('viability_criteria_assessment'),
                                'measure': sourced('Viability using a named set of criteria'),
                                'criteria_ref': 'first', 'criteria_met': sourced(met)})
    arm['outcomes'][0]['criterion_as_printed'] = sourced('The published threshold')
    study['comparisons'].append({'id': 'pooled', 'pooled_arm_refs': ['treatment', 'control'],
                                 'statistics': [{'measure':sourced('Pooled observation'),
                                                 'quantity':estimate(.4)}]})
    study['comparisons'][0]['statistics'][0]['test'] = sourced('Published test')
    study['comparisons'][0]['reference_comparison_ref'] = 'pooled'
    node(card, PROFILE + '/biostasis/studies').append({
        'id': 'other-study', 'viability_criteria': [{'id': 'other-criteria', 'name': sourced('Other criteria')}],
        'arms': [{'id': 'other-arm', 'stages': [{'id': 'other-stage', 'phase': term('storage')}]}],
        'comparisons': [{'id': 'other-comparison', 'pooled_arm_refs': ['other-arm', 'other-control']}]
    })
    node(card, PROFILE + '/biostasis/studies/1/arms').append({'id': 'other-control'})
    return card


@pytest.mark.parametrize('path,value,code,at', [
    (STAGE+'/oxygenation/value/note', 'Unexpected', 'REF_INPUT_SCHEMA', STAGE+'/oxygenation/value'),
    (STAGE+'/thermal/water_state/value/id', 'unknown', 'REF_INPUT_SCHEMA', STAGE+'/thermal/water_state/value/id'),
    (STAGE+'/thermal/temperature_role/value/id', 'unknown', 'REF_INPUT_SCHEMA', STAGE+'/thermal/temperature_role/value/id'),
    (STAGE+'/thermal/duration_below_tg/estimate/value/unit', 'L', 'REF_BIOSTASIS_UNIT', STAGE+'/thermal/duration_below_tg/estimate/value/unit'),
    (STAGE+'/environment/value', 'human_clinical', 'REF_INPUT_SCHEMA', STAGE+'/environment/value'),
    (ARM+'/model/recipient_taxon/value', 'UBERON:0002107', 'REF_INPUT_SCHEMA', ARM+'/model/recipient_taxon/value'),
    (ARM+'/model/vascular_anastomosis/src', REMOVE, 'REF_INPUT_SCHEMA', ARM+'/model/vascular_anastomosis'),
    (ARM+'/specimen/kind/value/id', 'unknown', 'REF_INPUT_SCHEMA', ARM+'/specimen/kind/value/id'),
    (ISCHEMIA+'/type/value/id', 'unknown', 'REF_INPUT_SCHEMA', ISCHEMIA+'/type/value/id'),
    (ISCHEMIA+'/start_event/src', REMOVE, 'REF_INPUT_SCHEMA', ISCHEMIA+'/start_event'),
    (ISCHEMIA+'/duration/estimate/value/number', -1, 'REF_BIOSTASIS_TIME', ISCHEMIA+'/duration/estimate/value/number'),
    (PERFUSION+'/access/inlets/0/control/value/id', 'unknown', 'REF_INPUT_SCHEMA', PERFUSION+'/access/inlets/0/control/value/id'),
    (PERFUSION+'/access/configuration/value/id', 'unknown', 'REF_INPUT_SCHEMA', PERFUSION+'/access/configuration/value/id'),
    (PERFUSION+'/access/inlets/0/site/value', 'NCBITaxon:9606', 'REF_INPUT_SCHEMA', PERFUSION+'/access/inlets/0/site/value'),
    (PERFUSION+'/access/outlets/0/kind/value/id', 'unknown', 'REF_INPUT_SCHEMA', PERFUSION+'/access/outlets/0/kind/value/id'),
    (PERFUSION+'/active_duration/estimate/value/unit', 'kg', 'REF_BIOSTASIS_UNIT', PERFUSION+'/active_duration/estimate/value/unit'),
    (PERFUSION+'/perfusate/components/0/role/value/id', 'unknown', 'REF_INPUT_SCHEMA', PERFUSION+'/perfusate/components/0/role/value/id'),
    (PERFUSION+'/management/0/value/id', 'unknown', 'REF_INPUT_SCHEMA', PERFUSION+'/management/0/value/id'),
    (PERFUSION+'/device/build/value/id', 'unknown', 'REF_INPUT_SCHEMA', PERFUSION+'/device/build/value/id'),
    (PERFUSION+'/circuit/oxygenator/value/id', 'unknown', 'REF_INPUT_SCHEMA', PERFUSION+'/circuit/oxygenator/value/id'),
    (PERFUSION+'/circuit/reservoir/src', REMOVE, 'REF_INPUT_SCHEMA', PERFUSION+'/circuit/reservoir'),
    (PERFUSION+'/flow/0/role/value/id', 'unknown', 'REF_INPUT_SCHEMA', PERFUSION+'/flow/0/role/value/id'),
    (PERFUSION+'/pressure/0/role/value/id', 'unknown', 'REF_INPUT_SCHEMA', PERFUSION+'/pressure/0/role/value/id'),
    (ARM+'/series/0/type/value/id', 'unknown', 'REF_INPUT_SCHEMA', ARM+'/series/0/type/value/id'),
    (ARM+'/series/0/points', [], 'REF_INPUT_SCHEMA', ARM+'/series/0/points'),
    (POINT+'/elapsed', REMOVE, 'REF_INPUT_SCHEMA', POINT),
    (POINT+'/quantity', REMOVE, 'REF_INPUT_SCHEMA', POINT),
    (POINT+'/stage_ref', REMOVE, 'REF_INPUT_SCHEMA', POINT),
    (POINT+'/time_origin', REMOVE, 'REF_INPUT_SCHEMA', POINT),
    (POINT+'/stage_ref', 'missing', 'REF_BIOSTASIS_STAGE_REF', POINT+'/stage_ref'),
    (POINT+'/elapsed/estimate/value/number', -1, 'REF_BIOSTASIS_TIME', POINT+'/elapsed/estimate/value/number'),
    (POINT+'/elapsed/estimate/value/unit', 'L', 'REF_BIOSTASIS_UNIT', POINT+'/elapsed/estimate/value/unit'),
    (POINT+'/quantity/estimate/value/unit', 'g', 'REF_BIOSTASIS_UNIT', POINT+'/quantity/estimate/value/unit'),
    (POINT+'/elapsed/estimate/src', 'missing', 'REF_SOURCE_UNKNOWN',
     'added.profile.biostasis.studies[0].arms[0].series[0].points[0].elapsed.estimate'),
    (ARM+'/series/0/points/1/elapsed/bounds/lower', REMOVE, 'REF_INPUT_SCHEMA', ARM+'/series/0/points/1/elapsed/bounds'),
    (ARM+'/outcomes/1/criteria_ref', REMOVE, 'REF_INPUT_SCHEMA', ARM+'/outcomes/1'),
    (ARM+'/outcomes/1/criteria_met', REMOVE, 'REF_INPUT_SCHEMA', ARM+'/outcomes/1'),
    (OUTCOME+'/criteria_ref', 'first', 'REF_INPUT_SCHEMA', OUTCOME),
    (OUTCOME+'/criteria_met', True, 'REF_INPUT_SCHEMA', OUTCOME),
    (STUDY+'/viability_criteria/0/name/src', REMOVE, 'REF_INPUT_SCHEMA', STUDY+'/viability_criteria/0/name'),
    (STUDY+'/viability_criteria/1/id', 'first', 'REF_BIOSTASIS_DUPLICATE_ID', STUDY+'/viability_criteria/1/id'),
    (ARM+'/outcomes/1/criteria_ref', 'other-criteria', 'REF_BIOSTASIS_CRITERIA_REF', ARM+'/outcomes/1/criteria_ref'),
    (ARM+'/outcomes/1/criteria_ref', 'missing', 'REF_BIOSTASIS_CRITERIA_REF', ARM+'/outcomes/1/criteria_ref'),
    (OUTCOME+'/assessment_time_origin', REMOVE, 'REF_INPUT_SCHEMA', OUTCOME),
    (OUTCOME+'/criterion_as_printed/src', REMOVE, 'REF_INPUT_SCHEMA', OUTCOME+'/criterion_as_printed'),
    (OUTCOME+'/stage_ref', 'other-stage', 'REF_BIOSTASIS_STAGE_REF', OUTCOME+'/stage_ref'),
    (COMPARISON+'/reference_arm_ref', 'other-arm', 'REF_BIOSTASIS_ARM_REF', COMPARISON+'/reference_arm_ref'),
    (COMPARISON+'/reference_comparison_ref', 'other-comparison', 'REF_BIOSTASIS_COMPARISON_REF', COMPARISON+'/reference_comparison_ref'),
    (COMPARISON+'/p', estimate(.2), 'REF_INPUT_SCHEMA', COMPARISON),
    (STATISTIC+'/p/estimate/value/number', 1.1, 'REF_BIOSTASIS_PVALUE', STATISTIC+'/p/estimate/value/number'),
    (STUDY+'/comparisons/1/pooled_arm_refs/1', REMOVE, 'REF_INPUT_SCHEMA', STUDY+'/comparisons/1/pooled_arm_refs'),
    (STUDY+'/comparisons/1/pooled_arm_refs/1', 'treatment', 'REF_BIOSTASIS_POOLED_ARM_DUPLICATE', STUDY+'/comparisons/1/pooled_arm_refs/1'),
    (STUDY+'/comparisons/1/pooled_arm_refs/1', 'other-arm', 'REF_BIOSTASIS_ARM_REF', STUDY+'/comparisons/1/pooled_arm_refs/1'),
    (STUDY+'/comparisons/1/reference_arm_ref', 'control', 'REF_INPUT_SCHEMA', STUDY+'/comparisons/1'),
])
def test_extended_matrix(path, value, code, at):
    card = expanded()
    assert_valid(card)
    change(card, path, value)
    result = check_refs.check(card)
    assert (code, at) in {(item['code'], item['path']) for item in result['errors']}, result['errors']


@pytest.mark.parametrize('initial,path,value,code,at', [
    ({'uncertainty': STAT_RANGE}, '/uncertainty/upper/value/number', 0, 'REF_BIOSTASIS_INTERVAL', UNCERTAINTY+'/upper/value/number'),
    ({'uncertainty': {**STAT_RANGE, 'lower': datum(.1, 'h'), 'upper': datum(.3, 'h')}}, '/uncertainty/upper/value/unit', 'min', 'REF_BIOSTASIS_UNIT', UNCERTAINTY+'/upper/value/unit'),
    ({'uncertainty': STAT_RANGE}, '/uncertainty/upper', REMOVE, 'REF_INPUT_SCHEMA', UNCERTAINTY),
    ({'uncertainty': CONFIDENCE}, '/uncertainty/lower', REMOVE, 'REF_INPUT_SCHEMA', UNCERTAINTY),
    ({**estimate(0), 'uncertainty': STD_DEV}, '/uncertainty/kind', REMOVE, 'REF_INPUT_SCHEMA', UNCERTAINTY),
    ({**estimate(0), 'uncertainty': STD_DEV}, '/uncertainty/kind/value', 'unknown', 'REF_INPUT_SCHEMA', UNCERTAINTY+'/kind/value'),
    (estimate(0), '/estimate', REMOVE, 'REF_INPUT_SCHEMA', QUANTITY),
    ({**estimate(0), 'uncertainty': STD_DEV}, '/estimate', REMOVE, 'REF_INPUT_SCHEMA', QUANTITY),
    ({**estimate(0), 'uncertainty': STD_ERROR}, '/uncertainty/amount', REMOVE, 'REF_INPUT_SCHEMA', UNCERTAINTY),
    ({**estimate(0), 'uncertainty': STD_DEV}, '/uncertainty/amount/value/number', -.1, 'REF_INPUT_SCHEMA', UNCERTAINTY+'/amount/value/number'),
    ({**estimate(0), 'uncertainty': STD_DEV}, '/uncertainty/lower', datum(.1), 'REF_INPUT_SCHEMA', UNCERTAINTY),
    ({'uncertainty': CONFIDENCE}, '/uncertainty/amount', datum(.1), 'REF_INPUT_SCHEMA', UNCERTAINTY),
    ({'uncertainty': STAT_RANGE}, '/uncertainty/level', datum(95, '%'), 'REF_INPUT_SCHEMA', UNCERTAINTY),
    ({'uncertainty': CONFIDENCE}, '/uncertainty/level/value/number', 100, 'REF_INPUT_SCHEMA', UNCERTAINTY+'/level/value/number'),
    ({'uncertainty': CONFIDENCE}, '/uncertainty/level/value/number', 0, 'REF_INPUT_SCHEMA', UNCERTAINTY+'/level/value/number'),
    ({'uncertainty': CONFIDENCE}, '/uncertainty/level/value/unit', '1', 'REF_INPUT_SCHEMA', UNCERTAINTY+'/level/value/unit'),
    ({**estimate(0), 'n': datum(4)}, '/n/value/number', 0, 'REF_INPUT_SCHEMA', QUANTITY+'/n/value/number'),
    ({**estimate(0), 'n': datum(4)}, '/n/value/number', 2.5, 'REF_INPUT_SCHEMA', QUANTITY+'/n/value/number'),
    ({**estimate(0), 'uncertainty': STD_DEV, 'summary_statistic': sourced('mean')}, '/uncertainty/kind/value', 'range', 'REF_INPUT_SCHEMA', UNCERTAINTY),
    ({**estimate(0), 'summary_statistic': sourced('median')}, '/summary_statistic/value', 'unknown', 'REF_INPUT_SCHEMA', QUANTITY+'/summary_statistic/value'),
    (interval(0, 1), '/bounds/upper', REMOVE, 'REF_INPUT_SCHEMA', QUANTITY+'/bounds'),
    (interval(0, 1), '/bounds/upper/value/number', -1, 'REF_BIOSTASIS_INTERVAL', QUANTITY+'/bounds/upper/value/number'),
    (interval(0, 1), '/estimate', datum(.5), 'REF_INPUT_SCHEMA', QUANTITY),
    ({'qualifier': sourced('lower'), 'bounds': {'lower': datum(0)}}, '/bounds/upper', datum(1), 'REF_INPUT_SCHEMA', QUANTITY+'/bounds'),
    ({'qualifier': sourced('upper'), 'bounds': {'upper': datum(1)}}, '/bounds/lower', datum(0), 'REF_INPUT_SCHEMA', QUANTITY+'/bounds'),
    ({**estimate(0), 'qualifier': sourced('approximate')}, '/qualifier/value', 'unknown', 'REF_INPUT_SCHEMA', QUANTITY+'/qualifier/value'),
    ({'uncertainty': IQR}, '/uncertainty/lower', REMOVE, 'REF_INPUT_SCHEMA', UNCERTAINTY),
    ({'uncertainty': IQR}, '/uncertainty/level', datum(95, '%'), 'REF_INPUT_SCHEMA', UNCERTAINTY),
    (DIGITIZED, '/digitization/axis_precision', REMOVE, 'REF_INPUT_SCHEMA', QUANTITY+'/digitization'),
    (DIGITIZED, '/digitization/axis_precision/value/unit', 'kg', 'REF_BIOSTASIS_UNIT', QUANTITY+'/digitization/axis_precision/value/unit'),
    (DIGITIZED, '/digitization/axis_precision/value/number', 0, 'REF_INPUT_SCHEMA', QUANTITY+'/digitization/axis_precision/value/number'),
])
def test_quantity_matrix(initial, path, value, code, at):
    from copy import deepcopy

    card = bio()
    change(card, QUANTITY, deepcopy(initial))
    assert_valid(card)
    change(card, QUANTITY + path, value)
    result = check_refs.check(card)
    assert (code, at) in {(item['code'], item['path']) for item in result['errors']}, result['errors']


def codes_and_paths(report):
    return {(item['code'], item['path']) for item in report['errors']}


@pytest.mark.parametrize('which,path,value,code,at', [
    ('old', PROFILE+'/domain', [BIO], 'REF_INPUT_SCHEMA', PROFILE+'/domain'),
    ('old', '/vocabularies/profiles', pin('profiles', 3), 'REF_INPUT_SCHEMA', '/vocabularies/profiles'),
    ('plain', PROFILE+'/biostasis', {}, 'REF_INPUT_SCHEMA', PROFILE),
    ('plain', '/vocabularies/profiles', pin('profiles', 3), 'REF_INPUT_SCHEMA', '/vocabularies/profiles/id'),
    ('plain', '/vocabularies/biostasis', pin('biostasis'), 'REF_INPUT_SCHEMA', '/vocabularies'),
    ('aging', '/vocabularies/profiles', pin('profiles', 1), 'REF_INPUT_SCHEMA', '/vocabularies/profiles/id'),
    ('both', '/vocabularies/profiles', pin('profiles', 2), 'REF_INPUT_SCHEMA', '/vocabularies/profiles/id'),
    ('both', '/vocabularies/hallmarks', REMOVE, 'REF_INPUT_SCHEMA', '/vocabularies'),
    ('author', '/author/layers/profile/domain', ['none'], 'REF_DOMAIN_MISMATCH', 'profile.domain'),
    ('author', '/author/layers/profile/biostasis', {}, 'REF_INPUT_SCHEMA', '/author/layers/profile'),
])
def test_domain_mutations(which, path, value, code, at):
    card = {'old':old_card, 'plain':plain, 'aging':plain, 'both':bio, 'author':bio}[which]()
    if which in ('aging','both'):
        card['vocabularies']['hallmarks'] = pin('hallmarks')
        if which == 'aging':
            card['vocabularies']['profiles'] = pin('profiles', 2)
        change(card, PROFILE+'/domain', [AGING] if which == 'aging' else [AGING,BIO])
    if which == 'author':
        change(card, '/author/layers/profile/domain', [BIO])
    if path == PROFILE+'/biostasis':
        value = node(bio(),path)
    assert_valid(card)
    change(card, path, value)
    assert (code, at) in codes_and_paths(check_refs.check(card))


@pytest.mark.parametrize('path,value', [('/vocabularies/profiles', REMOVE),
    ('/vocabularies/profiles/id', 'unknown'), ('/vocabularies/profiles/sha256', 'sha256:'+'1'*64)])
def test_bad_registry_pin_rejected_by_gap_checker(path, value):
    card = plain()
    assert_valid(card)
    change(card, path, value)
    assert ('GAP_PROFILE_PIN','vocabularies.profiles') in codes_and_paths(gaps(card))


@pytest.mark.parametrize('path,value,at', [
    (STAGE+'/method/value/note', REMOVE, STAGE+'/method/value'),
    (STAGE+'/method/value/note', '', STAGE+'/method/value/note'),
    (STAGE+'/method/value/note', '  ', STAGE+'/method/value/note'),
    (OUTCOME+'/type/value/note', REMOVE, OUTCOME+'/type/value'),
    (STAGE+'/oxygenation/value/note', REMOVE, STAGE+'/oxygenation/value'),
    (PERFUSION+'/parameters/0/name/note', REMOVE, PERFUSION+'/parameters/0/name'),
])
def test_other_requires_meaningful_note(path, value, at):
    card = bio()
    parent = path.removesuffix('/note')
    change(card, parent, {'id':'other','note':'Named differently in the source'})
    assert_valid(card)
    change(card, path, value)
    assert ('REF_INPUT_SCHEMA',at) in codes_and_paths(check_refs.check(card))


@pytest.mark.parametrize('path,at', [(STAGE+'/method/value/note', STAGE+'/method/value'),
                                     (OUTCOME+'/type/value/note', OUTCOME+'/type/value')])
def test_named_term_rejects_other_note(path, at):
    card = bio()
    assert_valid(card)
    change(card, path, 'Unexpected')
    assert ('REF_INPUT_SCHEMA',at) in codes_and_paths(check_refs.check(card))


@pytest.mark.parametrize('name', ['flow','pressure','po2','fio2','temperature'])
def test_parameters_refuse_dedicated_fields(name):
    card = bio()
    assert_valid(card)
    path = PERFUSION+'/parameters/0/name/id'
    change(card, path, name)
    assert ('REF_BIOSTASIS_PARAMETER_DUPLICATE',path) in codes_and_paths(check_refs.check(card))


def test_cpa_steps_require_a_loading_or_unloading_phase():
    card = bio()
    change(card, STAGE+'/phase', term('cpa_loading'))
    change(card, STAGE+'/cpa_steps', [{'duration': estimate(1, 'h')}])
    assert_valid(card)
    change(card, STAGE+'/phase', term('storage'))
    assert ('REF_INPUT_SCHEMA',STAGE) in codes_and_paths(check_refs.check(card))


@pytest.mark.parametrize('variant', ['direct','bounded','missing_mass','foreign_mass'])
def test_normalized_flow_requires_same_arm_inputs(variant):
    card = expanded()
    mass = '/specimen/mass/estimate/value/number'
    change(card, STUDY+'/arms/1/specimen', {'mass':estimate(2, 'kg')})
    flow = PERFUSION+'/flow/1/quantity/estimate/value/number'
    target = PERFUSION+'/flow/0/quantity'
    inputs = [ref(flow),ref(ARM+mass)]
    normalized = derived(1, 'mL/(min.kg)', *inputs)
    q = {'estimate':normalized}
    if variant == 'bounded':
        q = interval(1,2,'mL/(min.kg)')
        q['bounds'] = {'lower':normalized,'upper':derived(2,'mL/(min.kg)',*inputs)}
    node(card, PERFUSION+'/flow').insert(0,{'quantity':q})
    assert_valid(card)
    if variant == 'direct':
        change(card, target+'/estimate', datum(1,'mL/(min.kg)'))
        at = target+'/estimate'
    elif variant == 'bounded':
        change(card, target+'/bounds/upper', datum(2,'mL/(min.kg)'))
        at = target+'/bounds/upper'
    else:
        at = target+'/estimate/derivation/inputs'
        change(card, at, inputs[:1] if variant == 'missing_mass' else [ref(flow),ref(STUDY+'/arms/1'+mass)])
    assert ('REF_BIOSTASIS_NORMALIZED_FLOW',at) in codes_and_paths(check_refs.check(card))


@pytest.mark.parametrize('substitute', ['mass_sd','flow_axis_precision'])
def test_normalized_centre_refuses_non_estimate_operand(substitute):
    card = expanded()
    specimen_mass = ARM+'/specimen/mass'
    absolute_flow = PERFUSION+'/flow/0/quantity'
    change(card,specimen_mass+'/uncertainty',{'kind':sourced('sd'),'amount':datum(.1,'kg')})
    change(card,absolute_flow+'/digitization',{'axis_precision':datum(.25,'mL/min')})
    nominal_flow = ref(absolute_flow+'/estimate/value/number')
    mass = ref(specimen_mass+'/estimate/value/number')
    normalized = {'estimate':derived(1,'mL/(min.kg)',nominal_flow,mass)}
    node(card,PERFUSION+'/flow').append({'quantity':normalized})
    assert_valid(card)
    at = PERFUSION+'/flow/1/quantity/estimate/derivation/inputs'
    if substitute == 'mass_sd':
        change(card,at+'/1/pointer',specimen_mass+'/uncertainty/amount/value/number')
    else:
        change(card,at+'/0/pointer',absolute_flow+'/digitization/axis_precision/value/number')
    assert ('REF_BIOSTASIS_NORMALIZED_FLOW',at) in codes_and_paths(check_refs.check(card))


def test_normalized_sd_uses_the_absolute_sd_and_mass_estimate():
    card = expanded()
    absolute = PERFUSION+'/flow/0/quantity'
    mass = ref(ARM+'/specimen/mass/estimate/value/number')
    change(card,absolute+'/uncertainty',{'kind':sourced('sd'),'amount':datum(.5,'mL/min')})
    normalized = {'estimate':derived(1,'mL/(min.kg)',ref(absolute+'/estimate/value/number'),mass),
                  'uncertainty':{'kind':sourced('sd'),
                                 'amount':derived(.5,'mL/(min.kg)',
                                                  ref(absolute+'/uncertainty/amount/value/number'),mass)}}
    node(card,PERFUSION+'/flow').append({'quantity':normalized})
    assert_valid(card)
    at = PERFUSION+'/flow/1/quantity/uncertainty/amount/derivation/inputs'
    change(card,at+'/0/pointer',absolute+'/estimate/value/number')
    assert ('REF_BIOSTASIS_NORMALIZED_FLOW',at) in codes_and_paths(check_refs.check(card))


@pytest.mark.parametrize('mutation,code,suffix', [
    ('delete_formula', 'REF_INPUT_SCHEMA', '/derivation'),
    ('delete_inputs', 'REF_INPUT_SCHEMA', '/derivation'),
    ('add_src', 'REF_INPUT_SCHEMA', ''),
    ('missing_pointer', 'REF_BIOSTASIS_DERIVATION_REF', '/derivation/inputs/0/pointer'),
    ('empty_terminal_locator', 'REF_BIOSTASIS_DERIVATION_REF', '/derivation/inputs/0/pointer'),
    ('self_cycle', 'REF_BIOSTASIS_DERIVATION_CYCLE', '/derivation/inputs/0/pointer'),
    ('long_cycle', 'REF_BIOSTASIS_DERIVATION_CYCLE', '/derivation/inputs/0/pointer'),
])
def test_derived_field_references(mutation, code, suffix):
    card = bio()
    estimate_pointer = QUANTITY+'/estimate'
    mass = ARM+'/specimen/mass/estimate'
    target = mass+'/value/number'
    change(card, mass+'/src', 'number_src')
    change(card, estimate_pointer, derived(2, '1', ref(target)))
    if mutation == 'long_cycle':
        change(card, estimate_pointer, derived(2, '1', {'src':'quote_src','quote':'Sourced start point'}))
        change(card, mass, derived(1, 'kg', ref(estimate_pointer+'/value/number')))
    assert_valid(card)
    if mutation.startswith('delete_'):
        change(card, estimate_pointer+'/derivation/'+mutation.removeprefix('delete_'), REMOVE)
    elif mutation == 'add_src':
        change(card, estimate_pointer+'/src', 'abstract')
    elif mutation == 'empty_terminal_locator':
        change(card, '/added/sources/number_src/locator', '')
    else:
        next_pointer = {'missing_pointer':'/missing', 'self_cycle':estimate_pointer+'/value/number',
                        'long_cycle':mass+'/value/number'}[mutation]
        if mutation == 'long_cycle':
            change(card, estimate_pointer+'/derivation/inputs/0', ref(next_pointer))
        else:
            change(card, estimate_pointer+suffix, next_pointer)
    assert (code,estimate_pointer+suffix) in codes_and_paths(check_refs.check(card))


@pytest.mark.parametrize('mutation,code,suffix', [
    ('no_formula','REF_INPUT_SCHEMA','/derivation'),
    ('empty_inputs','REF_INPUT_SCHEMA','/derivation/inputs'),
    ('no_src','REF_INPUT_SCHEMA','/derivation/inputs/0'),
    ('empty_locator','REF_BIOSTASIS_DERIVATION_SOURCE','/derivation/inputs/0/src'),
    ('unknown_src','REF_SOURCE_UNKNOWN',''),
])
def test_derived_quote_has_source(mutation, code, suffix):
    card = bio()
    pointer = QUANTITY+'/estimate'
    change(card, pointer, derived(4, '1', {'src':'quote_src','quote':'Reported input'}))
    assert_valid(card)
    if mutation == 'no_formula':
        change(card, pointer+'/derivation/formula', REMOVE)
    elif mutation == 'empty_inputs':
        change(card, pointer+suffix, [])
    elif mutation == 'no_src':
        change(card, pointer+suffix+'/src', REMOVE)
    elif mutation == 'empty_locator':
        change(card, '/added/sources/quote_src/locator', '')
    else:
        change(card, pointer+'/derivation/inputs/0/src', 'unknown')
        pointer = 'added.profile.biostasis.studies[0].arms[0].outcomes[0].quantity.estimate.derivation.inputs[0]'
    assert (code,pointer+suffix) in codes_and_paths(check_refs.check(card))


@pytest.mark.parametrize('field,mutation,checker,code', [
    ('perfusion.active_duration','empty_query','refs','REF_INPUT_SCHEMA'),
    ('perfusion.active_duration','no_locator','gaps','GAP_INSPECTION_LOCATOR'),
    ('perfusion.active_duration','populated','gaps','GAP_PATH_POPULATED'),
    ('perfusion.hematocrit','no_scope','refs','REF_INPUT_SCHEMA'),
    ('perfusion.hematocrit','populated','gaps','GAP_PATH_POPULATED'),
])
def test_gaps_on_absent_scientific_field(field, mutation, checker, code):
    card = bio()
    path = f'profile.biostasis.studies[0].arms[0].stages[0].{field}'
    card['added']['gaps'] = []
    at = path
    if field.endswith('active_duration'):
        row = gap(path,'searched_not_found')
        row.update(query_ids=['search'], inspected_artifacts=[
            {'kind':'artifact','sha256':'sha256:'+'1'*64,'json_pointer':'/body/figures/0'}])
    else:
        change(card, PERFUSION+'/hematocrit', REMOVE)
        row = gap(path,'not_applicable_scope')
        row['scope_ref'] = ref('/author/layers/core/statement')
    card['added']['gaps'].append(row)
    assert_valid(card)
    if mutation == 'empty_query':
        row['query_ids'] = []
        at = '/added/gaps/0/query_ids'
    elif mutation == 'no_scope':
        del row['scope_ref']
        at = '/added/gaps/0'
    elif mutation == 'no_locator':
        del row['inspected_artifacts'][0]['json_pointer']
    else:
        change(card, STAGE+'/'+field.replace('.','/'), estimate(.2, 'h' if field.endswith('duration') else '1'))
    report = check_refs.check(card) if checker == 'refs' else gaps(card)
    assert (code,at) in codes_and_paths(report), report['errors']


@pytest.mark.parametrize('mutation,checker,code', [
    ('wrong_path','refs','REF_BIOSTASIS_PROTOCOL_REF'), ('not_reference','refs','REF_BIOSTASIS_PROTOCOL_REF'),
    ('no_gap','refs','REF_BIOSTASIS_PROTOCOL_GAP'), ('other_stage','refs','REF_BIOSTASIS_PROTOCOL_GAP'),
    ('populated','gaps','GAP_PATH_POPULATED'),
])
def test_protocol_pointer_and_gap(mutation, checker, code):
    card = bio()
    references = '/added/layers/evidence/references'
    change(card, references, [{'identifier':sourced('PMID:1'),'src':'abstract'}])
    field = 'profile.biostasis.studies[0].arms[0].stages[0].thermal.temperature'
    card['added']['gaps'] = [gap(field)]
    change(card, STAGE+'/thermal', {'water_state':term('liquid')})
    protocol = STAGE+'/protocol_refs/0'
    change(card, STAGE+'/protocol_refs', [
        {'field':field,'citation':sourced('Adapted from a published protocol'),'reference_ref':ref(references+'/0')}])
    assert_valid(card)
    if mutation in ('wrong_path','not_reference'):
        at = protocol+'/reference_ref/pointer'
        change(card, at, references+'/10' if mutation == 'wrong_path' else '/added/layers/evidence/lines/0')
    elif mutation == 'populated':
        at = field
        change(card, STAGE+'/thermal', {'temperature':estimate(4,'Cel')})
    else:
        at = protocol+'/field'
        if mutation == 'no_gap':
            card['added']['gaps'].clear()
        else:
            change(card, at, field.replace('stages[0]','stages[1]'))
    report = check_refs.check(card) if checker == 'refs' else gaps(card)
    assert (code,at) in codes_and_paths(report), report['errors']


def with_ledger(card):
    checked_at = '2026-12-10T12:00:00Z'
    card['added']['integrity'] = {'entailment':[]}
    entries = {}
    for item in check_ledger.value_items(card):
        record = {'pointer':item['pointer'],'basis':item['basis'],'checked_at':checked_at,
                  'verdict':'entails','checker':{'name':'synthetic-control','version':'1.0',
                                                 'prompt_sha256':'sha256:'+'1'*64}}
        card['added']['integrity']['entailment'].append(record)
        item.setdefault('source_passage','Synthetic source passage.')
        entries[check_ledger.key_of(item)] = [check_ledger.entry(item,record)]
    card['content_hash'] = content_hash(card)
    return check_ledger.new_ledger(card,entries)


@pytest.mark.parametrize('pointer,field,value', [
    (QUANTITY+'/estimate/derivation/inputs/0','quote','Different checked text.'),
    (PERFUSION+'/parameters/0','site','Different site.'),
])
def test_ledger_rejects_stale_scientific_projection(pointer, field, value):
    card = bio()
    change(card,QUANTITY+'/estimate',derived(4,'1',{'src':'quote_src','quote':'Synthetic source reports an input of 4.'}))
    ledger = with_ledger(card)
    assert_valid(card)
    assert check_ledger.check(card,ledger) == []
    change(card,pointer+'/'+field,value)
    card['content_hash'] = content_hash(card)
    updated = check_ledger.new_ledger(card,ledger['entries'],ledger['notes'])
    assert_valid(card)
    errors = check_ledger.check(card,updated)
    assert len(errors) == 1
    assert errors[0].startswith(f'{pointer}|src: the value differs from the value that was checked')


@pytest.mark.parametrize('member,value,diagnostic', [
    ('content_hash', 'sha256:'+'0'*64, 'ledger content_hash'),
    ('card_version', 999, 'ledger card_version'),
    ('proposition_version', 999, 'ledger proposition_version'),
    ('format', 'unrecognized', 'ledger format'),
    ('target_sha256', 'sha256:'+'0'*64, 'target projection binding'),
    ('estimate', None, QUANTITY+'/estimate|src'),
])
def test_ledger_refuses_stale_envelope_or_history(member, value, diagnostic):
    card = bio()
    if member == 'target_sha256':
        node(card,'/added/layers/evidence/lines/0')['direction'] = sourced('neutral')
    ledger = with_ledger(card)
    assert_valid(card)
    assert check_ledger.check(card,ledger) == []
    if member == 'estimate':
        del ledger['entries'][QUANTITY+'/estimate|src']
    elif member == 'target_sha256':
        key = '/added/layers/evidence/lines/0/direction|src'
        ledger['entries'][key][0][member] = value
        diagnostic = key+': '+diagnostic
    else:
        ledger[member] = value
    errors = check_ledger.check(card,ledger)
    assert len(errors) == 1 and diagnostic in errors[0], errors


@pytest.mark.parametrize('kind', ['uncertainties','alternative_explanations','opens','explains'])
def test_child_only_core_lists_still_require_explicit_release(kind):
    from tests.test_child_sourced_lists import card as with_child_list

    card, _, pointer = with_child_list(kind, '1.5.0')
    card['standard_version'] = '1.5'
    card['vocabularies'].update(profiles=pin('profiles',3), biostasis=pin('biostasis'))
    card['added']['layers']['profile']['domain'] = [BIO]
    card['added']['layers']['profile']['biostasis'] = {}
    if 'domain' in card['author']['layers']['profile']:
        card['author']['layers']['profile']['domain'] = [BIO]
    assert_valid(card)
    ledger = with_ledger(card)
    assert not check_ledger.check(card,ledger)
    assert any(item['pointer'].startswith(pointer+'/value/') for item in check_ledger.value_items(card))
    change(card, '/added/by/standard_release', REMOVE)
    assert check_refs.check(card)['errors']
    assert codes_and_paths({'errors':check_ledger.source_mode_errors(card)}) == {
        ('REF_SOURCE_MODE',pointer)
    }


@pytest.mark.parametrize('which', ['1.1-aging','1.4.2-child'])
def test_released_examples_keep_their_original_format_and_hash(which):
    filename = {'1.1-aging':'intermittent-rapamycin-mtorc2','1.4.2-child':'muller-child-sourced'}[which]
    card = load(ROOT / 'examples' / 'cards' / (filename+'.json'))
    assert content_hash(card) == card['content_hash']
    assert_valid(card)


def test_absent_biostasis_data_can_use_a_profile_pin_and_gap():
    card = bio()
    change(card,PROFILE+'/biostasis',REMOVE)
    assert_valid(card)
    card['added']['gaps'].append(gap('profile.biostasis.studies[]'))
    assert_valid(card)


@pytest.mark.parametrize('name', ['duration','active_duration','hematocrit','fio2'])
@pytest.mark.parametrize('side', ['lower','upper'])
def test_limits_also_apply_to_each_observation_bound(name, side):
    card = bio()
    unit = 'h' if 'duration' in name else '1'
    path = PERFUSION+'/'+name
    change(card,path,{'qualifier':sourced(side),'bounds':{side:datum(.5,unit)}})
    assert_valid(card)
    bad = -1 if unit == 'h' else 1.5
    at = path+f'/bounds/{side}/value/number'
    change(card,at,bad)
    code = {'fio2':'FIO2','hematocrit':'FRACTION'}.get(name,'TIME')
    assert ('REF_BIOSTASIS_'+code,at) in codes_and_paths(check_refs.check(card))


@pytest.mark.parametrize('path,value,code,at', [
    ('/bounds/upper/value/unit','%', 'REF_BIOSTASIS_PVALUE','/bounds/upper/value/unit'),
    ('/bounds/upper',REMOVE,'REF_INPUT_SCHEMA','/bounds'),
])
def test_p_threshold_shape_and_unit(path,value,code,at):
    card = bio()
    pointer = STATISTIC+'/p'
    change(card,pointer,{'qualifier':sourced('upper'),'bounds':{'upper':datum(.05)},'as_printed':sourced('p < 0.05')})
    assert_valid(card)
    change(card,pointer+path,value)
    assert (code,pointer+at) in codes_and_paths(check_refs.check(card))


@pytest.mark.parametrize('side,bad', [('lower',-.1),('upper',1.1)])
def test_p_uncertainty_bounds_are_probabilities(side,bad):
    from copy import deepcopy

    card = bio()
    pointer = STATISTIC+'/p'
    change(card,pointer,{'uncertainty':deepcopy(CONFIDENCE)})
    assert_valid(card)
    at = pointer+f'/uncertainty/{side}/value/number'
    change(card,at,bad)
    assert ('REF_BIOSTASIS_PVALUE',at) in codes_and_paths(check_refs.check(card))


def test_ns_requires_printed_wording_and_cannot_label_an_ordinary_quantity():
    card = bio()
    change(card,STATISTIC+'/p',{'qualifier':sourced('not_significant'),'as_printed':sourced('NS')})
    change(card,STATISTIC+'/quantity',{**estimate(1),'qualifier':sourced('exact')})
    assert_valid(card)
    change(card,STATISTIC+'/p/as_printed',REMOVE)
    assert ('REF_INPUT_SCHEMA',STATISTIC+'/p') in codes_and_paths(check_refs.check(card))
    change(card,STATISTIC+'/p/as_printed',sourced('NS'))
    at = STATISTIC+'/quantity/qualifier/value'
    change(card,at,'not_significant')
    assert ('REF_INPUT_SCHEMA',at) in codes_and_paths(check_refs.check(card))


def test_organ_and_recipient_points_keep_separate_time_and_measurement_sources():
    card = expanded()
    assert_valid(card)
    for prefix, expected in [
        (ARM+'/series/0/points/1', {'time_origin','elapsed/qualifier','elapsed/bounds/lower','elapsed/bounds/upper',
                                  'quantity/estimate','quantity/n'}),
        (ARM+'/series/1/points/0', {'time_origin','elapsed/estimate','quantity/qualifier','quantity/bounds/lower',
                                  'quantity/bounds/upper','quantity/summary_statistic',
                                  'quantity/digitization/axis_precision','quantity/uncertainty/kind',
                                  'quantity/uncertainty/lower','quantity/uncertainty/upper','quantity/uncertainty/level'}),
    ]:
        items = {item['pointer'].removeprefix(prefix+'/'):item for item in check_ledger.value_items(card)
                 if item['pointer'].startswith(prefix+'/')}
        assert items.keys() == expected
        assert {item['basis'] for item in items.values()} == {'src'}
        if 'quantity/uncertainty/lower' in items:
            assert items['quantity/uncertainty/lower']['src'] != items['quantity/bounds/lower']['src']
    at = ARM+'/stages/1/environment'
    change(card,at,sourced('in_vivo','ci_src'))
    assert_valid(card)
    selected = {i['pointer']:i['src'] for i in check_ledger.value_items(card) if i['pointer'].endswith('/environment')}
    assert selected[at] == 'ci_src' and selected[STAGE+'/environment'] == 'abstract'


@pytest.mark.parametrize('pmid', ['31501557','18329491','7766302','5872343','38235423'])
def test_acceptance_extract_routes_and_passages(pmid):
    import hashlib
    import json

    directory = ROOT/'tests/fixtures/biostasis'
    source = directory/'sources'/f'obd-{pmid}.json'
    row = load(source)
    card = load(directory/f'obd-{pmid}.json')
    ledger = load(directory/f'obd-{pmid}-ledger.json')
    assert_valid(card)
    assert content_hash(card) == card['content_hash']
    assert card['author']['source']['source_text_sha256'] == 'sha256:'+hashlib.sha256(source.read_bytes()).hexdigest()
    items = check_ledger.value_items(card)
    passages = {}
    for item in items:
        locator = card['added']['sources'][item['src']]['locator']
        raw = node(row,locator.removeprefix('OBD extract JSON:'))
        passages[check_ledger.key_of(item)] = json.dumps(raw,ensure_ascii=False,sort_keys=True)
    assert check_ledger.check(card,ledger,passages) == []
    arms = node(card,STUDY+'/arms')
    assert len(arms) == len(row['arms'])
    for converted, original in zip(arms,row['arms']):
        assert [step['id'] for step in converted['stages']] == [step['id'] for step in original['steps']]
        assert {o['stage_ref'] for o in converted.get('outcomes',[])} <= {step['id'] for step in original['steps']}
        if pmid == '38235423':
            assert len(converted['outcomes']) == len(original['series']['marker:adenosine_triphosphate'])
            assert len(converted['series']) == 2
            assert sum(len(series['points']) for series in converted['series']) == len(original['series']['marker:lactate'])
            assert {series['subject']['value'] for series in converted['series']} == {'organ','recipient'}


@pytest.mark.parametrize('path', [
    STAGE+'/phase', STAGE+'/method', STAGE+'/purpose/0', STAGE+'/oxygenation',
    STAGE+'/thermal/temperature_role', OUTCOME+'/type', ARM+'/role',
    ARM+'/series/0/type', POINT+'/time_origin', ISCHEMIA+'/type',
    PERFUSION+'/waveform', PERFUSION+'/schedule', PERFUSION+'/access/configuration',
    PERFUSION+'/access/inlets/0/waveform', PERFUSION+'/access/inlets/0/control',
    PERFUSION+'/access/outlets/0/kind', PERFUSION+'/management/0',
    PERFUSION+'/perfusate/components/0/role', PERFUSION+'/device/build',
    PERFUSION+'/circuit/oxygenator', PERFUSION+'/circuit/reservoir',
    PERFUSION+'/flow/0/role', PERFUSION+'/pressure/0/role',
])
def test_closed_codes_require_notes_only_for_other(path):
    from copy import deepcopy

    control = expanded()
    assert_valid(control)
    for code, note, at in (
        ('unknown', None, '/value/id'), ('other', None, '/value'),
        ('other', '', '/value/note'), ('other', '  ', '/value/note'),
        (node(control,path)['value']['id'], 'unexpected', '/value'),
    ):
        card = deepcopy(control)
        value = {'id':code}
        if note is not None:
            value['note'] = note
        change(card,path,sourced(value))
        assert ('REF_INPUT_SCHEMA',path+at) in codes_and_paths(check_refs.check(card))
    change(control,path,term('other',note='An attributed description'))
    assert_valid(control)


@pytest.mark.parametrize('path', [
    PROFILE+'/biostasis', STUDY, ARM, ARM+'/specimen', ARM+'/model',
    STAGE, STAGE+'/thermal', PERFUSION, PERFUSION+'/access',
    PERFUSION+'/access/inlets/0', PERFUSION+'/access/outlets/0', PERFUSION+'/perfusate',
    PERFUSION+'/perfusate/components/0', PERFUSION+'/device', PERFUSION+'/circuit',
    PERFUSION+'/parameters/0', PERFUSION+'/flow/0', PERFUSION+'/pressure/0',
    ISCHEMIA, OUTCOME, QUANTITY, QUANTITY+'/estimate', QUANTITY+'/estimate/value',
    ARM+'/series/0', POINT, COMPARISON, STATISTIC, STUDY+'/viability_criteria/0',
])
def test_new_record_shapes_are_closed(path):
    card = expanded()
    change(card,path+'/unexpected',1)
    assert ('REF_INPUT_SCHEMA',path) in codes_and_paths(check_refs.check(card))


def test_perfusion_sequence_controls():
    card = expanded()
    arm = node(card,ARM)
    stages = arm['stages']
    stages.insert(0,{'id':'static','phase':term('storage'),'method':term('static_cold_storage')})
    stages[1]['method'] = term('hope')
    stages[1]['purpose'].append(term('viability_assessment'))
    stages[1]['perfusion']['schedule'] = term('intermittent')
    stages[1]['perfusion']['hematocrit'] = estimate(.4)
    stages[1]['perfusion']['access'] = {'configuration':term('dual_inlet')}
    stages.insert(2,{'id':'nmp','phase':term('perfusion'),'method':term('normothermic_machine_perfusion')})
    arm['specimen']['donor'] = term('dcd')
    arm['specimen']['ischemia'].extend([
        {'type':term('agonal_warm'),'duration':estimate(2,'h'),'start_event':sourced('Another event')},
        {'type':term('cold'),'duration':estimate(4,'h')},
        {'type':term('pre_perfusion'),'duration':estimate(3,'h')},
        {'type':term('warm'),'duration':estimate(1,'h')},
    ])
    assert_valid(card)
    assert [s['method']['value']['id'] for s in stages[:3]] == [
        'static_cold_storage','hope','normothermic_machine_perfusion'
    ]


def test_card_hash_cli_detects_changed_card(tmp_path):
    import json
    from subprocess import run
    import sys

    card = bio()
    with_ledger(card)
    path = tmp_path/'biostasis-card.json'
    path.write_text(json.dumps(card))
    command = [sys.executable,str(ROOT/'tools/content_hash.py'),'--check',str(path)]
    assert run(command,capture_output=True,check=False).returncode == 0
    card['content_hash'] = 'sha256:'+'1'*64
    path.write_text(json.dumps(card))
    result = run(command,capture_output=True,text=True,check=False)
    assert result.returncode != 0 and 'content_hash' in result.stderr+result.stdout


def test_group_count_uses_dimensionless_count():
    card = bio()
    assert_valid(card)
    at = ARM+'/n/value/unit'
    change(card,at,'%')
    assert ('REF_INPUT_SCHEMA',at) in codes_and_paths(check_refs.check(card))


def test_duplicate_arm_id_without_comparison():
    card = bio()
    change(card,STUDY+'/comparisons',REMOVE)
    assert_valid(card)
    at = STUDY+'/arms/1/id'
    change(card,at,'treatment')
    assert ('REF_BIOSTASIS_DUPLICATE_ID',at) in codes_and_paths(check_refs.check(card))


@pytest.mark.parametrize('which,key,value,code', [
    ('assessment','criteria_ref',REMOVE,'REF_INPUT_SCHEMA'),
    ('assessment','criteria_met',REMOVE,'REF_INPUT_SCHEMA'),
    ('ordinary','criteria_ref','first','REF_INPUT_SCHEMA'),
    ('ordinary','criteria_met',True,'REF_INPUT_SCHEMA'),
    ('assessment','criteria_ref','other-criteria','REF_BIOSTASIS_CRITERIA_REF'),
    ('assessment','criteria_ref','missing','REF_BIOSTASIS_CRITERIA_REF'),
])
def test_named_criteria_attach_only_to_criteria_assessments(which,key,value,code):
    card = expanded()
    outcomes = node(card,ARM+'/outcomes')
    outcomes.append(outcomes.pop(0))
    assert_valid(card)
    target = ARM+('/outcomes/0' if which == 'assessment' else '/outcomes/2')
    change(card,target+'/'+key,value)
    at = target if code == 'REF_INPUT_SCHEMA' else target+'/'+key
    assert (code,at) in codes_and_paths(check_refs.check(card))


@pytest.mark.parametrize('key,value,code,at', [
    ('/pooled_arm_refs/1',REMOVE,'REF_INPUT_SCHEMA','/pooled_arm_refs'),
    ('/reference_arm_ref','control','REF_INPUT_SCHEMA',''),
    ('/pooled_arm_refs/1','treatment','REF_BIOSTASIS_POOLED_ARM_DUPLICATE','/pooled_arm_refs/1'),
    ('/pooled_arm_refs/1','other-arm','REF_BIOSTASIS_ARM_REF','/pooled_arm_refs/1'),
])
def test_pooled_comparison_uses_its_own_distinct_arms(key,value,code,at):
    card = expanded()
    comparisons = node(card,STUDY+'/comparisons')
    comparisons.reverse()
    assert_valid(card)
    change(card,COMPARISON+key,value)
    assert (code,COMPARISON+at) in codes_and_paths(check_refs.check(card))


@pytest.mark.parametrize('which,path,value,at', [
    ('static',STAGE+'/oxygenation/value/id','unknown',STAGE+'/oxygenation/value/id'),
    ('static',STAGE+'/oxygenation/src',REMOVE,STAGE+'/oxygenation'),
    ('structural',OUTCOME+'/type/value/id','unknown',OUTCOME+'/type/value/id'),
    ('organism',ARM+'/specimen/kind/value/id','unknown',ARM+'/specimen/kind/value/id'),
])
def test_closed_codes_on_matrix_controls(which,path,value,at):
    card = expanded()
    if which == 'static':
        change(card,STAGE+'/phase',term('storage'))
        change(card,STAGE+'/method',term('static_cold_storage'))
    elif which == 'structural':
        change(card,OUTCOME+'/type',term('structural_state'))
    else:
        change(card,ARM+'/specimen/kind',term('whole_organism'))
        change(card,ARM+'/specimen/term',REMOVE)
    assert_valid(card)
    change(card,path,value)
    assert ('REF_INPUT_SCHEMA',at) in codes_and_paths(check_refs.check(card))


def test_circuit_control_keeps_named_solution_and_component_sources():
    card = expanded()
    port = node(card,PERFUSION)
    port['perfusate']['components'].extend([
        {'role':term('colloid'),'name':sourced('Published colloid','ci_src')},
        {'role':term('additive'),'name':sourced('Published additive','number_src')},
    ])
    port['flow'].append({'as_printed':sourced('The paper reports a flow per unit specimen mass.')})
    change(card,STAGE+'/solution',{'id':sourced('uw')})
    assert_valid(card)
    assert check_ledger.check(card,with_ledger(card)) == []


def test_significance_does_not_require_a_test_for_each_result():
    card = expanded()
    change(card,STATISTIC+'/test',REMOVE)
    change(card,STUDY+'/statistical_methods',[sourced('The paper lists its tests in Methods.')])
    assert_valid(card)


def test_point_time_interval_requires_lower_bound():
    card = expanded()
    change(card,POINT+'/elapsed',interval(0,5,'h'))
    assert_valid(card)
    at = POINT+'/elapsed/bounds'
    change(card,at+'/lower',REMOVE)
    assert ('REF_INPUT_SCHEMA',at) in codes_and_paths(check_refs.check(card))


@pytest.mark.parametrize('include_aging',[False,True])
def test_current_profile_ledger_with_measurements(include_aging):
    card = bio()
    if include_aging:
        profile = node(card,PROFILE)
        profile['domain'] = [AGING,BIO]
        atom = node(card,'/added/layers/core/atoms/0/id')
        profile['aging_hallmarks'] = sourced([{'hallmark':'deregulated_nutrient_sensing','atom_refs':[atom]}])
        card['vocabularies']['hallmarks'] = pin('hallmarks')
    ledger = with_ledger(card)
    assert_valid(card)
    assert check_ledger.check(card,ledger) == []
    assert '/added/layers/core/opens/value/0|src' in ledger['entries']
    assert QUANTITY+'/estimate|src' in ledger['entries']


@pytest.mark.parametrize('name',['dialysis','hemofiltration','hemoadsorption'])
def test_blood_purification_does_not_require_duration(name):
    card = bio()
    change(card,PERFUSION+'/parameters/1/name/id',name)
    assert_valid(card)
    assert 'quantity' not in node(card,PERFUSION+'/parameters/1')


def test_public_examples_keep_reported_dispersion_and_observation_intervals():
    cards = ROOT/'examples/cards'
    tessier = load(cards/'biostasis-partially-frozen-liver.json')
    expected = [(-4.67,5.13),(26,15.13)]
    for arm,(mean,sd) in zip(node(tessier,STUDY+'/arms'),expected,strict=True):
        quantity = arm['outcomes'][0]['quantity']
        assert quantity['estimate']['value'] == {'number':mean,'unit':'%'}
        assert quantity['uncertainty']['kind']['value'] == 'sd'
        assert quantity['uncertainty']['amount']['value'] == {'number':sd,'unit':'%'}
        assert quantity['uncertainty']['kind']['src'] != quantity['uncertainty']['amount']['src']
    hosgood = load(cards/'biostasis-kidney-cold-storage-and-nmp.json')
    ci = node(hosgood,STATISTIC+'/quantity/uncertainty')
    assert ci['kind']['value'] == 'ci'
    assert [ci[part]['value']['number'] for part in ('lower','upper','level')] == [.69,1.84,95]
    han = load(cards/'biostasis-nanowarmed-kidney.json')
    duration = node(han,STUDY+'/arms/1/stages/0/duration')
    assert [duration['bounds'][part]['value']['number'] for part in ('lower','upper')] == [1,100]
    clarke = load(cards/'biostasis-extended-liver-perfusion.json')
    points = node(clarke,ARM+'/series/0/points')
    assert [p['quantity']['as_printed']['value'] for p in points] == [
        '7.98 (1.63–16.03) mmol/hour','5.78 (4.98–7.63) mmol/hour'
    ]


@pytest.mark.parametrize('release', ['1.4.0', '1.4.1', '1.4.2'])
def test_current_card_commands_accept_retained_formats(tmp_path, release):
    import json
    from subprocess import run
    import sys

    from tests.test_child_sourced_lists import card as with_child_list

    card, _, _ = with_child_list('opens', release, parent=release != '1.4.2')
    ledger = with_ledger(card)
    card_path = tmp_path / 'card.json'
    ledger_path = tmp_path / 'ledger.json'
    card_path.write_text(json.dumps(card))
    ledger_path.write_text(json.dumps(ledger))

    for tool, paths in [
        ('validate_card', [card_path]),
        ('check_card_refs', [card_path]),
        ('check_card_gaps', [card_path]),
        ('check_card_ledger', [card_path, ledger_path]),
    ]:
        result = run([sys.executable, str(ROOT / 'tools' / f'{tool}.py'), *map(str, paths)],
                     text=True, capture_output=True, check=False)
        assert result.returncode == 0, (tool, result.stdout, result.stderr)
