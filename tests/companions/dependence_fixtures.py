"""Invented metadata snapshots only; no actual publication, cohort or evidence."""
import copy
import hashlib
import json


def encode(value):
    return json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode('utf-8')


def provenance(origin='added'):
    return {'declarer':'invented-declarer','version':'assertion-v1','reason':'Invented metadata exercise.',
            'locator':'invented-section','origin':origin,'source_sha256':'sha256:'+'c'*64,
            'source_version':'source-v1','raw_statement':'Invented supplied statement, not a verified quotation.',
            'status':'declared','uncertainty':'not_verified','assessed_by':'invented-assessor','assessed_at':'2030-01-01T00:00:00Z'}


def scope(**changes):
    out={'version':'v1','population':'toy population','unit':'participant','subset':'whole',
         'window':'toy window','endpoint':'toy endpoint'}
    out.update(changes)
    return out


def entity(ident,kind='cohort',identifier=None,namespace='toy',version='v1'):
    return {'id':ident,'role':'publication' if kind=='publication' else 'data_unit','kind':kind,
            'namespace':namespace,'identifier':identifier or ident,'version':version,'provenance':provenance()}


def assertion(ident,relation,left,right,extent=None,selected_scope=None):
    return {'id':ident,'relation':relation,'left':left,'right':right,'extent':extent,
            'scope':scope() if selected_scope is None else copy.deepcopy(selected_scope),'provenance':provenance()}


def use(ident,index,units,publication,origin_state='known',selected_scope=None):
    return {'id':ident,'artifact':'snapshot','pointer':'/added/layers/evidence/lines/'+str(index),
            'publications':[{'entity':publication,'role':'reports'}], 'origin_state':origin_state,
            'data_units':list(units),'scope':scope() if selected_scope is None else copy.deepcopy(selected_scope),
            'provenance':provenance()}


def snapshot():
    def line(label,key):
        return {'statement':'Invented line metadata.',
                'independence_group':{'value':label,'src':'invented-source','key':{'scheme':'doi','id':key}}}
    return {'kind':'invented_json_snapshot','content_hash':'sha256:'+'a'*64,
            'added':{'layers':{'evidence':{'lines':[line('group1','10.0000/toy-a'),line('group2','10.0000/toy-b')]}}},
            'note':'Invented software metadata, not a scientific card.'}


def bind(descriptor,artifacts,policy):
    descriptor['policy_sha256']='sha256:'+hashlib.sha256(encode(policy)).hexdigest()
    descriptor['artifacts']=[{'id':key,'sha256':'sha256:'+hashlib.sha256(value).hexdigest()} for key,value in artifacts.items()]
    return descriptor,artifacts


def case(policy,mode='distinct'):
    artifacts={'snapshot':encode(snapshot())}
    descriptor={'contract':policy['profile'],'version':'descriptor-v1','policy_sha256':'', 'artifacts':[],
                'entities':[entity('p1','publication'),entity('p2','publication'),entity('c1'),entity('c2')],
                'uses':[use('u1',0,['c1'],'p1'),use('u2',1,['c2'],'p2')],'assertions':[]}
    if mode=='shared':descriptor['uses'][1]['data_units']=['c1']
    elif mode=='unknown':
        for u in descriptor['uses']:u['data_units']=[];u['origin_state']='unknown'
    elif mode!='distinct':raise ValueError('unsupported invented fixture mode')
    return bind(descriptor,artifacts,policy)


def bundle(descriptor=None,artifacts=None,pairs=None):
    from tools.companions import codec,dependence
    from tools.companions.bindings import make_binding
    from tools.companions.envelope import artifact,new
    from tests.companions.fixtures import context
    ctx=context();policy=ctx.policy(dependence.PROFILE)
    if descriptor is None:descriptor,artifacts=case(policy)
    descriptor=copy.deepcopy(descriptor);artifacts=dict(artifacts)
    declaration=b'{"invented":"data-use identity, scope, provenance and relation declarations"}'
    declaration_id='dependence-declarations'
    for row in descriptor['entities']+descriptor['uses']+descriptor['assertions']:
        row['provenance']['source_sha256']=codec.raw_digest(declaration)
    raw_artifacts=dict(artifacts);raw_artifacts[declaration_id]=declaration
    records=[]
    for key,raw in artifacts.items():
        doc=codec.loads(raw);records.append(artifact(key,'card',raw,doc.get('standard_version')))
    records.append(artifact(declaration_id,'declaration',declaration))
    bindings=[];use_bindings=[]
    for use_record in descriptor['uses']:
        binding=make_binding(codec.parse(artifacts[use_record['artifact']]),use_record['artifact'],'record',use_record['pointer'],'evidence.lines[]',use_record['pointer'])
        bindings.append(binding);use_bindings.append({'use':use_record['id'],'binding':binding['id']})
    component={'id':'dependence','profile':dependence.PROFILE,'policy_id':policy['id'],
               'policy_sha256':ctx.policy_digest(dependence.PROFILE),'binding_ids':[b['id'] for b in bindings],
               'provenance':{'artifact':declaration_id,'selector':'/invented'},
               'payload':{'descriptor':descriptor,'use_bindings':use_bindings,
                          'pairs':[{'id':'pair','left':'u1','right':'u2'}] if pairs is None else pairs}}
    return new(ctx,records,bindings,[component]),raw_artifacts,ctx
