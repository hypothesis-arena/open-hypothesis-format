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
CLOSED_GROUPS = {
    'method': (
        'static_cold_storage hypothermic_machine_perfusion hope d_hope subnormothermic_machine_perfusion '
        'normothermic_machine_perfusion supercooling partial_freezing isochoric_freezing isochoric_supercooling '
        'vitrification other'
    ),
    'warming_method': 'nanowarming dielectric convective_warming other',
    'outcome_type': (
        'viability function transplantation recipient_survival graft_survival injury toxicity '
        'viability_criteria_assessment structural_state other'
    ),
    'specimen_kind': 'organ tissue cells whole_organism',
    'donor_kind': 'living dbd dcd',
    'environment': 'in_vivo ex_vivo in_vitro',
    'event_direction': 'success failure neutral',
    'perfusion_waveform': 'pulsatile continuous other',
    'perfusion_control': 'pressure_controlled flow_controlled other',
    'perfusion_schedule': 'single_session intermittent other',
    'access_configuration': 'single_inlet dual_inlet other',
    'outlet_kind': 'vascular_return urine bile other',
    'stage_purpose': 'preservation viability_assessment reconditioning pretransplant_preparation other',
    'oxygenation': 'oxygenated none deoxygenated other',
    'water_state': 'glass supercooled ice liquid partially_frozen',
    'ischemia_interval_type': 'warm agonal_warm functional_warm cold pre_perfusion other',
    'perfusate_component_role': 'oxygen_carrier colloid additive cpa other',
    'perfusate_management': 'recirculating single_pass partial_exchange replacement other',
    'perfusion_marker': (
        'lactate lactate_clearance ph po2 pco2 bicarbonate vascular_resistance bile_output urine_output '
        'oxygen_consumption alt ast glucose atp other'
    ),
    'perfusion_parameter': (
        'tidal_volume tidal_volume_per_mass peep ventilation_rate sweep_gas_flow '
        'dialysis hemofiltration hemoadsorption other'
    ),
}
REQUIRED_GROUPS = CLOSED_GROUPS.keys() | {
    'assay', 'cpa', 'device', 'device_product', 'perfusion_access', 'perfusate_component',
    'solution', 'species', 'specimen', 'viability_criteria',
}
PRIMARY_SOURCE_GROUPS = {'solution', 'device_product'}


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
    for group in sorted(REQUIRED_GROUPS - groups.keys()):
        errors.append(('BIO_VOCAB_REQUIRED_GROUP', f'/vocabularies/{group}'))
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
        prior_errors = len(errors)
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
            if group in PRIMARY_SOURCE_GROUPS and 'source' not in term:
                errors.append(('BIO_VOCAB_REQUIRED_SOURCE', f'{term_pointer}/source'))
            elif 'source' in term and (not nonblank(term['source']) or term['source'] not in sources):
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
        if group in CLOSED_GROUPS and len(errors) == prior_errors:
            expected = set(CLOSED_GROUPS[group].split())
            if expected - seen:
                errors.append(('BIO_VOCAB_REQUIRED_CODE', pointer))
            if seen - expected:
                errors.append(('BIO_VOCAB_UNEXPECTED_CODE', pointer))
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


def check_mapping_snapshot(document, snapshot):
    """Check every mapping against the frozen records of its declared release."""
    if not isinstance(snapshot, dict) or snapshot.get('schema') != 'ohf:biostasis-mappings@1':
        return [('BIO_MAPPING_SNAPSHOT', '/schema')]
    snapshot_sources = snapshot.get('sources')
    if not isinstance(snapshot_sources, dict) or not snapshot_sources:
        return [('BIO_MAPPING_SNAPSHOT', '/sources')]
    errors = []
    indexed = {}
    for source_id, source in snapshot_sources.items():
        if document['sources'].get(source_id, {}).get('version') != source['version']:
            errors.append(('BIO_MAPPING_VERSION', f'/sources/{source_id}/version'))
        indexed[source_id] = {
            (binding['group'], binding['id'], record['iri']): binding['relation']
            for record in source['records']
            for binding in record['bindings']
        }

    for group, terms in document['vocabularies'].items():
        for index, term in enumerate(terms):
            for mapping_index, mapping in enumerate(term.get('mappings', [])):
                pointer = f'/vocabularies/{group}/{index}/mappings/{mapping_index}'
                source_id = mapping['source']
                key = (group, term['id'], mapping['iri'])
                if source_id not in indexed:
                    errors.append(('BIO_MAPPING_RELEASE', f'{pointer}/source'))
                elif key not in indexed[source_id]:
                    errors.append(('BIO_MAPPING_IRI', f'{pointer}/iri'))
                elif indexed[source_id][key] != mapping['relation']:
                    errors.append(('BIO_MAPPING_RELATION', f'{pointer}/relation'))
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
    snapshot = root / 'biostasis-mappings-1.json'
    try:
        catalogue = load(args.catalogue) if args.catalogue else None
        document = load(vocabulary)
        vocabulary_errors = check_vocabulary(document)
        results = [(vocabulary, vocabulary_errors),
                   (registry, check_registry(load(old), load(registry), catalogue))]
        if not vocabulary_errors:
            results.append((snapshot, check_mapping_snapshot(document, load(snapshot))))
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(2, f'{error}\n')
    for path, errors in results:
        for code, pointer in errors:
            print(f'{path.name}:{pointer}: {code}')
        if not errors:
            print(f'{path.name}: OK')
    return int(any(errors for _, errors in results))


if __name__ == '__main__':
    raise SystemExit(main())
