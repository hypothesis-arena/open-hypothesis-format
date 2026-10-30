"""All original quantity run/check/refuse families, migrated to the common exact codec."""
import copy
from decimal import Decimal
from fractions import Fraction
import hashlib
import json
from pathlib import Path

import pytest
from tools.companions import quantities as engine, codec, api as companion
from tools.companions.errors import ContractError
from tests.companions import quantity_fixtures as fx


class CapturedInputs:
    """Test-only supplied-byte capture; production compare/source_bytes require it explicitly."""
    artifacts = {}
    ContractError = ContractError
    canonical, digest, _bytes_digest = staticmethod(codec.canonical), staticmethod(codec.digest), staticmethod(codec.raw_digest)
    _rational = staticmethod(engine._rational)

    @classmethod
    def normalize(cls, artifact, selection, policy):
        result = engine.normalize(artifact, selection, policy)
        cls.artifacts[codec.raw_digest(artifact)] = artifact
        return result

    @staticmethod
    def verify_annotation(*args): return engine.verify_annotation(*args)

    @classmethod
    def source_bytes(cls, annotation, policy): return engine.source_bytes(annotation, policy, cls.artifacts)

    @classmethod
    def compare(cls, left, right, purpose, policy): return engine.compare(left,right,purpose,policy,cls.artifacts)

    @classmethod
    def verify_comparison(cls, report,left,right,purpose,policy):
        return engine.verify_comparison(report,left,right,purpose,policy,cls.artifacts)

api = CapturedInputs
FAMILY_RESULTS = None


def run():
    from tests.companions.fixtures import context
    policy = context().policy(engine.PROFILE)
    assert api.digest(policy) == engine.POLICY_SHA256 == context().policy_digest(engine.PROFILE)
    assert set(policy['units']) == {'g', 'kg', 'mg', 'ug', 'µg', 'μg', 'mcg', 'L', 'mL', 's', 'min', 'h', 'd'}
    assert len(policy['paths']) == 6 and len(fx.POINTERS) == 6 and len(fx.UNHANDLED_LOGICAL) == 19
    assert set(policy['comparison_context']) == {'literal_value', 'interval_bounds', 'uncertainty_summary'}
    assert policy['channels'] == ['binding', 'conversion', 'dimension', 'context', 'uncertainty']
    assert policy['bounds']['coefficient_digits'] == 128 and policy['bounds']['exponent_abs'] == 100
    assert policy['bounds']['reduced_component_digits'] == 512 and policy['bounds']['bytes'] == 1048576
    assert policy['binding']['identities'] == ['artifact_sha256','raw_text_sha256','content_hash','declared_target_digest','report_id']
    assert policy['binding']['identity_substitution'] == 'refuse'
    assert policy['binding']['verification'] == 'type-sensitive canonical recomputation'
    assert policy['binding']['reuse_after_input_change'] == 'refuse; require new association'
    assert policy['binding']['source_artifact_mutation'] == 'never' and policy['roundtrips']['separate_guarantees'] is True
    results = []
    def expect(value): assert value
    def check(name, action):
        action();results.append({'case': name, 'result': 'PASS'})
    def refuse(name, action):
        def oracle():
            try: action()
            except api.ContractError: return
            raise AssertionError('expected structured refusal: ' + name)
        check(name, oracle)
    def rational(value):return Fraction(int(value['n']), int(value['d']))
    def annotated(artifact, selection):
        original = bytes(artifact);before = api.canonical(selection)
        result = api.normalize(artifact, selection, policy)
        assert artifact == original and api.canonical(selection) == before
        assert set(result['channels']) == set(policy['channels'])
        assert result['status'] == 'ANNOTATED' and result['scientific_comparability'] == 'not_assessed'
        assert result['source_truth'] == 'not_verified' and result['actual_checker_invocations'] == 0
        assert api.verify_annotation(codec.loads(api.canonical(result)), artifact, selection, policy)
        assert api.source_bytes(result, policy) == artifact
        converted = result['channels']['conversion']
        factor = rational(converted['factor'])
        assert all(rational(out) / factor == rational(raw) for raw,out in zip(converted['original_values'], converted['values']))
        return result
    def comparison(left, right, purpose):
        result = api.compare(left, right, purpose, policy)
        assert set(result['channels']) == set(policy['channels'])
        assert result['scientific_comparability'] == 'not_assessed' and result['actual_checker_invocations'] == 0
        assert api.verify_comparison(codec.loads(api.canonical(result)), left, right, purpose, policy)
        return result
    def relation(result):return result['channels']['conversion']['numeric_relation']
    def basic(pointer=fx.DOSE, raw=None, family='mass', interval=False):
        artifact,selection=fx.case(policy,pointer,raw,family,interval)
        return artifact,selection,annotated(artifact,selection)
    artifact, selection, base = basic()
    original_policy = api.canonical(policy)
    for pointer,raw,family,interval in [
        (fx.DOSE,'1 g','mass',False),(fx.LINE_DOSE,'1000 mg','mass',False),
        (fx.CONCENTRATION,'1 mg/mL','mass_per_volume',False),(fx.LINE_CONCENTRATION,'1 g/L','mass_per_volume',False),
        (fx.HORIZON,'48 h','time',False),(fx.INTERVAL,'1 to 2 mg','mass',True)]:
        check('selected-path-' + pointer, lambda pointer=pointer,raw=raw,family=family,interval=interval: basic(pointer,raw,family,interval))
    for symbol,factor in [('g',Fraction(1)),('kg',Fraction(1000)),('mg',Fraction(1,1000)),('ug',Fraction(1,1000000)),
                          ('µg',Fraction(1,1000000)),('μg',Fraction(1,1000000)),('mcg',Fraction(1,1000000))]:
        _,_,out=basic(raw='1 '+symbol)
        check('mass-unit-' + symbol,lambda out=out,factor=factor:expect(rational(out['channels']['conversion']['values'][0])==factor))
    for symbol,expected in [('L',Fraction(1)),('mL',Fraction(1000))]:
        _,_,out=basic(fx.CONCENTRATION,'1 g/'+symbol,'mass_per_volume')
        check('volume-unit-' + symbol,lambda out=out,expected=expected:expect(rational(out['channels']['conversion']['values'][0])==expected))
    for symbol,expected in [('s',1),('min',60),('h',3600),('d',86400)]:
        _,_,out=basic(fx.HORIZON,'1 '+symbol,'time')
        check('time-unit-' + symbol,lambda out=out,expected=expected:expect(rational(out['channels']['conversion']['values'][0])==expected))
    _,_,micro=basic(raw='1 µg');_,_,greek=basic(raw='1 μg')
    check('micro-alias-raw-distinct',lambda:expect(micro['identities']['raw_text_sha256']!=greek['identities']['raw_text_sha256'] and micro['channels']['conversion']['values']==greek['channels']['conversion']['values']))
    _,_,milligrams=basic(raw='1000 mg')
    check('one-gram-equals-thousand-milligrams',lambda:expect(relation(comparison(base,milligrams,'literal_value'))=='equal'))
    _,_,ca=basic(fx.CONCENTRATION,'1 mg/mL','mass_per_volume');_,_,cb=basic(fx.CONCENTRATION,'1 g/L','mass_per_volume')
    check('mass-volume-equivalence',lambda:expect(relation(comparison(ca,cb,'literal_value'))=='equal'))
    _,_,ha=basic(fx.HORIZON,'48 h','time');_,_,hb=basic(fx.HORIZON,'2 d','time')
    check('fixed-time-equivalence',lambda:expect(relation(comparison(ha,hb,'literal_value'))=='equal'))
    for raw in ['0 mg','-1 mg','0.1 mg','0.1000000000000000001 mg','1e-20 g','  1.0 mg\t']:
        _,_,out=basic(raw=raw)
        check('raw-and-arithmetic-roundtrip-' + raw,lambda out=out,raw=raw:expect(out['raw']['value']==raw))
    _,_,precise=basic(raw='0.1000000000000000001 mg');_,_,less_precise=basic(raw='0.1 mg')
    check('decimal-precision-not-float-rounded',lambda:expect(precise['channels']['conversion']['values']!=less_precise['channels']['conversion']['values']))
    _,_,rate=basic(raw='1 mg/g/d',family='mass_per_mass_per_time')
    check('rate-exact-recurring-fraction',lambda:expect(rational(rate['channels']['conversion']['values'][0])==Fraction(1,86400000)))
    _,_,per_g=basic(raw='1 mg/g',family='mass_per_mass');_,_,per_100g=basic(raw='1 mg/100g',family='mass_per_mass')
    check('denominator-magnitude-explicit-factor',lambda:expect(rational(per_g['channels']['conversion']['values'][0])==100*rational(per_100g['channels']['conversion']['values'][0])))
    kg_pairs=[]
    for raw in ('10 mg/kg','0.01 mg/g','10 µg/g'):
        _,_,out=basic(raw=raw,family='mass_per_mass');kg_pairs.append(out)
        check('kilogram-exact-'+raw,lambda out=out:expect(rational(out['channels']['conversion']['values'][0])==Fraction(1,100000)))
    for index,out in enumerate(kg_pairs):
        check('kilogram-paired-equality-'+str(index),lambda out=out:expect(relation(comparison(kg_pairs[0],out,'literal_value'))=='equal'))
    _,_,kg_rate=basic(raw='1 mg/kg/d',family='mass_per_mass_per_time')
    check('kilogram-rate-exact',lambda:expect(rational(kg_rate['channels']['conversion']['values'][0])==Fraction(1,86400000000)))
    for field,value in [('denominator_kind','solution_mass'),('denominator_referent','toy:solution'),('route','intravenous')]:
        s=copy.deepcopy(kg_pairs[0]['input']['selection']);s['context'][field]=fx.declared(value)
        out=annotated(api.source_bytes(kg_pairs[0],policy),s);r=comparison(kg_pairs[0],out,'literal_value')
        check('kilogram-context-mismatch-'+field,lambda r=r:expect(r['channels']['context']['status']=='mismatch' and relation(r) is None))
    s=copy.deepcopy(kg_pairs[0]['input']['selection']);s['context']['denominator_kind']=fx.unknown()
    out=annotated(api.source_bytes(kg_pairs[0],policy),s)
    check('kilogram-does-not-infer-body-mass',lambda:expect(comparison(out,out,'literal_value')['channels']['context']['status']=='unscorable' and relation(comparison(out,out,'literal_value')) is None))
    check('mass-ratio-not-dimensionless',lambda:expect(per_g['channels']['dimension']['family']=='mass_per_mass' and per_g['channels']['conversion']['base_expression']=='g/g'))
    check('amount-vs-per-mass-no-comparison',lambda:expect(relation(comparison(base,per_g,'literal_value')) is None))
    changed=copy.deepcopy(per_g['input']['selection']);changed['context']['denominator_kind']=fx.declared('solution_mass')
    alternative=annotated(api.source_bytes(per_g,policy),changed)
    check('body-mass-vs-solution-mass',lambda:expect(relation(comparison(per_g,alternative,'literal_value')) is None and comparison(per_g,alternative,'literal_value')['channels']['context']['status']=='mismatch'))
    changed=copy.deepcopy(per_g['input']['selection']);changed['context']['denominator_kind']=fx.unknown()
    ambiguous=annotated(api.source_bytes(per_g,policy),changed)
    check('per-mass-does-not-infer-body',lambda:expect(relation(comparison(ambiguous,ambiguous,'literal_value')) is None))
    for field,value in [('route','intravenous'),('time_basis','cumulative'),('formulation','other formulation'),('substance','toy:other')]:
        altered=copy.deepcopy(selection);altered['context'][field]=fx.declared(value);out=annotated(artifact,altered)
        check('literal-context-diff-' + field,lambda out=out:expect(relation(comparison(base,out,'literal_value')) is None))
    for origin in ('after_toy_birth',None):
        altered=copy.deepcopy(ha['input']['selection']);altered['context']['time_origin']=fx.declared(origin) if origin else fx.unknown()
        out=annotated(api.source_bytes(ha,policy),altered)
        check('horizon-origin-' + str(origin),lambda out=out:expect(relation(comparison(ha,out,'literal_value')) is None))

    independent_context={
        'literal_value':['substance','formulation','route','denominator_kind','denominator_referent','time_basis','quantity_kind'],
        'interval_bounds':['substance','formulation','route','denominator_kind','denominator_referent','time_basis','quantity_kind','interval_kind','lower_closed','upper_closed'],
        'uncertainty_summary':['substance','formulation','route','denominator_kind','denominator_referent','time_basis','quantity_kind','interval_kind','lower_closed','upper_closed','uncertainty_kind','uncertainty_level','uncertainty_method']}
    assert policy['comparison_context']==independent_context
    _,_,range_a=basic(fx.INTERVAL,'1 to 2 mg','mass',True);_,_,range_b=basic(fx.INTERVAL,'0.001 to 0.002 g','mass',True)
    for purpose,required in independent_context.items():
        left,right=(base,milligrams) if purpose=='literal_value' else (range_a,range_b)
        positive=comparison(left,right,purpose)
        check('purpose-positive-' + purpose,lambda positive=positive,purpose=purpose:expect(relation(positive)==('equal' if purpose=='literal_value' else 'equal_bounds')))
        for field in required:
            for mode in ('unknown','missing','null'):
                altered=copy.deepcopy(left['input']['selection'])
                if mode=='missing':del altered['context'][field]
                elif mode=='null':altered['context'][field]=None
                else:altered['context'][field]=fx.unknown()
                out=annotated(api.source_bytes(left,policy),altered)
                report=comparison(out,right,purpose)
                check('required-' + purpose + '-' + field + '-' + mode,lambda report=report:expect(report['channels']['context']['status']=='unscorable' and relation(report) is None))
            altered=copy.deepcopy(left['input']['selection']);altered['context'][field]=fx.unknown();out=annotated(api.source_bytes(left,policy),altered)
            check('unknown-not-self-match-' + purpose + '-' + field,lambda out=out,purpose=purpose:expect(relation(comparison(out,out,purpose)) is None))
    for field in policy['comparison_context']['literal_value']:
        altered=copy.deepcopy(selection);altered['context'][field]=fx.declared('unknown');out=annotated(artifact,altered)
        check('unknown-marker-not-match-' + field,lambda out=out:expect(comparison(out,out,'literal_value')['channels']['context']['status']=='unscorable'))
    for field in ('lower_closed','upper_closed','interval_kind','uncertainty_kind','uncertainty_level','uncertainty_method'):
        altered=copy.deepcopy(range_a['input']['selection'])
        old=altered['context'][field]['value'];altered['context'][field]=fx.declared(not old if type(old) is bool else 'different supplied '+old)
        out=annotated(api.source_bytes(range_a,policy),altered)
        purpose='interval_bounds' if field in ('lower_closed','upper_closed','interval_kind') else 'uncertainty_summary'
        check('interval-uncertainty-diff-' + field,lambda out=out,purpose=purpose:expect(relation(comparison(range_a,out,purpose)) is None))
    changed=copy.deepcopy(range_a['input']['selection']);changed['context']['lower_closed']=fx.declared(False);changed['context']['upper_closed']=fx.declared(False)
    open_range=annotated(api.source_bytes(range_a,policy),changed)
    check('declared-open-bounds-not-unknown',lambda:expect(open_range['channels']['context']['by_purpose']['interval_bounds']['status']=='declared'))
    check('closure-difference-not-hidden',lambda:expect(relation(comparison(range_a,open_range,'interval_bounds')) is None))
    check('point-not-an-interval',lambda:expect(relation(comparison(base,base,'interval_bounds')) is None))
    check('range-not-a-point-midpoint',lambda:expect(relation(comparison(range_a,range_a,'literal_value')) is None))
    unknown_uncertainty=copy.deepcopy(range_a['input']['selection']);unknown_uncertainty['context']['uncertainty_level']=fx.unknown();unknown_uncertainty['context']['uncertainty_method']=fx.unknown()
    out=annotated(api.source_bytes(range_a,policy),unknown_uncertainty)
    check('no-default-confidence-or-method',lambda:expect(relation(comparison(out,out,'uncertainty_summary')) is None))
    for kind in ('prediction_interval','SD','SE','author_belief'):
        altered=copy.deepcopy(range_a['input']['selection']);altered['context']['uncertainty_kind']=fx.declared(kind)
        out=annotated(api.source_bytes(range_a,policy),altered)
        check('uncertainty-kinds-not-converted-' + kind,lambda out=out:expect(relation(comparison(out,out,'uncertainty_summary')) is None))
    for purpose in (None,True,'other','PASS'):
        refuse('unsupported-purpose-' + str(purpose),lambda purpose=purpose:api.compare(base,milligrams,purpose,policy))

    for token in ['Kg','KG','l','wk','mo','a','IU','%','mol','ML','degC','°C','dB']:
        a,s=fx.case(policy,raw='1 '+token)
        refuse('closed-unit-' + token,lambda a=a,s=s:api.normalize(a,s,policy))
    for raw in ['>5 mg','<1 mg','about 1 mg','~1 mg','1 mg every other day','1 to infinity mg','1±0.1 mg','1-2 mg','1 mg and 2 mg','log(2) mg','1 mg/(100 g)','1 mol/L','1 mg/Kg/d']:
        a,s=fx.case(policy,raw=raw)
        refuse('refused-class-' + raw,lambda a=a,s=s:api.normalize(a,s,policy))
    for raw in ['1 mg/0g','1 mg/-1g','1 g/g/g','1 L','1 min','2 to 1 mg']:
        a,s=fx.case(policy,raw=raw)
        refuse('dimension-denominator-order-' + raw,lambda a=a,s=s:api.normalize(a,s,policy))
    for logical in fx.UNHANDLED_LOGICAL:
        altered=copy.deepcopy(selection);altered['pointer']='/added/layers/'+logical.replace('[]','/0').replace('.','/')+'/value'
        refuse('unhandled-row-' + logical,lambda altered=altered:api.normalize(artifact,altered,policy))
    for pointer in fx.POINTERS:
        altered=copy.deepcopy(selection);altered['pointer']=pointer.replace('/added/','/author/')
        refuse('other-zone-' + pointer,lambda altered=altered:api.normalize(artifact,altered,policy))
    selected_object_pairs=[]
    for pointer in fx.POINTERS:
        family='time' if pointer==fx.HORIZON else ('mass_per_volume' if 'concentration' in pointer else 'mass')
        a,s=fx.case(policy,pointer,family=family,interval=pointer==fx.INTERVAL)
        check('typed-array-positive-'+pointer,lambda a=a,s=s:annotated(a,s))
        doc=json.loads(a)
        if '/predictions/' in pointer:parent=doc['added']['layers'];key='predictions'
        else:parent=doc['added']['layers']['evidence'];key='lines'
        parent[key]={'0':parent[key][0]}
        bad=fx.encode(doc);changed=copy.deepcopy(s);changed['artifact_sha256']=api._bytes_digest(bad)
        selected_object_pairs.append((bad,changed))
        refuse('numeric-object-is-not-array-'+pointer,lambda bad=bad,changed=changed:api.normalize(bad,changed,policy))
        doc=json.loads(a)
        if '/predictions/' in pointer:parent=doc['added']['layers'];key='predictions'
        else:parent=doc['added']['layers']['evidence'];key='lines'
        parent[key].append(copy.deepcopy(parent[key][0]));other=fx.encode(doc);second=copy.deepcopy(s)
        second['pointer']=pointer.replace('/0/','/1/');second['artifact_sha256']=api._bytes_digest(other)
        check('typed-array-nonzero-positive-'+pointer,lambda other=other,second=second:annotated(other,second))
    for segment in ('added','layers','evidence','intervention','prediction_item','line_item'):
        doc=json.loads(artifact);s=copy.deepcopy(selection)
        if segment=='added':doc['added']=[doc['added']]
        elif segment=='layers':doc['added']['layers']=[doc['added']['layers']]
        elif segment=='evidence':s['pointer']=fx.LINE_DOSE;doc['added']['layers']['evidence']=[doc['added']['layers']['evidence']]
        elif segment=='intervention':doc['added']['layers']['predictions'][0]['intervention']=[doc['added']['layers']['predictions'][0]['intervention']]
        elif segment=='prediction_item':doc['added']['layers']['predictions'][0]=[]
        else:s['pointer']=fx.LINE_DOSE;doc['added']['layers']['evidence']['lines'][0]=[]
        a=fx.encode(doc);s['artifact_sha256']=api._bytes_digest(a)
        refuse('selected-named-object-'+segment,lambda a=a,s=s:api.normalize(a,s,policy))
    for pointer in [fx.DOSE.replace('/0/','/99/'),fx.DOSE.replace('/0/','/'+'9'*5000+'/'),fx.DOSE+'/other',fx.DOSE.replace('/0/','/00/')]:
        altered=copy.deepcopy(selection);altered['pointer']=pointer
        refuse('pointer-domain-' + str(len(pointer)),lambda altered=altered:api.normalize(artifact,altered,policy))
    snapshot=json.loads(artifact);fx.replace_value(snapshot,fx.INTERVAL,{'level':'95%','lower':1.0,'upper':2.0,'contrast':'toy X vs Y','scale':'source reported'})
    a=fx.encode(snapshot);s=fx.case(policy,fx.INTERVAL,family='mass',interval=True)[1];s['artifact_sha256']=api._bytes_digest(a)
    refuse('existing-numeric-CI-unsupported-not-rewritten',lambda:api.normalize(a,s,policy))
    for value in (None,False,0,1.0,{},''):
        snapshot=json.loads(artifact);fx.replace_value(snapshot,fx.DOSE,value);a=fx.encode(snapshot);s=copy.deepcopy(selection);s['artifact_sha256']=api._bytes_digest(a)
        refuse('raw-missing-or-wrong-type-' + type(value).__name__,lambda a=a,s=s:api.normalize(a,s,policy))
    for mutation in ('unknown-wrapper','missing-src','bad-paraphrase','unpaired-basis'):
        snapshot=json.loads(artifact);wrapper=snapshot['added']['layers']['predictions'][0]['intervention']['dose']
        if mutation=='unknown-wrapper':wrapper['extra_scientific_member']='not silently discarded'
        elif mutation=='missing-src':del wrapper['src']
        elif mutation=='bad-paraphrase':wrapper.update(paraphrase=1,basis_quote='invented')
        else:wrapper['basis_quote']='invented'
        a=fx.encode(snapshot);s=copy.deepcopy(selection);s['artifact_sha256']=api._bytes_digest(a)
        refuse('wrapper-' + mutation,lambda a=a,s=s:api.normalize(a,s,policy))

    identities=[base['identities'][key] for key in ('artifact_sha256','raw_text_sha256','content_hash','declared_target_digest')]+[base['report_id']]
    check('five-distinct-identities',lambda:expect(len(set(identities))==5))
    for wrong in (base['identities']['content_hash'],base['identities']['declared_target_digest'],base['identities']['raw_text_sha256']):
        altered=copy.deepcopy(selection);altered['artifact_sha256']=wrong
        refuse('identity-substitution-' + wrong[:12],lambda altered=altered:api.normalize(artifact,altered,policy))
    indented=json.dumps(json.loads(artifact),ensure_ascii=False,indent=2).encode();s=copy.deepcopy(selection);s['artifact_sha256']=api._bytes_digest(indented);reserialized=annotated(indented,s)
    check('reserialization-new-binding-same-raw-value',lambda:expect(reserialized['report_id']!=base['report_id'] and reserialized['identities']['raw_text_sha256']==base['identities']['raw_text_sha256']))
    refuse('reserialization-stale-annotation',lambda:api.verify_annotation(base,indented,s,policy))
    old_compare=comparison(base,milligrams,'literal_value')
    refuse('stale-comparison-new-serialization',lambda:api.verify_comparison(old_compare,reserialized,milligrams,'literal_value',policy))
    for mutation in ('pointer','raw','provenance','target-label','context','table-pin','policy-pin'):
        a=artifact;s=copy.deepcopy(selection)
        if mutation=='pointer':s['pointer']=fx.LINE_DOSE
        elif mutation=='raw':snapshot=json.loads(a);fx.replace_value(snapshot,fx.DOSE,'2 g');a=fx.encode(snapshot);s['artifact_sha256']=api._bytes_digest(a)
        elif mutation=='provenance':s['provenance']['artifact_sha256']='sha256:'+'d'*64
        elif mutation=='target-label':s['declared_target_digest']='sha256:'+'d'*64
        elif mutation=='context':s['context']['route']=fx.declared('intravenous')
        elif mutation=='table-pin':s['rule_table_sha256']='sha256:'+'d'*64
        else:s['policy_sha256']='sha256:'+'d'*64
        refuse('stale-' + mutation,lambda a=a,s=s:api.verify_annotation(base,a,s,policy))
    changed_policy=copy.deepcopy(policy);changed_policy['units']['mg']['factor']['d']='100'
    refuse('ambient-policy-change',lambda:api.normalize(artifact,selection,changed_policy))
    for field in ('lower_closed','upper_closed'):
        s=copy.deepcopy(range_a['input']['selection']);s['context'][field]=fx.declared(1)
        refuse('closure-bool-int-' + field,lambda s=s:api.normalize(api.source_bytes(range_a,policy),s,policy))
    for field in ('substance','uncertainty_level'):
        s=copy.deepcopy(selection);s['context'][field]=fx.declared(1.0)
        refuse('context-no-float-coercion-' + field,lambda s=s:api.normalize(artifact,s,policy))
    for label,mutate in [
        ('zero-bool',lambda r:r.__setitem__('actual_checker_invocations',False)),
        ('count-float',lambda r:r['channels']['conversion'].__setitem__('number_count',Decimal('1.0'))),
        ('nested-count-bool',lambda r:r['channels']['conversion'].__setitem__('number_count',True)),
        ('fraction-string-number',lambda r:r['channels']['conversion']['values'][0].__setitem__('n',1))]:
        changed=copy.deepcopy(base);mutate(changed)
        refuse('report-alias-' + label,lambda changed=changed:api.verify_annotation(changed,artifact,selection,policy))
    def reverse_keys(value):
        if type(value) is dict:return {k:reverse_keys(value[k]) for k in reversed(value)}
        if type(value) is list:return [reverse_keys(v) for v in value]
        return value
    check('keyorder-roundtrip-positive',lambda:expect(api.verify_annotation(reverse_keys(base),artifact,reverse_keys(selection),reverse_keys(policy))))
    changed=copy.deepcopy(old_compare);changed['channels']['conversion']['numeric_relation']='greater'
    refuse('comparison-tampering',lambda:api.verify_comparison(changed,base,milligrams,'literal_value',policy))

    for raw in [('9'*128)+' mg','1e100 mg','1e-100 mg','-0.0 mg']:
        check('numeric-near-bound-' + str(len(raw)) + '-' + raw[-9:],lambda raw=raw:basic(raw=raw))
    for raw in [('9'*129)+' mg','1e101 mg','1e-101 mg','1e5000 mg','1e-5000 mg','1e'+'9'*5000+' mg','NaN mg','Infinity mg']:
        a,s=fx.case(policy,raw=raw)
        refuse('numeric-refusal-' + str(len(raw)),lambda a=a,s=s:api.normalize(a,s,policy))
    check('component-512-digit-positive',lambda:expect(len(api._rational(Fraction(10**511,1))['n'])==512))
    check('denominator-512-digit-positive',lambda:expect(len(api._rational(Fraction(1,10**511+1))['d'])==512))
    refuse('component-513-digit-refuses',lambda:api._rational(Fraction(10**512,1)))
    refuse('denominator-513-digit-refuses',lambda:api._rational(Fraction(1,10**512+1)))
    tiny='0.'+'0'*126+'1e-100'
    expansion=('9'*128)+'e100 mg/'+tiny+'g/'+tiny+'s';a,s=fx.case(policy,raw=expansion,family='mass_per_mass_per_time');s['context']['time_basis']=fx.declared('per_second')
    refuse('actual-conversion-reduced-expansion',lambda:api.normalize(a,s,policy))
    near='1e60 mg/'+tiny+'g/1e-100s';a,s=fx.case(policy,raw=near,family='mass_per_mass_per_time');s['context']['time_basis']=fx.declared('per_second')
    check('actual-large-exact-fraction-within-bound',lambda:annotated(a,s))
    for bad in [b'\xff',b'{"x":NaN}',b'{"x":Infinity}',b'{"x":1,"x":2}',b'{"x":'+b'9'*5000+b'}',b'['*1100+b'0'+b']'*1100]:
        s=copy.deepcopy(selection);s['artifact_sha256']=api._bytes_digest(bad)
        refuse('artifact-parser-bound-' + str(len(bad)),lambda bad=bad,s=s:api.normalize(bad,s,policy))
    snapshot=json.loads(artifact);fx.replace_value(snapshot,fx.DOSE,'\ud800');bad=json.dumps(snapshot,ensure_ascii=True).encode();s=copy.deepcopy(selection);s['artifact_sha256']=api._bytes_digest(bad)
    refuse('escaped-lone-surrogate-structured-refusal',lambda:api.normalize(bad,s,policy))
    too_big=b' '*1048577;s=copy.deepcopy(selection);s['artifact_sha256']=api._bytes_digest(too_big)
    refuse('artifact-byte-bound',lambda:api.normalize(too_big,s,policy))
    snapshot=json.loads(artifact);snapshot['padding']='"'*300000;bad=fx.encode(snapshot);s=copy.deepcopy(selection);s['artifact_sha256']=api._bytes_digest(bad);assert len(bad)<1048576
    refuse('report-byte-bound-before-acceptance',lambda:api.normalize(bad,s,policy))
    snapshot=json.loads(artifact);snapshot['padding']='α'*5000;a=fx.encode(snapshot);s=copy.deepcopy(selection);s['artifact_sha256']=api._bytes_digest(a)
    check('multibyte-artifact-positive',lambda:annotated(a,s))
    for value in [10**5000,float('nan'),float('inf'),1e101,'\ud800',(1,2),{1:'key'}]:
        refuse('canonical-domain-' + type(value).__name__,lambda value=value:api.canonical(value))
    cyclic=[];cyclic.append(cyclic);refuse('canonical-cycle',lambda:api.canonical(cyclic))
    def before_serialization(ns,value):
        saved_dumps=ns['json'].dumps
        def forbidden(*args,**kwargs):raise AssertionError('oversized serialization was started')
        ns['json'].dumps=forbidden
        try:
            try:ns['canonical'](value)
            except ns['ContractError']:return
            raise AssertionError('oversized input was accepted')
        finally:ns['json'].dumps=saved_dumps
    for size in (100000,900000):
        compact=['x'*size]*1000
        check('shared-input-before-serialization-'+str(size),lambda compact=compact:before_serialization(vars(codec),compact))
    # The old prototype accepted >64KiB strings. These positives use the shared cap per string.
    def exact_budget(character, object_mode=False):
        values, size = [], 8 if object_mode else 2
        width = len(json.dumps(character,ensure_ascii=False).encode()) - 2
        while 1048576 - size > 65539:
            count = min(10000, (1048576 - size - 4) // width)
            size += 2 + count * width + bool(values)
            values.append(character * count)
        values.append('x' * (1048576 - size - 3))
        return {'k':values} if object_mode else values
    for label,character in [('ascii','x'),('escaped','\x00'),('short-escapes','"'),('utf8','😀'),
                            ('array','a'),('object','b')]:
        value = exact_budget(character, label=='object')
        expected=json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode('utf-8')
        assert len(expected)==1048576
        check('encoded-bound-exact-'+label,lambda value=value,expected=expected:expect(api.canonical(value)==expected))
        items=value['k'] if type(value) is dict else value
        expanded=items[:-1]+[items[-1]+'x']
        over={'k':expanded} if type(value) is dict else expanded
        check('encoded-bound-over-before-serialization-'+label,lambda over=over:before_serialization(vars(codec),over))
    for label,value in [('keys',{'"'*65537:0}),('values',['\\'*60000]*10),
                        ('mixed',{'α'*20000:['\x01'*60000]*3})]:
        check('encoded-aggregate-'+label,lambda value=value:before_serialization(vars(codec),value))
    small={'control':'\b\f\n\r\t\x00\x1f"\\/','utf8':'α😀\u2028\u2029',
           'number':[Decimal('-0.0'),Decimal('1.0'),Decimal('1e-20'),False,None]}
    expected=(b'{"control":'+json.dumps(small['control'],ensure_ascii=False).encode()+
              b',"number":[-0.0e0,1.0e0,1.0e-20,false,null],"utf8":'+
              json.dumps(small['utf8'],ensure_ascii=False).encode()+b'}')
    check('canonical-escaping-string-equivalence-and-new-decimal-vectors',lambda:expect(api.canonical(small)==expected))
    assert codec.canonical(Decimal('1.0'))==b'1.0e0'
    assert codec.canonical(Decimal('-0.0'))==b'-0.0e0'
    assert codec.canonical(Decimal('1e-20'))==b'1.0e-20'
    saved=engine.normalize
    def fault(*args):raise RuntimeError('invented programming fault')
    engine.normalize=fault
    try:
        try:api.verify_annotation(base,artifact,selection,policy)
        except RuntimeError:results.append({'case':'programming-fault-propagates','result':'PASS'})
        else:raise AssertionError('programming fault masked')
    finally:engine.normalize=saved

    records={}
    records['A']=base;records['B']=milligrams;records['C']=per_g
    s=copy.deepcopy(selection);s['context']['route']=fx.declared('intravenous');records['D']=annotated(artifact,s)
    rejected=[]
    try:a,s=fx.case(policy,raw='1 AU');records['E']=api.normalize(a,s,policy)
    except api.ContractError:rejected.append('E')
    s=copy.deepcopy(selection);s['context']['route']=fx.unknown();records['F']=annotated(artifact,s)
    hits=[key for key,out in records.items() if relation(comparison(base,out,'literal_value'))=='equal']
    check('invented-mass-retrieval-hitset',lambda:expect(hits==['A','B'] and rejected==['E']))
    horizon_records={'A':ha,'B':hb}
    for key,origin in [('C','after_other_event'),('D',None)]:
        s=copy.deepcopy(ha['input']['selection']);s['context']['time_origin']=fx.declared(origin) if origin else fx.unknown();horizon_records[key]=annotated(api.source_bytes(ha,policy),s)
    horizon_hits=[key for key,out in horizon_records.items() if relation(comparison(hb,out,'literal_value'))=='equal']
    check('invented-origin-retrieval-hitset',lambda:expect(horizon_hits==['A','B']))

    mutations=[];source=Path(engine.__file__).read_text()
    def mutant(name,before,after,oracle):
        assert source.count(before)==1,(name,source.count(before));ns={'__name__':engine.__name__,'__package__':engine.__package__,'__file__':engine.__file__}
        exec(compile(source.replace(before,after),'<memory-only-mutation>','exec'),ns)
        try:oracle(ns)
        except AssertionError:mutations.append({'case':name,'result':'EXPECTED_ASSERTION_FAILURE','API_errors':0})
        else:raise AssertionError('mutation survived: '+name)
    def must_refuse(ns,a,s):
        try:ns['normalize'](a,s,policy)
        except ns['ContractError']:return
        raise AssertionError('invalid input accepted')
    wrong=copy.deepcopy(selection);wrong['artifact_sha256']='sha256:'+'0'*64
    mutant('remove-artifact-byte-binding',"if _bytes_digest(artifact) != selection['artifact_sha256']:",'if False:',lambda ns:must_refuse(ns,artifact,wrong))
    s=copy.deepcopy(selection);s['context']['route']=fx.unknown();unknown_annotation=annotated(artifact,s)
    mutant('ignore-unknown-context',"eligible = dimension['status'] == 'compatible' and context['status'] == 'matched'", "eligible = dimension['status'] == 'compatible'",lambda ns:expect(ns['compare'](unknown_annotation,unknown_annotation,'literal_value',policy,api.artifacts)['channels']['conversion']['numeric_relation'] is None))
    alias=copy.deepcopy(base);alias['actual_checker_invocations']=False
    def typed_refusal(ns):
        try:ns['verify_annotation'](alias,artifact,selection,policy)
        except ns['ContractError']:return
        raise AssertionError('typed alias admitted')
    mutant('remove-type-sensitive-verification',"canonical(annotation) != canonical(normalize(artifact, selection, policy))", "annotation != normalize(artifact, selection, policy)",typed_refusal)
    a,s=fx.case(policy,raw='9'*129+' mg')
    mutant('remove-coefficient-limit','if len(whole) + len(fractional) > 128:','if False:',lambda ns:must_refuse(ns,a,s))
    a,s=fx.case(policy,raw='1e101 mg')
    mutant('remove-exponent-limit','if abs(exp) > 100:','if False:',lambda ns:must_refuse(ns,a,s))
    a,s=fx.case(policy,raw=expansion,family='mass_per_mass_per_time');s['context']['time_basis']=fx.declared('per_second')
    mutant('remove-reduced-component-limit','if abs(value.numerator) >= 10 ** 512 or value.denominator >= 10 ** 512:','if False:',lambda ns:must_refuse(ns,a,s))
    a,s=fx.case(policy,fx.INTERVAL,'2 to 1 mg','mass',True)
    mutant('remove-interval-order','if form == \'range\' and values[0] > values[1]:','if False:',lambda ns:must_refuse(ns,a,s))
    wrong_policy=copy.deepcopy(policy);wrong_policy['units']['mg']['factor']['d']='100'
    ns={'__name__':engine.__name__,'__package__':engine.__package__,'__file__':engine.__file__};exec(compile(source,'<memory-rule-mutation>','exec'),ns);ns['POLICY_SHA256']=ns['digest'](wrong_policy)
    a1,s1=fx.case(wrong_policy,raw='1 g');a2,s2=fx.case(wrong_policy,raw='1000 mg')
    l=ns['normalize'](a1,s1,wrong_policy);r=ns['normalize'](a2,s2,wrong_policy)
    try:assert ns['compare'](l,r,'literal_value',wrong_policy,{api._bytes_digest(a1):a1,api._bytes_digest(a2):a2})['channels']['conversion']['numeric_relation']=='equal'
    except AssertionError:mutations.append({'case':'wrong-mass-rule-factor','result':'EXPECTED_ASSERTION_FAILURE','API_errors':0})
    else:raise AssertionError('wrong factor survived')
    from tests.companions.test_mutations import variant
    shared_mutant=variant(codec,'BYTE_CAP = 1048576','BYTE_CAP = 2097152')
    try:before_serialization(vars(shared_mutant),['x'*60000]*20)
    except AssertionError:mutations.append({'case':'remove-preallocation-aggregate-budget','result':'EXPECTED_ASSERTION_FAILURE','API_errors':0})
    else:raise AssertionError('shared budget mutant survived')
    a,s=selected_object_pairs[0]
    mutant('permit-numeric-object-as-array','if position == array_position:','if position == array_position and type(node) is list:',lambda ns:must_refuse(ns,a,s))
    kg_policy=copy.deepcopy(policy);kg_policy['units']['kg']['factor']['n']='1'
    ns={'__name__':engine.__name__,'__package__':engine.__package__,'__file__':engine.__file__};exec(compile(source,'<memory-kilogram-mutation>','exec'),ns);ns['POLICY_SHA256']=ns['digest'](kg_policy)
    a1,s1=fx.case(kg_policy,raw='10 mg/kg',family='mass_per_mass');a2,s2=fx.case(kg_policy,raw='0.01 mg/g',family='mass_per_mass')
    l=ns['normalize'](a1,s1,kg_policy);r=ns['normalize'](a2,s2,kg_policy)
    try:assert ns['compare'](l,r,'literal_value',kg_policy,{api._bytes_digest(a1):a1,api._bytes_digest(a2):a2})['channels']['conversion']['numeric_relation']=='equal'
    except AssertionError:mutations.append({'case':'wrong-kilogram-rule-factor','result':'EXPECTED_ASSERTION_FAILURE','API_errors':0})
    else:raise AssertionError('wrong kilogram factor survived')
    assert api.canonical(policy)==original_policy
    return {'status':'PASS_INVENTED_ONLY','checks':len(results),'results':results,'memory_mutations':mutations,
            'enumeration':{'paths':6,'unit_spellings':13,'purposes':3,'channels':5,'numeric_limits':[128,100,512,1048576]},
            'retrieval':{'mass_hits':hits,'mass_rejected':rejected,'horizon_hits':horizon_hits},
            'actual_checker_invocations':0,'scientific_comparability':'not_assessed','source_card_validation':'not_performed'}


def test_original_unit_binding_context_refusal_and_mutation_families():
    global FAMILY_RESULTS
    FAMILY_RESULTS=run()
    assert FAMILY_RESULTS['status']=='PASS_INVENTED_ONLY'
    assert len(FAMILY_RESULTS['memory_mutations'])==11
    assert all(m['API_errors']==0 for m in FAMILY_RESULTS['memory_mutations'])


def evaluate_bundle(env,artifacts,ctx):
    return companion.evaluate(codec.canonical(env),artifacts,ctx,required_profile=engine.PROFILE)


@pytest.mark.parametrize('pointer,family,interval',[(fx.DOSE,'mass',False),(fx.LINE_DOSE,'mass',False),
    (fx.CONCENTRATION,'mass_per_volume',False),(fx.LINE_CONCENTRATION,'mass_per_volume',False),
    (fx.HORIZON,'time',False),(fx.INTERVAL,'mass',True)])
def test_actual_shared_component_handles_each_of_six_paths(pointer,family,interval):
    env,artifacts,ctx=fx.bundle([(pointer,family,interval)])
    result=evaluate_bundle(env,artifacts,ctx)
    assert companion.verify_report(codec.canonical(result),codec.canonical(env),artifacts,ctx,required_profile=engine.PROFILE)
    row=result['components'][0]
    assert set(row['annotations'][0]['annotation']['channels'])==set(ctx.policy(engine.PROFILE)['channels'])
    assert row['admitted_support_records']==row['admitted_acceptances']==0
    assert row['scientific_comparability']=='NOT_ASSESSED'
    assert 'artifact_utf8' not in row['annotations'][0]['annotation']['input']


@pytest.mark.parametrize('pointer',fx.POINTERS)
def test_actual_component_refuses_numeric_object_as_selected_array(pointer):
    doc=fx.document();parent=doc['added']['layers'] if '/predictions/' in pointer else doc['added']['layers']['evidence']
    key='predictions' if '/predictions/' in pointer else 'lines';parent[key]={'0':parent[key][0]}
    raw=fx.encode(doc)
    # The common token binding can resolve an object key; the selected path must still demand an array.
    from tools.companions.bindings import make_binding
    env,artifacts,ctx=fx.bundle();old=env['bindings'][0]
    doc=codec.parse(raw);logical=('predictions[]' if '/predictions/' in pointer else 'evidence.lines[]')
    suffix=pointer.split('/0/',1)[1].removesuffix('/value').replace('/','.')
    b=make_binding(doc,'card','value',pointer,logical+'.'+suffix,pointer)
    artifacts['card']=raw
    env['artifacts'][0].update(bytes=len(raw),sha256=codec.raw_digest(raw))
    env['bindings']=[b];env['components'][0]['binding_ids']=[b['id']]
    env['components'][0]['payload']['annotations'][0]['value_binding']=b['id']
    with pytest.raises(ContractError,match='selected_container'):
        evaluate_bundle(env,artifacts,ctx)


@pytest.mark.parametrize('value',[1,True,Decimal('1.0'),'1'])
def test_declared_closures_require_actual_boolean(value):
    env,artifacts,ctx=fx.bundle([(fx.INTERVAL,'mass',True)])
    env['components'][0]['payload']['annotations'][0]['context']['lower_closed']=fx.declared(value)
    if type(value) is bool:evaluate_bundle(env,artifacts,ctx)
    else:
        with pytest.raises(ContractError,match='context_type'):evaluate_bundle(env,artifacts,ctx)


@pytest.mark.parametrize('value',[1,True,Decimal('1.0'),'1'])
def test_context_label_never_coerces_json_number_or_boolean(value):
    env,artifacts,ctx=fx.bundle()
    env['components'][0]['payload']['annotations'][0]['context']['substance']=fx.declared(value)
    if type(value) is str:evaluate_bundle(env,artifacts,ctx)
    else:
        with pytest.raises(ContractError):evaluate_bundle(env,artifacts,ctx)


@pytest.mark.parametrize('literal,positive',[('1',True),('true',False),('1.0',False),('"1"',False)])
def test_saved_component_count_result_has_strict_wire_type(literal,positive):
    env,artifacts,ctx=fx.bundle();result=evaluate_bundle(env,artifacts,ctx)
    wire=codec.canonical(result).replace(b'"number_count":1',b'"number_count":'+literal.encode())
    if positive:assert companion.verify_report(wire,codec.canonical(env),artifacts,ctx,required_profile=engine.PROFILE)
    else:
        with pytest.raises(ContractError,match='STALE_DIAGNOSTIC'):
            companion.verify_report(wire,codec.canonical(env),artifacts,ctx,required_profile=engine.PROFILE)


@pytest.mark.parametrize('value',[1,True,Decimal('1.0'),'1'])
def test_rational_components_stay_strings_in_saved_reports(value):
    env,artifacts,ctx=fx.bundle();result=evaluate_bundle(env,artifacts,ctx)
    row=result['components'][0]['annotations'][0]['annotation'];assert row['channels']['conversion']['values'][0]['n']=='1'
    row['channels']['conversion']['values'][0]['n']=value
    if type(value) is str:assert companion.verify_report(codec.canonical(result),codec.canonical(env),artifacts,ctx,required_profile=engine.PROFILE)
    else:
        with pytest.raises(ContractError,match='STALE_DIAGNOSTIC'):
            companion.verify_report(codec.canonical(result),codec.canonical(env),artifacts,ctx,required_profile=engine.PROFILE)


@pytest.mark.parametrize('mutation',['pointer','wrong_logical','record_kind','instance','provenance','policy','raw_card'])
def test_actual_binding_provenance_policy_and_immutable_bytes_are_required(mutation):
    from tools.companions.bindings import make_binding
    env,artifacts,ctx=fx.bundle();b=env['bindings'][0]
    if mutation=='provenance':env['components'][0]['payload']['annotations'][0]['provenance']['artifact']='absent'
    elif mutation=='policy':env['components'][0]['policy_sha256']='sha256:'+'0'*64
    elif mutation=='raw_card':artifacts['card']+=b' '
    else:
        pointer=b['pointer']+'/absent' if mutation=='pointer' else b['pointer']
        if mutation=='pointer':b['pointer']=pointer
        else:
            b=make_binding(codec.parse(artifacts['card']),'card','record' if mutation=='record_kind' else 'value',pointer,
                           'predictions[].horizon' if mutation=='wrong_logical' else b['logical_path'],
                           'another-instance' if mutation=='instance' else pointer)
            env['bindings']=[b];env['components'][0]['binding_ids']=[b['id']]
            env['components'][0]['payload']['annotations'][0]['value_binding']=b['id']
    with pytest.raises(ContractError):evaluate_bundle(env,artifacts,ctx)


def test_same_artifact_multiple_values_comparison_and_raw_roundtrip(tmp_path):
    from tools.companions.retention import export_bundle,import_bundle
    rows=[(fx.DOSE,'mass',False),(fx.LINE_DOSE,'mass',False)]
    env,artifacts,ctx=fx.bundle(rows,[{'id':'pair','left':'q0','right':'q1','purpose':'literal_value'}])
    result=evaluate_bundle(env,artifacts,ctx)
    comparison=result['components'][0]['comparisons'][0]['comparison']
    assert comparison['channels']['conversion']['numeric_relation']=='equal'
    export_bundle(tmp_path/'bundle',codec.canonical(env),artifacts,ctx,required_profile=engine.PROFILE)
    wire,recovered,saved=import_bundle(tmp_path/'bundle',ctx,required_profile=engine.PROFILE)
    assert wire==codec.canonical(env) and recovered==artifacts and saved==codec.canonical(result)
    assert companion.source_bytes(saved,wire,recovered,ctx,required_profile=engine.PROFILE,artifact_id='card')==artifacts['card']


def test_concentration_never_becomes_a_dose_obligation_or_scientific_support():
    from tests.companions.fixtures import card,bundle
    c=card('intervention_effect','ohf:intervention-pharmacology@1')
    intervention=c['added']['layers']['predictions'][0]['intervention']
    del intervention['dose'];intervention['nominal_concentration']={'value':'1 mg/mL','src':'invented'}
    env,artifacts,ctx=bundle(c)
    before=companion.evaluate(codec.canonical(env),artifacts,ctx,required_profile='ohf-applicability-coverage/1')['components'][0]
    q,qa,_=fx.bundle([(fx.CONCENTRATION,'mass_per_volume',False)],raw=artifacts['card'])
    env['artifacts']+=q['artifacts'][1:];artifacts.update({k:v for k,v in qa.items() if k!='card'})
    env['bindings']+=q['bindings'];env['components']+=q['components']
    result=evaluate_bundle(env,artifacts,ctx)
    coverage,quantity=result['components']
    row=next(x for x in env['components'][0]['payload']['records'] if x['path']=='predictions[].intervention.dose')
    assert row['state']=='not_supplied' and row['requirement_id'] in coverage['coverage']['unresolved_values']
    assert coverage['coverage']==before['coverage']
    assert quantity['annotations'][0]['annotation']['channels']['conversion']['family']=='mass_per_volume'
    assert quantity['admitted_support_records']==quantity['admitted_acceptances']==0
    assert coverage['entailment_support']['admitted_support_records']==0


def test_selected_numeric_ci_remains_unsupported_not_reinterpreted_as_source_text():
    snapshot=fx.document();fx.replace_value(snapshot,fx.INTERVAL,{'level':'95%','lower':1,'upper':2,'contrast':'invented','scale':'source'})
    # A valid common value binding can point at this existing numeric branch; quantity selection refuses it.
    from tools.companions.bindings import make_binding
    env,artifacts,ctx=fx.bundle();raw=fx.encode(snapshot);doc=codec.parse(raw)
    b=make_binding(doc,'card','value',fx.INTERVAL,'evidence.lines[].confidence_interval',fx.INTERVAL)
    env['artifacts'][0].update(bytes=len(raw),sha256=codec.raw_digest(raw));artifacts['card']=raw
    env['bindings']=[b];env['components'][0]['binding_ids']=[b['id']];env['components'][0]['payload']['annotations'][0]['value_binding']=b['id']
    with pytest.raises(ContractError,match='unsupported_subform'):evaluate_bundle(env,artifacts,ctx)


def test_companion_schema_validates_closed_quantity_shape():
    from jsonschema import Draft202012Validator
    schema=json.loads((Path(__file__).resolve().parents[2]/'schema/companion-envelope-1.schema.json').read_bytes())
    env,_,_=fx.bundle([(fx.INTERVAL,'mass',True)])
    assert not list(Draft202012Validator(schema).iter_errors(env))
    env['components'][0]['payload']['annotations'][0]['context']['lower_closed']['value']=1
    assert list(Draft202012Validator(schema).iter_errors(env))


@pytest.mark.parametrize('size',[60000,100000,900000])
def test_repeated_input_refuses_under_explicit_64mib_before_output_allocation(size):
    import subprocess
    import sys
    worker=Path(__file__).with_name('quantity_budget_worker.py')
    result=subprocess.run([sys.executable,'-I','-B',str(worker),str(size)],capture_output=True,text=True,timeout=15)
    assert result.returncode==0,result.stderr
    record=json.loads(result.stdout)
    assert record['code']=='COMPANION_LIMIT_EXCEEDED' and record['memory_bytes']==64*1024**2


def test_new_quantity_codec_decimal_vectors_are_explicitly_not_old_host_json_bytes():
    for value,expected in [(Decimal('1.0'),b'1.0e0'),(Decimal('-0.0'),b'-0.0e0'),(Decimal('1e-20'),b'1.0e-20')]:
        assert codec.canonical(value)==expected
        assert codec.canonical(codec.loads(expected))==expected
    assert codec.canonical(1)!=codec.canonical(Decimal('1.0'))
    assert codec.canonical(True)!=codec.canonical(1)!=codec.canonical('1')


def test_quantity_annotation_on_invented_schema_valid_1_4_card_keeps_separate_shape():
    env,artifacts,ctx=fx.bundle(valid_card=True)
    result=evaluate_bundle(env,artifacts,ctx)['components'][0]
    assert result['structural_shape'][0]['schema_valid'],result['structural_shape'][0]['errors']
    assert codec.loads(artifacts['card'])['standard_version']=='1.4'
    assert result['admitted_support_records']==result['admitted_acceptances']==0


def test_saved_quantity_fixture_verifies_without_concentration_to_dose_comparison():
    from tests.companions.fixtures import context
    p=Path(__file__).with_name('fixtures')
    wire=(p/'quantity-envelope-2.json').read_bytes()
    artifacts={'card':(p/'quantity-card.json').read_bytes(),
               'quantity-declarations':(p/'quantity-declarations.json').read_bytes()}
    saved=(p/'quantity-report-2.json').read_bytes();ctx=context()
    assert companion.verify_report(saved,wire,artifacts,ctx,required_profile=engine.PROFILE)
    result=codec.loads(saved)['components'][0]
    assert result['structural_shape'][0]['schema_valid']
    compare=result['comparisons'][0]['comparison']
    assert compare['channels']['dimension']['status']=='incompatible'
    assert compare['channels']['conversion']['numeric_relation'] is None
    assert result['admitted_support_records']==0
