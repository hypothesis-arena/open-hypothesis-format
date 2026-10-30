"""Reusable contracts link to concrete using fields instead of repeating them."""
import hashlib
import re


class ReuseGap(AssertionError):
    pass

if __package__:
    from .spec_applicability import encoded,within,rule,rule_text,predicate_text,unique
else:
    from spec_applicability import encoded,within,rule,rule_text,predicate_text,unique


def shared(key):
    return key!='type:card' and key.startswith(('type:','reference:','wrapper:','wrapper-form:'))


def anchor(key):
    return 'contract-'+hashlib.sha256(key.encode('utf-8')).hexdigest()[:16]


def page(key):
    if shared(key):return 'serialized-types.md'
    if key.startswith('use:'):return 'serialized-uses.md'
    if key.startswith('record:layers'):return 'serialized-scientific-fields.md'
    return 'serialized-fields.md'


def target(key):
    return page(key)+'#'+anchor(key)


def label(key):
    text=key.removeprefix('use:').removeprefix('record:')
    text=text.replace('.layers.','.').replace('layers.','').replace('.value','').replace('[]','').replace('/','.')
    parts=text.split('.')
    if key.startswith('use:'):return parts[0]+': '+'.'.join(parts[-3:])
    return '.'.join(parts[-3:])


def reference_id(key):
    return 'r'+hashlib.sha256(key.encode('utf-8')).hexdigest()[:8]


def link(key):
    return '[`'+label(key)+'`]['+reference_id(key)+']'


def using_fields(paths):
    concrete={key:values for key,values in paths.items() if key.startswith(('record:','use:'))}
    result={}
    for key,values in paths.items():
        if not shared(key):continue
        result[key]={}
        for path in values:
            candidates=[(len(parent),owner) for owner,parents in concrete.items()
                        for parent in parents if within(path,parent)]
            if not candidates:raise ReuseGap('USING_FIELD_UNRESOLVED '+key+' '+path)
            result[key][path]=sorted(candidates,key=lambda item:(-item[0],item[1]))[0][1]
    return result


def using_forms(inventory,path,shape):
    result=[]
    for field in inventory.fields:
        if field['path'] not in {path,path+'.value'}:continue
        result.append({'at':'field' if field['path']==path else 'value',
                       'shape':shape(field['node'],True),**rule(inventory,field)})
    # An array item (or resolved reference) can itself be the source object;
    # it need not have a same-path entry in a parent's properties map.
    for item in inventory.instances:
        node=item['node']
        if item['path']!=path or not isinstance(node,dict):continue
        members=node.get('properties',{})
        if 'value' in members and ({'src','locator'} & set(members)):
            result.append({'at':'field','shape':shape(node,True),**rule(inventory,item)})
    return unique(result)


def source_template(node):
    if not isinstance(node,dict):return None
    members=node.get('members',[])
    if 'value' not in members or not ({'src','locator'} & set(members)):return None
    # The only parameter is this field's logical value; source binding and all
    # local source-member constraints remain exact in the reusable template.
    import copy
    result=copy.deepcopy(node)
    result['property_constraints']['value']={'value_parameter':True}
    if 'selectors' in result:
        result['selectors'].pop('value',None)
        if not result['selectors']:result.pop('selectors')
    return result


def source_forms(inventory,paths,shape):
    templates={};cases={}
    concrete={key:values for key,values in paths.items() if key.startswith(('record:','use:'))}
    roots={'.'.join(p).replace('.[]','[]').replace('.{}','{}') for p in inventory.wrapper_paths}
    for key,selected in concrete.items():
        for path in selected:
            if path not in roots and not key.startswith('use:'):continue
            forms=using_forms(inventory,path,shape);cases.setdefault(key,{})[path]=forms
            for form in forms:
                template=source_template(form['shape']) if form['at']=='field' else None
                if template is None:continue
                name='wrapper-form:'+hashlib.sha256(encoded(template).encode()).hexdigest()[:16]
                entry=templates.setdefault(name,{'shape':template,'using_fields':{}})
                entry['using_fields'][path]=key
    return templates,cases


def member_contracts(inventory,templates):
    result={}
    for row in inventory.requirements:
        key=row['key']
        if not shared(key):continue
        owners=result.setdefault(key,set())
        if key.startswith('wrapper:'):
            matches=[(len(path),name) for name,entry in templates.items()
                     for path in entry['using_fields'] if within(row['path'],path)]
            if not matches:raise ReuseGap('MEMBER_CONTRACT_UNRESOLVED '+key+' '+row['path'])
            nearest=max(length for length,_ in matches)
            owners.update(name for length,name in matches if length==nearest)
        elif row['context'].refs:
            ref=row['context'].refs[-1]
            owners.add('type:'+('root' if ref=='#' else ref[2:]))
        if not owners:raise ReuseGap('MEMBER_CONTRACT_UNRESOLVED '+key)
    return {key:sorted(values) for key,values in result.items()}


def reusable_applicability(key,entry,uses):
    text='Applies wherever this contract is selected; using fields state their applicability.'
    if entry['role']=='field':text+='\n- Member forms: '+', '.join('['+owner+']('+target(owner)+')' for owner in entry['member_contracts'])+'.'
    return text+'\n- Using fields: '+', '.join(link(owner) for owner in sorted(set(uses.values())))+'.'


def shape_representation(roots):
    """Name composition forms locally; never inline a recursive choice tree."""
    if not roots:raise ReuseGap('REPRESENTATION_FORM_UNRESOLVED')
    nodes=[];names={}
    def name(node):
        identity=encoded(node)
        if identity not in names:
            names[identity]='Form '+str(len(names)+1);nodes.append(node)
        return names[identity]
    initial=[name(node) for node in roots]
    lines=['Use '+(' or '.join(dict.fromkeys(initial)))+'.']
    for node in nodes:
        title=names[encoded(node)]
        if isinstance(node,bool):
            lines.append('- '+title+': '+('any JSON value' if node else 'no value is permitted')+'.');continue
        parts=[]
        if 'type_ref' in node:
            key='type:'+node['type_ref']
            parts.append('the ['+node['type_ref']+']('+target(key)+') representation')
        if node.get('value_parameter'):parts.append('the logical value form selected by the using field')
        for key in ['type','const','enum']:
            if key in node:parts.append(key+' '+encoded(node[key]))
        if 'members' in node:parts.append('members '+', '.join('`'+v+'`' for v in node['members']))
        if 'required' in node:parts.append('required '+', '.join('`'+v+'`' for v in node['required']))
        if 'selectors' in node:
            parts.extend('`'+member+'` '+predicate_text(value,'this record.'+member)
                         for member,value in sorted(node['selectors'].items()))
        for key in ['allOf','anyOf','oneOf']:
            if key in node:parts.append(key+' ['+', '.join(name(v) for v in node[key])+']')
        for key in ['items','contains','not','property_names']:
            if key in node:parts.append(key+' '+name(node[key]))
        if 'if' in node:
            condition=predicate_text(node['if'],'this record')
            for branch in ['then','else']:
                if branch in node:parts.append(branch+' '+name(node[branch])+' '+('when' if branch=='then' else 'unless')+' ['+condition+']')
        if 'property_constraints' in node:
            parts.extend('`'+member+'` follows '+name(value) for member,value in sorted(node['property_constraints'].items()))
        if 'additional_properties' in node:
            value=node['additional_properties']
            parts.append('additional properties '+('forbidden' if value is False else 'permitted' if value is True else name(value)))
        if 'dependent_required' in node:
            parts.extend('when `'+trigger+'` exists, requires '+', '.join('`'+m+'`' for m in members)
                         for trigger,members in sorted(node['dependent_required'].items()))
        consumed={'value_parameter','type_ref','type','const','enum','members','required','selectors','allOf','anyOf','oneOf','items','contains','not','property_names','if','then','else','property_constraints','additional_properties','dependent_required'}
        parts.extend(key+' `'+encoded(value)+'`' for key,value in sorted(node.items()) if key not in consumed)
        lines.append('- '+title+': '+('; '.join(parts) or 'no further constraint')+'.')
    return '\n'.join(lines)


def representation(key,entry):
    if key=='type:card':
        value=entry['shape']
        return ('A closed JSON object with required members '+', '.join('`'+v+'`' for v in value['required'])+
                '. Its standard_version is one of '+', '.join('`'+v+'`' for v in value['standard_versions'])+
                '. Apply the per-format rules in [README](README.md); the index retains the exact root clauses.')
    if key=='type:Gap/path':
        return ('A nonblank string naming the missing logical field. Use the catalogue paths and disposition rules in '
                '[Gaps](README.md#gaps) and [the path policy](gap-path-policy.json); instantiate an array slot with its decimal index. '
                'The retained indexed forms specify the permitted path families and format exclusions.')
    if key.startswith('wrapper:') and key.endswith('/value'):
        return 'The logical value representation is stated by the linked using field. Its selected field and format determine the value type; forms from another logical field are not interchangeable.'
    if 'source_forms' in entry:
        roots=[];applications=[]
        for path,forms in sorted(entry['source_forms'].items()):
            repeated_values=set()
            for item in forms:
                template=source_template(item['shape']) if item['at']=='field' else None
                if template is not None:
                    value=item['shape']['property_constraints']['value']
                    repeated_values.add(encoded({**item,'at':'value','shape':value}))
            for item in forms:
                if item['at']=='value' and encoded(item) in repeated_values:continue
                template=source_template(item['shape']) if item['at']=='field' else None
                if template is not None:
                    name='wrapper-form:'+hashlib.sha256(encoded(template).encode()).hexdigest()[:16]
                    value=item['shape']['property_constraints']['value'];roots.append(value)
                    applications.append((path,item,'use [source object]('+target(name)+') with value',value))
                else:
                    roots.append(item['shape']);applications.append((path,item,item['at']+' follows',item['shape']))
        simple=unique(roots)
        if len(simple)==1 and all(not item['conditions'] and not item['choices'] and not item['dependencies'] for _,item,_,_ in applications):
            value=simple[0]
            if isinstance(value,dict) and set(value)=={'type_ref'}:
                description='['+value['type_ref'].removeprefix('$defs/')+']('+target('type:'+value['type_ref'])+') form'
            elif value=={'type':'string','minLength':1,'pattern':r'\S'}:
                description='a nonblank JSON string'
            else:description=None
            if description:
                lines=[]
                for path,item,phrase,_ in applications:
                    prefix='' if len(entry['source_forms'])==1 else 'For `'+path.split('.')[0]+'`: '
                    if description=='a nonblank JSON string':phrase=phrase.replace('with value','with')
                    lines.append(prefix+phrase+' '+description+(' value' if description=='a nonblank JSON string' else '')+'.')
                return '\n'.join(dict.fromkeys(lines))
        text=shape_representation(roots);names={}
        for node in roots:
            if encoded(node) not in names:names[encoded(node)]='Form '+str(len(names)+1)
        lines=[]
        for path,item,phrase,node in applications:
            condition=rule_text(item)
            prefix=''
            if len(entry['source_forms'])>1:
                prefix='For `'+path.split('.')[0]+'`: '
            suffix=(' in '+', '.join(item['formats'])+' '+condition if condition!='without an additional condition' else '')
            lines.append('- '+prefix+phrase+' '+names[encoded(node)]+suffix+'.')
        return text+'\n'+'\n'.join(dict.fromkeys(lines))
    if entry['role']=='type':roots=[entry['shape']]
    else:roots=unique([variant['shape'] for variant in entry['variants']])
    return shape_representation(roots)


def check_reuse(inventory,entries,paths,Gap,shape):
    uses=using_fields(paths)
    templates,cases=source_forms(inventory,paths,shape)
    members=member_contracts(inventory,templates)
    for key,data in templates.items():
        if key not in entries:raise Gap('UNDOCUMENTED_SOURCE_FORM '+key)
        if encoded(entries[key].get('shape'))!=encoded(data['shape']):raise Gap('SOURCE_FORM_CHANGED '+key)
        uses[key]=data['using_fields']
    for key in list(paths)+list(templates):
        entry=entries[key]
        if key in cases:
            if encoded(entry.get('source_forms'))!=encoded(cases[key]):raise Gap('USING_FIELD_REPRESENTATION_CHANGED '+key)
        if shared(key):
            expected=uses[key]
            if encoded(entry.get('using_fields'))!=encoded(expected):raise Gap('SHARED_USING_FIELDS_CHANGED '+key)
            if entry['role']=='field' and entry.get('member_contracts')!=members[key]:raise Gap('SHARED_MEMBER_FORMS_CHANGED '+key)
            paragraph=entry['paragraphs']['Applicability']
            line=re.search(r'^- Using fields: (.+)\.$',paragraph,re.M)
            wanted={reference_id(owner) for owner in expected.values()}
            if len(wanted)!=len(set(expected.values())):raise Gap('USING_REFERENCE_ID_COLLISION '+key)
            links=[] if line is None else re.findall(r'\]\[([^\]]+)\]',line[1])
            if len(links)!=len(set(links)) or set(links)!=wanted:raise Gap('SHARED_USING_LINKS_CHANGED '+key)
            for owner in expected.values():
                if entry.get('reference_links',{}).get(reference_id(owner))!=target(owner):raise Gap('SHARED_USING_LINK_TARGET_CHANGED '+key)
            if paragraph!=reusable_applicability(key,entry,expected):raise Gap('SHARED_APPLICABILITY_CHANGED '+key)
        if entry['paragraphs']['Representation']!=representation(key,entry):raise Gap('REPRESENTATION_FORMS_CHANGED '+key)
