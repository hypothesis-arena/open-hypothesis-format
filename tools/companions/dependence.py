"""Bound data-use identities, scoped assertions and deterministic dependence diagnostics."""
import copy
import re

from .codec import canonical, digest, raw_digest as _bytes_digest, parse, loads, BYTE_CAP
from .errors import ContractError, exact, require, text

CONTRACT = 'ohf-data-dependence/1'
PROFILE = CONTRACT
POLICY_SHA256 = 'sha256:c9c3741ef9c9e79e7ae70b4fdad3390868f744bfd1da685667002898a403f01d'
MAX_BYTES = BYTE_CAP


def _json_artifact(data):
    document = parse(data)
    if type(document.value) is not dict:
        _fail('artifact_shape', 'snapshot root must be an object')
    return data.decode('utf-8'), document.value


def _order(value):
    """Total semantic-key order; raw assertion arrays are never sorted."""
    def json_key(v):
        return [json_key(x) for x in v] if type(v) is tuple else v
    return canonical(json_key(value)), repr(value)


def _fail(code, message):
    raise ContractError(code, detail=message)


def _shape(value, required, optional=()):
    if type(value) is not dict or not set(required) <= value.keys() or value.keys() - set(required) - set(optional):
        _fail('shape', 'missing or unsupported object members')


def _text(value):
    if type(value) is not str or not value.strip():
        _fail('text', 'a supplied nonblank string is required')


def _hash(value):
    if type(value) is not str or not re.fullmatch(r'sha256:[0-9a-f]{64}', value):
        _fail('identity', 'a SHA-256 identity is required')


def _policy(policy):
    if digest(policy) != POLICY_SHA256:
        _fail('policy', 'explicit exact policy selection required')


def _scope(value, policy):
    _shape(value, policy['scope_fields'])
    for item in value.values():
        if item is not None:
            _text(item)
    return all(item is not None and item.strip().casefold() not in policy['unknown_markers'] for item in value.values())


def _equal_scope(left, right, policy):
    return _scope(left, policy) and _scope(right, policy) and canonical(left) == canonical(right)


def _unit_scope(scope, units, policy):
    return bool(units) and _scope(scope,policy) and all(_known_version(e,policy) and e['version']==scope['version'] for e in units)


def _provenance(value):
    _shape(value, ('declarer','version','reason','locator','origin','source_sha256','source_version',
                   'raw_statement','status','uncertainty','assessed_by','assessed_at'))
    for key, item in value.items():
        _text(item)
    _hash(value['source_sha256'])
    if value['origin'] not in ('author','added'):
        _fail('origin', 'assertion origin must retain author or added')


def _known_version(entity, policy):
    value = entity['version']
    return value is not None and value.strip().casefold() not in policy['unknown_markers']


def _base(entity):
    ident = entity['identifier'].casefold() if entity['namespace'] == 'doi' else entity['identifier']
    return entity['kind'], entity['namespace'], ident


def _identity(entity, policy):
    return _base(entity) + (entity['version'],) if _known_version(entity, policy) else None


def _node(entity, policy):
    return _identity(entity, policy) or ('local_version_unknown', entity['id'])


def _line(doc, pointer):
    if type(pointer) is not str:
        _fail('pointer', 'selected pointer must be text')
    match = re.fullmatch(r'/added/layers/evidence/lines/(0|[1-9][0-9]*)', pointer)
    if match is None:
        _fail('unsupported_zone_path', 'only added evidence-line array members are selected')
    node = doc
    for member in ('added','layers','evidence','lines'):
        if type(node) is not dict or member not in node:
            _fail('selected_container', 'selected named container must be an object with its member')
        node = node[member]
    if type(node) is not list:
        _fail('selected_container', 'evidence.lines must be an array')
    token = match[1]
    if len(token) > 5 or int(token) >= len(node):
        _fail('pointer', 'selected array index unresolved')
    line = node[int(token)]
    if type(line) is not dict:
        _fail('selected_container', 'selected evidence line must be an object')
    return line


def _legacy(line):
    raw = line.get('independence_group')
    key = raw.get('key') if type(raw) is dict else None
    parsed = None
    if type(key) is dict and set(key) == {'scheme','id'} and type(key['scheme']) is str and type(key['id']) is str:
        if key['scheme'] in ('doi','pmid','pmcid','registry','accession') and key['id'].strip():
            parsed = (key['scheme'], key['id'].lower() if key['scheme']=='doi' else key['id'])
    return {'raw': copy.deepcopy(raw), 'parsed_key': parsed, 'assessment': 'legacy_supplied_not_reinterpreted'}


def _lineage(nodes, edges, depth):
    adjacent = {node: set() for node in sorted(nodes,key=_order)}
    for left, right in edges:
        adjacent[left].add(right)
    incoming = {node: 0 for node in sorted(nodes,key=_order)}
    for parents in adjacent.values():
        for parent in sorted(parents,key=_order):incoming[parent] += 1
    ready = sorted((n for n in nodes if incoming[n]==0),key=_order)
    order = []
    while ready:
        ready.sort(key=_order)
        node=ready.pop();order.append(node)
        for parent in sorted(adjacent[node],key=_order):
            incoming[parent] -= 1
            if incoming[parent]==0:ready.append(parent)
    if len(order)!=len(nodes):
        _fail('lineage_cycle', 'derived_from cycle makes the descriptor unscorable')
    ancestors,heights={},{}
    for node in reversed(order):
        collected,height={node},0
        for parent in sorted(adjacent[node],key=_order):
            collected.update(ancestors[parent]);height=max(height,1+heights[parent])
        if height>depth:_fail('lineage_depth', 'lineage traversal exceeds selected depth')
        ancestors[node]=collected;heights[node]=height
    return ancestors


def _components(entities, assertions, scope, policy):
    nodes = {_node(e,policy) for e in entities.values()}
    adjacent = {node: set() for node in sorted(nodes,key=_order)}
    if scope is not None and _scope(scope,policy):
        for row in assertions:
            if row['relation'] != 'same_unit' or not _equal_scope(row['scope'],scope,policy):
                continue
            left,right = entities[row['left']],entities[row['right']]
            if not (_known_version(left,policy) and _known_version(right,policy)):
                continue
            if not (left['version']==scope['version']==right['version']):
                continue
            a,b=_node(left,policy),_node(right,policy);adjacent[a].add(b);adjacent[b].add(a)
    roots = {}
    for node in sorted(nodes,key=_order):
        if node in roots:
            continue
        seen, pending = set(), [node]
        while pending:
            item=pending.pop()
            if item in seen:
                continue
            seen.add(item);pending.extend(sorted(adjacent[item]-seen,key=_order))
        root=min(seen,key=_order)
        roots.update({item:root for item in sorted(seen,key=_order)})
    return roots


def _validate(descriptor, artifacts, policy):
    _policy(policy);canonical(descriptor)
    _shape(descriptor, ('contract','version','policy_sha256','artifacts','entities','uses','assertions'))
    if descriptor['contract'] != CONTRACT or descriptor['policy_sha256'] != POLICY_SHA256:
        _fail('selection', 'contract and policy selection differ')
    _text(descriptor['version'])
    for name in ('artifacts','entities','uses','assertions'):
        if type(descriptor[name]) is not list or len(descriptor[name]) > policy['bounds'][name]:
            _fail('container_bound', 'selected array type or size bound violated: '+name)
    if type(artifacts) is not dict or any(type(k) is not str or type(v) is not bytes for k,v in artifacts.items()):
        _fail('artifact_domain', 'artifact map must have text keys and immutable bytes')
    if len(artifacts) > policy['bounds']['artifacts'] or sum({_bytes_digest(v):len(v) for v in artifacts.values()}.values()) > MAX_BYTES:
        _fail('artifact_domain', 'aggregate retained artifact bytes exceed domain')
    bindings,documents,texts = {},{},{}
    for row in descriptor['artifacts']:
        _shape(row,('id','sha256'));_text(row['id']);_hash(row['sha256'])
        ident=row['id']
        if ident in bindings or ident not in artifacts:
            _fail('artifact_identity', 'duplicate or missing artifact binding')
        if _bytes_digest(artifacts[ident]) != row['sha256']:
            _fail('artifact_identity', 'actual artifact bytes differ from binding')
        texts[ident],documents[ident]=_json_artifact(artifacts[ident]);bindings[ident]=row
    if set(artifacts) != set(bindings):
        _fail('artifact_identity', 'extra artifact input not silently ignored')
    entities={}
    for row in descriptor['entities']:
        _shape(row,('id','role','kind','namespace','identifier','version','provenance'))
        for key in ('id','role','kind','namespace','identifier'):_text(row[key])
        if row['namespace'].strip().casefold() in policy['unknown_markers'] or row['identifier'].strip().casefold() in policy['unknown_markers']:
            _fail('entity_identity', 'unknown origin belongs in the origin state, not a matching identifier')
        if row['namespace'] != 'doi' and row['namespace'].casefold() == 'doi':
            _fail('doi_namespace', 'namespace case variants refuse; select exact doi')
        if row['id'] in entities:
            _fail('entity_identity', 'duplicate local entity id')
        if not (row['role']=='publication' and row['kind']=='publication' or row['role']=='data_unit' and row['kind'] in policy['data_unit_kinds']):
            _fail('entity_kind', 'unsupported explicit entity role/kind')
        if row['version'] is not None:_text(row['version'])
        _provenance(row['provenance']);entities[row['id']]=row
    uses,legacy={},{}
    selected_bindings=set()
    for row in descriptor['uses']:
        _shape(row,('id','artifact','pointer','publications','origin_state','data_units','scope','provenance'))
        for key in ('id','artifact','pointer','origin_state'):_text(row[key])
        if row['id'] in uses or row['artifact'] not in documents:
            _fail('use_identity', 'duplicate use or missing artifact')
        binding=(bindings[row['artifact']]['sha256'],row['pointer'])
        if binding in selected_bindings:_fail('use_identity', 'one exact line binding cannot acquire ambiguous use ids')
        selected_bindings.add(binding)
        selected=_line(documents[row['artifact']],row['pointer']);legacy[row['id']]=_legacy(selected)
        if type(row['publications']) is not list or type(row['data_units']) is not list:
            _fail('selected_container', 'publication and origin inventory must be arrays')
        if len(row['publications']) > len(entities) or len(row['data_units']) > len(entities):
            _fail('inventory_bound', 'inventory exceeds entity domain')
        if row['origin_state'] not in policy['origin_states']:
            _fail('origin_state', 'known/partial/unknown required')
        if row['origin_state']=='known' and not row['data_units'] or row['origin_state']=='unknown' and row['data_units']:
            _fail('origin_state', 'known needs supplied origins; unknown cannot hide a populated inventory')
        data_seen=set();pub_seen=set()
        for ref in row['data_units']:
            _text(ref)
            if ref in data_seen or ref not in entities or entities[ref]['role']!='data_unit':
                _fail('origin_identity', 'data unit missing, duplicated or wrongly typed')
            data_seen.add(ref)
        for ref in row['publications']:
            _shape(ref,('entity','role'));_text(ref['entity']);_text(ref['role'])
            if ref['entity'] not in entities or entities[ref['entity']]['role']!='publication' or ref['role'] not in ('reports','cites'):
                _fail('publication_identity', 'publication role/ref unsupported')
            token=(ref['entity'],ref['role'])
            if token in pub_seen:_fail('publication_identity', 'duplicate publication use')
            pub_seen.add(token)
        _scope(row['scope'],policy);_provenance(row['provenance']);uses[row['id']]=row
    assertion_ids=set();edges=[]
    for row in descriptor['assertions']:
        _shape(row,('id','relation','left','right','scope','extent','provenance'))
        for key in ('id','relation','left','right'):_text(row[key])
        if row['id'] in assertion_ids or row['relation'] not in policy['relations']:
            _fail('assertion_identity', 'duplicate id or unsupported relation')
        assertion_ids.add(row['id']);_scope(row['scope'],policy);_provenance(row['provenance'])
        kind=row['relation']
        if kind=='overlap':
            if type(row['extent']) is not str or row['extent'] not in ('full','partial','unknown'):_fail('extent', 'overlap extent required')
        elif row['extent'] is not None:_fail('extent', 'extent belongs only to overlap')
        if kind=='repeated_use':
            if row['left'] not in uses or row['right'] not in uses or row['left']==row['right']:
                _fail('repeated_use', 'two different resolved data uses required')
            left={_node(entities[x],policy) for x in uses[row['left']]['data_units']}
            right={_node(entities[x],policy) for x in uses[row['right']]['data_units']}
            if not left.intersection(right):_fail('repeated_use', 'uses do not share one identical declared data unit')
        else:
            if row['left'] not in entities or row['right'] not in entities:_fail('assertion_target', 'unresolved entity')
            left,right=entities[row['left']],entities[row['right']]
            if kind=='same_unit':
                if left['role']!=right['role'] or left['kind']!=right['kind']:_fail('cross_kind_alias', 'same_unit is within one explicit kind only')
            elif left['role']!='data_unit' or right['role']!='data_unit':_fail('assertion_target', 'data relation endpoints must be data units')
            if kind=='derived_from':edges.append((_node(left,policy),_node(right,policy)))
    nodes={_node(e,policy) for e in entities.values() if e['role']=='data_unit'}
    ancestors=_lineage(nodes,edges,policy['bounds']['depth'])
    scopes={canonical(a['scope']) for a in descriptor['assertions'] if a['relation']=='same_unit' and _scope(a['scope'],policy)}
    for encoded in sorted(scopes):
        scope=loads(encoded);roots=_components(entities,descriptor['assertions'],scope,policy)
        scoped_edges=[(roots[_node(entities[a['left']],policy)],roots[_node(entities[a['right']],policy)]) for a in descriptor['assertions'] if a['relation']=='derived_from' and _equal_scope(a['scope'],scope,policy)]
        _lineage({roots[x] for x in nodes},scoped_edges,policy['bounds']['depth'])
    return {'entities':entities,'uses':uses,'legacy':legacy,'texts':texts,'documents':documents,'ancestors':ancestors}


def _finish(core):
    core['report_id']=digest(core)
    canonical(core)
    return core


def validate(descriptor, artifacts, policy):
    """Check the bounded descriptor, exact bindings and declared lineage only."""
    _validate(descriptor,artifacts,policy)
    return True


def diagnose(descriptor, artifacts, left_use, right_use, policy):
    state=_validate(descriptor,artifacts,policy)
    _text(left_use);_text(right_use)
    if left_use not in state['uses'] or right_use not in state['uses']:_fail('use_identity', 'pair targets unresolved')
    entities=state['entities'];left=state['uses'][left_use];right=state['uses'][right_use]
    equal_scope=(_equal_scope(left['scope'],right['scope'],policy)
                 and _unit_scope(left['scope'],[entities[x] for x in left['data_units']],policy)
                 and _unit_scope(right['scope'],[entities[x] for x in right['data_units']],policy))
    roots=_components(entities,descriptor['assertions'],left['scope'] if equal_scope else None,policy)
    pairs=[(entities[a],entities[b]) for a in left['data_units'] for b in right['data_units']]
    shared=any(_identity(a,policy) is not None and _identity(a,policy)==_identity(b,policy) for a,b in pairs)
    aliased=any(_known_version(a,policy) and _known_version(b,policy) and roots[_node(a,policy)]==roots[_node(b,policy)] for a,b in pairs)
    version_unknown=any(_base(a)==_base(b) and not (_known_version(a,policy) and _known_version(b,policy)) for a,b in pairs)
    ancestry=any({roots[x] for x in state['ancestors'][_node(a,policy)]}.intersection({roots[x] for x in state['ancestors'][_node(b,policy)]}) for a,b in pairs)
    def pair_key(a,b):return tuple(sorted((roots[_node(a,policy)],roots[_node(b,policy)]),key=_order))
    relevant={pair_key(a,b) for a,b in pairs if _known_version(a,policy) and _known_version(b,policy)}
    buckets={key:{'overlap':set(),'disjoint':False,'assertions':[]} for key in sorted(relevant,key=_order)}
    applied=[];inactive=[]
    for row in descriptor['assertions']:
        relation=row['relation']
        scoped=equal_scope and _equal_scope(row['scope'],left['scope'],policy)
        if relation in ('overlap','disjoint'):
            a,b=entities[row['left']],entities[row['right']]
            key=pair_key(a,b)
            if scoped and _known_version(a,policy) and _known_version(b,policy) and key in buckets:
                buckets[key]['assertions'].append(row['id']);applied.append(row['id'])
                if relation=='overlap':buckets[key]['overlap'].add(row['extent'])
                else:buckets[key]['disjoint']=True
            else:inactive.append(row['id'])
        elif relation=='repeated_use':
            if scoped and shared and {row['left'],row['right']}=={left_use,right_use}:applied.append(row['id'])
            else:inactive.append(row['id'])
        elif relation=='same_unit':
            a,b=entities[row['left']],entities[row['right']]
            if scoped and _known_version(a,policy) and _known_version(b,policy) and a['version']==row['scope']['version']==b['version']:applied.append(row['id'])
            else:inactive.append(row['id'])
    conflicts=[];extents=set()
    for key,bucket in buckets.items():
        extents.update(bucket['overlap'])
        if len(bucket['overlap']-{'unknown'})>1 or bucket['disjoint'] and (bucket['overlap'] or key[0]==key[1]):
            conflicts.append({'entity_pair':repr(key),'assertions':list(bucket['assertions']),'reason':'incompatible_same_scoped_pair'})
    complete=left['origin_state']=='known' and right['origin_state']=='known'
    known_pairs=bool(pairs) and all(_known_version(a,policy) and _known_version(b,policy) for a,b in pairs)
    disjoint=equal_scope and complete and known_pairs and all(buckets[pair_key(a,b)]['disjoint'] for a,b in pairs)
    if conflicts:status='conflicting'
    elif shared and equal_scope:status='shared_declared_unit'
    elif aliased and equal_scope:status='alias_shared'
    elif version_unknown:status='potential_same_unit_version_unknown'
    elif extents:
        known_extents=extents-{'unknown'}
        extent=next(iter(known_extents)) if complete and len(pairs)==1 and len(known_extents)==1 else 'unknown'
        status='declared_overlap_'+extent
    elif disjoint:status='declared_disjoint_scoped'
    elif ancestry:status='shared_ancestor_potential'
    else:status='no_basis_unknown'
    if status not in policy['pair_statuses']:_fail('policy', 'unsupported diagnostic status')
    lg,rg=state['legacy'][left_use],state['legacy'][right_use]
    legacy_warning=lg['parsed_key'] is not None and lg['parsed_key']==rg['parsed_key']
    core={'contract':CONTRACT,'status':'DIAGNOSTIC','pair_status':status,
          'inputs':{'descriptor':copy.deepcopy(descriptor),
                    'left_use':left_use,'right_use':right_use,'policy_sha256':POLICY_SHA256},
          'binding':{'scope_equal_explicit':equal_scope,'artifact_identities':copy.deepcopy(descriptor['artifacts']),
                     'left_line':copy.deepcopy(_line(state['documents'][left['artifact']],left['pointer'])),
                     'right_line':copy.deepcopy(_line(state['documents'][right['artifact']],right['pointer']))},
          'signals':{'shared_known_identity':shared,'scoped_alias':aliased and equal_scope,'version_unknown_potential':version_unknown,
                     'shared_lineage_potential':ancestry,'supplied_overlap_extents':sorted(extents),'conflicts':conflicts},
          'coverage':{'left':left['origin_state'],'right':right['origin_state'],'scope_unscorable':not equal_scope},
          'assertions':copy.deepcopy(descriptor['assertions']),'applied_assertion_ids':applied,'inactive_symmetric_assertion_ids':inactive,
          'lineage_assertion_ids':[a['id'] for a in descriptor['assertions'] if a['relation']=='derived_from'],
          'legacy':{'left':copy.deepcopy(lg['raw']),'right':copy.deepcopy(rg['raw']),'equal_origin_key_warning':legacy_warning,
                    'assessment':'legacy_only_not_cohort_identity'},
          'source_truth':'not_verified','scientific_independence':'not_assessed','canonical_card_validation':'not_performed'}
    return _finish(core)


def verify_diagnostic(report, descriptor, artifacts, left_use, right_use, policy):
    if canonical(report)!=canonical(diagnose(descriptor,artifacts,left_use,right_use,policy)):
        _fail('stale_diagnostic', 'diagnostic differs from exact recomputation')
    return True


def source_bytes(report, artifact_id, policy, artifacts):
    """Recover actual supplied retained bytes after exact diagnostic recomputation."""
    canonical(report)
    if type(report) is not dict or 'inputs' not in report:
        _fail('report_input', 'retained input references required')
    _shape(report['inputs'],('descriptor','left_use','right_use','policy_sha256'))
    inputs=report['inputs']
    verify_diagnostic(report,inputs['descriptor'],artifacts,inputs['left_use'],inputs['right_use'],policy)
    _text(artifact_id)
    if type(artifacts) is not dict or artifact_id not in artifacts:
        _fail('artifact_identity', 'actual retained artifact unresolved')
    return artifacts[artifact_id]


def evaluate(component, documents, bindings, artifacts, artifact_bytes, context):
    payload=component['payload']
    exact(payload,'descriptor use_bindings pairs')
    descriptor=payload['descriptor']
    exact(descriptor,'contract version policy_sha256 artifacts entities uses assertions')
    require(type(descriptor['artifacts']) is list and type(descriptor['uses']) is list,
            'COMPANION_DATA_DEPENDENCE')
    selected={}
    for row in descriptor['artifacts']:
        exact(row,'id sha256')
        require(text(row['id']) and row['id'] in documents and row['id'] not in selected,
                'COMPANION_ARTIFACT_REQUIRED')
        require(row['sha256']==artifacts[row['id']]['sha256'],'COMPANION_ARTIFACT')
        selected[row['id']]=artifact_bytes[row['id']]
    policy=context.policy(PROFILE)
    validate(descriptor,selected,policy)
    require(type(payload['use_bindings']) is list and len(payload['use_bindings'])<=128,
            'COMPANION_BINDING')
    uses={u['id']:u for u in descriptor['uses']}
    mapped,claimed=set(),set()
    for row in payload['use_bindings']:
        exact(row,'use binding')
        require(type(row['use']) is str and row['use'] in uses and row['use'] not in mapped
                and type(row['binding']) is str and row['binding'] in bindings,'COMPANION_BINDING')
        use,b=uses[row['use']],bindings[row['binding']]
        require(b['kind']=='record' and b['artifact']==use['artifact']
                and b['pointer']==use['pointer'] and b['instance']==use['pointer']
                and b['logical_path']=='evidence.lines[]','COMPANION_BINDING',detail='exact selected evidence-line instance required')
        mapped.add(row['use']);claimed.add(row['binding'])
    require(mapped==set(uses) and claimed==set(component['binding_ids']), 'COMPANION_BINDING')
    provenance_hashes={a['sha256'] for a in artifacts.values()}
    for row in descriptor['entities']+descriptor['uses']+descriptor['assertions']:
        require(row['provenance']['source_sha256'] in provenance_hashes,'COMPANION_PROVENANCE',
                detail='provenance must reference a registered immutable artifact')
    require(type(payload['pairs']) is list and len(payload['pairs'])<=512,'COMPANION_DATA_DEPENDENCE')
    diagnostics,ids=[],set()
    for row in payload['pairs']:
        exact(row,'id left right')
        require(text(row['id']) and row['id'] not in ids,'COMPANION_DATA_DEPENDENCE')
        ids.add(row['id'])
        diagnostics.append({'id':row['id'],'diagnostic':diagnose(descriptor,selected,row['left'],row['right'],policy)})
    shapes=[]
    for ident in sorted(selected,key=_order):
        errors=context.shape_errors(documents[ident].value)
        shapes.append({'artifact':ident,'schema_valid':not errors,'errors':errors})
    return {'id':component['id'],'profile':PROFILE,'policy_id':component['policy_id'],
            'policy_sha256':component['policy_sha256'],'structural_shape':shapes,'diagnostics':diagnostics,
            'source_truth':'ASSERTED_NOT_VERIFIED','scientific_independence':'NOT_ASSESSED',
            'admitted_support_records':0,'admitted_acceptances':0,'resource_admission':'NOT_EVALUATED'}
