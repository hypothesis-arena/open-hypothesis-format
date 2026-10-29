"""Normative coverage joins, with invented changes that must lose coverage."""
import json
from pathlib import Path

import pytest

from tools import check_spec_coverage as coverage
from tools.public_inputs import PUBLIC_PROFILE, selected_view

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def contract():
    return {
        'schema': json.loads((ROOT / 'schema/hypothesis-1.schema.json').read_text()),
        'text': (ROOT / 'spec/serialized-fields.md').read_text(),
        'index': json.loads((ROOT / 'spec/serialized-field-contracts.json').read_text()),
        'relation_schema': json.loads((ROOT / 'schema/hypothesis-relations-1.schema.json').read_text()),
    }


def check(data):
    return coverage.check_contracts(**data)


def test_current_normative_contract_covers_contextual_requirements(contract):
    inventory = check(contract)
    assert inventory.requirements and inventory.nonpositive and inventory.references
    assert inventory.version_clauses
    assert not coverage.relation_locations(inventory)


def test_explicit_public_view_has_the_same_normative_contract():
    direct = coverage.check_root(ROOT)
    with selected_view(ROOT, PUBLIC_PROFILE) as view:
        public = coverage.check_root(view)
    assert coverage.expected_fields(public) == coverage.expected_fields(direct)
    assert public.references == direct.references


@pytest.mark.parametrize('location', ['root', 'reference', 'conditional', 'array', 'dependency'])
def test_undocumented_required_member_refuses_at_coverage_join(contract, location):
    schema = contract['schema']
    field = {'type': 'string'}
    if location == 'root':
        schema['properties']['new_member'] = field
        schema['required'].append('new_member')
    elif location == 'reference':
        schema['$defs']['Gap']['properties']['new_member'] = field
        schema['$defs']['Gap']['required'].append('new_member')
    elif location == 'conditional':
        schema['$defs']['Gap']['allOf'].append({
            'if': {'properties': {'disposition': {'const': 'blocked'}}, 'required': ['disposition']},
            'then': {'properties': {'new_member': field}, 'required': ['new_member']},
        })
    elif location == 'array':
        schema['properties']['audit_records'] = {'type': 'array', 'items': {'$ref': '#/$defs/AuditRecord'}}
        schema['$defs']['AuditRecord'] = {'type': 'object', 'properties': {'new_member': field}, 'required': ['new_member']}
    else:
        schema['$defs']['Gap']['properties']['new_member'] = field
        schema['$defs']['Gap']['dependentRequired'] = {'reason': ['new_member']}
    with pytest.raises(coverage.CoverageGap, match=r'^UNDOCUMENTED_REQUIRED_FIELD .*new_member$'):
        check(contract)


@pytest.mark.parametrize('part', ['Meaning', 'Representation', 'Applicability'])
@pytest.mark.parametrize('key', ['record:$/id', 'type:$defs/Gap'])
def test_heading_and_index_without_explanation_do_not_cover(contract, key, part):
    pattern = '## ' + ('Type' if key.startswith('type:') else 'Field') + ' `' + key + '`'
    start = contract['text'].index(pattern)
    end = contract['text'].find('\n## ', start + len(pattern))
    end = len(contract['text']) if end < 0 else end
    block = contract['text'][start:end]
    import re
    changed, count = re.subn(r'^' + part + r': .+?(?=\n\n|\Z)', part + ': ', block, flags=re.M | re.S)
    assert count == 1
    contract['text'] = contract['text'][:start] + changed + contract['text'][end:]
    assert pattern in contract['text']
    with pytest.raises(coverage.CoverageGap, match=r'^ENTRY_EXPLANATION_(MISSING|EMPTY) '):
        check(contract)


def test_retained_heading_and_schema_derived_index_alone_are_insufficient(contract):
    contract['text'] = '\n'.join('## ' + entry['role'].title() + ' `' + key + '`\n'
                                for key, entry in contract['index']['entries'].items())
    with pytest.raises(coverage.CoverageGap, match=r'^ENTRY_EXPLANATION_MISSING '):
        check(contract)


def test_changed_explanation_is_not_authorized_by_unchanged_file_location(contract):
    contract['text'] = contract['text'].replace('Meaning: Closed root record', 'Meaning: Changed root record', 1)
    with pytest.raises(coverage.CoverageGap, match=r'^ENTRY_EXPLANATION_CHANGED type:card Meaning$'):
        check(contract)


def test_erased_applicability_contract_with_all_prose_retained_refuses(contract):
    entry = contract['index']['entries']['type:Gap/disposition']
    entry['variants'] = []
    with pytest.raises(coverage.CoverageGap, match=r'^FIELD_APPLICABILITY_OR_SHAPE_CHANGED type:Gap/disposition$'):
        check(contract)


def test_changed_conditional_value_constraint_needs_documented_contract(contract):
    contract['schema']['$defs']['Gap']['allOf'][0]['then']['properties']['query_ids']['minItems'] = 2
    with pytest.raises(coverage.CoverageGap, match=r'^(FIELD_APPLICABILITY_OR_SHAPE_CHANGED|TYPE_REPRESENTATION_CHANGED) '):
        check(contract)


def test_root_prohibition_change_is_context_not_an_undocumented_positive_field(contract):
    contract['schema']['allOf'].append({'if': {'properties': {'standard_version': {'const': '1.0'}}},
                                      'then': {'not': {'required': ['added']}}})
    with pytest.raises(coverage.CoverageGap, match=r'^ROOT_RECORD_CONTRACT_CHANGED$'):
        check(contract)


def add_relation(schema, name='additional_links'):
    schema['properties'][name] = {
        'type': 'array', 'items': {
            'type': 'object', 'properties': {'source': {'type': 'string'}, 'target': {'type': 'string'}}}}


def test_second_optional_undocumented_relation_mechanism_refuses(contract):
    add_relation(contract['schema'])
    with pytest.raises(coverage.CoverageGap, match=r'^UNDOCUMENTED_RELATION additional_links'):
        check(contract)


def test_relation_mechanism_reached_through_local_reference_also_refuses(contract):
    contract['schema']['$defs']['ExtraEdges'] = {
        'type': 'array', 'items': {'type': 'object', 'properties': {'source': {}, 'target': {}}}}
    contract['schema']['properties']['additional_links'] = {'$ref': '#/$defs/ExtraEdges'}
    with pytest.raises(coverage.CoverageGap, match=r'^UNDOCUMENTED_RELATION additional_links'):
        check(contract)


def test_documented_optional_relation_change_is_not_forbidden_by_a_count(contract):
    # Invented approval of a different contract, not permission to change the actual format.
    add_relation(contract['schema'])
    entries = contract['index']['entries']
    entries['type:card']['shape'] = coverage.card_shape(contract['schema'])
    paths = coverage.relation_locations(coverage.Inventory(contract['schema']).run())
    entries['between-card-relations']['embedded_paths'] = paths
    for path in paths:
        key = 'relation:' + path
        paragraphs = {
            'Meaning': 'Invented optional additional links between records for this control only.',
            'Representation': 'An array of objects with source and target text identifiers.',
            'Applicability': 'Optional in this invented contract; supplied elements follow this form.',
        }
        entries[key] = {'id': key, 'role': 'relation', 'content_sha256': {
            name: coverage.digest(value) for name, value in paragraphs.items()}}
        contract['text'] += '\n## Relation `' + key + '`\n\n' + '\n\n'.join(
            name + ': ' + value for name, value in paragraphs.items()) + '\n'
    assert check(contract)


def test_unused_definition_is_not_an_applicable_card_requirement(contract):
    contract['schema']['$defs']['UnusedRecord'] = {
        'type': 'object', 'required': ['uncovered_unused'], 'unhandled_unused_keyword': True}
    assert check(contract)


@pytest.mark.parametrize('keyword', ['unevaluatedProperties', 'prefixItems', '$dynamicRef'])
def test_unsupported_reachable_construct_has_named_coverage_gap(keyword):
    with pytest.raises(coverage.CoverageGap, match=r'^UNSUPPORTED_KEYWORD # ' + keyword.replace('$', r'\$') + '$'):
        coverage.Inventory({keyword: True}).run()


@pytest.mark.parametrize('ref,code', [('https://invalid.example/type', 'UNSUPPORTED_REFERENCE'),
                                       ('#/$defs/Missing', 'UNRESOLVED_REFERENCE')])
def test_reference_gaps_are_named(ref, code):
    with pytest.raises(coverage.CoverageGap, match='^' + code + ' '):
        coverage.Inventory({'$ref': ref}).run()


def test_predicate_and_prohibition_presence_do_not_become_positive_obligations():
    inventory = coverage.Inventory({
        'type': 'object', 'properties': {'optional': {'type': ['object', 'null'],
            'properties': {'value': {'type': 'string'}}, 'required': ['value']}},
        'if': {'required': ['selector']}, 'then': {'required': ['selected']},
        'else': {'required': ['fallback']}, 'not': {'required': ['forbidden']},
    }).run()
    rows = {row['path']: row for row in inventory.requirements}
    assert set(rows) == {'optional.value', 'selected', 'fallback'}
    assert rows['optional.value']['context'].parents == ('optional',)
    assert rows['optional.value']['parent_type'] == 'object'
    assert rows['selected']['context'].conditions == (('#/if@$', 'then'),)
    assert rows['fallback']['context'].conditions == (('#/if@$', 'else'),)
    assert {(row['path'], row['context'].mode) for row in inventory.nonpositive} == {
        ('selector', 'predicate'), ('forbidden', 'prohibition')}


def test_dependencies_compositions_arrays_and_dynamic_values_keep_context():
    inventory = coverage.Inventory({'properties': {
        'records': {'type': 'array', 'items': {'anyOf': [
            {'type': 'object', 'required': ['left']}, {'type': 'object', 'required': ['right']}]},
                    'contains': {'required': ['special']}},
        'lookup': {'additionalProperties': {'required': ['label']}},
    }, 'dependentRequired': {'trigger': ['dependent']}}).run()
    rows = {row['path']: row for row in inventory.requirements}
    assert set(rows) == {'records[].left', 'records[].right', 'records[].special', 'lookup{}.label', 'dependent'}
    assert rows['dependent']['context'].dependencies == (('#/dependentRequired', '$', 'trigger'),)
    assert rows['records[].left']['context'].branches[-1][1:3] == ('anyOf', 0)
    assert rows['records[].right']['context'].branches[-1][1:3] == ('anyOf', 1)
    assert rows['records[].special']['context'].branches[-1][1:3] == ('contains', 'some-element')
    assert rows['lookup{}.label']['context'].parents == ('lookup', 'lookup{}')


def test_format_conditions_narrow_versions_without_requiring_predicate_fields():
    inventory = coverage.Inventory({'properties': {'standard_version': {'enum': ['1.0', '1.4']}},
        'if': {'properties': {'standard_version': {'const': '1.4'}}, 'required': ['standard_version']},
        'then': {'required': ['modern']}, 'else': {'required': ['earlier']}}).run()
    assert [(row['path'], row['versions']) for row in inventory.requirements] == [
        ('modern', ('1.4',)), ('earlier', ('1.0',))]
    assert [row['path'] for row in inventory.nonpositive] == ['standard_version']
    assert all(row['version_context'] == ('#/if@$',) for row in inventory.requirements)


def test_reused_type_conditions_keep_separate_instance_namespaces():
    schema = {'properties': {'left': {'$ref': '#/$defs/Choice'}, 'right': {'$ref': '#/$defs/Choice'}},
              '$defs': {'Choice': {'if': {'required': ['selector']},
                                  'then': {'oneOf': [{'required': ['a']}, {'required': ['b']}]}}}}
    inventory = coverage.Inventory(schema).run()
    assert set(inventory.conditions) == {'#/$defs/Choice/if@left', '#/$defs/Choice/if@right'}
    for row in inventory.requirements:
        side = row['parent']
        assert row['context'].conditions == (('#/$defs/Choice/if@' + side, 'then'),)
        variant = coverage.required_variant(inventory, row)
        assert variant['conditions'][0]['at'] == '@parent'
        assert variant['choices'][0]['at'] == '@parent'


def test_reference_cycles_are_bounded_and_retained():
    inventory = coverage.Inventory({'$ref': '#/$defs/Node', '$defs': {'Node': {
        'type': 'object', 'required': ['name'], 'properties': {
            'name': {'type': 'string'}, 'child': {'$ref': '#/$defs/Node'}}}}}).run()
    assert [row['path'] for row in inventory.requirements] == ['name']
    assert len(inventory.cycles) == 1
    assert inventory.cycles[0]['ref'] == '#/$defs/Node'
    assert inventory.cycles[0]['path'] == 'child'


def test_recursion_requires_an_explicit_documented_type_contract():
    schema = {'type': 'object', 'properties': {'child': {'$ref': '#/$defs/Node'}},
              '$defs': {'Node': {'type': 'object', 'properties': {'next': {'$ref': '#/$defs/Node'}}}}}
    entries = {
        'type:card': {'role': 'type', 'shape': coverage.card_shape(schema)},
        'type:$defs/Node': {'role': 'type', 'shape': coverage.shape(schema['$defs']['Node'])},
        'between-card-relations': {'role': 'relation', 'artifact_id': 'ohf:hypothesis-relations@1',
                                   'container': 'edges', 'embedded_paths': []},
    }
    text = ''
    for key, entry in entries.items():
        paragraphs = {'Meaning': 'An invented record for the bounded recursion control.',
                      'Representation': 'An object whose optional next member selects the same type.',
                      'Applicability': 'Only a supplied object selects this recursive form.'}
        entry.update(id=key, content_sha256={k: coverage.digest(v) for k, v in paragraphs.items()})
        text += '\n## ' + entry['role'].title() + ' `' + key + '`\n\n' + '\n\n'.join(
            k + ': ' + v for k, v in paragraphs.items()) + '\n'
    relation = {'$id': 'ohf:hypothesis-relations@1', 'properties': {'edges': {'type': 'array'}}}
    index = {'format': 'ohf-spec-field-contracts/1', 'entries': entries}
    with pytest.raises(coverage.CoverageGap, match=r'^UNDOCUMENTED_RECURSION type:\$defs/Node$'):
        coverage.check_contracts(schema, text, index, relation)
    entries['type:$defs/Node']['recursive'] = True
    assert coverage.check_contracts(schema, text, index, relation).cycles


def test_unreachable_boolean_branch_is_not_a_card_obligation():
    inventory = coverage.Inventory({'if': False, 'then': {'required': ['impossible']},
                                     'else': {'required': ['applicable']}}).run()
    assert [row['member'] for row in inventory.requirements] == ['applicable']


def test_allof_and_reference_sibling_requirements_are_both_retained():
    inventory = coverage.Inventory({'$ref': '#/$defs/Shared', 'required': ['sibling'],
        'allOf': [{'required': ['combined']}], '$defs': {'Shared': {'required': ['referenced']}}}).run()
    rows = {row['member']: row for row in inventory.requirements}
    assert set(rows) == {'referenced', 'sibling', 'combined'}
    assert rows['referenced']['context'].refs == ('#/$defs/Shared',)
    assert rows['combined']['context'].branches == (('#', 'allOf', 0, '$'),)


def test_unhandled_nested_negation_refuses_instead_of_silently_losing_context():
    with pytest.raises(coverage.CoverageGap, match=r'^UNSUPPORTED_NESTED_NEGATION #/not$'):
        coverage.Inventory({'not': {'not': {'required': ['value']}}}).run()


@pytest.mark.parametrize('link', ['serialized-fields.md', 'serialized-field-contracts.json'])
def test_each_contract_source_must_be_named_in_normative_readme(contract, tmp_path, link):
    (tmp_path / 'spec').mkdir()
    readme = (ROOT / 'spec/README.md').read_text().replace('](' + link + ')', '](elsewhere)')
    (tmp_path / 'spec/README.md').write_text(readme)
    with pytest.raises(coverage.CoverageGap, match=r'^ENTRY_SOURCE_NOT_NAMED_NORMATIVE '):
        coverage.check_root(tmp_path)
