"""Entirely invented fixtures; no public study/card payload is loaded."""
import copy
import json
from functools import lru_cache
from pathlib import Path

from tools.companions import coverage
from tools.companions.codec import canonical, parse, raw_digest
from tools.companions.context import Context, REGISTRY_PATH
from tools.companions.envelope import PROFILE, artifact, new

HERE = Path(__file__).resolve().parent


@lru_cache(maxsize=1)
def context():
    return Context.from_repo()


def wrap(value):
    return {'value': value, 'src': 'invented'}


def card(kind='association', profile='none', version='1.4'):
    c = json.loads((HERE / 'fixtures/card.json').read_bytes())
    c['standard_version'] = version
    c['added']['layers']['core']['kind']['value'] = kind
    c['added']['layers']['profile']['domain'] = profile if version == '1.1' else [profile]
    if profile != 'none':
        c['facets']['intervention_type'] = 'invented intervention'
        c['added']['layers']['predictions'][0]['intervention'] = {
            'agent': wrap('Invented agent'), 'dose': wrap('10 mg/kg')}
    if kind == 'mechanism':
        c['added']['layers']['mechanism'] = {'summary': wrap('Invented mechanism description'),
                                           'steps': [{'id': 's_invented', 'subject_ref': 'e_a',
                                                      'relation': wrap('affects'), 'object_ref': 'e_b'}]}
    return c


def evidence():
    return [{'artifact': 'declarations', 'selector': '/coverage'}]


def bundle(c=None, operation='complete', ctx=None):
    c = card() if c is None else c
    wire = json.dumps(c, ensure_ascii=False, indent=2).encode()
    return bundle_bytes(wire, operation, ctx)


def bundle_bytes(wire, operation='complete', ctx=None):
    ctx = ctx or context()
    document = parse(wire)
    declaration_bytes = (HERE / 'fixtures/declarations.json').read_bytes()
    comp, bindings = coverage.empty_component(
        document, 'card', ctx, operation={'reported_status': operation, 'reason': 'Explicit invented operation assertion'},
        provenance=evidence()[0])
    for entry in coverage.expected_requirements(document, 'card', ctx)['expected']:
        comp['payload']['records'].append(coverage.record_for(
            entry, 'present' if entry['supplied'] else 'not_supplied',
            'Explicit invented supply assertion; not source truth.', evidence()))
    declared = document.value.get('standard_version') if type(document.value) is dict else None
    release = document.value
    for member in ('added', 'by', 'standard_release', 'version'):
        release = release.get(member) if type(release) is dict else None
    artifacts = [artifact('card', 'card', wire, declared, release),
                 artifact('declarations', 'declaration', declaration_bytes)]
    envelope = new(ctx, artifacts, bindings, [comp])
    return envelope, {'card': wire, 'declarations': declaration_bytes}, ctx


def report(c=None, operation='complete'):
    from tools.companions.api import evaluate
    env, artifacts, ctx = bundle(c, operation)
    return evaluate(canonical(env), artifacts, ctx, required_profile=PROFILE)['components'][0]


def envelope_schema():
    """Resolve the exact schema selected by the authenticated current context."""
    root = HERE.parents[1]
    registry_bytes = (root / REGISTRY_PATH).read_bytes()
    assert raw_digest(registry_bytes) == context().identity['registry_sha256']
    record = json.loads(registry_bytes)['envelope_schema']
    raw = (root / record['path']).read_bytes()
    assert (raw_digest(raw), len(raw)) == (record['sha256'], record['bytes'])
    return json.loads(raw)
