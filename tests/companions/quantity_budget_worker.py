"""Explicit offline 64MiB allocation-refusal worker; invented repeated strings only."""
import json
import os
from pathlib import Path
import resource
import sys

root=Path(__file__).resolve().parents[2]
resource.setrlimit(resource.RLIMIT_AS,(64*1024**2,)*2)
resource.setrlimit(resource.RLIMIT_CPU,(10,10))
def guard(event,args):
    if event.startswith('socket.'):raise RuntimeError('offline worker')
    if event=='open' and isinstance(args[0],(str,bytes,os.PathLike)):
        path=os.path.abspath(os.fsdecode(args[0]))
        if any(path==str(root/p) or path.startswith(str(root/p)+'/') for p in ('examples/cards','examples/ledgers','tests/fixtures')):
            raise RuntimeError('payload outside worker scope')
sys.addaudithook(guard)
sys.path.insert(0,str(root))
from tools.companions.codec import canonical
from tools.companions.errors import ContractError
size=int(sys.argv[1]);assert size in (60000,100000,900000)
value=['x'*size]*1000
try:
    canonical(value)
except ContractError as error:
    assert error.code=='COMPANION_LIMIT_EXCEEDED'
    print(json.dumps({'result':'REFUSED_BEFORE_SERIALIZATION','code':error.code,'size':size,'occurrences':1000,'memory_bytes':64*1024**2}))
else:raise AssertionError('oversized representation accepted')
