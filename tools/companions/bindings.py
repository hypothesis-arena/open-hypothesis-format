"""Typed artifact bindings. Slot addresses are not fictitious JSON pointers."""
from .codec import digest, raw_digest
from .errors import exact, require, text


def make_binding(document, artifact, kind, pointer, logical_path, instance, slot=None):
    value = {'artifact': artifact, 'kind': kind, 'pointer': pointer,
             'token_sha256': raw_digest(document.token(pointer)),
             'logical_path': logical_path, 'instance': instance, 'slot': slot}
    return {'id': 'b_' + digest(value)[7:], **value}


def validate_binding(binding, documents):
    exact(binding, 'id artifact kind pointer token_sha256 logical_path instance slot')
    require(type(binding['artifact']) is str and binding['artifact'] in documents,
            'COMPANION_ARTIFACT_REQUIRED')
    doc = documents[binding['artifact']]
    require(binding['kind'] in ('value', 'record', 'slot') and text(binding['logical_path'])
            and text(binding['instance']), 'COMPANION_BINDING')
    if binding['kind'] == 'slot':
        exact(binding['slot'], 'member instance empty_parent')
        require(text(binding['slot']['member'])
                and binding['slot']['instance'] == binding['instance']
                and type(binding['slot']['empty_parent']) is bool, 'COMPANION_BINDING')
    else:
        require(binding['slot'] is None, 'COMPANION_BINDING')
    expected = make_binding(doc, binding['artifact'], binding['kind'], binding['pointer'],
                            binding['logical_path'], binding['instance'], binding['slot'])
    require(digest(expected) == digest(binding), 'COMPANION_BINDING', detail='stale token or binding id')


def nearest_parent(document, pointer):
    while pointer not in document.spans:
        pointer = pointer.rsplit('/', 1)[0]
    return pointer
