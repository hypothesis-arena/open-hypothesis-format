"""Normative coverage joins, with invented changes that must lose coverage."""
import json
from pathlib import Path

import pytest

from tools import check_spec_coverage as coverage
from tools.public_inputs import PUBLIC_PROFILE, selected_view
from tools.spec_applicability import build_applicability, render_applicability, predicate_text
from tools import spec_reuse as reuse

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def contract():
    return {
        'schema': json.loads((ROOT / 'schema/hypothesis-1.schema.json').read_text()),
        'text': coverage.read_prose(ROOT),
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
    index = {'format': 'ohf-spec-field-contracts/1', 'entries': entries, 'applicability': {}}
    with pytest.raises(coverage.CoverageGap, match=r'^UNDOCUMENTED_RECURSION type:\$defs/Node$'):
        coverage.check_contracts(schema, text, index, relation)
    entries['type:$defs/Node']['recursive'] = True
    inventory = coverage.Inventory(schema).run()
    facts, paths = build_applicability(inventory)
    index['applicability'] = facts
    templates, cases = reuse.source_forms(inventory, paths, coverage.shape)
    assert not templates
    uses = reuse.using_fields(paths)
    for key, selected in paths.items():
        if key not in entries:
            entries[key] = {'id': key, 'role': 'field'}
        entry = entries[key]
        if key in cases:entry['source_forms'] = cases[key]
        if reuse.shared(key):entry['using_fields'] = uses[key]
        entry['applicability_paths'] = selected
    text = ''
    for key, entry in entries.items():
        paragraphs = {'Meaning': 'An invented bounded recursion contract for this control.'}
        if key == 'between-card-relations':
            paragraphs.update(Representation='An array of detached relation records.', Applicability='Only when a detached relation is recorded.')
        else:
            paragraphs['Representation'] = reuse.representation(key, entry)
            paragraphs['Applicability'] = (reuse.reusable_applicability(key, entry, uses[key]) if reuse.shared(key)
                                           else render_applicability(paths[key], facts, entry['role']))
        entry['content_sha256'] = {k: coverage.digest(v) for k, v in paragraphs.items()}
        text += '\n## ' + entry['role'].title() + ' `' + key + '`\n\n' + '\n\n'.join(k + ': ' + v for k, v in paragraphs.items()) + '\n'
    text += '\n## Link index\n\n' + '\n'.join('[' + reuse.reference_id(k) + ']: ' + reuse.target(k) for k in paths)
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


def replace_applicability(contract, key, transform):
    """A paired poison updates the hash, so a hash pin cannot kill it."""
    import re
    start = contract['text'].index('## Field `' + key + '`')
    end = contract['text'].find('\n## ', start + 5)
    end = len(contract['text']) if end < 0 else end
    block = contract['text'][start:end]
    match = re.search(r'^Applicability: ([^\n]*(?:\n[^\n]+)*)', block, re.M)
    assert match
    new = transform(match.group(1))
    assert new != match.group(1)
    contract['text'] = contract['text'][:start] + block[:match.start(1)] + new + block[match.end(1):] + contract['text'][end:]
    contract['index']['entries'][key]['content_sha256']['Applicability'] = coverage.digest(new)


@pytest.mark.parametrize('property_', ['Formats', 'Containment', 'Requiredness', 'Prohibitions'])
def test_wrong_applicability_property_refuses_even_with_updated_paragraph_hash(contract, property_):
    import re
    key = 'record:author.generator/kind'
    replace_applicability(contract, key, lambda text: re.sub(
        r'^- ' + property_ + r': .+$', '- ' + property_ + ': Incorrect declared property.', text, flags=re.M))
    with pytest.raises(coverage.CoverageGap, match=r'^ENTRY_APPLICABILITY_PROPERTY_CHANGED .* ' + property_ + '$'):
        check(contract)


def test_old_generic_applicability_with_new_hash_is_not_a_description(contract):
    replace_applicability(contract, 'record:author.generator/kind', lambda _: (
        'Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children.'))
    with pytest.raises(coverage.CoverageGap, match=r'^ENTRY_APPLICABILITY_PROPERTY_SYNTAX '):
        check(contract)


@pytest.mark.parametrize('property_', ['formats', 'containment', 'requiredness', 'prohibitions'])
def test_changed_index_property_cannot_redeclare_schema_applicability(contract, property_):
    path = 'author.generator.kind'
    contract['index']['applicability'][path][property_] = ['incorrect property']
    with pytest.raises(coverage.CoverageGap, match=r'^APPLICABILITY_PROPERTY_CHANGED ' + path + ' ' + property_ + '$'):
        check(contract)


def test_generator_kind_reader_can_follow_required_parents_and_formats(contract):
    facts = contract['index']['applicability']['author.generator.kind']
    assert facts['formats'] == ['1.0', '1.1', '1.2', '1.3', '1.4']
    assert [v['path'] for v in facts['containment']] == ['$', 'author', 'author.generator']
    assert [v['presence']['kind'] for v in facts['containment']] == ['root', 'required_by_forms', 'required_by_forms']
    assert facts['requiredness']['kind'] == 'required_by_forms'
    assert all(not item['conditions'] and not item['choices'] and not item['dependencies']
               for item in facts['requiredness']['rules'])
    assert not facts['prohibitions']
    key = 'record:author.generator/kind'
    start = contract['text'].index('## Field `' + key + '`')
    end = contract['text'].find('\n## ', start + 5)
    text = contract['text'][start:end]
    assert '`author` is required' in text and '`author.generator` is required' in text
    assert '`author.generator.kind` is required' in text


def test_concrete_formats_account_for_ancestor_prohibitions_and_forced_types():
    schema = {'properties': {'standard_version': {'enum': ['1.0', '1.4']},
        'record': {'type': 'object', 'properties': {'value': {'type': ['object', 'string'],
            'properties': {'number': {'type': 'string'}}, 'required': ['number']},
            'extra': {'type': 'object', 'properties': {'id': {}}, 'required': ['id']}}}},
        'if': {'properties': {'standard_version': {'const': '1.0'}}, 'required': ['standard_version']},
        'then': {'properties': {'record': {'not': {'required': ['extra']},
                    'properties': {'value': {'type': 'string'}}}}}}
    facts, _ = build_applicability(coverage.Inventory(schema).run())
    assert facts['record.value.number']['formats'] == ['1.4']
    assert facts['record.extra.id']['formats'] == ['1.4']
    assert facts['record.extra.id']['containment'][1]['presence']['kind'] == 'optional'
    assert facts['record.extra.id']['prohibitions'][0]['at'] == 'record'


def test_conditional_requiredness_names_then_else_and_dependency_triggers():
    schema = {'properties': {'standard_version': {'enum': ['1.4']}},
              'if': {'required': ['selector']}, 'then': {'required': ['on']},
              'else': {'required': ['off']}, 'dependentRequired': {'trigger': ['linked']}}
    facts, _ = build_applicability(coverage.Inventory(schema).run())
    on = facts['on']['requiredness']['rules'][0]['conditions'][0]
    off = facts['off']['requiredness']['rules'][0]['conditions'][0]
    assert on == {'at': '$', 'predicate': {'required': ['selector']}, 'branch': 'then'}
    assert off == {**on, 'branch': 'else'}
    assert facts['linked']['requiredness']['rules'][0]['dependencies'] == [{'at': '$', 'member': 'trigger'}]


def test_not_required_conjunction_does_not_falsely_prohibit_each_member():
    schema = {'properties': {'standard_version': {'enum': ['1.4']}}, 'required': ['a'],
              'not': {'required': ['a', 'b']}}
    facts, _ = build_applicability(coverage.Inventory(schema).run())
    assert facts['a']['formats'] == ['1.4']
    assert facts['a']['prohibitions'][0]['predicate'] == {'required': ['a', 'b']}


def test_predicate_wording_is_stable_after_canonical_index_roundtrip():
    node = {'properties': {'z': {'const': 'last'}, 'a': {'const': 'first'}},
            'selectors': {'y': {'const': 'right'}, 'b': {'const': 'left'}}}
    retained = json.loads(coverage.canonical(node))
    assert predicate_text(node, 'record') == predicate_text(retained, 'record')


def test_boolean_cannot_alias_a_numeric_applicability_branch(contract):
    for path, fact in contract['index']['applicability'].items():
        for rule in fact['requiredness']['rules']:
            for choice in rule['choices']:
                if type(choice['option']) is int and choice['option'] in (0, 1):
                    choice['option'] = bool(choice['option'])
                    with pytest.raises(coverage.CoverageGap, match=r'^APPLICABILITY_PROPERTY_CHANGED .* requiredness$'):
                        check(contract)
                    return
    pytest.fail('No actual branch selector was exercised')


def rewrite_paragraph(contract, key, name, transform):
    import re
    role = contract['index']['entries'][key]['role'].title()
    start = contract['text'].index('## ' + role + ' `' + key + '`')
    end = contract['text'].find('\n## ', start + 5)
    end = len(contract['text']) if end < 0 else end
    body = contract['text'][start:end]
    found = re.search(r'^' + name + r': ([^\n]*(?:\n[^\n]+)*)', body, re.M)
    assert found
    replacement = transform(found[1])
    assert replacement != found[1]
    contract['text'] = contract['text'][:start] + body[:found.start(1)] + replacement + body[found.end(1):] + contract['text'][end:]
    contract['index']['entries'][key]['content_sha256'][name] = coverage.digest(replacement)


def test_shared_contracts_link_to_concrete_using_fields_with_retained_properties(contract):
    entries = contract['index']['entries']
    for key in ['type:$defs/Logical:SourceText', 'wrapper:added/value', 'type:reference/kind']:
        entry = entries[key]
        assert len(entry['using_fields']) > 20
        for path, owner in entry['using_fields'].items():
            assert path in contract['index']['applicability']
            assert owner.startswith(('record:', 'use:'))
            assert entries[owner]['role'] == 'field'
            assert entries[owner]['applicability_paths']
    using = entries['use:added.layers.core.statement']
    assert using['applicability_paths'] == ['added.layers.core.statement']
    assert contract['index']['applicability']['added.layers.core.statement']['requiredness']['kind'] == 'optional'


@pytest.mark.parametrize('poison', ['missing', 'extra', 'duplicate'])
def test_shared_using_link_set_refuses_changes_even_with_new_hash(contract, poison):
    import re
    key = 'wrapper:added/value'
    def change(text):
        line = re.search(r'^- Using fields: (.+)\.$', text, re.M)
        links = re.findall(r'\[`[^`]+`\]\[r[0-9a-f]{8}\]', line[1])
        assert links
        if poison == 'missing':new = ', '.join(links[1:])
        elif poison == 'extra':new = line[1] + ', ' + reuse.link('record:$/id')
        else:new = line[1] + ', ' + links[0]
        return text[:line.start(1)] + new + text[line.end(1):]
    rewrite_paragraph(contract, key, 'Applicability', change)
    with pytest.raises(coverage.CoverageGap, match=r'^SHARED_USING_LINKS_CHANGED '):
        check(contract)


def test_shared_using_path_cannot_be_reassigned_to_an_unrelated_field(contract):
    entry = contract['index']['entries']['wrapper:added/value']
    path = next(iter(entry['using_fields']))
    entry['using_fields'][path] = 'record:$/id'
    with pytest.raises(coverage.CoverageGap, match=r'^SHARED_USING_FIELDS_CHANGED '):
        check(contract)


def test_reference_definition_must_resolve_to_the_actual_using_entry(contract):
    owner = next(iter(contract['index']['entries']['wrapper:added/value']['using_fields'].values()))
    source = '[' + reuse.reference_id(owner) + ']: ' + reuse.target(owner)
    assert source in contract['text']
    contract['text'] = contract['text'].replace(source, '[' + reuse.reference_id(owner) + ']: ' + reuse.target('record:$/id'))
    with pytest.raises(coverage.CoverageGap, match=r'^SHARED_USING_LINK_TARGET_CHANGED '):
        check(contract)


def test_reuse_does_not_hide_concrete_using_field_applicability(contract):
    replace_applicability(contract, 'use:added.layers.core.statement', lambda text: text.replace(
        '- Requiredness: Optional in the containing object.', '- Requiredness: Required in the containing object.'))
    with pytest.raises(coverage.CoverageGap, match=r'^ENTRY_APPLICABILITY_PROPERTY_CHANGED .* Requiredness$'):
        check(contract)


def test_missing_using_entry_cannot_be_replaced_by_a_shared_anchor(contract):
    key = 'use:added.layers.core.statement'
    start = contract['text'].index('## Field `' + key + '`')
    end = contract['text'].find('\n## ', start + 5)
    contract['text'] = contract['text'][:start] + contract['text'][end:]
    contract['index']['entries'].pop(key)
    with pytest.raises(coverage.CoverageGap, match=r'^UNDOCUMENTED_USING_FIELD '):
        check(contract)


def test_shared_member_must_link_its_actual_parent_contract(contract):
    contract['index']['entries']['type:reference/kind']['member_contracts'] = ['type:card']
    with pytest.raises(coverage.CoverageGap, match=r'^SHARED_MEMBER_FORMS_CHANGED '):
        check(contract)


def test_named_representation_forms_are_checked_beyond_paragraph_hash(contract):
    rewrite_paragraph(contract, 'type:$defs/Logical:RightsTerms', 'Representation',
                      lambda text: text.replace('allOf', 'anyOf', 1))
    with pytest.raises(coverage.CoverageGap, match=r'^REPRESENTATION_FORMS_CHANGED '):
        check(contract)


def test_documentation_stays_bounded_and_choices_are_not_recursive_inline_lines(contract):
    pages = [(ROOT / 'spec' / name).read_bytes() for name in coverage.PROSE_FILES]
    assert sum(map(len, pages)) < 1280 * 1024
    assert max(map(len, pages)) < 448 * 1024
    entries = coverage.parse_entries(contract['text'], contract['index'])
    assert max(len(match[0].encode()) for match in coverage.BLOCK.finditer(contract['text'])) < 20 * 1024
    assert max(len(line.encode()) for entry in entries.values()
               for line in entry['paragraphs']['Representation'].splitlines()) < 2048


def test_oversized_entry_has_an_intended_readability_refusal(contract):
    rewrite_paragraph(contract, 'record:$/id', 'Representation', lambda text: text + ' detail' * 3500)
    with pytest.raises(coverage.CoverageGap, match=r'^ENTRY_TOO_LARGE '):
        check(contract)


def test_oversized_prose_page_refuses_before_reading_the_other_pages(tmp_path):
    (tmp_path / 'spec').mkdir()
    (tmp_path / 'spec' / coverage.PROSE_FILES[0]).write_bytes(b'x' * (448 * 1024 + 1))
    with pytest.raises(coverage.CoverageGap, match=r'^PROSE_PAGE_TOO_LARGE '):
        coverage.read_prose(tmp_path)


def test_unresolved_presentation_form_is_named_instead_of_becoming_empty_text():
    with pytest.raises(reuse.ReuseGap, match=r'^REPRESENTATION_FORM_UNRESOLVED$'):
        reuse.shape_representation([])


def test_source_objects_in_array_items_have_their_own_reusable_form(contract):
    path = 'author.layers.core.names[]'
    entry = contract['index']['entries']['use:' + path]
    forms = entry['source_forms'][path]
    actual = reuse.using_forms(coverage.Inventory(contract['schema']).run(), path, coverage.shape)
    assert actual == forms
    objects = [v['shape'] for v in forms if v['at'] == 'field' and isinstance(v['shape'], dict)
               and {'value', 'locator'} <= set(v['shape'].get('members', []))]
    assert objects and all({'value', 'locator'} <= set(v['required']) for v in objects)
    owners = contract['index']['entries']['wrapper:author/value']['member_contracts']
    assert any(path in contract['index']['entries'][owner]['using_fields'] for owner in owners)


def test_boolean_cannot_replace_a_numeric_type_constraint_even_with_reworded_prose(contract):
    key = 'type:$defs/Logical:SourceText'
    entry = contract['index']['entries'][key]
    assert type(entry['shape']['minLength']) is int and entry['shape']['minLength'] == 1
    entry['shape']['minLength'] = True
    rewrite_paragraph(contract, key, 'Representation', lambda _: reuse.representation(key, entry))
    with pytest.raises(coverage.CoverageGap, match=r'^TYPE_REPRESENTATION_CHANGED '):
        check(contract)


@pytest.mark.parametrize('keys', [
    ('type:$defs/ChallengeSearch', 'type:$defs/Gap'),
    ('type:Gap/disposition', 'type:Gap/path'),
    ('between-card-relations', 'type:card'),
])
@pytest.mark.parametrize('poison', ['swap', 'move_to_other_entry', 'move_later_to_first', 'move_between_paragraphs'])
def test_physical_locators_belong_to_the_immediately_following_entry(tmp_path, poison, keys):
    import re
    (tmp_path / 'spec').mkdir()
    for name in coverage.PROSE_FILES:
        (tmp_path / 'spec' / name).write_bytes((ROOT / 'spec' / name).read_bytes())
    assert coverage.read_prose(tmp_path) == coverage.read_prose(ROOT)
    path = tmp_path / 'spec' / reuse.page(keys[0])
    assert reuse.page(keys[0]) == reuse.page(keys[1])
    text = path.read_text()
    index = json.loads((ROOT / 'spec/serialized-field-contracts.json').read_text())
    tags = ['<a id="' + reuse.anchor(key) + '"></a>' for key in keys]
    if poison == 'swap':
        # Byte-exact distinguishing stimulus from the independent review.
        changed = text.replace(tags[0], 'REVIEW_ONLY_ANCHOR_SWAP').replace(tags[1], tags[0]).replace('REVIEW_ONLY_ANCHOR_SWAP', tags[1])
    elif poison == 'move_to_other_entry':
        changed = text.replace(tags[0], '', 1).replace(tags[1], tags[0] + '\n\n' + tags[1], 1)
    elif poison == 'move_later_to_first':
        changed = text.replace(tags[1], '', 1).replace(tags[0], tags[1] + '\n\n' + tags[0], 1)
    else:
        changed = text.replace(tags[0], '', 1)
        start = changed.index('## ' + index['entries'][keys[1]]['role'].title() + ' `' + keys[1] + '`')
        at = changed.index('\n\nRepresentation:', start)
        changed = changed[:at] + '\n\n' + tags[0] + changed[at:]
    ids = lambda value: sorted(re.findall(r'<a id="([^"]+)"></a>', value))
    assert changed != text and ids(changed) == ids(text)
    path.write_text(changed)
    # Explanations, index and target URLs are identical; only physical ownership changes.
    mutant_prose = '\n\n'.join((tmp_path / 'spec' / name).read_text() for name in coverage.PROSE_FILES)
    coverage.parse_entries(mutant_prose, index)
    with pytest.raises(coverage.CoverageGap, match=r'^ENTRY_LOCATOR_OWNER_CHANGED '):
        coverage.read_prose(tmp_path)


def test_physical_locator_may_have_blank_lines_before_its_own_entry(tmp_path):
    (tmp_path / 'spec').mkdir()
    for name in coverage.PROSE_FILES:
        (tmp_path / 'spec' / name).write_bytes((ROOT / 'spec' / name).read_bytes())
    path = tmp_path / 'spec/serialized-types.md'
    text = path.read_text()
    key = 'type:$defs/ChallengeSearch'
    tag = '<a id="' + reuse.anchor(key) + '"></a>'
    path.write_text(text.replace(tag + '\n\n## Type `' + key + '`', tag + '\n\n\n\n## Type `' + key + '`', 1))
    assert coverage.read_prose(tmp_path)


def test_simple_delegated_meanings_link_to_the_exact_existing_field_heading(contract):
    import re
    headings = re.findall(r'^### `([^`]+)`', (ROOT / 'spec/fields.md').read_text(), re.M)
    slug = lambda value: re.sub(r'[^a-z0-9_-]', '', value.lower())
    assert len({slug(value) for value in headings}) == len(headings)
    checked = 0
    entries = coverage.parse_entries(contract['text'], contract['index'])
    for key, entry in entries.items():
        if not key.startswith('use:'):continue
        match = re.fullmatch(r'The (?:author|added|declared) \[([^\]]+)\]\((fields\.md(?:#[^)]*)?)\) field\.', entry['paragraphs']['Meaning'])
        if match and match[1] in headings:
            assert match[2] == 'fields.md#' + slug(match[1])
            checked += 1
    assert checked


@pytest.mark.parametrize('link', coverage.PROSE_FILES + ['serialized-field-contracts.json'])
def test_each_contract_source_must_be_named_in_normative_readme(contract, tmp_path, link):
    (tmp_path / 'spec').mkdir()
    readme = (ROOT / 'spec/README.md').read_text().replace('](' + link + ')', '](elsewhere)')
    (tmp_path / 'spec/README.md').write_text(readme)
    with pytest.raises(coverage.CoverageGap, match=r'^ENTRY_SOURCE_NOT_NAMED_NORMATIVE '):
        coverage.check_root(tmp_path)


@pytest.mark.parametrize(('logical_path', 'entry_key'), [
    ('predictions[].equivalence_bounds', 'type:$defs/Logical:IntervalAndRule'),
    ('predictions[].predictive_uncertainty', 'type:$defs/Logical:DistributionOrAssessment'),
    ('profile.dose_response.range', 'type:$defs/Logical:QuantityInterval'),
])
def test_shared_meanings_reuse_their_catalogue_definitions_verbatim(contract, logical_path, entry_key):
    catalogue = json.loads((ROOT / 'public/standard-1/field-catalogue.json').read_text())
    definitions = [row['definition'] for row in catalogue['fields'] if row['path'] == logical_path]
    assert len(definitions) == 1
    entries = coverage.parse_entries(contract['text'], contract['index'])
    assert entries[entry_key]['paragraphs']['Meaning'] == definitions[0]
