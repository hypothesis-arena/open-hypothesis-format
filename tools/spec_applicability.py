"""Concrete, property-checked reader-facing applicability of serialized fields."""
import json
import re


def encoded(value):
    return json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':'))


def child(parent,member):
    return member if parent=='$' else parent+'.'+member


def within(path,parent):
    return path==parent or parent=='$' or path.startswith((parent+'.',parent+'[]',parent+'{}'))


def guard(inventory,context):
    conditions=[]
    for key,branch in context.conditions:
        item=inventory.conditions[key]
        conditions.append({'at':item['instance'],'predicate':item['predicate'],'branch':branch})
    choices=[]
    for location,operator,index,scope in context.branches:
        if operator=='allOf':continue
        key=location+'@'+scope+'/'+operator+('/'+str(index) if operator!='contains' else '')
        node=inventory.branches[key]['node']
        # The enclosing form is named concretely; its complete representation is
        # already bound in the field/type contract rather than repeated here.
        summary={k:node[k] for k in ['type','const','enum','required','$ref'] if isinstance(node,dict) and k in node}
        if isinstance(node,dict) and 'properties' in node:
            summary['selectors']={k:{n:v[n] for n in ['const','enum'] if n in v}
                                  for k,v in node['properties'].items() if isinstance(v,dict) and any(n in v for n in ['const','enum'])}
        choices.append({'at':scope,'operator':operator,'option':index,'form':summary})
    return {'conditions':conditions,'choices':choices,
            'dependencies':[{'at':scope,'member':member} for _,scope,member in context.dependencies]}


def formats(inventory,context):
    result=list(context.allowed_versions or inventory.versions or ['unspecified'])
    for item in guard(inventory,context)['conditions']:
        if item['at']!='$' or item['branch']!='then' or not isinstance(item['predicate'],dict):continue
        value=item['predicate'].get('properties',{}).get('standard_version',{})
        if 'const' in value:result=[v for v in result if v==value['const']]
        if 'enum' in value:result=[v for v in result if v in value['enum']]
    return result


def format_only(inventory,context):
    return (not context.dependencies and all(op=='allOf' for _,op,_,_ in context.branches)
            and all(inventory.conditions[k]['instance']=='$'
                    and inventory.is_version_predicate(inventory.conditions[k]['predicate'])
                    for k,_ in context.conditions))


def forbidden_members(node):
    """Only single-member presence predicates prove absence, never conjunctions."""
    if not isinstance(node,dict):return []
    if set(node)=={'required'} and len(node['required'])==1:return node['required']
    if set(node)=={'anyOf'}:
        members=[forbidden_members(v) for v in node['anyOf']]
        if all(members):return sorted({member for group in members for member in group})
    return []


def rule(inventory,row):
    return {'formats':formats(inventory,row['context']),**guard(inventory,row['context'])}


def unique(rows):
    return [value for _,value in sorted({encoded(v):v for v in rows}.items())]


def applicability_paths(inventory):
    paths={}
    parents={}
    for row in inventory.requirements:
        paths.setdefault(row['key'],set()).add(row['path'])
        parents[row['path']]=list(row['context'].parents)
    for use in inventory.reference_uses:
        ref=use['ref'];key='type:'+('root' if ref=='#' else ref[2:])
        paths.setdefault(key,set()).add(use['path'])
        parents.setdefault(use['path'],[p for p in use['context'].parents if p!=use['path']])
    paths['type:card']={'$'};parents['$']=[]
    concrete={p for key,values in paths.items() if key.startswith('record:') for p in values}
    instances={item['path']:item for item in inventory.instances}
    for raw_path in sorted(inventory.wrapper_paths):
        path='.'.join(raw_path).replace('.[]','[]').replace('.{}','{}') or '$'
        if path not in concrete:
            paths['use:'+path]={path};concrete.add(path)
            parents[path]=[p for p in instances[path]['context'].parents if p!=path]
    for use in sorted(inventory.reference_uses,key=lambda item:(len(item['path']),item['path'])):
        path=use['path']
        if path!='$' and not any(within(path,parent) for parent in concrete):
            paths['use:'+path]={path};concrete.add(path)
            parents[path]=[p for p in use['context'].parents if p!=path]
    return paths,parents


def build_applicability(inventory):
    requirements={}
    for row in inventory.requirements:requirements.setdefault(row['path'],[]).append(row)
    paths,parents=applicability_paths(inventory)
    instances={}
    lineages={}
    for item in inventory.instances:
        instances.setdefault(item['path'],[]).append(item)
        lineages[item['path']]=[p for p in item['context'].parents if p!=item['path']]
    lineages.update(parents)
    availability={}

    def available(path):
        if path in availability:return availability[path]
        result=list(inventory.versions or ['unspecified'])
        for item in inventory.prohibitions:
            if not format_only(inventory,item['context']):continue
            for name in forbidden_members(item['node']):
                if within(path,child(item['path'],name)):
                    result=[v for v in result if v not in formats(inventory,item['context'])]
        for prefix in dict.fromkeys(['$']+lineages.get(path,[])):
            if path==prefix:continue
            items=instances.get(prefix,[])
            suffix=path[len(prefix):] if prefix!='$' else '.'+path
            needed='array' if suffix.startswith('[]') else 'object'
            for item in items:
                node=item['node']
                if not format_only(inventory,item['context']):continue
                kind=node.get('type') if isinstance(node,dict) else None
                kinds=kind if isinstance(kind,list) else [kind]
                if node is False or (kind is not None and needed not in kinds):
                    result=[v for v in result if v not in formats(inventory,item['context'])]
        availability[path]=result
        return result

    def presence(path):
        if path.endswith('[]'):return {'kind':'array_item','rules':[]}
        if path.endswith('{}'):return {'kind':'map_value','rules':[]}
        rules=[]
        for row in requirements.get(path,[]):
            item=rule(inventory,row)
            item['formats']=[v for v in item['formats'] if v in available(path)]
            if item['formats']:rules.append(item)
        rules=unique(rules)
        return {'kind':'required_by_forms' if rules else 'optional','rules':rules}

    facts={}
    for path in sorted(set().union(*paths.values())):
        chain=[{'path':'$','presence':{'kind':'root','rules':[]},'formats':list(inventory.versions or ['unspecified'])}]
        for parent in parents[path]:
            chain.append({'path':parent,'presence':presence(parent),'formats':available(parent)})
        prohibitions=[]
        for item in inventory.prohibitions:
            members=forbidden_members(item['node'])
            relevant=(path==item['path'] or (within(path,item['path']) and
                      (not members or any(within(path,child(item['path'],m)) for m in members)))
                      )
            if relevant:prohibitions.append({'at':item['path'],'predicate':item['node'],**rule(inventory,item)})
        facts[path]={'formats':available(path),'containment':chain,
                     'requiredness':presence(path) if path!='$' else {'kind':'root','rules':[]},
                     'prohibitions':unique(prohibitions)}
    return facts,{key:sorted(value) for key,value in paths.items()}


def predicate_text(node,scope):
    """Reader wording for the actual predicate, including missing-key semantics."""
    if isinstance(node,bool):return 'always matches' if node else 'never matches'
    parts=[]
    if 'required' in node:parts.append('has '+', '.join('`'+child(scope,k)+'`' for k in node['required']))
    for key,value in sorted(node.get('properties',{}).items()):
        where=child(scope,key)
        parts.append('if `'+where+'` is present, it '+predicate_text(value,where))
    if 'const' in node:parts.append('equals `'+encoded(node['const'])+'`')
    if 'enum' in node:parts.append('is one of '+', '.join('`'+encoded(v)+'`' for v in node['enum']))
    if 'type' in node:parts.append('has JSON type `'+encoded(node['type'])+'`')
    for keyword,word in [('allOf','all'),('anyOf','at least one'),('oneOf','exactly one')]:
        if keyword in node:parts.append('matches '+word+' of ['+'; '.join(predicate_text(v,scope) for v in node[keyword])+']')
    if 'not' in node:parts.append('does not match ['+predicate_text(node['not'],scope)+']')
    if '$ref' in node:parts.append('matches the referenced form `'+node['$ref']+'`')
    if 'items' in node:parts.append('has every supplied item matching ['+predicate_text(node['items'],scope+'[]')+']')
    if 'contains' in node:parts.append('has at least one item matching ['+predicate_text(node['contains'],scope+'[]')+']')
    if 'if' in node:
        condition=predicate_text(node['if'],scope)
        if 'then' in node:parts.append('when ['+condition+'], it '+predicate_text(node['then'],scope))
        if 'else' in node:parts.append('when ['+condition+'] is false, it '+predicate_text(node['else'],scope))
    for trigger,members in sorted(node.get('dependentRequired',{}).items()):
        parts.append('when `'+child(scope,trigger)+'` exists, has '+', '.join('`'+child(scope,m)+'`' for m in members))
    if 'additionalProperties' in node:
        parts.append('has additional properties matching ['+predicate_text(node['additionalProperties'],scope+'{}')+']')
    if 'propertyNames' in node:parts.append('has property names matching ['+predicate_text(node['propertyNames'],scope+'{name}')+']')
    for keyword in ['pattern','format','minimum','maximum','exclusiveMinimum','exclusiveMaximum','minLength','maxLength','minItems','maxItems','minProperties','maxProperties','uniqueItems']:
        if keyword in node:parts.append('satisfies '+keyword+' `'+encoded(node[keyword])+'`')
    if 'selectors' in node:
        for member,value in sorted(node['selectors'].items()):
            parts.append('selects `'+child(scope,member)+'` that '+predicate_text(value,child(scope,member)))
    return ' and '.join(parts) if parts else 'matches the unrestricted form'


def rule_text(item):
    parts=[]
    for condition in item['conditions']:
        parts.append(('when' if condition['branch']=='then' else 'when it is false that')+' ['+
                     predicate_text(condition['predicate'],condition['at'])+']')
    for dependency in item['dependencies']:
        parts.append('when `'+child(dependency['at'],dependency['member'])+'` exists')
    for choice in item['choices']:
        name=('a matching array item' if choice['operator']=='contains' else 'option '+str(choice['option']+1))
        form=choice['form']
        description=('which '+predicate_text(form,choice['at']) if form else
                     'with its complete constraints in the enclosing representation alternative')
        parts.append('in '+choice['operator']+' '+name+' at `'+choice['at']+'`, '+description)
    return '; '.join(parts) or 'without an additional condition'


def format_text(values):
    numbers=[re.fullmatch(r'(\d+)\.(\d+)',v) for v in values]
    if len(values)>2 and all(numbers):
        majors=[int(m[1]) for m in numbers];minors=[int(m[2]) for m in numbers]
        if len(set(majors))==1 and minors==list(range(minors[0],minors[0]+len(minors))):
            return '`'+values[0]+'–'+values[-1]+'`'
    return ', '.join('`'+v+'`' for v in values) if values else 'none (this path is prohibited by the declared formats)'


def presence_text(path,value):
    kind=value['kind']
    if kind=='root':return '`$` is the required card object'
    if kind=='array_item':return '`'+path+'` is each supplied array item; cardinality follows its array representation'
    if kind=='map_value':return '`'+path+'` is each supplied map value'
    if kind=='optional':return '`'+path+'` is optional in its containing object'
    return '`'+path+'` is required in its containing object in '+ ' OR '.join(
        'formats '+format_text(item['formats'])+' '+rule_text(item) for item in value['rules'])


def concise_presence(path,value,active_formats):
    if value['kind']=='required_by_forms':
        unconditional=set()
        for item in value['rules']:
            if not item['conditions'] and not item['choices'] and not item['dependencies']:
                unconditional.update(item['formats'])
        if set(active_formats)<=unconditional:return '`'+path+'` is required in its containing object'
    return presence_text(path,value)


def properties_text(path,fact,role):
    containment='; then '.join(concise_presence(item['path'],item['presence'],fact['formats']) for item in fact['containment'])
    requiredness=concise_presence(path,fact['requiredness'],fact['formats'])
    if '.layers.' in path:
        parts=[];parent='$'
        for item in fact['containment']:
            current=item['path'];text=concise_presence(current,item['presence'],fact['formats'])
            label=current if parent=='$' else current[len(parent):].removeprefix('.')
            if current=='$':parts.append('`$` (required card)')
            elif item['presence']['kind']=='array_item':parts.append('`[]` (each supplied array item)')
            elif item['presence']['kind']=='map_value':parts.append('`{}` (each supplied map value)')
            else:parts.append(text.replace('`'+current+'`','`'+label+'`',1).replace(' in its containing object','',1))
            parent=current
        containment=' → '.join(parts)
        requiredness=requiredness.replace('`'+path+'`','`'+path.rsplit('.',1)[-1]+'`',1)
        if fact['requiredness']['kind']=='optional':requiredness='Optional in the containing object'
        elif requiredness.endswith(' is required in its containing object'):requiredness='Required in the containing object'
    if role=='type':requiredness='This type supplies the representation at this path; '+requiredness
    prohibitions='; '.join('In formats '+format_text(item['formats'])+', at `'+item['at']+'`, refuse ['+
                          predicate_text(item['predicate'],item['at'])+'] '+rule_text(item) for item in fact['prohibitions'])
    return {'Formats':format_text(fact['formats']), 'Containment':containment,
            'Requiredness':requiredness,'Prohibitions':prohibitions or 'None additional at this path'}


def render_applicability(paths,facts,role):
    lines=[]
    for path in paths:
        lines.append('For `'+path+'`:')
        lines.extend('- '+key+': '+value+'.' for key,value in properties_text(path,facts[path],role).items())
    return '\n'.join(lines)


def check_applicability(inventory,entries,retained,Gap,shape):
    facts,paths=build_applicability(inventory)
    if not isinstance(retained,dict) or set(retained)!=set(facts):raise Gap('APPLICABILITY_PATH_SET_CHANGED')
    for path,value in facts.items():
        old=retained[path]
        if not isinstance(old,dict) or old.keys()!=value.keys():raise Gap('APPLICABILITY_PROPERTY_SET_CHANGED '+path)
        for property_,expected in value.items():
            if encoded(old[property_])!=encoded(expected):raise Gap('APPLICABILITY_PROPERTY_CHANGED '+path+' '+property_)
    for key,actual_paths in paths.items():
        if key not in entries:raise Gap('UNDOCUMENTED_USING_FIELD '+key)
        entry=entries[key]
        if entry.get('applicability_paths')!=actual_paths:raise Gap('ENTRY_APPLICABILITY_PATHS_CHANGED '+key)
        if not key.startswith(('record:','use:')) and key!='type:card':continue
        text=entry['paragraphs']['Applicability'];observed={};current=None
        for line in text.splitlines():
            match=re.fullmatch(r'For `([^`]+)`:',line)
            if match:
                current=match.group(1)
                if current in observed:raise Gap('ENTRY_APPLICABILITY_DUPLICATE_PATH '+key)
                observed[current]={};continue
            match=re.fullmatch(r'- (Formats|Containment|Requiredness|Prohibitions): (.+)\.',line)
            if not match or current is None:raise Gap('ENTRY_APPLICABILITY_PROPERTY_SYNTAX '+key)
            name,value=match.groups()
            if name in observed[current]:raise Gap('ENTRY_APPLICABILITY_DUPLICATE_PROPERTY '+key+' '+name)
            observed[current][name]=value
        if set(observed)!=set(actual_paths):raise Gap('ENTRY_APPLICABILITY_PATHS_CHANGED '+key)
        for path in actual_paths:
            wanted=properties_text(path,retained[path],entry['role'])
            for name,value in wanted.items():
                if observed[path].get(name)!=value:raise Gap('ENTRY_APPLICABILITY_PROPERTY_CHANGED '+key+' '+path+' '+name)
    if __package__:
        from .spec_reuse import check_reuse,ReuseGap
    else:
        from spec_reuse import check_reuse,ReuseGap
    try:check_reuse(inventory,entries,paths,Gap,shape)
    except ReuseGap as error:raise Gap(str(error)) from None
