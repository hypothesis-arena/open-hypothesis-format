"""Source-only offline cross-process oracle on the original conflict fixture and common envelope."""
import copy
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import resource
import sys
import types

ROOT=Path(__file__).resolve().parents[2]
request=json.loads(sys.stdin.read())
resource.setrlimit(resource.RLIMIT_CPU,(30,35))
resource.setrlimit(resource.RLIMIT_AS,(512*1024**2,)*2)
allowed=[ROOT/'tools',ROOT/'tests/companions',ROOT/'spec',ROOT/'schema',ROOT/'vocabularies/profiles-2.json',
         Path(sys.prefix).resolve(),Path(sys.base_prefix).resolve()/'lib',Path('/usr/lib'),Path('/usr/local/lib')]
guards={'network':0,'process':0,'file':0}
def audit(event,args):
    if event.startswith('socket.'):
        guards['network']+=1;raise RuntimeError('offline worker')
    if event.startswith(('subprocess.','os.system','os.spawn','os.exec','os.fork','os.posix_spawn')):
        guards['process']+=1;raise RuntimeError('worker cannot start processes')
    if event=='open' and isinstance(args[0],(str,bytes,os.PathLike)):
        p=Path(os.fsdecode(args[0])).resolve();mode,flags=args[1:3]
        writing=type(mode) is str and any(c in mode for c in 'wax+') or type(flags) is int and bool(flags&(os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC))
        if writing or not any(p.is_relative_to(root) for root in allowed) or any(p.is_relative_to(root) for root in allowed[:2]) and '__pycache__' in p.parts:
            guards['file']+=1;raise RuntimeError('source-only bounded worker read')
sys.addaudithook(audit)
loaded={}
def namespace(name,path):
    m=types.ModuleType(name);m.__path__=[str(path)];m.__package__=name
    m.__spec__=importlib.util.spec_from_loader(name,loader=None,is_package=True);sys.modules[name]=m
    if '.' in name:setattr(sys.modules[name.rsplit('.',1)[0]],name.rsplit('.',1)[1],m)
    return m
namespace('tools',ROOT/'tools');namespace('tools.companions',ROOT/'tools/companions')
namespace('tests',ROOT/'tests');namespace('tests.companions',ROOT/'tests/companions')
def source(name,path):
    raw=(ROOT/path).read_bytes();sha=hashlib.sha256(raw).hexdigest();assert sha==request['source_pins'][path]
    m=types.ModuleType(name);m.__file__=str(ROOT/path);m.__package__=name.rsplit('.',1)[0]
    m.__spec__=importlib.util.spec_from_loader(name,loader=None);sys.modules[name]=m
    setattr(sys.modules[m.__package__],name.rsplit('.',1)[1],m)
    exec(compile(raw,str(ROOT/path),'exec'),m.__dict__);loaded[path]=sha
    return m
for name in ('errors','codec','bindings','envelope','coverage','execution','quantities','dependence','context','research','api','retention'):
    source('tools.companions.'+name,'tools/companions/'+name+'.py')
source('tests.companions.fixtures','tests/companions/fixtures.py')
source('tests.companions.dependence_fixtures','tests/companions/dependence_fixtures.py')
checks=source('tests.companions.test_data_dependence','tests/companions/test_data_dependence.py')
from tools.companions import dependence,codec,api
from tools.companions.context import Context
from tests.companions import dependence_fixtures as fx
ctx=Context.from_repo();policy=ctx.policy(dependence.PROFILE)
if request['poison']:
    path=ROOT/'tools/companions/dependence.py';raw=path.read_text()
    before='for key in sorted(relevant,key=_order)';assert raw.count(before)==1
    poison=types.ModuleType('tools.companions.dependence_poison');poison.__file__=str(path);poison.__package__='tools.companions'
    sys.modules[poison.__name__]=poison
    exec(compile(raw.replace(before,'for key in relevant'),'<inverse-sort poison>','exec'),poison.__dict__)
    api.dependence=poison;checks.engine=poison;dependence=poison
# The original cross_process_case function and its supplied graph/assertion fixture stay intact.
d,a=checks.cross_process_case(policy)
internal=checks.api.diagnose(d,a,'u1','u2',policy)
assert checks.check_cross_process_saved(internal,policy)
env,artifacts,_=fx.bundle(d,a);wire=codec.canonical(env)
report=api.evaluate(wire,artifacts,ctx,required_profile=dependence.PROFILE)
assert len(report['components'][0]['diagnostics'][0]['diagnostic']['signals']['conflicts'])==2
result={'original_report_utf8':codec.canonical(internal).decode(),'original_report_id':internal['report_id'],
        'report_utf8':codec.canonical(report).decode(),'report_id':report['report_id'],
        'input_sha256':codec.digest({'descriptor':d,'artifacts':{k:codec.raw_digest(v) for k,v in a.items()}}),
        'component_input_sha256':codec.raw_digest(wire),
        'runtime':{'isolated':sys.flags.isolated,'ignore_environment':sys.flags.ignore_environment,
                   'safe_path':sys.flags.safe_path,'no_user_site':sys.flags.no_user_site,
                   'hash_randomization':sys.flags.hash_randomization,'seed_env':os.environ.get('PYTHONHASHSEED'),
                   'hash_probe':hash('invented-order-control')},'loaded_sources':loaded}
if 'saved' in request:
    saved=request['saved']
    original=codec.loads(saved['original_report_utf8'].encode());full=codec.loads(saved['report_utf8'].encode())
    try:
        assert checks.check_cross_process_saved(original,policy)
        result['original_cross']='PASS'
    except (dependence.ContractError,AssertionError):result['original_cross']='REFUSED'
    try:
        api.verify_report(codec.canonical(full),wire,artifacts,ctx,required_profile=dependence.PROFILE)
        assert api.source_bytes(codec.canonical(full),wire,artifacts,ctx,required_profile=dependence.PROFILE,artifact_id='snapshot')==a['snapshot']
        result['component_cross']='PASS'
    except dependence.ContractError:result['component_cross']='REFUSED'
    # Actual input, derived-array and JSON type mutations remain refused independently of seed.
    mutated=copy.deepcopy(report);mutated['components'][0]['diagnostics'][0]['diagnostic']['signals']['conflicts'].reverse()
    try:api.verify_report(codec.canonical(mutated),wire,artifacts,ctx,required_profile=dependence.PROFILE)
    except dependence.ContractError:result['actual_mutation_refused']=True
    else:raise AssertionError('changed conflict order admitted')
assert not any(guards.values());result['guards']=guards
print(json.dumps(result,ensure_ascii=False,sort_keys=True,separators=(',',':')))
