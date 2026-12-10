"""Offline controls and single mutations for the biostasis vocabularies."""

from copy import deepcopy
from pathlib import Path

import pytest

from tools.check_biostasis_vocabulary import check_registry, check_vocabulary
from tools.strict_json import load


ROOT = Path(__file__).resolve().parents[1] / 'vocabularies'
VOCABULARY = load(ROOT / 'biostasis-1.json')
PROFILES_2 = load(ROOT / 'profiles-2.json')
PROFILES_3 = load(ROOT / 'profiles-3.json')


def test_offline_vocabulary_and_registry():
    assert check_vocabulary(VOCABULARY) == []
    assert check_registry(PROFILES_2, PROFILES_3) == []


def test_perfusion_parameter_dimensions_and_quantity_policy():
    terms = {term['id']: term for term in VOCABULARY['vocabularies']['perfusion_parameter']}
    assert {name: (term['dimension'], term['quantity_required']) for name, term in terms.items()
            if name != 'other'} == {
        'tidal_volume': ('volume', True),
        'tidal_volume_per_mass': ('volume_per_mass', True),
        'peep': ('pressure', True),
        'ventilation_rate': ('inverse_time', True),
        'sweep_gas_flow': ('volume_per_time', True),
        'dialysis': ('time', False),
        'hemofiltration': ('time', False),
        'hemoadsorption': ('time', False),
    }


DELETE = object()


def substitute(document, path, value):
    target = document
    steps = path.strip('/').split('/')
    for step in steps[:-1]:
        target = target[int(step) if isinstance(target, list) else step]
    key = int(steps[-1]) if isinstance(target, list) else steps[-1]
    if value is DELETE:
        del target[key]
    else:
        target[key] = value


@pytest.mark.parametrize(('path', 'bad_value', 'reason'), [
    ('/schema', 'ohf:biostasis@2', 'SCHEMA'),
    ('/sources', DELETE, 'SOURCES'),
    ('/vocabularies', DELETE, 'GROUPS'),
    ('/sources/ucum', False, 'SOURCE'),
    ('/sources/uberon/version', DELETE, 'VERSION'),
    ('/sources/uberon/iri', '2026-06-19', 'IRI'),
    ('/sources/uberon/license', DELETE, 'LICENSE'),
    ('/vocabularies/method', [], 'TERMS'),
    ('/vocabularies/method/0/id', DELETE, 'ID'),
    ('/vocabularies/method/1/id', 'static_cold_storage', 'DUPLICATE_ID'),
    ('/vocabularies/method/0/label', ' ', 'LABEL'),
    ('/vocabularies/method/0/source', 'unknown', 'UNKNOWN_SOURCE'),
    ('/vocabularies/specimen/0/mappings', False, 'MAPPINGS'),
    ('/vocabularies/specimen/0/mappings/0', False, 'MAPPING'),
    ('/vocabularies/specimen/0/mappings/0/relation', 'similar', 'RELATION'),
    ('/vocabularies/specimen/0/mappings/0/iri', 'UBERON:0002113', 'IRI'),
    ('/vocabularies/specimen/0/mappings/0/source', 'hosgood_2023', 'MAPPING_SOURCE'),
    ('/vocabularies/perfusion_parameter/0/id', 'flow', 'DEDICATED_PARAMETER'),
    ('/vocabularies/perfusion_parameter/0/dimension', DELETE, 'DIMENSION'),
    ('/vocabularies/perfusion_parameter/0/quantity_required', DELETE, 'QUANTITY_REQUIRED'),
])
def test_invalid_vocabulary_mutations(path, bad_value, reason):
    document = deepcopy(VOCABULARY)
    substitute(document, path, bad_value)
    assert check_vocabulary(document) == [(f'BIO_VOCAB_{reason}', path)]


@pytest.mark.parametrize(('path', 'bad_value', 'reason', 'reported_path'), [
    ('/schema', 'ohf:profiles@2', 'SCHEMA', '/schema'),
    ('/profiles/1', DELETE, 'PREDECESSOR', '/profiles'),
    ('/profiles/3/id', 'ohf:biostasis@2', 'PROFILE', '/profiles/3/id'),
    ('/profiles/3/paths/0', 'predictions[]', 'PATHS', '/profiles/3/paths'),
    ('/profiles/3/paths/1', 'profile.biostasis.studies[]', 'DUPLICATE_PATH', '/profiles/3/paths'),
])
def test_invalid_registry_mutations(path, bad_value, reason, reported_path):
    document = deepcopy(PROFILES_3)
    substitute(document, path, bad_value)
    assert check_registry(PROFILES_2, document) == [(f'BIO_REGISTRY_{reason}', reported_path)]


def test_catalogue_comparison_detects_a_missing_path():
    document = deepcopy(PROFILES_3)
    paths = document['profiles'][-1]['paths']
    catalogue = {'fields': [{'path': path} for path in paths]}
    assert check_registry(PROFILES_2, document, catalogue) == []
    paths.pop()
    assert check_registry(PROFILES_2, document, catalogue) == [('BIO_REGISTRY_CATALOGUE', '/profiles/3/paths')]
