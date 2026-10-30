"""Join contextual schema requirements to retained normative field and type entries."""
from dataclasses import dataclass,replace
import json
from urllib.parse import unquote

class CoverageGap(AssertionError):
    pass

META={'$schema','$id','title','description','$comment','default','examples','deprecated','readOnly','writeOnly'}
VALUES={'type','enum','const','pattern','format','minimum','maximum','exclusiveMinimum','exclusiveMaximum','minLength','maxLength','minItems','maxItems','uniqueItems','minProperties','maxProperties'}
STRUCT={'properties','$defs','$ref','required','additionalProperties','items','allOf','anyOf','oneOf','if','then','else','not','dependentRequired','contains','propertyNames'}
KNOWN=META|VALUES|STRUCT

def pointer(parts):
    return '#/'+'/'.join(str(p).replace('~','~0').replace('/','~1') for p in parts) if parts else '#'

def path_text(path):
    return '.'.join(path).replace('.[]','[]').replace('.{}','{}') or '$'

def canonical(value):
    return json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':'))

@dataclass(frozen=True)
class Context:
    mode:str='positive'
    parents:tuple=()
    branches:tuple=()
    conditions:tuple=()
    dependencies:tuple=()
    refs:tuple=()
    type_owner:object=None
    version_predicates:tuple=()
    allowed_versions:object=None

class Inventory:
    def __init__(self,schema):
        self.schema=schema
        self.requirements=[]
        self.nonpositive=[]
        self.fields=[]
        self.conditions={}
        self.cycles=[]
        self.relations=[]
        self.wrapper_paths={}
        self.nodes={}
        self.branches={}
        self.references={}
        self.versions=tuple(schema.get('properties',{}).get('standard_version',{}).get('enum',[]))
        self.version_clauses=[]
        self.instances=[]
        self.reference_uses=[]
        self.prohibitions=[]

    def resolve(self,ref):
        if ref=='#':return self.schema,()
        if not isinstance(ref,str) or not ref.startswith('#/'):
            raise CoverageGap('UNSUPPORTED_REFERENCE '+str(ref))
        parts=[p.replace('~1','/').replace('~0','~') for p in unquote(ref[2:]).split('/')]
        node=self.schema
        try:
            for part in parts:node=node[int(part)] if isinstance(node,list) else node[part]
        except (KeyError,IndexError,ValueError,TypeError):
            raise CoverageGap('UNRESOLVED_REFERENCE '+ref) from None
        return node,tuple(parts)

    def owner(self,node,path,context):
        props=node.get('properties',{})
        if 'value' in props and (('locator' in props) or ('src' in props)):
            kind='author' if 'locator' in props else 'added'
            if context.mode=='positive':self.wrapper_paths[path]=(kind,set(props))
            return 'wrapper:'+kind,path
        if path in self.wrapper_paths:
            kind,members=self.wrapper_paths[path]
            if set(props)<=members and (context.type_owner is None or context.type_owner[0].startswith('wrapper:')):
                return 'wrapper:'+kind,path
        if context.type_owner is not None:
            name,anchor=context.type_owner
            suffix=path[len(anchor):]
            return name+(':'+path_text(suffix) if suffix else ''),anchor
        normalized=path[1:] if len(path)>1 and path[0] in {'author','added'} and path[1]=='layers' else path
        return 'record:'+path_text(normalized),path

    def walk(self,node,path=(),location=(),context=Context()):
        if context.mode=='positive':
            self.instances.append({'path':path_text(path),'node':node,'context':context})
        if isinstance(node,bool):return
        if not isinstance(node,dict):raise CoverageGap('SCHEMA_NODE_NOT_OBJECT '+pointer(location))
        unknown=set(node)-KNOWN
        if unknown:raise CoverageGap('UNSUPPORTED_KEYWORD '+pointer(location)+' '+','.join(sorted(unknown)))
        self.nodes[pointer(location)]=node
        if '$ref' in node:
            ref=node['$ref'];target,parts=self.resolve(ref)
            identity=pointer(parts);self.references[identity]=target
            if context.mode=='positive':
                self.reference_uses.append({'path':path_text(path),'ref':identity,'context':context})
            if identity in context.refs:
                self.cycles.append({'path':path_text(path),'ref':identity,'context':context})
            else:
                name='type:'+parts[1] if len(parts)==2 and parts[0]=='$defs' else 'reference:'+pointer(parts)
                self.walk(target,path,parts,replace(context,refs=context.refs+(identity,),type_owner=(name,path)))
        if context.mode=='positive' and path and self.edge_shape(node):
            self.relations.append({'path':path_text(path),'schema':pointer(location),'context':context})
        owner,anchor=self.owner(node,path,context)
        for member in node.get('required',[]):
            if not isinstance(member,str):raise CoverageGap('REQUIRED_MEMBER_NOT_STRING '+pointer(location))
            row={'path':path_text(path+(member,)),'parent':path_text(path),'member':member,
                 'key':owner+'/'+member,'schema':pointer(location+('required',)),
                 'owner_schema':pointer(location),'context':context,'versions':context.allowed_versions,'parent_type':'object'}
            (self.requirements if context.mode=='positive' else self.nonpositive).append(row)
        if 'dependentRequired' in node:
            if not isinstance(node['dependentRequired'],dict):raise CoverageGap('DEPENDENT_REQUIRED_NOT_OBJECT '+pointer(location))
            for trigger,members in node['dependentRequired'].items():
                dependency=(pointer(location+('dependentRequired',)),path_text(path),trigger)
                ctx=replace(context,dependencies=context.dependencies+(dependency,))
                for member in members:
                    row={'path':path_text(path+(member,)),'parent':path_text(path),'member':member,
                         'key':owner+'/'+member,'schema':pointer(location+('dependentRequired',trigger)),
                         'owner_schema':pointer(location),'context':ctx,'versions':ctx.allowed_versions,'parent_type':'object'}
                    (self.requirements if ctx.mode=='positive' else self.nonpositive).append(row)
        within=replace(context,type_owner=(owner,path)) if owner.startswith('wrapper:') else context
        for name,child in node.get('properties',{}).items():
            child_path=path+(name,)
            if context.mode=='positive':
                self.fields.append({'path':path_text(child_path),'node':child,'owner':owner,
                                    'parent':path_text(path),'schema':pointer(location+('properties',name)),'context':context})
                if name in {'relations','edges'} or (isinstance(child,dict) and self.edge_shape(child)):
                    self.relations.append({'path':path_text(child_path),'schema':pointer(location+('properties',name)),'context':context})
            next_owner=within.type_owner
            if owner.startswith('wrapper:') and name=='value':next_owner=None
            self.walk(child,child_path,location+('properties',name),replace(within,parents=context.parents+(path_text(child_path),),type_owner=next_owner))
        if isinstance(node.get('additionalProperties'),dict):
            self.walk(node['additionalProperties'],path+('{}',),location+('additionalProperties',),replace(context,parents=context.parents+(path_text(path+('{}',)),)))
        if 'items' in node:
            if not isinstance(node['items'],(dict,bool)):raise CoverageGap('UNSUPPORTED_ITEMS '+pointer(location))
            self.walk(node['items'],path+('[]',),location+('items',),replace(context,parents=context.parents+(path_text(path+('[]',)),)))
        if 'contains' in node:
            ctx=replace(within,branches=within.branches+((pointer(location),'contains','some-element',path_text(path)),))
            self.branches[pointer(location)+'@'+path_text(path)+'/contains']={'scope':path_text(path),'node':node['contains']}
            self.walk(node['contains'],path+('[]',),location+('contains',),ctx)
        for keyword in ['allOf','anyOf','oneOf']:
            if keyword not in node:continue
            if not isinstance(node[keyword],list):raise CoverageGap('COMPOSITION_NOT_ARRAY '+pointer(location))
            for i,child in enumerate(node[keyword]):
                self.branches[pointer(location)+'@'+path_text(path)+'/'+keyword+'/'+str(i)]={'scope':path_text(path),'node':child}
                ctx=replace(within,branches=within.branches+((pointer(location),keyword,i,path_text(path)),))
                self.walk(child,path,location+(keyword,str(i)),ctx)
        if 'if' in node:
            identity=pointer(location+('if',))+'@'+path_text(path)
            self.conditions[identity]={'schema':pointer(location+('if',)),'instance':path_text(path),'predicate':node['if']}
            if not path and 'standard_version' in canonical(node['if']):self.version_clauses.append(identity)
            self.walk(node['if'],path,location+('if',),replace(context,mode='predicate'))
            for branch in ['then','else']:
                if branch in node:
                    if isinstance(node['if'],bool) and node['if']!=(branch=='then'):continue
                    ctx=replace(within,conditions=within.conditions+((identity,branch),))
                    if not path and self.is_version_predicate(node['if']):
                        ctx=replace(ctx,version_predicates=ctx.version_predicates+((identity,branch),))
                        if context.allowed_versions is not None:
                            allowed=tuple(v for v in context.allowed_versions
                                          if self.version_matches(node['if'],v)==(branch=='then'))
                            if not allowed:continue
                            ctx=replace(ctx,allowed_versions=allowed)
                    self.walk(node[branch],path,location+(branch,),ctx)
        elif 'then' in node or 'else' in node:
            raise CoverageGap('CONDITIONAL_WITHOUT_IF '+pointer(location))
        if 'not' in node:
            if context.mode=='prohibition':raise CoverageGap('UNSUPPORTED_NESTED_NEGATION '+pointer(location))
            if context.mode=='positive':
                self.prohibitions.append({'path':path_text(path),'node':node['not'],'context':context})
            self.walk(node['not'],path,location+('not',),replace(context,mode='prohibition'))
        if 'propertyNames' in node:
            self.walk(node['propertyNames'],path+('{name}',),location+('propertyNames',),replace(context,mode='predicate'))

    @staticmethod
    def edge_shape(node):
        if not isinstance(node,dict):return False
        if {'source','target'}<=node.get('properties',{}).keys():return True
        return Inventory.edge_shape(node['items']) if 'items' in node else False

    @staticmethod
    def is_version_predicate(node):
        if isinstance(node,bool):return True
        if not isinstance(node,dict):return False
        if set(node)-{'properties','required','anyOf','allOf','oneOf','not'}:return False
        if set(node.get('properties',{}))-{'standard_version'}:return False
        value=node.get('properties',{}).get('standard_version',{})
        if not isinstance(value,dict) or set(value)-{'const','enum','type'}:return False
        if 'type' in value and not isinstance(value['type'],str):return False
        if set(node.get('required',[]))-{'standard_version'}:return False
        return all(Inventory.is_version_predicate(child)
                   for keyword in ['allOf','anyOf','oneOf'] for child in node.get(keyword,[])) and (
                       'not' not in node or Inventory.is_version_predicate(node['not']))

    @staticmethod
    def version_matches(node,version):
        if isinstance(node,bool):return node
        value=node.get('properties',{}).get('standard_version',{})
        if 'const' in value and value['const']!=version:return False
        if 'enum' in value and version not in value['enum']:return False
        if 'type' in value and value['type']!='string':return False
        if 'not' in node and Inventory.version_matches(node['not'],version):return False
        if 'allOf' in node and not all(Inventory.version_matches(c,version) for c in node['allOf']):return False
        if 'anyOf' in node and not any(Inventory.version_matches(c,version) for c in node['anyOf']):return False
        if 'oneOf' in node and sum(Inventory.version_matches(c,version) for c in node['oneOf'])!=1:return False
        return True

    def run(self):
        self.walk(self.schema,context=Context(allowed_versions=self.versions or None))
        for row in self.requirements:row['version_context']=tuple(self.version_clauses)
        return self


"""Coverage joining and normative-entry parsing; no source or card validation."""
import hashlib,re

def digest(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()

def shape(node,constrained=False):
    if isinstance(node,bool):return node
    if not isinstance(node,dict):raise CoverageGap('SCHEMA_SHAPE_NOT_OBJECT')
    result={k:node[k] for k in sorted(VALUES) if k in node}
    if '$ref' in node:result['type_ref']='root' if node['$ref']=='#' else unquote(node['$ref'][2:]).replace('~1','/').replace('~0','~')
    if 'properties' in node:
        result['members']=sorted(node['properties'])
        selectors={k:{name:v[name] for name in ['const','enum'] if name in v}
                   for k,v in node['properties'].items() if isinstance(v,dict) and any(name in v for name in ['const','enum'])}
        if selectors:result['selectors']=selectors
        if constrained:result['property_constraints']={k:shape(v,True) for k,v in node['properties'].items()}
    if 'required' in node:result['required']=sorted(node['required'])
    if 'additionalProperties' in node:result['additional_properties']=shape(node['additionalProperties'])
    if 'items' in node:result['items']=shape(node['items'])
    for op in ['allOf','anyOf','oneOf']:
        if op in node:result[op]=[shape(child,constrained) for child in node[op]]
    if 'if' in node:
        result['if']=node['if']
        for branch in ['then','else']:
            if branch in node:result[branch]=shape(node[branch],True)
    if 'not' in node:result['not']=shape(node['not'])
    if 'dependentRequired' in node:result['dependent_required']=node['dependentRequired']
    if 'contains' in node:result['contains']=shape(node['contains'])
    if 'propertyNames' in node:result['property_names']=shape(node['propertyNames'])
    return result

def scope_name(scope,parent):
    if scope==parent:return '@parent'
    if scope=='$':return '$'
    if parent.startswith(scope+'.') or parent.startswith(scope+'[]') or parent.startswith(scope+'{}'):
        return '@ancestor'+parent[len(scope):]
    return scope

def required_variant(inventory,row):
    context=row['context'];parent=row['parent']
    conditions=[]
    for key,branch in context.conditions:
        item=inventory.conditions[key]
        conditions.append({'at':scope_name(item['instance'],parent),'predicate':item['predicate'],'branch':branch})
    choices=[]
    for location,op,index,instance in context.branches:
        if op=='allOf':continue
        key=location+'@'+instance+'/'+op+('/'+str(index) if op!='contains' else '')
        item=inventory.branches[key]
        choices.append({'operator':op,'at':scope_name(item['scope'],parent),'form':shape(item['node'])})
    node=inventory.nodes[row['owner_schema']]
    child=node.get('properties',{}).get(row['member'])
    if child is None:
        candidates=[v['node'] for v in inventory.fields if v['path']==row['path']]
        child=candidates[0] if candidates else True
    return {'binding':'@type' if row['key'].startswith(('type:','reference:')) else row['path'],
            'shape':shape(child),'parent_type':'object','conditions':conditions,
            'dependencies':[v[2] for v in context.dependencies],
            'choices':choices,'possible_formats':list(row['versions']) if row['versions'] is not None else None}

def expected_fields(inventory):
    result={}
    for row in inventory.requirements:
        variants=result.setdefault(row['key'],{})
        v=required_variant(inventory,row);variants[canonical(v)]=v
    return {key:[items[k] for k in sorted(items)] for key,items in result.items()}

BLOCK=re.compile(r'^## (Field|Type|Relation) `([^`]+)`\s*\n(.*?)(?=^## |\Z)',re.M|re.S)
def parse_entries(text,index):
    if not isinstance(index,dict) or set(index)!={'format','entries','applicability'} or index['format']!='ohf-spec-field-contracts/1':
        raise CoverageGap('ENTRY_INDEX_FORMAT')
    if not isinstance(index['entries'],dict):raise CoverageGap('ENTRY_INDEX_NOT_OBJECT')
    result={};reference_links={}
    for name,target in re.findall(r'^\[(r[0-9a-f]{8})\]: (\S+)$',text,re.M):
        if name in reference_links and reference_links[name]!=target:raise CoverageGap('USING_REFERENCE_ID_COLLISION '+name)
        reference_links[name]=target
    for match in BLOCK.finditer(text):
        role,key,body=match.groups()
        if len(match.group(0).encode('utf-8'))>20*1024:raise CoverageGap('ENTRY_TOO_LARGE '+key)
        original=index['entries'].get(key)
        if not isinstance(original,dict):raise CoverageGap('ENTRY_CONTRACT_MISSING '+key)
        data=dict(original)
        if data.get('id')!=key or data.get('role')!=role.lower():raise CoverageGap('ENTRY_IDENTITY_INVALID '+key)
        if key in result:raise CoverageGap('ENTRY_DUPLICATE '+key)
        paragraphs={}
        for name in ['Meaning','Representation','Applicability']:
            found=re.search(r'^'+name+r': ([^\n]*(?:\n[^\n]+)*)',body,re.M)
            if found is None or not found.group(1).strip():raise CoverageGap('ENTRY_EXPLANATION_MISSING '+key+' '+name)
            value=found.group(1).strip()
            if len(value)<10 or re.search(r'\b(TODO|TBD)\b',value):raise CoverageGap('ENTRY_EXPLANATION_EMPTY '+key+' '+name)
            if data.get('content_sha256',{}).get(name)!=digest(value):raise CoverageGap('ENTRY_EXPLANATION_CHANGED '+key+' '+name)
            paragraphs[name]=value
        data['paragraphs']=paragraphs;result[key]=data
        data['reference_links']=reference_links
    if not result:raise CoverageGap('NO_NORMATIVE_ENTRIES')
    missing=set(index['entries'])-set(result)
    if missing:raise CoverageGap('ENTRY_EXPLANATION_MISSING '+sorted(missing)[0])
    return result

def relation_locations(inventory):
    return sorted({v['path'] for v in inventory.relations})

def card_shape(schema):
    root=shape(schema)
    return {'type':schema.get('type'),'members':sorted(schema.get('properties',{})),
            'required':sorted(schema.get('required',[])),
            'additional_properties':schema.get('additionalProperties',True),
            'standard_versions':schema.get('properties',{}).get('standard_version',{}).get('enum',[]),
            'constraints':{key:root[key] for key in ['allOf','anyOf','oneOf','if','then','else','not','dependent_required'] if key in root}}


def check_contracts(schema,text,index,relation_schema):
    entries=parse_entries(text,index);inventory=Inventory(schema).run();expected=expected_fields(inventory)
    relation=entries.get('between-card-relations')
    if relation is None or relation.get('role')!='relation':raise CoverageGap('RELATION_CONTRACT_MISSING')
    if relation.get('artifact_id')!=relation_schema.get('$id') or relation.get('container')!='edges':
        raise CoverageGap('RELATION_ARTIFACT_CHANGED')
    if relation.get('container') not in relation_schema.get('properties',{}):raise CoverageGap('RELATION_CONTAINER_MISSING')
    embedded=relation.get('embedded_paths',[])
    for path in relation_locations(inventory):
        if path not in embedded:raise CoverageGap('UNDOCUMENTED_RELATION '+path)
        entry=entries.get('relation:'+path)
        if entry is None or entry.get('role')!='relation':raise CoverageGap('UNDOCUMENTED_RELATION '+path)
    for key in expected:
        if key not in entries or entries[key].get('role')!='field':raise CoverageGap('UNDOCUMENTED_REQUIRED_FIELD '+key)
    root_entry=entries.get('type:card')
    if root_entry is None or canonical(root_entry.get('shape'))!=canonical(card_shape(schema)):raise CoverageGap('ROOT_RECORD_CONTRACT_CHANGED')
    for key,variants in expected.items():
        if canonical(entries[key].get('variants'))!=canonical(variants):raise CoverageGap('FIELD_APPLICABILITY_OR_SHAPE_CHANGED '+key)
    for pointer_,node in inventory.references.items():
        key='type:'+('root' if pointer_=='#' else pointer_[2:])
        if key not in entries or entries[key].get('role')!='type':raise CoverageGap('UNDOCUMENTED_REACHABLE_TYPE '+key)
        if canonical(entries[key].get('shape'))!=canonical(shape(node)):raise CoverageGap('TYPE_REPRESENTATION_CHANGED '+key)
    for cycle in inventory.cycles:
        key='type:'+('root' if cycle['ref']=='#' else cycle['ref'][2:])
        if entries.get(key,{}).get('recursive') is not True:raise CoverageGap('UNDOCUMENTED_RECURSION '+key)
    if __package__:
        from .spec_applicability import check_applicability
    else:
        from spec_applicability import check_applicability
    check_applicability(inventory,entries,index['applicability'],CoverageGap,shape)
    return inventory

PROSE_FILES=['serialized-fields.md','serialized-scientific-fields.md','serialized-types.md','serialized-uses.md']


def read_prose(root):
    if __package__:
        from .spec_reuse import page,anchor
    else:
        from spec_reuse import page,anchor
    parts=[]
    for name in PROSE_FILES:
        raw=(root/'spec'/name).read_bytes()
        if len(raw)>448*1024:raise CoverageGap('PROSE_PAGE_TOO_LARGE '+name)
        text=raw.decode('utf-8')
        anchors=re.findall(r'<a id="([^"]+)"></a>',text)
        if len(anchors)!=len(set(anchors)):raise CoverageGap('ENTRY_LOCATOR_DUPLICATE '+name)
        for match in BLOCK.finditer(text):
            key=match.group(2)
            if page(key)!=name:raise CoverageGap('ENTRY_PAGE_CHANGED '+key)
            if anchor(key) not in anchors:raise CoverageGap('ENTRY_LOCATOR_MISSING '+key)
            preceding=re.search(r'<a id="([^"]+)"></a>[ \t\r\n]*\Z',text[:match.start()])
            if preceding is None or preceding[1]!=anchor(key):
                raise CoverageGap('ENTRY_LOCATOR_OWNER_CHANGED '+key)
        parts.append(text)
    if sum(len(part.encode('utf-8')) for part in parts)>1280*1024:raise CoverageGap('PROSE_TOTAL_TOO_LARGE')
    return '\n\n'.join(parts)


def check_root(root):
    readme=(root/'spec/README.md').read_text()
    for name in PROSE_FILES+['serialized-field-contracts.json']:
        if not re.search(r'\[[^\]]+\]\('+re.escape(name)+r'\)',readme):
            raise CoverageGap('ENTRY_SOURCE_NOT_NAMED_NORMATIVE '+name)
    return check_contracts(json.loads((root/'schema/hypothesis-1.schema.json').read_text()),
                           read_prose(root),
                           json.loads((root/'spec/serialized-field-contracts.json').read_text()),
                           json.loads((root/'schema/hypothesis-relations-1.schema.json').read_text()))

def main():
    import argparse
    from pathlib import Path
    parser=argparse.ArgumentParser(description='Check contextual serialized-field coverage and retained normative entries.')
    parser.add_argument('--profile',help='Explicit pinned public input manifest')
    args=parser.parse_args();root=Path(__file__).resolve().parents[1]
    try:
        if args.profile:
            if __package__:
                from .public_inputs import selected_view
            else:
                from public_inputs import selected_view
            with selected_view(root,args.profile) as view:inventory=check_root(view)
        else:inventory=check_root(root)
    except CoverageGap as error:raise SystemExit(str(error)) from None
    print('Spec coverage: '+str(len(inventory.requirements))+' contextual requirements joined; '
          +str(len(inventory.references))+' reachable types; predicates and prohibitions kept separate')

if __name__=='__main__':main()
