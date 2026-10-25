"""Synthetic context-binding regressions; these are not scientific judgments."""
import copy
import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator

from tools import check_ledger as ledger
from tools.content_hash import content_hash

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / 'schema/hypothesis-1.schema.json').read_text())
BUDGET = SCHEMA['properties']['added']['properties']['budget']
BUDGET_CARD = {'properties': {'added': {'properties': {'budget': BUDGET}}},
               'allOf': [c for c in SCHEMA['allOf']
                         if c.get('if', {}).get('properties', {}).get('standard_version') == {'const': '1.4'}]}


def budget_errors(budget):
    return list(Draft202012Validator(BUDGET_CARD).iter_errors(
        {'standard_version': '1.4', 'added': {'budget': budget}}))
DIRECTION = '/added/layers/evidence/lines/0/direction|src'


def sourced(value):
    return {'value': value, 'src': 's'}


def card_for(kind='atom'):
    core = {
        'statement': sourced('A fictional claim.'), 'kind': sourced('effect'),
        'scope': sourced('Mammals'), 'context': sourced(['At room temperature']),
        'assumptions': sourced([{'id': 'as1', 'text': 'Stable conditions'}]),
        'falsification_condition': sourced('No effect under matched conditions'),
        'atoms': [
            {'id': 'a_root', 'parent_ref': None, 'operator': sourced('AND'),
             'statement': sourced('Root claim'), 'scope': sourced('Adult mammals'),
             'context_override': sourced({'temperature': '20 C'})},
            {'id': 'a_child', 'parent_ref': 'a_root', 'operator': sourced('AND'),
             'statement': sourced('Child claim'), 'scope': sourced('Female adults'),
             'context_override': sourced({'diet': 'standard'}),
             'modality': sourced('possible'), 'claim_type': sourced('effect'),
             'role': sourced('main'), 'triple': sourced({'subject': 'x', 'relation': 'r', 'object': 'y'}),
             'requires': ['a_required'], 'contradicts': ['a_other']},
            {'id': 'a_required', 'parent_ref': None, 'statement': sourced('Required condition')},
            {'id': 'a_other', 'parent_ref': None, 'statement': sourced('Contradicting condition')},
        ],
    }
    prediction = {'id': 'p1', 'population': sourced('Female adults'),
                  'system': {k: sourced(k + ' condition') for k in (
                      'taxon', 'taxon_id', 'strain_or_line', 'sex', 'age_at_start', 'assessment_age',
                      'site', 'kind', 'environment', 'spatial_scale', 'temporal_scale')},
                  'intervention': {k: sourced(k + ' condition') for k in (
                      'agent', 'dose', 'regimen', 'duration', 'route', 'formulation',
                      'nominal_concentration', 'measured_concentration', 'intake', 'systemic_exposure')},
                  **{k: sourced(k + ' condition') for k in (
                      'comparator', 'control_reference', 'control_quality', 'control_type',
                      'endpoint', 'endpoint_orientation', 'endpoint_kind', 'summary_measure',
                      'intercurrent_events', 'missing_data_plan', 'direction', 'threshold',
                      'equivalence_bounds', 'horizon', 'age_window', 'effect_modifiers',
                      'predictive_uncertainty', 'intermediate_tests', 'form', 'epistemic_status',
                      'role', 'resolution', 'relational_prediction', 'known_result_ref',
                      'experimental_unit', 'test_plan_ref', 'test_cost', 'existing_data_tests',
                      'also_expected_under')},
                  'derives_from_atom_refs': ['a_child']}
    layers = {'core': core, 'predictions': [prediction],
              'profile': {'domain': sourced(['none'])},
              'mechanism': {'entities': [{'id': 'ent_x', 'label': 'X'},
                                         {'id': 'ent_y', 'label': 'Y'}],
                            'steps': [{'id': 'step1', 'subject_ref': 'ent_x',
                                       'object_ref': 'ent_y', 'relation': sourced('causes'),
                                       'sign': sourced('positive'), 'context': sourced('In adults')}]},
              'evidence': {'lines': [{'id': 'e1', 'target_ref': 'a_child' if kind == 'atom' else 'p1',
                                     'direction': sourced('supports')}]}}
    return {'id': 'h_fictional-binding', 'version': 1, 'standard_version': '1.4',
            'identity': {'proposition_id': 'h_fictional-binding', 'version': 1},
            'author': {'layers': {'core': {'statement': sourced('Original claim'),
                                          'scope': sourced('Mammals'),
                                          'atoms': copy.deepcopy(core['atoms'])},
                                  'predictions': [copy.deepcopy(prediction)]}},
            'added': {'layers': layers, 'integrity': {'entailment': []},
                      'at': '2026-01-01T00:00:00Z',
                      'budget': {'model_calls': 0, 'http_requests': 0,
                                 'input_tokens': None, 'output_tokens': None},
                      'sources': {'s': {'accessed_at': '2026-01-01T00:00:00Z'}}}}


def ledger_for(card):
    checks = []
    for item in ledger.value_items(card):
        checks.append({'pointer': item['pointer'], 'basis': item['basis'],
                       'verdict': 'entails', 'checked_at': '2026-01-02T00:00:00Z'})
    card['added']['integrity']['entailment'] = checks
    card['content_hash'] = content_hash(card)
    result = ledger.new_ledger(card)
    records = {ledger.key_of(r): r for r in checks}
    for item in ledger.value_items(card):
        ledger.add_entry(result, ledger.key_of(item),
                         ledger.entry(dict(item, source_passage='Synthetic passage'), records[ledger.key_of(item)]))
    return result


def path_value(card, path):
    for token in path:
        card = card[token]
    return card


ATOM = ('added', 'layers', 'core', 'atoms')
PREDICTION = ('added', 'layers', 'predictions', 0)
MUTATIONS = [
    ('atom', ATOM + (1, key, 'value'))
    for key in ('statement', 'scope', 'context_override', 'operator', 'modality', 'claim_type', 'role', 'triple')
] + [
    ('atom', ATOM + (0, key, 'value')) for key in ('statement', 'scope', 'context_override', 'operator')
] + [('atom', ATOM + (2, 'statement', 'value')), ('atom', ATOM + (3, 'statement', 'value'))] + [
    ('atom', ('added', 'layers', 'core', key, 'value'))
    for key in ('statement', 'kind', 'scope', 'context', 'assumptions', 'falsification_condition')
] + [('atom', ('author', 'layers', 'core', 'scope', 'value'))] + [
    ('prediction', PREDICTION + (key, 'value')) for key in (
        'population', 'comparator', 'control_reference', 'control_quality', 'control_type',
        'endpoint', 'endpoint_orientation', 'endpoint_kind', 'summary_measure',
        'intercurrent_events', 'missing_data_plan', 'direction', 'threshold', 'equivalence_bounds',
        'horizon', 'age_window', 'effect_modifiers', 'predictive_uncertainty', 'intermediate_tests',
        'form', 'epistemic_status', 'role', 'resolution', 'relational_prediction', 'known_result_ref',
        'experimental_unit', 'test_plan_ref', 'test_cost', 'existing_data_tests', 'also_expected_under')
] + [
    ('prediction', PREDICTION + ('system', key, 'value')) for key in (
        'taxon', 'taxon_id', 'strain_or_line', 'sex', 'age_at_start', 'assessment_age', 'site',
        'kind', 'environment', 'spatial_scale', 'temporal_scale')
] + [
    ('prediction', PREDICTION + ('intervention', key, 'value')) for key in (
        'agent', 'dose', 'regimen', 'duration', 'route', 'formulation',
        'nominal_concentration', 'measured_concentration', 'intake', 'systemic_exposure')
] + [('prediction', ATOM + (0, 'scope', 'value')),
     ('prediction', ATOM + (1, 'statement', 'value')),
     ('atom', ('author', 'layers', 'core', 'atoms', 0, 'scope', 'value')),
     ('prediction', ('author', 'layers', 'predictions', 0, 'horizon', 'value'))]


@pytest.mark.parametrize('kind,path', MUTATIONS, ids=lambda v: '/'.join(map(str, v)) if isinstance(v, tuple) else v)
def test_scientific_condition_change_invalidates_direction(kind, path):
    card = card_for(kind)
    old = ledger_for(card)
    assert ledger.check(card, old) == []
    previous = ledger.value_sha256(ledger.target_statement(card, card['added']['layers']['evidence']['lines'][0]))
    parent = path_value(card, path[:-1])
    current = parent[path[-1]]
    parent[path[-1]] = current + ' changed' if isinstance(current, str) else {'changed': current}
    target = ledger.target_statement(card, card['added']['layers']['evidence']['lines'][0])
    assert ledger.value_sha256(target) != previous
    # Deliberately update outer hashes: the direction check itself must still become stale.
    card['content_hash'] = old['content_hash'] = content_hash(card)
    errors = ledger.check(card, old)
    assert any(e.startswith(DIRECTION + ':') and ('value differs' in e or 'target' in e) for e in errors), errors


@pytest.mark.parametrize('path', [
    ('added', 'at'), ('added', 'budget', 'model_calls'),
    ('added', 'sources', 's', 'accessed_at'),
    ('added', 'layers', 'core', 'atoms', 1, 'scope', 'src'),
])
def test_irrelevant_provenance_does_not_change_target_binding(path):
    card = card_for()
    old = ledger_for(card)
    before = ledger.target_statement(card, card['added']['layers']['evidence']['lines'][0])
    parent = path_value(card, path[:-1])
    parent[path[-1]] = 42 if isinstance(parent[path[-1]], int) else 'changed metadata'
    assert ledger.target_statement(card, card['added']['layers']['evidence']['lines'][0]) == before
    card['content_hash'] = old['content_hash'] = content_hash(card)
    assert ledger.check(card, old) == []


def test_projection_binding_is_explicit_deterministic_and_missing_binding_is_rejected():
    card = card_for()
    old = ledger_for(card)
    target = ledger.target_statement(card, card['added']['layers']['evidence']['lines'][0])
    assert target['format'] == 'ohf-target-projection/1'
    assert old['entries'][DIRECTION][0]['target_sha256'] == ledger.value_sha256(target)
    assert old['entries'][DIRECTION][0]['target_projection'] == 'ohf-target-projection/1'
    reordered = json.loads(json.dumps(card, sort_keys=True))
    assert ledger.value_sha256(ledger.target_statement(reordered, reordered['added']['layers']['evidence']['lines'][0])) == ledger.value_sha256(target)
    del old['entries'][DIRECTION][0]['target_sha256']
    assert any(DIRECTION in e and 'target' in e for e in ledger.check(card, old))


@pytest.mark.parametrize('relationship', ['parent_ref', 'requires', 'contradicts'])
def test_changed_atom_relationship_invalidates_its_direction(relationship):
    card = card_for()
    old = ledger_for(card)
    child = card['added']['layers']['core']['atoms'][1]
    child[relationship] = 'a_other' if relationship == 'parent_ref' else ['a_root']
    card['content_hash'] = old['content_hash'] = content_hash(card)
    assert any(e.startswith(DIRECTION + ':') for e in ledger.check(card, old))


@pytest.mark.parametrize('mutation', ['unknown_parent', 'parent_cycle', 'unknown_prerequisite', 'duplicate_atom'])
def test_incomplete_or_cyclic_local_lineage_is_not_silently_omitted(mutation):
    card = card_for()
    atoms = card['added']['layers']['core']['atoms']
    if mutation == 'unknown_parent':
        atoms[1]['parent_ref'] = 'a_missing'
    elif mutation == 'parent_cycle':
        atoms[0]['parent_ref'] = 'a_child'
    elif mutation == 'unknown_prerequisite':
        atoms[1]['requires'] = ['a_missing']
    else:
        atoms.append(copy.deepcopy(atoms[0]))
    with pytest.raises(ValueError, match='(unresolved|cyclic|duplicate)'):
        ledger.target_statement(card, card['added']['layers']['evidence']['lines'][0])


def test_unrelated_prediction_and_notes_do_not_invalidate_direction():
    card = card_for()
    old = ledger_for(card)
    # No source wrapper on this unrelated scientific record: no extra checker item.
    card['added']['layers']['predictions'].append({'id': 'p_unrelated', 'population': 'Elsewhere'})
    card['added']['layers']['core']['atoms'].append(
        {'id': 'a_unrelated', 'parent_ref': None, 'statement': 'Unrelated annotation'})
    card['added']['sources']['s']['tool'] = 'different bookkeeping'
    card['content_hash'] = old['content_hash'] = content_hash(card)
    assert ledger.check(card, old) == []


def test_absent_atom_scope_still_binds_inherited_scope():
    card = card_for()
    del card['added']['layers']['core']['atoms'][1]['scope']
    old = ledger_for(card)
    card['added']['layers']['core']['scope']['value'] = 'Only young mammals'
    card['content_hash'] = old['content_hash'] = content_hash(card)
    assert any(e.startswith(DIRECTION + ':') for e in ledger.check(card, old))


def test_history_upgrade_does_not_invent_new_context_identity():
    card = card_for()
    old = ledger_for(card)
    old.pop('target_projection')
    old['canonicalisation'] = 'historical input rendering'
    for entry in old['entries'][DIRECTION]:
        entry.pop('target_projection')
        entry.pop('target_sha256')
    before = copy.deepcopy(old)
    assert ledger.upgrade(old)['canonicalisation'] == 'historical input rendering'
    assert 'target_projection' not in ledger.upgrade(old)
    assert any(DIRECTION in e and 'target projection binding' in e for e in ledger.check(card, old))
    assert old == before


def test_metadata_revision_keeps_scientific_digest_but_needs_new_envelope_lineage():
    card = card_for()
    old = ledger_for(card)
    before = ledger.target_statement(card, card['added']['layers']['evidence']['lines'][0])
    card['version'] = card['identity']['version'] = 2
    assert ledger.target_statement(card, card['added']['layers']['evidence']['lines'][0]) == before
    current = copy.deepcopy(old)
    card['content_hash'] = current['content_hash'] = content_hash(card)
    assert any('ledger card_version' in e for e in ledger.check(card, current))
    current['card_version'] = current['proposition_version'] = 2
    assert ledger.check(card, current) == []
    assert old['card_version'] == 1


def test_unrecorded_card_scope_is_explicitly_unknown_not_unrestricted():
    card = card_for()
    del card['added']['layers']['core']['scope']
    del card['author']['layers']['core']['scope']
    projection = ledger.target_statement(card, card['added']['layers']['evidence']['lines'][0])
    for zone in ('author', 'added'):
        assert 'scope' in projection['card_conditions'][zone]['not_recorded_core_conditions']


def test_explicit_idless_alternative_pointer_does_not_guess_cross_zone_counterparts():
    card = card_for()
    for zone in ('author', 'added'):
        card[zone]['layers']['core']['alternative_explanations'] = sourced([
            {'claim_or_ref': {'kind': 'literal', 'text': 'First alternative'}},
            {'claim_or_ref': {'kind': 'literal', 'text': 'Second alternative'}},
        ])
    line = card['added']['layers']['evidence']['lines'][0]
    line['target_ref'] = {'kind': 'card',
                         'pointer': '/added/layers/core/alternative_explanations/value/0'}
    projection = ledger.target_statement(card, line)
    assert projection['targets']['added']['record']['claim_or_ref']['text'] == 'First alternative'
    assert 'author' not in projection['targets']


@pytest.mark.parametrize('pointer', [
    '/added/layers/predictions/0/system',
    '/added/layers/core/atoms/1/statement',
    '/added/layers/mechanism/steps/0/context',
    '/added/layers/core/alternative_explanations/value/0/claim_or_ref',
    '/added/layers/appendix/source_extensions/core/atoms/0',
])
def test_partial_or_lookalike_pointer_cannot_drop_the_targets_other_conditions(pointer):
    card = card_for()
    line = card['added']['layers']['evidence']['lines'][0]
    line['target_ref'] = {'kind': 'card', 'pointer': pointer}
    with pytest.raises(ValueError, match='complete scientific target'):
        ledger.target_statement(card, line)


def test_step_entity_and_context_changes_are_bound():
    card = card_for()
    line = card['added']['layers']['evidence']['lines'][0]
    line['target_ref'] = 'step1'
    old = ledger_for(card)
    card['added']['layers']['mechanism']['entities'][0]['label'] = 'Other entity'
    card['content_hash'] = old['content_hash'] = content_hash(card)
    assert any(e.startswith(DIRECTION + ':') for e in ledger.check(card, old))


def test_atom_triple_entity_definition_is_part_of_the_target():
    card = card_for()
    child = card['added']['layers']['core']['atoms'][1]
    child['triple']['value'] = {'subject': {'entity_ref': 'ent_x'},
                               'relation': 'causes', 'object': {'entity_ref': 'ent_y'}}
    old = ledger_for(card)
    card['added']['layers']['mechanism']['entities'][0]['label'] = 'Another entity'
    card['content_hash'] = old['content_hash'] = content_hash(card)
    assert any(e.startswith(DIRECTION + ':') for e in ledger.check(card, old))


def test_local_pointer_and_id_aliases_have_the_same_scientific_projection():
    card = card_for()
    line = card['added']['layers']['evidence']['lines'][0]
    before = ledger.target_statement(card, line)
    line['target_ref'] = {'kind': 'card', 'pointer': '/added/layers/core/atoms/1'}
    assert ledger.target_statement(card, line) == before


def test_unknown_external_target_is_marked_unresolved_without_invented_context():
    card = card_for()
    line = card['added']['layers']['evidence']['lines'][0]
    line['target_ref'] = 'h_fictional-external@3'
    projection = ledger.target_statement(card, line)
    assert projection == {'format': 'ohf-target-projection/1', 'kind': 'external_unresolved',
                          'reference': 'h_fictional-external@3'}
    old = ledger_for(card)
    assert any(DIRECTION in e and 'external scientific target is unresolved' in e
               for e in ledger.check(card, old))


@pytest.mark.parametrize('field', ['study_system', 'system', 'intervention', 'sample', 'endpoint_kind'])
def test_changed_evidence_conditions_invalidate_the_direction(field):
    card = card_for()
    line = card['added']['layers']['evidence']['lines'][0]
    line[field] = sourced(field + ' before')
    old = ledger_for(card)
    line[field]['value'] = field + ' after'
    card['content_hash'] = old['content_hash'] = content_hash(card)
    assert any(e.startswith(DIRECTION + ':') for e in ledger.check(card, old))


@pytest.mark.parametrize('counter', list(BUDGET['properties']))
@pytest.mark.parametrize('value,valid', [(0, True), (1, True), (1.0, True), (-1, False), (1.5, False), (True, False)])
def test_known_budget_counter_domain(counter, value, valid):
    budget = {'model_calls': 0, 'http_requests': 0, 'input_tokens': 0, 'output_tokens': 0}
    assert not budget_errors(budget)
    budget[counter] = value
    assert (not budget_errors(budget)) is valid


def test_unknown_tokens_remain_unknown_and_unknown_call_counts_are_not_silently_relaxed():
    budget = {'model_calls': 0, 'http_requests': 0, 'input_tokens': None, 'output_tokens': None}
    assert not budget_errors(budget)
    budget['model_calls'] = None
    assert budget_errors(budget)


def released_style_history(card):
    """Independent statement-based fixture values for a format1.2/1.3 card."""
    prediction=card['added']['layers']['predictions'][0]
    target={k: prediction[k]['value'] for k in ('population','endpoint','direction') if k in prediction}
    line=card['added']['layers']['evidence']['lines'][0]
    expected_direction={'direction':line['direction']['value'],'target_statement':target}
    items=ledger.value_items(card)
    existing={ledger.key_of(r):r for r in card['added']['integrity']['entailment']}
    records=[copy.deepcopy(existing.get(ledger.key_of(i),
             {'pointer':i['pointer'],'basis':i['basis'],'verdict':'no',
              'checked_at':'2026-01-02T00:00:00Z'})) for i in items]
    card['added']['integrity']['entailment']=records
    card['content_hash']=content_hash(card)
    history={'format':'ohf-entailment-ledger/2','card_id':card['id'],
             'content_hash':card['content_hash'],'entries':{},'notes':{}}
    bykey={ledger.key_of(r):r for r in records}
    for item in items:
        value=expected_direction if ledger.key_of(item)==DIRECTION else item['value']
        given=dict(item,value=value,source_passage=item.get('source_passage','Invented paragraph'))
        # The released style has value/passage identities only, no projection metadata.
        entry={'value_sha256':ledger.value_sha256(given['value']),
               'passage_sha256':ledger.passage_sha256(given['source_passage']),
               'checked_at':bykey[ledger.key_of(item)]['checked_at'],'verdict':bykey[ledger.key_of(item)]['verdict']}
        note=bykey[ledger.key_of(item)].get('note')
        if note:
            entry['note_sha256']=ledger.note_sha256(note);history['notes'][entry['note_sha256']]=note
        history['entries'][ledger.key_of(item)]=[entry]
    return history,expected_direction


@pytest.mark.parametrize('version',['1.2','1.3'])
def test_released_direction_dispatch_keeps_statement_based_ledger(version):
    card=card_for('prediction');card['standard_version']=version
    history,expected=released_style_history(card)
    line=card['added']['layers']['evidence']['lines'][0]
    assert ledger.checked_value(card,DIRECTION.split('|')[0],line['direction'])==expected
    assert ledger.check(card,history)==[]
    # A condition outside the released three-member prediction statement is not introduced here.
    card['added']['layers']['predictions'][0]['horizon']['value']='Changed horizon'
    card['content_hash']=history['content_hash']=content_hash(card)
    errors=ledger.check(card,history)
    assert not any(e.startswith(DIRECTION+':') for e in errors)
    assert any(e.startswith('/added/layers/predictions/0/horizon|src:') for e in errors)


@pytest.mark.parametrize('version',['1.2','1.3'])
def test_released_ledger_writer_has_no_projection_envelope(version):
    card=card_for('prediction');card['standard_version']=version
    history=ledger.new_ledger(card)
    assert set(history)=={'format','canonicalisation','card_id','content_hash','entries','notes'}
    assert 'target_sha256' not in history['canonicalisation']


def test_format_1_4_direction_requires_its_own_projection_binding():
    card=card_for('prediction');card['standard_version']='1.4';history=ledger_for(card)
    assert ledger.check(card,history)==[]
    entry=history['entries'][DIRECTION][0]
    assert entry.pop('target_projection')==ledger.TARGET_PROJECTION
    entry.pop('target_sha256')
    errors=ledger.check(card,history)
    assert any(e.startswith(DIRECTION+': target projection binding is missing or stale') for e in errors)


@pytest.mark.parametrize('version',['1.2','1.3'])
def test_released_reader_does_not_enforce_new_envelope_metadata(version):
    card=card_for('prediction');card['standard_version']=version
    history,_=released_style_history(card)
    history.update(card_version=999,proposition_version=999,target_projection='uninterpreted-root-metadata')
    assert ledger.check(card,history)==[]
