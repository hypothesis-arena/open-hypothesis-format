"""Check the released biostasis vocabulary and its profile registry offline."""

import argparse
from pathlib import Path
from urllib.parse import urlsplit

if __package__:
    from .strict_json import load
else:
    from strict_json import load


ROOT = Path(__file__).resolve().parents[1]
RELATIONS = {'exact', 'broad', 'narrow'}
DIMENSIONS = {'volume', 'volume_per_mass', 'pressure', 'inverse_time', 'volume_per_time', 'time'}
DEDICATED_PARAMETERS = {'flow', 'pressure', 'po2', 'fio2', 'temperature'}


def nonblank(value):
    return isinstance(value, str) and bool(value.strip())


def web_iri(value):
    if not nonblank(value) or any(character.isspace() for character in value):
        return False
    try:
        parsed = urlsplit(value)
        return parsed.scheme in {'http', 'https'} and bool(parsed.hostname)
    except ValueError:
        return False


def check_vocabulary(document):
    """Return (diagnostic, pointer) pairs for a vocabulary document."""
    errors = []
    if not isinstance(document, dict) or document.get('schema') != 'ohf:biostasis@1':
        return [('BIO_VOCAB_SCHEMA', '/schema')]
    sources = document.get('sources')
    groups = document.get('vocabularies')
    if not isinstance(sources, dict) or not sources:
        return [('BIO_VOCAB_SOURCES', '/sources')]
    if not isinstance(groups, dict) or not groups:
        return [('BIO_VOCAB_GROUPS', '/vocabularies')]
    for source_id, source in sources.items():
        pointer = f'/sources/{source_id}'
        if not isinstance(source, dict):
            errors.append(('BIO_VOCAB_SOURCE', pointer))
            continue
        if not nonblank(source.get('version')):
            errors.append(('BIO_VOCAB_VERSION', f'{pointer}/version'))
        if not web_iri(source.get('iri')):
            errors.append(('BIO_VOCAB_IRI', f'{pointer}/iri'))
        if source.get('kind') == 'ontology' and not web_iri(source.get('license')):
            errors.append(('BIO_VOCAB_LICENSE', f'{pointer}/license'))

    for group, terms in groups.items():
        pointer = f'/vocabularies/{group}'
        if not isinstance(terms, list) or not terms:
            errors.append(('BIO_VOCAB_TERMS', pointer))
            continue
        seen = set()
        for index, term in enumerate(terms):
            term_pointer = f'{pointer}/{index}'
            if not isinstance(term, dict) or not nonblank(term.get('id')):
                errors.append(('BIO_VOCAB_ID', f'{term_pointer}/id'))
                continue
            term_id = term['id']
            if term_id in seen:
                errors.append(('BIO_VOCAB_DUPLICATE_ID', f'{term_pointer}/id'))
            seen.add(term_id)
            if not nonblank(term.get('label')):
                errors.append(('BIO_VOCAB_LABEL', f'{term_pointer}/label'))
            if 'source' in term and (not nonblank(term['source']) or term['source'] not in sources):
                errors.append(('BIO_VOCAB_UNKNOWN_SOURCE', f'{term_pointer}/source'))
            errors.extend(check_mappings(term.get('mappings', []), sources, term_pointer))
            if group == 'perfusion_parameter' and term_id != 'other':
                if term_id in DEDICATED_PARAMETERS:
                    errors.append(('BIO_VOCAB_DEDICATED_PARAMETER', f'{term_pointer}/id'))
                dimension = term.get('dimension')
                if not isinstance(dimension, str) or dimension not in DIMENSIONS:
                    errors.append(('BIO_VOCAB_DIMENSION', f'{term_pointer}/dimension'))
                if not isinstance(term.get('quantity_required'), bool):
                    errors.append(('BIO_VOCAB_QUANTITY_REQUIRED', f'{term_pointer}/quantity_required'))
    return errors


def check_mappings(mappings, sources, term_pointer):
    if not isinstance(mappings, list):
        return [('BIO_VOCAB_MAPPINGS', f'{term_pointer}/mappings')]
    errors = []
    for index, mapping in enumerate(mappings):
        pointer = f'{term_pointer}/mappings/{index}'
        if not isinstance(mapping, dict):
            errors.append(('BIO_VOCAB_MAPPING', pointer))
            continue
        relation = mapping.get('relation')
        if not isinstance(relation, str) or relation not in RELATIONS:
            errors.append(('BIO_VOCAB_RELATION', f'{pointer}/relation'))
        if not web_iri(mapping.get('iri')):
            errors.append(('BIO_VOCAB_IRI', f'{pointer}/iri'))
        source_id = mapping.get('source')
        source = sources.get(source_id) if nonblank(source_id) else None
        if not isinstance(source, dict) or source.get('kind') != 'ontology':
            errors.append(('BIO_VOCAB_MAPPING_SOURCE', f'{pointer}/source'))
    return errors


def check_registry(previous, registry, catalogue=None):
    """The new registry carries every previous entry and the biostasis paths."""
    if not isinstance(registry, dict) or registry.get('schema') != 'ohf:profiles@3':
        return [('BIO_REGISTRY_SCHEMA', '/schema')]
    rows = registry.get('profiles', [])
    prior = previous['profiles']
    if not isinstance(rows, list) or rows[:len(prior)] != prior or len(rows) != len(prior) + 1:
        return [('BIO_REGISTRY_PREDECESSOR', '/profiles')]
    entry = rows[-1]
    base = f'/profiles/{len(prior)}'
    if not isinstance(entry, dict) or entry.get('id') != 'ohf:biostasis@1':
        return [('BIO_REGISTRY_PROFILE', f'{base}/id')]
    paths = entry.get('paths')
    if not isinstance(paths, list) or not paths or any(
        not isinstance(path, str) or not path.startswith('profile.biostasis.') for path in paths
    ):
        return [('BIO_REGISTRY_PATHS', f'{base}/paths')]
    if len(set(paths)) != len(paths):
        return [('BIO_REGISTRY_DUPLICATE_PATH', f'{base}/paths')]
    if catalogue is not None:
        expected = {field['path'] for field in catalogue['fields'] if field['path'].startswith('profile.biostasis.')}
        if set(paths) != expected:
            return [('BIO_REGISTRY_CATALOGUE', f'{base}/paths')]
    return []


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--catalogue', type=Path, help='Also compare the registry with the given field catalogue')
    args = parser.parse_args()
    root = ROOT / 'vocabularies'
    vocabulary, old, registry = (root / name for name in ('biostasis-1.json', 'profiles-2.json', 'profiles-3.json'))
    try:
        catalogue = load(args.catalogue) if args.catalogue else None
        results = [(vocabulary, check_vocabulary(load(vocabulary))),
                   (registry, check_registry(load(old), load(registry), catalogue))]
    except (OSError, ValueError) as error:
        parser.exit(2, f'{error}\n')
    for path, errors in results:
        for code, pointer in errors:
            print(f'{path.name}:{pointer}: {code}')
        if not errors:
            print(f'{path.name}: OK')
    return int(any(errors for _, errors in results))


if __name__ == '__main__':
    raise SystemExit(main())
