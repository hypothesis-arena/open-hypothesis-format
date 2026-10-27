"""Validate one shared companion envelope and its actual retained artifacts."""
import re

from .codec import BYTE_CAP, canonical, digest, loads, parse, raw_digest
from .bindings import validate_binding
from .errors import exact, require, text

FORMAT = 'ohf-companion-envelope/1'
PROFILE = 'ohf-applicability-coverage/1'
EXECUTION_PROFILE = 'ohf-execution-provenance/1'
QUANTITY_PROFILE = 'ohf-quantity-annotation/1'
DEPENDENCE_PROFILE = 'ohf-data-dependence/1'
RESEARCH_PROFILE = 'ohf-research-contribution/1'
PROFILES = (PROFILE, EXECUTION_PROFILE, QUANTITY_PROFILE, DEPENDENCE_PROFILE, RESEARCH_PROFILE)
SHA = re.compile(r'sha256:[0-9a-f]{64}\Z')


def sha(value):
    return type(value) is str and SHA.fullmatch(value) is not None


def validate(envelope_bytes, artifact_bytes, context):
    """Return captured envelope and selected card documents; no file discovery/fetch."""
    envelope = loads(envelope_bytes)
    exact(envelope, 'format canonicalization limits validation_context artifacts bindings components')
    require(envelope['format'] == FORMAT and envelope['canonicalization'] == 'ohf-companion-json/1'
            and envelope['limits'] == 'ohf-companion-limits/1', 'COMPANION_VERSION')
    require(canonical(envelope['validation_context']) == canonical(context.identity), 'COMPANION_CONTEXT')
    require(type(envelope['artifacts']) is list and len(envelope['artifacts']) <= 32,
            'COMPANION_LIMIT_EXCEEDED', detail='artifact registry')
    require(type(artifact_bytes) is dict, 'COMPANION_ARTIFACT_REQUIRED')
    artifacts, retained, documents, unique = {}, set(), {}, {}
    for record in envelope['artifacts']:
        exact(record, 'id role sha256 bytes retention reason declared_version release')
        ident = record['id']
        require(text(ident) and ident not in artifacts and sha(record['sha256']), 'COMPANION_ARTIFACT')
        require(type(record['bytes']) is int and record['bytes'] >= 0,
                'COMPANION_ARTIFACT', ident, 'explicit nonnegative artifact size required')
        require(record['role'] in ('card', 'declaration', 'history', 'source'), 'COMPANION_ARTIFACT')
        require(record['release'] is None or text(record['release']), 'COMPANION_ARTIFACT')
        if record['retention'] == 'retained':
            require(record['bytes'] <= BYTE_CAP, 'COMPANION_LIMIT_EXCEEDED', ident)
            require(record['reason'] is None and ident in artifact_bytes, 'COMPANION_ARTIFACT_REQUIRED', ident)
            raw = artifact_bytes[ident]
            require(type(raw) is bytes and len(raw) == record['bytes'] and raw_digest(raw) == record['sha256'],
                    'COMPANION_ARTIFACT', ident, 'raw bytes differ')
            retained.add(ident)
            unique[record['sha256']] = len(raw)
            if record['role'] == 'card':
                doc = parse(raw)
                declared = doc.value.get('standard_version') if type(doc.value) is dict else None
                require(canonical(record['declared_version']) == canonical(declared), 'COMPANION_CARD_VERSION', ident)
                value = doc.value
                for member in ('added', 'by', 'standard_release', 'version'):
                    value = value.get(member) if type(value) is dict else None
                require(canonical(record['release']) == canonical(value), 'COMPANION_CARD_VERSION', ident,
                        'patch release must come from the card; absence remains null')
                documents[ident] = doc
            else:
                require(record['declared_version'] is None and record['release'] is None, 'COMPANION_ARTIFACT')
        else:
            require(record['retention'] == 'reference_only' and text(record['reason'])
                    and record['role'] != 'card' and record['declared_version'] is None
                    and record['release'] is None, 'COMPANION_ARTIFACT', ident)
        artifacts[ident] = record
    require(set(artifact_bytes) == retained, 'COMPANION_ARTIFACT_INVENTORY', detail='extra/missing bytes')
    require(sum(unique.values()) <= BYTE_CAP, 'COMPANION_LIMIT_EXCEEDED', detail='distinct retained artifacts')
    require(type(envelope['bindings']) is list and len(envelope['bindings']) <= 512,
            'COMPANION_LIMIT_EXCEEDED', detail='bindings')
    bindings = {}
    for binding in envelope['bindings']:
        require(type(binding) is dict and text(binding.get('id')) and binding['id'] not in bindings,
                'COMPANION_BINDING', detail='duplicate or missing binding id')
        validate_binding(binding, documents)
        bindings[binding['id']] = binding
    require(type(envelope['components']) is list and 0 < len(envelope['components']) <= 16,
            'REQUESTED_COMPANION_MISSING')
    components, referenced = set(), set()
    for component in envelope['components']:
        exact(component, 'id profile policy_id policy_sha256 binding_ids provenance payload')
        require(text(component['id']) and component['id'] not in components, 'COMPANION_COMPONENT')
        components.add(component['id'])
        require(type(component['profile']) is str and component['profile'] in PROFILES, 'COMPANION_PROFILE_UNSUPPORTED', str(component['profile']))
        require(component['policy_id'] == context.policy(component['profile'])['id']
                and component['policy_sha256'] == context.policy_digest(component['profile']), 'COMPANION_POLICY')
        ids = component['binding_ids']
        require(type(ids) is list and all(type(x) is str and x in bindings for x in ids)
                and len(ids) == len(set(ids)), 'COMPANION_BINDING')
        referenced.update(ids)
        reference(component['provenance'], artifacts)
    require(referenced == set(bindings), 'COMPANION_BINDING', detail='unclaimed binding')
    return envelope, artifacts, documents, bindings


def reference(ref, artifacts):
    exact(ref, 'artifact selector')
    require(text(ref['artifact']) and ref['artifact'] in artifacts and text(ref['selector']),
            'COMPANION_PROVENANCE', detail='immutable artifact reference and selector required')


def artifact(ident, role, raw, declared_version=None, release=None):
    """An explicit artifact constructor; byte verification still occurs on evaluation."""
    return {'id': ident, 'role': role, 'sha256': raw_digest(raw), 'bytes': len(raw),
            'retention': 'retained', 'reason': None,
            'declared_version': declared_version, 'release': release}


def new(context, artifacts, bindings, components):
    return {'format': FORMAT, 'canonicalization': 'ohf-companion-json/1',
            'limits': 'ohf-companion-limits/1', 'validation_context': context.identity,
            'artifacts': artifacts, 'bindings': bindings, 'components': components}
