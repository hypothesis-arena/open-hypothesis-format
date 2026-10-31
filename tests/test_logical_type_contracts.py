"""Logical type meanings preserve each selected value representation."""
import hashlib
import json
from pathlib import Path
import re

import pytest


ROOT = Path(__file__).resolve().parents[1]
MEANINGS = {
    'DistributionOrAssessment': 'Declared predictive interval or event probability with target and scale; its source binding identifies who stated it.',
    'QuantityAndSource': 'Source-literal amount or count, with its source binding retained by the surrounding record.',
    'TextAndSource': 'Source-literal procedure or justification, with the source binding supplied by its surrounding value.',
    'IntervalAndSource': 'Confidence interval for a reported estimate, retained as source-literal text or a structured record; only the structured form requires lower/upper endpoints, confidence level, contrast and scale.',
}


def read(path):
    return json.loads((ROOT / path).read_text())


def meaning(name):
    text = (ROOT / 'spec/serialized-types.md').read_text()
    pattern = r'^## Type `type:\$defs/Logical:' + re.escape(name) + r'`\n\nMeaning: ([^\n]+)'
    matches = re.findall(pattern, text, re.M)
    assert len(matches) == 1
    return matches[0]


@pytest.mark.parametrize('name', MEANINGS)
def test_meaning_states_the_full_selected_value_contract(name):
    # Direct prose comparison also distinguishes a coherently rehashed restriction.
    assert meaning(name) == MEANINGS[name]


@pytest.mark.parametrize('zone', ['predictions[]', 'evidence.lines[]'])
def test_quantity_meaning_keeps_declared_predicted_exposure(zone):
    fields = read('public/standard-1/field-catalogue.json')['fields']
    field = next(row for row in fields if row['path'] == zone + '.intervention.systemic_exposure')
    assert 'Measured or predicted' in field['definition']
    text = meaning('QuantityAndSource')
    assert 'amount or count' in text and 'measured' not in text
    assert 'source binding retained by the surrounding record' in text


def test_procedure_and_justification_are_both_type_uses():
    fields = read('public/standard-1/field-catalogue.json')['fields']
    uses = {row['path']: row for row in fields if row['logical_type'] == 'TextAndSource'}
    assert 'Analysis/test' in uses['evidence.lines[].statistical_procedure']['definition']
    assert 'Source rationale' in uses['predictions[].intercurrent_events[].justification']['definition']
    assert 'procedure or justification' in meaning('TextAndSource')
    assert 'source binding supplied by its surrounding value' in meaning('TextAndSource')


def test_interval_member_requirements_belong_to_the_structured_alternative():
    definition = read('schema/hypothesis-1.schema.json')['$defs']['Logical:IntervalAndSource']
    literal, structured = definition['anyOf']
    assert literal == {'$ref': '#/$defs/Logical%3ASourceText'}
    assert structured['type'] == 'object'
    assert set(structured['required']) == {'lower', 'upper', 'level', 'contrast', 'scale'}
    assert structured['additionalProperties'] is False
    text = meaning('IntervalAndSource')
    assert 'source-literal text or a structured record' in text
    assert 'only the structured form requires lower/upper endpoints, confidence level, contrast and scale' in text


def test_quotation_contract_is_the_source_text_shape_with_separate_check_metadata():
    schema = read('schema/hypothesis-1.schema.json')
    assert schema['$defs']['Logical:SourceQuotation'] == {'$ref': '#/$defs/Logical%3ASourceText'}
    text = meaning('SourceQuotation')
    assert text == 'Quoted source wording kept without silent rewriting; verification and reuse metadata remain separately recorded.'
    for path in ['spec/field-catalogue.json', 'public/standard-1/field-catalogue.json',
                 'spec/field-reference.json', 'public/standard-1/field-reference.json']:
        field = next(row for row in read(path)['fields'] if row['path'] == 'evidence.lines[].quote')
        assert field['logical_type'] == 'SourceQuotation'


def test_logical_type_names_do_not_assert_an_implicit_completed_check():
    schema = read('schema/hypothesis-1.schema.json')
    index = read('spec/serialized-field-contracts.json')
    names = [key.removeprefix('Logical:') for key in schema['$defs'] if key.startswith('Logical:')]
    names += [key.removeprefix('type:$defs/Logical:') for key in index['entries']
              if key.startswith('type:$defs/Logical:')]
    for path in ['spec/field-catalogue.json', 'public/standard-1/field-catalogue.json',
                 'spec/field-reference.json', 'public/standard-1/field-reference.json']:
        names += [row['logical_type'] for row in read(path)['fields']]
    for name in names:
        assert not name.startswith(('Verified', 'Validated', 'Confirmed', 'Checked')), name
    assert 'type:$defs/Logical:SourceQuotation' in index['entries']
    assert '## Type `type:$defs/Logical:SourceQuotation`' in (ROOT / 'spec/serialized-types.md').read_text()


def test_selected_companion_context_binds_current_sources_without_reusing_a_reference_record():
    from tools.companions.context import Context, REGISTRY_PATH
    from tools.companions.errors import ContractError

    assert REGISTRY_PATH == 'spec/companion-policies/context-4.json'
    context = Context.from_repo()
    registry = read(REGISTRY_PATH)
    for name, record in registry['source_files'].items():
        raw = (ROOT / record['path']).read_bytes()
        assert len(raw) == record['bytes']
        assert 'sha256:' + hashlib.sha256(raw).hexdigest() == context.identity['sources'][name]
    reference = (ROOT / 'spec/companion-policies/context-1.json').read_bytes()
    with pytest.raises(ContractError, match='^COMPANION_CONTEXT'):
        Context(reference, {}, {})
