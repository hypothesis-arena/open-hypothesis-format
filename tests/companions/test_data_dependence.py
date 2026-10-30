"""Original dependence families and common-envelope, DOI and cross-process controls."""
import copy
from decimal import Decimal
import hashlib
import json
from pathlib import Path

import pytest
from tools.companions import dependence as engine,codec,api as companion
from tools.companions.errors import ContractError
from tests.companions import dependence_fixtures as fx


class CapturedInputs:
    """Test-only actual byte capture; production recovery takes the map explicitly."""
    artifacts={}
    canonical,digest=staticmethod(codec.canonical),staticmethod(codec.digest)
    ContractError=ContractError
    POLICY_SHA256=engine.POLICY_SHA256

    @staticmethod
    def validate(*args):return engine.validate(*args)

    @classmethod
    def diagnose(cls,descriptor,artifacts,left,right,policy):
        result=engine.diagnose(descriptor,artifacts,left,right,policy)
        cls.artifacts.update(artifacts)
        return result

    @staticmethod
    def verify_diagnostic(*args):return engine.verify_diagnostic(*args)

    @classmethod
    def source_bytes(cls,report,ident,policy):
        # Recover only the exact source inventory selected by this report.
        keys=[r['id'] for r in report['inputs']['descriptor']['artifacts']]
        return engine.source_bytes(report,ident,policy,{k:cls.artifacts[k] for k in keys})


api=CapturedInputs
FAMILY_RESULTS=None
CROSS_PROCESS_RESULTS=None


def refusal(action,code=None):
    try:action()
    except ContractError as error:
        if code is not None:assert error.code==code,(error.code,code)
        return
    raise AssertionError('required refusal missing')


def cross_process_case(policy):
    """Two independent conflicting pairs; exact supplied input shared by workers."""
    descriptor,artifacts=fx.case(policy)
    descriptor['entities'] += [fx.entity('c3'),fx.entity('c4')]
    descriptor['uses'][0]['data_units']=['c1','c3']
    descriptor['uses'][1]['data_units']=['c2','c4']
    for index,(left,right) in enumerate([('c1','c2'),('c3','c4')]):
        descriptor['assertions'] += [fx.assertion('overlap'+str(index),'overlap',left,right,'partial'),
                                     fx.assertion('disjoint'+str(index),'disjoint',left,right)]
    return descriptor,artifacts


def check_cross_process_saved(saved,policy):
    """The caller may supply an unchanged report made in a fresh interpreter."""
    descriptor,artifacts=cross_process_case(policy)
    assert api.verify_diagnostic(saved,descriptor,artifacts,'u1','u2',policy)
    assert api.source_bytes(saved,'snapshot',policy)==artifacts['snapshot']
    assert saved['assertions']==descriptor['assertions']
    assert len(saved['signals']['conflicts'])==2
    return True


def run():
    from tests.companions.fixtures import context
    policy=context().policy(engine.PROFILE)
    assert api.digest(policy)==engine.POLICY_SHA256==context().policy_digest(engine.PROFILE)
    assert policy['relations']==['same_unit','repeated_use','derived_from','overlap','disjoint']
    assert policy['pair_statuses']==['shared_declared_unit','alias_shared','potential_same_unit_version_unknown','shared_ancestor_potential','declared_overlap_full','declared_overlap_partial','declared_overlap_unknown','declared_disjoint_scoped','conflicting','no_basis_unknown']
    assert len(policy['pair_statuses'])==10
    assert policy['data_unit_kinds']==['dataset','cohort','experiment']
    assert policy['origin_states']==['known','partial','unknown']
    assert all(policy['bounds'][k]==v for k,v in {'bytes':1048576,'artifacts':32,'uses':128,'entities':256,'assertions':512,'depth':32,'json_nodes':20000}.items())
    results=[]
    def expect(value):assert value
    def check(ident,name,fn):fn();results.append({'plan_case':ident,'case':name,'result':'PASS'})
    def refuse(ident,name,fn,code=None):
        def oracle():
            try:fn()
            except api.ContractError as error:
                if code:assert error.code==code,(error.code,code)
                return
            raise AssertionError('expected refusal: '+name)
        check(ident,name,oracle)
    def report(d,a):
        before=api.canonical(d);raw=dict(a);assert api.validate(d,a,policy)
        r=api.diagnose(d,a,'u1','u2',policy)
        assert r['status']=='DIAGNOSTIC' and r['pair_status'] in policy['pair_statuses']
        assert r['source_truth']=='not_verified' and r['scientific_independence']=='not_assessed'
        assert r['assertions']==d['assertions'] and r['inputs']['descriptor']==d
        assert api.verify_diagnostic(codec.loads(api.canonical(r)),d,a,'u1','u2',policy)
        for key,value in a.items():assert api.source_bytes(r,key,policy)==value
        assert api.canonical(d)==before and a==raw
        assert not {'independent','independent_count','weight','score','ranking','effective_n'} & r.keys()
        return r
    def status(d,a):return report(d,a)['pair_status']
    def add(d,relation,left='c1',right='c2',extent=None,scope=None):
        row=fx.assertion('r'+str(len(d['assertions'])),relation,left,right,extent,scope);d['assertions'].append(row);return row
    def ent(d,ident):return next(e for e in d['entities'] if e['id']==ident)
    d,a=fx.case(policy);base=report(d,a)
    check('U01','different-publications-no-edge-unknown',lambda:expect(base['pair_status']=='no_basis_unknown'))
    d,a=fx.case(policy,'shared');check('I03','different-papers-common-cohort',lambda:expect(status(d,a)=='shared_declared_unit'))
    d,a=fx.case(policy);ent(d,'p1').update(namespace='doi',identifier='10.0000/ABC');ent(d,'p2').update(namespace='doi',identifier='10.0000/abc');add(d,'same_unit','p1','p2')
    check('I01','doi-publication-case-not-data-alias',lambda:expect(status(d,a)=='no_basis_unknown'))
    ent(d,'p2').update(namespace='pmid',identifier='123456')
    check('I02','explicit-bibliographic-alias-not-data-alias',lambda:expect(status(d,a)=='no_basis_unknown'))
    d,a=fx.case(policy);ent(d,'c1').update(namespace='doi',identifier='10.0000/DATA');ent(d,'c2').update(namespace='doi',identifier='10.0000/data')
    check('I01','explicit-data-kind-doi-case',lambda:expect(status(d,a)=='shared_declared_unit'))
    for field,value in [('namespace','other'),('identifier','DATA'),('version','v2')]:
        d,a=fx.case(policy);ent(d,'c1')['identifier']='same';ent(d,'c2')['identifier']='same';ent(d,'c2')[field]=value
        check('I06','identity-tuple-exact-'+field,lambda d=d,a=a:expect(status(d,a)!='shared_declared_unit'))
    d,a=fx.case(policy);ent(d,'c1')['identifier']='same';ent(d,'c2')['identifier']='same';ent(d,'c2')['version']=None
    check('I08','missing-version-potential',lambda:expect(status(d,a)=='potential_same_unit_version_unknown'))
    ent(d,'c1')['version']=None
    check('U05','unknown-version-not-known-self-match',lambda:expect(status(d,a)=='potential_same_unit_version_unknown'))
    for marker in [None,'unknown','unavailable']:
        d,a=fx.case(policy);ent(d,'c1')['identifier']='same';ent(d,'c2')['identifier']='same';ent(d,'c2')['version']=marker;add(d,'disjoint')
        check('I08','unknown-version-never-disjoint-'+str(marker),lambda d=d,a=a:expect(status(d,a)=='potential_same_unit_version_unknown'))
    d,a=fx.case(policy);d['uses'][1]['publications']=[{'entity':'p1','role':'reports'}];ent(d,'c1')['kind']='experiment';ent(d,'c2')['kind']='experiment'
    check('I04','one-publication-two-experiments-no-independence',lambda:expect(status(d,a)=='no_basis_unknown'))
    d,a=fx.case(policy,'shared');ent(d,'p1')['version']='preprint-v1';ent(d,'p2')['version']='journal-v2'
    check('I05','publication-versions-not-new-sample',lambda:expect(status(d,a)=='shared_declared_unit'))
    d,a=fx.case(policy);ent(d,'c1')['identifier']='Toy cohort';ent(d,'c2')['identifier']='TOY-cohort'
    check('I07','no-name-heuristic',lambda:expect(status(d,a)=='no_basis_unknown'))
    add(d,'same_unit');check('I07','supplied-alias-only',lambda:expect(status(d,a)=='alias_shared'))
    add(d,'same_unit','c2','c1');check('B07','same-unit-cycle-allowed',lambda:expect(status(d,a)=='alias_shared'))
    d,a=fx.case(policy);d['entities'].append(fx.entity('c3'));add(d,'same_unit','c1','c3');add(d,'same_unit','c3','c2')
    check('I07','same-unit-chain-equivalence',lambda:expect(status(d,a)=='alias_shared'))
    ent(d,'c2')['kind']='dataset';refuse('B08','cross-kind-alias',lambda:api.validate(d,a,policy),'cross_kind_alias')
    d,a=fx.case(policy,'shared');add(d,'repeated_use','u1','u2')
    check('case_a','explicit-reanalysis-repeated-use',lambda:expect(status(d,a)=='shared_declared_unit'))
    d,a=fx.case(policy);add(d,'repeated_use','u1','u2');refuse('B08','repeated-use-needs-common-unit',lambda:api.validate(d,a,policy),'repeated_use')
    d,a=fx.case(policy);d['entities'].append(fx.entity('root'));add(d,'derived_from','c1','root');add(d,'derived_from','c2','root')
    lineage=report(d,a);check('O03','common-ancestor-only-potential',lambda:expect(lineage['pair_status']=='shared_ancestor_potential'))
    for kind in ('dataset','experiment'):
        d,a=fx.case(policy);ent(d,'c1')['kind']=kind;ent(d,'c2')['kind']=kind;d['entities'].append(fx.entity('root'));add(d,'derived_from','c1','root');add(d,'derived_from','c2','root')
        check('case_b','shared-controls-or-repeated-data-'+kind,lambda d=d,a=a:expect(status(d,a)=='shared_ancestor_potential'))
    d,a=fx.case(policy);ent(d,'c1').update(identifier='D',version='v1');ent(d,'c2').update(identifier='D',version='v2');add(d,'derived_from','c2','c1')
    check('case_c','new-dataset-release-is-lineage-not-independence',lambda:expect(status(d,a)=='shared_ancestor_potential'))
    d,a=fx.case(policy);ent(d,'c1').update(namespace='trial',identifier='T/arm-A');ent(d,'c2').update(namespace='trial',identifier='T/arm-B')
    check('case_d','different-arms-no-inference',lambda:expect(status(d,a)=='no_basis_unknown'))
    d,a=fx.case(policy);d['uses'][1]['publications']=copy.deepcopy(d['uses'][0]['publications'])
    check('case_e','common-publication-lab-does-not-create-cohort',lambda:expect(status(d,a)=='no_basis_unknown'))
    d,a=fx.case(policy);d['entities'].append(fx.entity('common'));d['uses'][0]['data_units'].append('common');d['uses'][1]['data_units'].append('common');d['uses'][1]['origin_state']='partial'
    check('case_f','mixed-origins-known-reuse-retained',lambda:expect(status(d,a)=='shared_declared_unit' and report(d,a)['coverage']['right']=='partial'))
    check('U03','partial-unknown-remainder-not-cleared',lambda:expect(report(d,a)['coverage']['right']=='partial'))
    d,a=fx.case(policy,'unknown');ent(d,'p1')['provenance']['raw_statement']='Invented meta-analysis of partially known studies.'
    check('case_g','meta-publication-not-primary-unit',lambda:expect(status(d,a)=='no_basis_unknown'))
    d['uses'][0]['origin_state']='partial';d['uses'][0]['data_units']=['c1'];d['uses'][0]['publications'][0]['role']='cites';d['uses'][1]['origin_state']='known';d['uses'][1]['data_units']=['c1']
    check('case_h','review-cites-same-observations',lambda:expect(status(d,a)=='shared_declared_unit'))
    for extent in ('full','partial','unknown'):
        d,a=fx.case(policy);add(d,'overlap',extent=extent)
        check('O01','explicit-overlap-'+extent,lambda d=d,a=a,extent=extent:expect(status(d,a)=='declared_overlap_'+extent))
        d['uses'][0]['origin_state']='partial'
        check('case_f','partial-inventory-overlap-aggregate-unknown-'+extent,lambda d=d,a=a:expect(status(d,a)=='declared_overlap_unknown'))
    d,a=fx.case(policy);add(d,'overlap',extent='full');add(d,'overlap',extent='unknown')
    check('O01','unknown-extent-not-contradictory-known-extent',lambda:expect(status(d,a)=='declared_overlap_full'))
    for relation in ('overlap','disjoint'):
        d,a=fx.case(policy);d['entities'].append(fx.entity('middle'));add(d,relation,'c1','middle','partial' if relation=='overlap' else None);add(d,relation,'middle','c2','partial' if relation=='overlap' else None)
        check('O02' if relation=='overlap' else 'O04','no-transitivity-'+relation,lambda d=d,a=a:expect(status(d,a)=='no_basis_unknown'))
    for mode in ('overlap-disjoint','full-partial','alias-disjoint','known-identity-disjoint'):
        d,a=fx.case(policy,'shared' if mode=='known-identity-disjoint' else 'distinct')
        if mode=='overlap-disjoint':add(d,'overlap',extent='full');add(d,'disjoint')
        elif mode=='full-partial':add(d,'overlap',extent='full');add(d,'overlap',extent='partial')
        elif mode=='alias-disjoint':add(d,'same_unit');add(d,'disjoint')
        else:add(d,'disjoint','c1','c1')
        check('O06','conflict-retains-all-'+mode,lambda d=d,a=a:expect(status(d,a)=='conflicting' and report(d,a)['assertions']==d['assertions']))
    d,a=fx.case(policy);add(d,'disjoint');check('O07','scoped-declared-disjoint-only',lambda:expect(status(d,a)=='declared_disjoint_scoped'))
    for field in policy['scope_fields']:
        for value in (None,'unknown','different'):
            d,a=fx.case(policy);add(d,'disjoint');d['uses'][1]['scope'][field]=value
            check('O05','scope-no-match-'+field+'-'+str(value),lambda d=d,a=a:expect(status(d,a)!='declared_disjoint_scoped'))
        d,a=fx.case(policy);row=add(d,'disjoint')
        d['uses'][0]['scope'][field]=None;d['uses'][1]['scope'][field]=None;row['scope'][field]=None
        check('O05','equal-unknown-scope-never-matches-'+field,lambda d=d,a=a:expect(status(d,a)=='no_basis_unknown'))
    d,a=fx.case(policy);add(d,'disjoint');d['uses'][0]['origin_state']='partial'
    check('U02','partial-not-complete-disjoint',lambda:expect(status(d,a)=='no_basis_unknown'))
    d,a=fx.case(policy,'unknown');check('U02','empty-unknown-not-independent',lambda:expect(status(d,a)=='no_basis_unknown'))
    d['uses'][0]['origin_state']='known';refuse('U02','empty-known-origin-refuses',lambda:api.validate(d,a,policy),'origin_state')
    d,a=fx.case(policy);ent(d,'c1')['identifier']='unknown';refuse('U05','unknown-label-not-cohort-id',lambda:api.validate(d,a,policy),'entity_identity')
    d,a=fx.case(policy);add(d,'same_unit');check('U04','assertion-provenance-not-truth',lambda:expect(report(d,a)['source_truth']=='not_verified'))
    for same_key in (False,True):
        d,a=fx.case(policy);doc=json.loads(a['snapshot']);lines=doc['added']['layers']['evidence']['lines'];lines[1]['independence_group']['value']=lines[0]['independence_group']['value']
        if same_key:lines[1]['independence_group']['key']['id']='10.0000/TOY-A'
        a['snapshot']=fx.encode(doc);fx.bind(d,a,policy);r=report(d,a)
        check('I09','legacy-local-labels-'+str(same_key),lambda r=r,same_key=same_key:expect(r['pair_status']=='no_basis_unknown' and r['legacy']['equal_origin_key_warning']==same_key))
    d,a=fx.case(policy,'shared');check('I09','renamed-group-does-not-split-data',lambda:expect(status(d,a)=='shared_declared_unit'))
    d,a=fx.case(policy);doc=json.loads(a['snapshot']);doc['added']['layers']['evidence']['lines']={str(i):line for i,line in enumerate(doc['added']['layers']['evidence']['lines'])};bad={'snapshot':fx.encode(doc)};fx.bind(d,bad,policy)
    object_case=(copy.deepcopy(d),dict(bad));refuse('B01','numeric-key-object-refuses',lambda:api.validate(d,bad,policy),'selected_container')
    for pointer in ['/author/layers/evidence/lines/0','/added/layers/evidence/lines/00','/added/layers/evidence/lines/99999','/added/layers/evidence/lines/0/value']:
        d,a=fx.case(policy);d['uses'][0]['pointer']=pointer;refuse('B01','wrong-pointer-'+pointer,lambda d=d,a=a:api.validate(d,a,policy))
    d,a=fx.case(policy);original=report(d,a);changed={'snapshot':json.dumps(json.loads(a['snapshot']),ensure_ascii=False,indent=2).encode()};refuse('B02','artifact-rehash-needed',lambda:api.validate(d,changed,policy),'artifact_identity');fx.bind(d,changed,policy)
    refuse('B02','reserialized-report-refuses',lambda:api.verify_diagnostic(original,d,changed,'u1','u2',policy));check('B02','reserialized-new-association-positive',lambda:report(d,changed))
    for mutation in ('line-order','identity','version','alias','lineage','extent','scope','provenance','issuer','zone','sourcehash','raw-statement','policy'):
        d,a=fx.case(policy);add(d,'overlap',extent='full');old=report(d,a);doc=copy.deepcopy(d);raw=dict(a)
        if mutation=='line-order':snap=json.loads(raw['snapshot']);snap['added']['layers']['evidence']['lines'].reverse();raw['snapshot']=fx.encode(snap);fx.bind(doc,raw,policy)
        elif mutation=='identity':ent(doc,'c1')['identifier']='new'
        elif mutation=='version':ent(doc,'c1')['version']='v2'
        elif mutation=='alias':doc['assertions'][0]['relation']='same_unit';doc['assertions'][0]['extent']=None
        elif mutation=='lineage':doc['assertions'][0]['relation']='derived_from';doc['assertions'][0]['extent']=None
        elif mutation=='extent':doc['assertions'][0]['extent']='partial'
        elif mutation=='scope':doc['assertions'][0]['scope']['window']='other'
        elif mutation=='policy':doc['policy_sha256']='sha256:'+'d'*64
        else:
            key={'provenance':'reason','issuer':'declarer','zone':'origin','sourcehash':'source_sha256','raw-statement':'raw_statement'}[mutation]
            doc['assertions'][0]['provenance'][key]='author' if key=='origin' else ('sha256:'+'d'*64 if key=='source_sha256' else 'changed')
        refuse('B03' if mutation=='line-order' else ('B09' if mutation in ('issuer','zone','sourcehash','raw-statement') else 'B04'),'stale-'+mutation,lambda doc=doc,raw=raw,old=old:api.verify_diagnostic(old,doc,raw,'u1','u2',policy))
    d,a=fx.case(policy);original=report(d,a)
    for value in (0,Decimal('0.0'),None):
        changed=copy.deepcopy(original);changed['signals']['shared_known_identity']=value
        refuse('B05','typed-report-alias-'+str(value),lambda changed=changed:api.verify_diagnostic(changed,d,a,'u1','u2',policy))
    reverse=lambda value:{k:value[k] for k in reversed(value)}
    check('B05','keyorder-roundtrip-positive',lambda:expect(api.verify_diagnostic(reverse(original),reverse(d),a,'u1','u2',reverse(policy))))
    def preflight(ns,value):
        saved=ns['json'].dumps
        def forbid(*args,**kwargs):raise AssertionError('oversize serializer reached')
        ns['json'].dumps=forbid
        try:
            try:ns['canonical'](value)
            except ns['ContractError']:return
            raise AssertionError('oversize accepted')
        finally:ns['json'].dumps=saved
    for name,value in [('shared',['x'*900000]*1000),('escapes',['\x00'*100000]*2),('keys',{'"'*600000:0}),('utf8',['😀'*200000]*2)]:
        check('B06','preallocation-'+name,lambda value=value:preflight(vars(codec),value))
    # Common per-string bounds apply as well as the retained 1MiB byte cap.
    for name,character in [('ascii','x'),('utf8','😀'),('controls','\x00')]:
        values,size=[],2
        width=len(json.dumps(character,ensure_ascii=False).encode())-2
        while 1048576-size>65539:
            count=min(10000,(1048576-size-4)//width)
            size+=2+count*width+bool(values);values.append(character*count)
        values.append('x'*(1048576-size-3));value=values
        expected=json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode();assert len(expected)==1048576
        check('B06','exact-byte-bound-'+name,lambda value=value,expected=expected:expect(api.canonical(value)==expected))
        over=value[:-1]+[value[-1]+'x']
        check('B06','over-byte-bound-'+name,lambda over=over:preflight(vars(codec),over))
    for value in ['\ud800',float('nan'),10**5000,(1,2),{1:'key'}]:refuse('B06','bad-json-domain-'+type(value).__name__,lambda value=value:api.canonical(value))
    for malformed in [b'\xff',b'{"x":1,"x":2}',b'{"x":NaN}',b'{"x":'+b'9'*5000+b'}']:
        d,a=fx.case(policy);a['snapshot']=malformed;fx.bind(d,a,policy);refuse('B06','bad-artifact-'+str(len(malformed)),lambda d=d,a=a:api.validate(d,a,policy))
    for mutation in ('duplicate-entity','unresolved','extra-member','unsupported-relation','wrong-container','bad-origin','wrong-kind','bad-provenance'):
        d,a=fx.case(policy)
        if mutation=='duplicate-entity':d['entities'].append(copy.deepcopy(d['entities'][0]))
        elif mutation=='unresolved':d['uses'][0]['data_units']=['missing']
        elif mutation=='extra-member':d['uses'][0]['extra']='not ignored'
        elif mutation=='unsupported-relation':add(d,'invented-unhandled')
        elif mutation=='wrong-container':d['uses']={'0':d['uses'][0]}
        elif mutation=='bad-origin':d['uses'][0]['origin_state']='notfound'
        elif mutation=='wrong-kind':ent(d,'c1')['kind']='participant'
        else:ent(d,'c1')['provenance']['source_sha256']='not-a-hash'
        refuse('B08','invalid-descriptor-'+mutation,lambda d=d,a=a:api.validate(d,a,policy))
    for edge_count in (32,33):
        d,a=fx.case(policy);ids=['c1']
        for i in range(edge_count):ident='n'+str(i);d['entities'].append(fx.entity(ident));ids.append(ident);add(d,'derived_from',ids[-2],ids[-1])
        if edge_count==32:check('B07','lineage-depth-exact32',lambda d=d,a=a:expect(api.validate(d,a,policy)))
        else:refuse('B07','lineage-depth-over33',lambda d=d,a=a:api.validate(d,a,policy),'lineage_depth')
    d,a=fx.case(policy);add(d,'derived_from');add(d,'derived_from','c2','c1');cycle_case=(copy.deepcopy(d),dict(a))
    refuse('B07','lineage-cycle-refuses-whole',lambda:api.validate(d,a,policy),'lineage_cycle')
    d,a=fx.case(policy);add(d,'same_unit');add(d,'derived_from');refuse('B07','scoped-alias-collapsed-lineage-cycle',lambda:api.validate(d,a,policy),'lineage_cycle')
    for collection,bound in [('artifacts',32),('uses',128),('entities',256),('assertions',512)]:
        d,a=fx.case(policy)
        if collection=='artifacts':
            d['artifacts']=[];a={};payload=fx.encode(fx.snapshot())
            for i in range(bound):a['snapshot' if i==0 else 'a'+str(i)]=payload
            fx.bind(d,a,policy)
        elif collection=='uses':
            snapshot=json.loads(a['snapshot']);lines=snapshot['added']['layers']['evidence']['lines']
            while len(d['uses'])<bound:
                row=copy.deepcopy(d['uses'][0]);row['id']='u'+str(len(d['uses'])+1)
                row['pointer']='/added/layers/evidence/lines/'+str(len(lines));lines.append(copy.deepcopy(lines[0]));d['uses'].append(row)
            a['snapshot']=fx.encode(snapshot);fx.bind(d,a,policy)
        elif collection=='entities':
            while len(d['entities'])<bound:d['entities'].append(fx.entity('x'+str(len(d['entities']))))
        else:
            for i in range(bound):add(d,'overlap',extent='unknown')
        if collection=='assertions':
            # 512 full provenance+scope records exceed the new common20k node bound.
            check('B07','collection-exact-'+collection,lambda d=d,a=a:refusal(lambda:api.validate(d,a,policy),'COMPANION_LIMIT_EXCEEDED'))
        else:check('B07','collection-exact-'+collection,lambda d=d,a=a:expect(api.validate(d,a,policy)))
        if collection=='artifacts':a['overflow']=payload;fx.bind(d,a,policy)
        else:
            row=copy.deepcopy(d[collection][-1]);row['id']='overflow';d[collection].append(row)
        refuse('B07','collection-over-'+collection,lambda d=d,a=a:api.validate(d,a,policy))
    d,a=fx.case(policy);before=api.canonical(d);r=report(d,a)
    check('C03','raw-and-assertion-retention',lambda:expect(api.canonical(d)==before and api.source_bytes(r,'snapshot',policy)==a['snapshot']))
    for version in ('1.0','1.1','1.2','1.3','1.4'):
        d,a=fx.case(policy);snap=json.loads(a['snapshot']);snap['standard_version']=version;a['snapshot']=fx.encode(snap);fx.bind(d,a,policy)
        check('C01','legacy-version-not-regraded-'+version,lambda d=d,a=a:expect(status(d,a)=='no_basis_unknown'))
    d,a=fx.case(policy);d['uses'][0]['data_units']=['c1','c2'];d['uses'][1]['data_units']=[];d['uses'][1]['origin_state']='unknown'
    check('C02','one-paper-origin-key-does-not-collapse-units',lambda:expect(status(d,a)=='no_basis_unknown' and len(report(d,a)['inputs']['descriptor']['uses'][0]['data_units'])==2))
    r=report(d,a);check('C03','artifact-content-and-report-identities-distinct',lambda:expect(r['report_id']!=d['artifacts'][0]['sha256'] and 'content_hash' in json.loads(api.source_bytes(r,'snapshot',policy))))
    d,a=fx.case(policy,'shared');check('V01','toy-reuse-visible-no-independent-credit',lambda:expect(status(d,a)=='shared_declared_unit'))
    d,a=fx.case(policy);d['uses'][0]['publications']=copy.deepcopy(d['uses'][1]['publications'])
    check('V02','toy-one-paper-two-origins-not-merged',lambda:expect(status(d,a)=='no_basis_unknown'))
    saved=engine.diagnose
    def fault(*args):raise RuntimeError('invented programming fault')
    engine.diagnose=fault
    try:
        try:api.verify_diagnostic({},d,a,'u1','u2',policy)
        except RuntimeError:results.append({'plan_case':'B06','case':'programming-fault-propagates','result':'PASS'})
        else:raise AssertionError('programming fault masked')
    finally:engine.diagnose=saved
    descriptor,artifacts=cross_process_case(policy)
    multiple=report(descriptor,artifacts)
    check('O06','multiple-conflicts-preserve-all',lambda:expect(multiple['pair_status']=='conflicting' and len(multiple['signals']['conflicts'])==2 and multiple['assertions']==descriptor['assertions']))
    check('B05','derived-conflicts-total-order',lambda:expect(multiple['signals']['conflicts']==sorted(multiple['signals']['conflicts'],key=lambda row:(row['entity_pair'],tuple(row['assertions'])))))
    check('C03','unchanged-saved-report-roundtrip',lambda:expect(check_cross_process_saved(codec.loads(api.canonical(multiple)),policy)))
    def reverse_object_keys(value):
        if type(value) is dict:return {k:reverse_object_keys(value[k]) for k in reversed(value)}
        if type(value) is list:return [reverse_object_keys(x) for x in value]
        return value
    check('B05','all-object-insertion-orders-canonical-equal',lambda:expect(api.canonical(api.diagnose(reverse_object_keys(descriptor),dict(reversed(list(artifacts.items()))),'u1','u2',reverse_object_keys(policy)))==api.canonical(multiple)))
    poisoned=copy.deepcopy(multiple);poisoned['signals']['conflicts'].reverse()
    refuse('B04','saved-conflict-array-reordering-refuses',lambda:api.verify_diagnostic(poisoned,descriptor,artifacts,'u1','u2',policy),'stale_diagnostic')
    refuse('B04','saved-conflict-array-reordering-source-recovery-refuses',lambda:api.source_bytes(poisoned,'snapshot',policy),'stale_diagnostic')
    changed=copy.deepcopy(descriptor);changed['assertions'].reverse()
    refuse('B04','raw-assertion-array-order-is-changed-input',lambda:api.verify_diagnostic(multiple,changed,artifacts,'u1','u2',policy),'stale_diagnostic')
    mutations=[];source=Path(engine.__file__).read_text()
    def mutant(name,before,after,oracle):
        assert source.count(before)==1,(name,source.count(before));ns={'__name__':engine.__name__,'__package__':engine.__package__,'__file__':engine.__file__};exec(compile(source.replace(before,after),'<memory-only-mutation>','exec'),ns)
        try:oracle(ns)
        except AssertionError:mutations.append({'case':name,'result':'EXPECTED_ASSERTION_FAILURE','API_errors':0})
        else:raise AssertionError('mutation survived: '+name)
    def must_refuse(ns,d,a):
        try:ns['validate'](d,a,policy)
        except ns['ContractError']:return
        raise AssertionError('invalid descriptor accepted')
    from tests.companions.test_mutations import variant
    shared_mutant=variant(codec,'BYTE_CAP = 1048576','BYTE_CAP = 2097152')
    try:preflight(vars(shared_mutant),['x'*60000]*20)
    except AssertionError:mutations.append({'case':'remove-preallocation-byte-budget','result':'EXPECTED_ASSERTION_FAILURE','API_errors':0})
    else:raise AssertionError('shared byte-budget mutant survived')
    mutant('permit-numeric-object-array',"if type(node) is not list:\n        _fail('selected_container', 'evidence.lines must be an array')", "if type(node) is dict:\n        node = list(node.values())\n    if type(node) is not list:\n        _fail('selected_container', 'evidence.lines must be an array')",lambda ns:must_refuse(ns,*object_case))
    d,a=fx.case(policy);alias=report(d,a);alias['signals']['shared_known_identity']=0
    def refuse_alias(ns):
        try:ns['verify_diagnostic'](alias,d,a,'u1','u2',policy)
        except ns['ContractError']:return
        raise AssertionError('typed alias admitted')
    mutant('remove-typed-verification',"canonical(report)!=canonical(diagnose(descriptor,artifacts,left_use,right_use,policy))","report!=diagnose(descriptor,artifacts,left_use,right_use,policy)",refuse_alias)
    d,a=fx.case(policy)
    mutant('missing-edge-becomes-disjoint',"else:status='no_basis_unknown'","else:status='declared_disjoint_scoped'",lambda ns:expect(ns['diagnose'](d,a,'u1','u2',policy)['pair_status']=='no_basis_unknown'))
    d,a=fx.case(policy);d['entities'].append(fx.entity('middle'));add(d,'overlap','c1','middle','partial');add(d,'overlap','middle','c2','partial')
    mutant('overlap-unioned-as-alias',"if row['relation'] != 'same_unit' or not _equal_scope(row['scope'],scope,policy):","if row['relation'] not in ('same_unit','overlap') or not _equal_scope(row['scope'],scope,policy):",lambda ns:expect(ns['diagnose'](d,a,'u1','u2',policy)['pair_status']=='no_basis_unknown'))
    d,a=fx.case(policy);add(d,'overlap',extent='full');add(d,'disjoint')
    mutant('hide-conflict',"if conflicts:status='conflicting'","if False:status='conflicting'",lambda ns:expect(ns['diagnose'](d,a,'u1','u2',policy)['pair_status']=='conflicting'))
    d,a=fx.case(policy);add(d,'disjoint');d['uses'][0]['origin_state']='partial'
    mutant('partial-inventory-false-complete',"complete=left['origin_state']=='known' and right['origin_state']=='known'","complete=True",lambda ns:expect(ns['diagnose'](d,a,'u1','u2',policy)['pair_status']!='declared_disjoint_scoped'))
    mutant('remove-lineage-cycle-refusal','if len(order)!=len(nodes):','if False:',lambda ns:must_refuse(ns,*cycle_case))
    d,a=fx.case(policy);row=add(d,'disjoint');row['scope']['window']=None
    for u in d['uses']:u['scope']['window']=None
    mutant('unknown-scope-becomes-match',"return all(item is not None and item.strip().casefold() not in policy['unknown_markers'] for item in value.values())",'return True',lambda ns:expect(ns['diagnose'](d,a,'u1','u2',policy)['pair_status']=='no_basis_unknown'))
    d,a=fx.case(policy)
    for e in d['entities']:
        if e['role']=='data_unit':e['identifier']='same';e['version']=None
    mutant('unknown-version-becomes-known',"return value is not None and value.strip().casefold() not in policy['unknown_markers']",'return True',lambda ns:expect(ns['diagnose'](d,a,'u1','u2',policy)['pair_status']=='potential_same_unit_version_unknown'))
    d,a=fx.case(policy);add(d,'overlap',extent='full')
    mutant('discard-retained-assertions',"'assertions':copy.deepcopy(descriptor['assertions'])","'assertions':[]",lambda ns:expect(ns['diagnose'](d,a,'u1','u2',policy)['assertions']==d['assertions']))
    d,a=fx.case(policy);ent(d,'c1')['identifier']='unknown'
    mutant('unknown-id-self-match',"if row['namespace'].strip().casefold() in policy['unknown_markers'] or row['identifier'].strip().casefold() in policy['unknown_markers']:",'if False:',lambda ns:must_refuse(ns,d,a))
    d,a=fx.case(policy);add(d,'same_unit');ent(d,'c2')['kind']='dataset'
    mutant('permit-cross-kind-alias',"if left['role']!=right['role'] or left['kind']!=right['kind']:",'if False:',lambda ns:must_refuse(ns,d,a))
    return {'status':'PASS_INVENTED_ONLY','checks':len(results),'results':results,'memory_mutations':mutations,
            'enumeration':{'data_unit_kinds':policy['data_unit_kinds'],'origin_states':policy['origin_states'],'relations':policy['relations'],'pair_statuses':policy['pair_statuses'],'bounds':policy['bounds']},
            'source_truth':'not_verified','scientific_independence':'not_assessed','canonical_card_validation':'not_performed'}


def test_original_identity_scope_lineage_conflict_and_mutation_families():
    global FAMILY_RESULTS
    FAMILY_RESULTS=run()
    assert FAMILY_RESULTS['status']=='PASS_INVENTED_ONLY'
    assert len(FAMILY_RESULTS['memory_mutations'])==13
    assert all(x['API_errors']==0 for x in FAMILY_RESULTS['memory_mutations'])


def test_cross_process_fixture_saved_recovery_and_inverse_sort_poison():
    global CROSS_PROCESS_RESULTS
    import os
    import subprocess
    import sys
    root=Path(__file__).resolve().parents[2]
    worker=Path(__file__).with_name('dependence_seed_worker.py')
    paths=[*list((root/'tools/companions').glob('*.py')),
           Path(__file__).with_name('fixtures.py'),Path(__file__).with_name('dependence_fixtures.py'),Path(__file__)]
    pins={str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    random_seed=str(int.from_bytes(os.urandom(4),'big') or 314159)
    if random_seed in ('0','1','2'):random_seed='314159'
    labels=['0','1','2',random_seed,'isolated'];trace=[]
    def invoke(label,poison,saved=None):
        request={'source_pins':pins,'poison':poison}
        if saved is not None:request['saved']=saved
        isolated=label=='isolated';flags=['-I','-B'] if isolated else ['-B','-s','-P']
        env={'PATH':'/usr/bin:/bin'}
        if not isolated:env['PYTHONHASHSEED']=label
        assert os.getloadavg()[0]/len(os.sched_getaffinity(0))<0.9
        result=subprocess.run([sys.executable,*flags,str(worker)],input=json.dumps(request),capture_output=True,text=True,timeout=45,env=env)
        assert result.returncode==0,result.stderr
        data=json.loads(result.stdout);runtime=data['runtime']
        assert runtime['safe_path'] and runtime['no_user_site']
        assert runtime['ignore_environment']==int(isolated)
        assert runtime['seed_env']==(None if isolated else label)
        assert runtime['hash_randomization']==(0 if label=='0' else 1)
        trace.append({'seed':label,'poison':poison,'mode':'verify' if saved else 'generate','runtime':runtime,'guards':data['guards']})
        return data
    def matrix(poison):
        generated={label:invoke(label,poison) for label in labels}
        origins={'0':'1','1':'2','2':'1',random_seed:'0','isolated':'1'}
        verified={label:invoke(label,poison,generated[origins[label]]) for label in labels}
        return generated,verified
    def oracle(generated,verified):
        for key in ('input_sha256','component_input_sha256','original_report_utf8','original_report_id','report_utf8','report_id'):
            assert len({r[key] for r in generated.values()})==1,'cross-seed mismatch: '+key
        assert all(r['original_cross']==r['component_cross']=='PASS' for r in verified.values()),'unchanged saved report refused'
        assert all(r['actual_mutation_refused'] for r in verified.values())
    generated,verified=matrix(False);oracle(generated,verified)
    assert generated['1']['runtime']['hash_probe']==verified['1']['runtime']['hash_probe']
    poison,poison_verified=matrix(True)
    try:oracle(poison,poison_verified)
    except AssertionError as error:poison_result={'status':'EXPECTED_ASSERTION_FAILURE','reason':str(error).split('\n',1)[0]}
    else:raise AssertionError('inverse-sort poison survived')
    assert poison['1']['report_utf8']!=poison['2']['report_utf8']
    assert poison['1']['original_report_utf8']!=poison['2']['original_report_utf8']
    assert any(r['original_cross']=='REFUSED' and r['component_cross']=='REFUSED' for r in poison_verified.values())
    CROSS_PROCESS_RESULTS={'status':'PASS','seeds':labels,'random_seed':random_seed,'serial_workers':len(trace),
                           'cross_seed_original_and_common_accepts':5,'inverse_sort_poison':poison_result,'trace':trace,
                           'canonical_report_sha256':hashlib.sha256(generated['0']['report_utf8'].encode()).hexdigest(),
                           'candidate_report_ids':{k:v['report_id'] for k,v in generated.items()},
                           'poison_common_report_ids':{k:v['report_id'] for k,v in poison.items()},
                           'poison_original_report_ids':{k:v['original_report_id'] for k,v in poison.items()},
                           'original_fixture_preserved':True,'production_seed_override':False}


def evaluate_bundle(env,artifacts,ctx):
    return companion.evaluate(codec.canonical(env),artifacts,ctx,required_profile=engine.PROFILE)


@pytest.mark.parametrize('namespace',['DOI','DoI','dOi'])
@pytest.mark.parametrize('entity_id',['p1','c1'])
def test_doi_namespace_case_variants_refuse_for_publication_and_data_units(namespace,entity_id):
    from tests.companions.fixtures import context
    policy=context().policy(engine.PROFILE);d,a=fx.case(policy)
    next(e for e in d['entities'] if e['id']==entity_id)['namespace']=namespace
    env,artifacts,ctx=fx.bundle(d,a)
    with pytest.raises(ContractError,match='doi_namespace'):evaluate_bundle(env,artifacts,ctx)


@pytest.mark.parametrize('left,right',[('10.0000/DATA','10.0000/data'),('10.0000/Straße','10.0000/STRASSE')])
def test_exact_doi_casefolds_identifier_and_retains_raw_spelling(left,right,tmp_path):
    from tests.companions.fixtures import context
    from tools.companions.retention import export_bundle,import_bundle
    policy=context().policy(engine.PROFILE);d,a=fx.case(policy)
    for ident,value in [('c1',left),('c2',right)]:next(e for e in d['entities'] if e['id']==ident).update(namespace='doi',identifier=value)
    env,artifacts,ctx=fx.bundle(d,a);result=evaluate_bundle(env,artifacts,ctx)
    diagnostic=result['components'][0]['diagnostics'][0]['diagnostic']
    assert diagnostic['pair_status']=='shared_declared_unit'
    assert not diagnostic['legacy']['equal_origin_key_warning']
    assert [e['identifier'] for e in diagnostic['inputs']['descriptor']['entities'] if e['role']=='data_unit']==[left,right]
    export_bundle(tmp_path/'export',codec.canonical(env),artifacts,ctx,required_profile=engine.PROFILE)
    wire,recovered,report=import_bundle(tmp_path/'export',ctx,required_profile=engine.PROFILE)
    assert wire==codec.canonical(env) and recovered==artifacts
    assert companion.verify_report(report,wire,recovered,ctx,required_profile=engine.PROFILE)


def test_namespace_fold_alternative_is_killed_by_the_refusal_pair():
    import types
    from tests.companions.fixtures import context
    policy=context().policy(engine.PROFILE);d,a=fx.case(policy)
    for entity in d['entities']:
        if entity['role']=='data_unit':entity.update(namespace='DOI',identifier='10.0000/SAME')
    refusal(lambda:engine.validate(d,a,policy),'doi_namespace')
    source=Path(engine.__file__).read_text()
    source=source.replace("if row['namespace'] != 'doi' and row['namespace'].casefold() == 'doi':",'if False:')
    source=source.replace("ident = entity['identifier'].casefold() if entity['namespace'] == 'doi' else entity['identifier']\n    return entity['kind'], entity['namespace'], ident", "namespace=entity['namespace'].casefold() if entity['namespace'].casefold()=='doi' else entity['namespace']\n    ident=entity['identifier'].casefold() if namespace=='doi' else entity['identifier']\n    return entity['kind'],namespace,ident")
    ns={'__name__':engine.__name__,'__package__':engine.__package__,'__file__':engine.__file__}
    exec(compile(source,'<nonadopted namespace-fold alternative>','exec'),ns)
    assert ns['diagnose'](d,a,'u1','u2',policy)['pair_status']=='shared_declared_unit'
    with pytest.raises(AssertionError,match='required refusal'):
        refusal(lambda:ns['validate'](d,a,policy),'doi_namespace')


@pytest.mark.parametrize('value',[1,True,Decimal('1.0'),'1'])
@pytest.mark.parametrize('member',['descriptor_version','entity_version','scope_endpoint','provenance_version'])
def test_explicit_text_members_do_not_coerce_numeric_or_boolean_aliases(value,member):
    env,artifacts,ctx=fx.bundle();descriptor=env['components'][0]['payload']['descriptor']
    if member=='descriptor_version':descriptor['version']=value
    elif member=='entity_version':descriptor['entities'][0]['version']=value
    elif member=='scope_endpoint':descriptor['uses'][0]['scope']['endpoint']=value
    else:descriptor['uses'][0]['provenance']['source_version']=value
    if type(value) is str:evaluate_bundle(env,artifacts,ctx)
    else:
        with pytest.raises(ContractError):evaluate_bundle(env,artifacts,ctx)


@pytest.mark.parametrize('value',[1,True,Decimal('1.0'),'1'])
def test_saved_boolean_signal_type_is_exact(value):
    from tests.companions.fixtures import context
    d,a=fx.case(context().policy(engine.PROFILE),'shared');env,artifacts,ctx=fx.bundle(d,a)
    result=evaluate_bundle(env,artifacts,ctx)
    result['components'][0]['diagnostics'][0]['diagnostic']['signals']['shared_known_identity']=value
    if value is True:assert companion.verify_report(codec.canonical(result),codec.canonical(env),artifacts,ctx,required_profile=engine.PROFILE)
    else:
        with pytest.raises(ContractError,match='STALE_DIAGNOSTIC'):
            companion.verify_report(codec.canonical(result),codec.canonical(env),artifacts,ctx,required_profile=engine.PROFILE)


@pytest.mark.parametrize('mutation',['logical','pointer','instance','kind','missing_use','missing_binding','raw_card','unregistered_provenance'])
def test_exact_actual_line_instance_and_registered_provenance_required(mutation):
    from tools.companions.bindings import make_binding
    env,artifacts,ctx=fx.bundle();component=env['components'][0];b=env['bindings'][0]
    if mutation=='missing_use':component['payload']['use_bindings'].pop()
    elif mutation=='missing_binding':component['binding_ids'].pop()
    elif mutation=='raw_card':artifacts['snapshot']+=b' '
    elif mutation=='unregistered_provenance':component['payload']['descriptor']['uses'][0]['provenance']['source_sha256']='sha256:'+'d'*64
    else:
        pointer='/added/layers/evidence/lines/1' if mutation=='pointer' else b['pointer']
        updated=make_binding(codec.parse(artifacts['snapshot']),'snapshot','value' if mutation=='kind' else 'record',pointer,
                             'evidence.lines[].risk_of_bias' if mutation=='logical' else b['logical_path'],
                             'another-instance' if mutation=='instance' else pointer)
        env['bindings'][0]=updated;component['binding_ids'][0]=updated['id'];component['payload']['use_bindings'][0]['binding']=updated['id']
    with pytest.raises(ContractError):evaluate_bundle(env,artifacts,ctx)


def test_original_cycle_and_scoped_alias_collapsed_cycle_refuse_in_common_component():
    from tests.companions.fixtures import context
    policy=context().policy(engine.PROFILE)
    for mode in ('direct','alias'):
        d,a=fx.case(policy)
        d['assertions']=[fx.assertion('a','derived_from','c1','c2'),
                         fx.assertion('b','derived_from' if mode=='direct' else 'same_unit','c2','c1')]
        env,artifacts,ctx=fx.bundle(d,a)
        with pytest.raises(ContractError,match='lineage_cycle'):evaluate_bundle(env,artifacts,ctx)


def test_scope_endpoint_does_not_match_or_fill_a_card_prediction_endpoint():
    from tests.companions.fixtures import context
    policy=context().policy(engine.PROFILE);d,a=fx.case(policy,'shared')
    doc=json.loads(a['snapshot']);doc['added']['layers']['predictions']=[{'endpoint':{'value':'toy endpoint','src':'invented'}}]
    a['snapshot']=fx.encode(doc);fx.bind(d,a,policy);d['uses'][1]['scope']['endpoint']=None
    env,artifacts,ctx=fx.bundle(d,a);r=evaluate_bundle(env,artifacts,ctx)['components'][0]
    diag=r['diagnostics'][0]['diagnostic']
    assert not diag['binding']['scope_equal_explicit'] and diag['coverage']['scope_unscorable']
    assert diag['pair_status'] not in ('shared_declared_unit','declared_disjoint_scoped')
    d['uses'][1]['scope']['endpoint']='toy endpoint'
    doc['added']['layers']['predictions'][0]['endpoint']['value']='entirely different card endpoint'
    a['snapshot']=fx.encode(doc);fx.bind(d,a,policy)
    env,artifacts,ctx=fx.bundle(d,a);diag=evaluate_bundle(env,artifacts,ctx)['components'][0]['diagnostics'][0]['diagnostic']
    assert diag['pair_status']=='shared_declared_unit'  # Declared use scope only; no card endpoint join.
    assert r['admitted_support_records']==r['admitted_acceptances']==0


def test_reference_only_provenance_is_explicit_incomplete_not_source_truth():
    env,artifacts,ctx=fx.bundle();record=env['artifacts'][-1]
    record.update(retention='reference_only',reason='Invented declaration is explicitly not retained')
    del artifacts[record['id']]
    result=evaluate_bundle(env,artifacts,ctx)
    assert result['retention']['status']=='INCOMPLETE'
    assert result['components'][0]['source_truth']=='ASSERTED_NOT_VERIFIED'
    with pytest.raises(ContractError,match='RETENTION_INCOMPLETE'):
        companion.evaluate(codec.canonical(env),artifacts,ctx,required_profile=engine.PROFILE,require_retention=True)


def test_common_schema_closes_descriptor_and_does_not_accept_version_bool():
    from jsonschema import Draft202012Validator
    schema=json.loads((Path(__file__).resolve().parents[2]/'schema/companion-envelope-1.schema.json').read_bytes())
    env,_,_=fx.bundle();assert not list(Draft202012Validator(schema).iter_errors(env))
    env['components'][0]['payload']['descriptor']['version']=True
    assert list(Draft202012Validator(schema).iter_errors(env))


def test_saved_conflict_fixture_roundtrips_common_registry_and_raw_assertions():
    from tests.companions.fixtures import context
    from tools.companions.retention import export_bundle,import_bundle
    p=Path(__file__).with_name('fixtures');ctx=context()
    wire=(p/'dependence-envelope-2.json').read_bytes()
    artifacts={'snapshot':(p/'dependence-snapshot.json').read_bytes(),
               'dependence-declarations':(p/'dependence-declarations.json').read_bytes()}
    saved=(p/'dependence-report-2.json').read_bytes()
    assert companion.verify_report(saved,wire,artifacts,ctx,required_profile=engine.PROFILE)
    component=codec.loads(saved)['components'][0];diag=component['diagnostics'][0]['diagnostic']
    assert diag['pair_status']=='conflicting' and len(diag['signals']['conflicts'])==2
    assert diag['assertions']==codec.loads(wire)['components'][0]['payload']['descriptor']['assertions']
    assert component['admitted_support_records']==component['admitted_acceptances']==0


def worker_read_guard(tmp_path,variant='current'):
    """Exercise the production allowlist and audit AST without executing worker I/O."""
    import ast
    import os
    from types import SimpleNamespace
    workspace=(tmp_path/'workspace').resolve()
    source=Path(__file__).with_name('dependence_seed_worker.py').read_text()
    predicate="any(p.is_relative_to(root) for root in allowed[:2]) and '__pycache__' in p.parts"
    assert source.count(predicate)==1
    if variant=='old':source=source.replace(predicate,"p.is_relative_to(ROOT) and '__pycache__' in p.parts")
    elif variant=='dropped':source=source.replace(predicate,'False')
    else:assert variant=='current'
    nodes=[n for n in ast.parse(source).body
           if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id in ('allowed','guards') for t in n.targets)
           or isinstance(n,ast.FunctionDef) and n.name=='audit']
    namespace={'ROOT':workspace,'Path':Path,'os':os,
               'sys':SimpleNamespace(prefix=str(workspace/'.venv'),base_prefix='/usr')}
    exec(compile(ast.Module(body=nodes,type_ignores=[]),'<worker guard AST>','exec'),namespace)
    # The predicate derives its roots from these same production allowlist entries.
    assert namespace['allowed'][:2]==[workspace/'tools',workspace/'tests/companions']
    return namespace


def guard_admits(namespace,path):
    try:namespace['audit']('open',(str(path),'rb',0))
    except RuntimeError as error:raise AssertionError('permitted runtime cache was refused') from error


def guard_refuses(namespace,path):
    try:namespace['audit']('open',(str(path),'rb',0))
    except RuntimeError:return
    raise AssertionError('required file refusal was lost')


def test_checkout_local_runtime_cache_is_admitted_by_the_existing_allowlist(tmp_path):
    ns=worker_read_guard(tmp_path)
    runtime=ns['ROOT']/'.venv/lib/python3.12/site-packages/jsonschema/__pycache__/__init__.pyc'
    guard_admits(ns,runtime)
    assert not any(ns['guards'].values())


@pytest.mark.parametrize('relative',['tools/__pycache__/codec.pyc','tests/companions/__pycache__/fixtures.pyc'])
def test_owned_code_cache_remains_refused(tmp_path,relative):
    ns=worker_read_guard(tmp_path);guard_refuses(ns,ns['ROOT']/relative)
    assert ns['guards']['file']==1


def test_path_outside_the_production_allowlist_remains_refused(tmp_path):
    ns=worker_read_guard(tmp_path);guard_refuses(ns,tmp_path/'outside/unlisted.pyc')
    assert ns['guards']['file']==1


def test_old_predicate_is_killed_by_checkout_local_runtime_cache_control(tmp_path):
    ns=worker_read_guard(tmp_path,'old')
    with pytest.raises(AssertionError,match='runtime cache was refused'):
        guard_admits(ns,ns['ROOT']/'.venv/lib/python3.12/site-packages/jsonschema/__pycache__/__init__.pyc')


@pytest.mark.parametrize('relative',['tools/__pycache__/codec.pyc','tests/companions/__pycache__/fixtures.pyc'])
def test_dropped_cache_check_is_killed_by_each_owned_root_control(tmp_path,relative):
    ns=worker_read_guard(tmp_path,'dropped')
    with pytest.raises(AssertionError,match='required file refusal'):
        guard_refuses(ns,ns['ROOT']/relative)
