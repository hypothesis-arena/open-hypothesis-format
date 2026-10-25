"""Independent-review regressions using invented inputs only, not scientific verdicts."""
import copy

import pytest

from tests.test_target_projection import card_for, ledger_for, sourced, DIRECTION
from tools import check_ledger as ledger
from tools.content_hash import content_hash


def alternative(card, reference=None, text=None):
    claim = {'kind': 'literal', 'text': text} if text is not None else {
        'kind': 'reference', 'ref': reference}
    card['added']['layers']['core']['alternative_explanations'] = sourced(
        [{'id': 'alt1', 'claim_or_ref': claim}])
    card['added']['layers']['evidence']['lines'][0]['target_ref'] = 'alt1'


def checked_direction(card):
    line = card['added']['layers']['evidence']['lines'][0]
    return ledger.checked_value(card, DIRECTION.split('|')[0], line['direction'])


def direction_errors(card, history):
    card['content_hash'] = history['content_hash'] = content_hash(card)
    return [e for e in ledger.check(card, history) if e.startswith(DIRECTION + ':')]


@pytest.mark.parametrize('zone,kind', [
    ('added', 'atom'), ('author', 'atom'),
    ('added', 'prediction'), ('author', 'prediction'),
])
def test_local_scientific_referent_changes_invalidate_alternative_direction(zone, kind):
    card = card_for()
    path = 'core/atoms/1' if kind == 'atom' else 'predictions/0'
    alternative(card, {'kind': 'card', 'pointer': '/' + zone + '/layers/' + path})
    history = ledger_for(card)
    assert not ledger.check(card, history)
    before = copy.deepcopy(checked_direction(card))
    original_history = copy.deepcopy(history['entries'][DIRECTION])
    node = card[zone]['layers']['core']['atoms'][1] if kind == 'atom' else card[zone]['layers']['predictions'][0]
    node['statement' if kind == 'atom' else 'horizon']['value'] = 'A different fictional scientific condition'
    after = checked_direction(card)
    assert before != after
    assert ledger.value_sha256(before['target_statement']) != ledger.value_sha256(after['target_statement'])
    assert direction_errors(card, history)
    assert ledger.active(history['entries'][DIRECTION], ledger.value_sha256(after)) == []
    assert history['entries'][DIRECTION] == original_history


def test_alternative_reference_chain_binds_transitive_local_target():
    card = card_for()
    records = [
        {'id': 'alt1', 'claim_or_ref': {'kind': 'reference', 'ref': {
            'kind': 'card', 'pointer': '/added/layers/core/alternative_explanations/value/1'}}},
        {'id': 'alt2', 'claim_or_ref': {'kind': 'reference', 'ref': {
            'kind': 'card', 'pointer': '/added/layers/predictions/0'}}},
    ]
    card['added']['layers']['core']['alternative_explanations'] = sourced(records)
    card['added']['layers']['evidence']['lines'][0]['target_ref'] = 'alt1'
    history = ledger_for(card)
    assert not ledger.check(card, history)
    card['added']['layers']['predictions'][0]['intervention']['dose']['value'] = 'Changed fictional dose'
    assert direction_errors(card, history)


def test_alternative_external_reference_cannot_become_current_direction_support():
    card = card_for()
    alternative(card, 'h_fictional-external@9')
    history = ledger_for(card)
    errors = direction_errors(card, history)
    assert any('external scientific target is unresolved' in e for e in errors)
    item = next(item for item in ledger.value_items(card) if ledger.key_of(item) == DIRECTION)
    record = next(r for r in card['added']['integrity']['entailment'] if ledger.key_of(r) == DIRECTION)
    active, error = ledger._active_for(DIRECTION, item, record, history['entries'][DIRECTION], None)
    assert active == [] and error


def test_literal_alternative_still_binds_its_claim_and_keeps_metadata_out():
    card = card_for()
    alternative(card, text='A fictional literal explanation')
    history = ledger_for(card)
    before = checked_direction(card)
    record = card['added']['layers']['core']['alternative_explanations']['value'][0]
    record['src'] = 'different wrapper metadata'
    assert checked_direction(card) == before
    assert not direction_errors(card, history)
    record['claim_or_ref']['text'] = 'A different literal explanation'
    assert direction_errors(card, history)


@pytest.mark.parametrize('failure', ['self_cycle', 'two_cycle', 'ambiguous_id', 'dangling', 'partial'])
def test_bad_reference_closure_refuses_instead_of_silently_using_a_token(failure):
    card = card_for()
    ref = {'kind': 'card', 'pointer': '/added/layers/core/alternative_explanations/value/0'}
    alternative(card, ref)
    records = card['added']['layers']['core']['alternative_explanations']['value']
    if failure == 'two_cycle':
        records[0]['claim_or_ref']['ref']['pointer'] = '/added/layers/core/alternative_explanations/value/1'
        records.append({'id': 'alt2', 'claim_or_ref': {'kind': 'reference', 'ref': {
            'kind': 'card', 'pointer': '/added/layers/core/alternative_explanations/value/0'}}})
    elif failure == 'ambiguous_id':
        records.append(copy.deepcopy(records[0]))
    elif failure == 'dangling':
        records[0]['claim_or_ref']['ref']['pointer'] = '/added/layers/predictions/999'
    elif failure == 'partial':
        records[0]['claim_or_ref']['ref']['pointer'] = '/added/layers/predictions/0/system'
    with pytest.raises(ValueError):
        checked_direction(card)


def test_reference_depth_is_bounded():
    card = card_for()
    records = [{'id': 'alt' + str(i), 'claim_or_ref': {'kind': 'reference', 'ref': {
        'kind': 'card', 'pointer': '/added/layers/core/alternative_explanations/value/' + str(i + 1)}}}
        for i in range(40)]
    records[-1]['claim_or_ref'] = {'kind': 'literal', 'text': 'Terminal fictional claim'}
    card['added']['layers']['core']['alternative_explanations'] = sourced(records)
    card['added']['layers']['evidence']['lines'][0]['target_ref'] = 'alt0'
    with pytest.raises(ValueError, match='reference (depth|budget)'):
        checked_direction(card)


def test_branching_counterpart_reference_expansion_has_a_shared_budget():
    card = card_for()
    for zone in ('author', 'added'):
        records = [{'id': 'alt' + str(i), 'claim_or_ref': {'kind': 'reference', 'ref': {
            'kind': 'card', 'pointer': '/' + zone + '/layers/core/alternative_explanations/value/' + str(i + 1)}}}
            for i in range(9)]
        records[-1]['claim_or_ref'] = {'kind': 'literal', 'text': 'Terminal fictional claim'}
        card[zone]['layers']['core']['alternative_explanations'] = sourced(records)
    card['added']['layers']['evidence']['lines'][0]['target_ref'] = 'alt0'
    with pytest.raises(ValueError, match='reference budget'):
        checked_direction(card)


def withheld(card):
    line = card['added']['layers']['evidence']['lines'][0]
    line['quote_withheld'] = sourced({
        'paraphrase': 'Fictional objection before',
        'abstract_quote': 'Exact fictional abstract sentence',
        'reason': 'licence_unknown', 'locator': 'Fictional page1',
        'record_ref': {'scheme': 'pmid', 'id': '123'},
    })
    return line


def test_withheld_scientific_paraphrase_change_stales_actual_direction_input():
    card = card_for()
    line = withheld(card)
    history = ledger_for(card)
    assert not ledger.check(card, history)
    before = copy.deepcopy(checked_direction(card))
    unchanged_target = copy.deepcopy(before['target_statement'])
    line['quote_withheld']['value']['paraphrase'] = 'Entirely different fictional objection'
    after = checked_direction(card)
    assert before != after and after['target_statement'] == unchanged_target
    assert direction_errors(card, history)
    assert ledger.active(history['entries'][DIRECTION], ledger.value_sha256(after)) == []


def test_withheld_logical_members_survive_while_wrapper_bookkeeping_stays_stable():
    card = card_for()
    line = withheld(card)
    history = ledger_for(card)
    before = checked_direction(card)
    assert before['evidence_conditions']['quote_withheld']['paraphrase'] == 'Fictional objection before'
    assert before['evidence_conditions']['quote_withheld']['locator'] == 'Fictional page1'
    line['quote_withheld'].update(src='other bookkeeping', paraphrase=True,
                                  assessed_at='2099-01-01T00:00:00Z')
    assert checked_direction(card) == before
    assert direction_errors(card, history) == []


def test_scientific_value_is_not_recursively_filtered_by_metadata_member_names():
    payload = {'value': 'Scientific value member', 'src': 'Scientific source member',
               'paraphrase': 'Scientific paraphrase member', 'locator': 'Scientific location member',
               'checked_at': 'Scientific time member'}
    wrapper = sourced(payload)
    assert ledger._semantic(wrapper) == payload


def cross_zone_entity_card(target_zone):
    card = card_for()
    other = 'added' if target_zone == 'author' else 'author'
    layers = card[target_zone]['layers']
    layers['mechanism'] = {'entities': [
        {'id': 'target_x', 'label': 'Target-zone X'},
        {'id': 'target_y', 'label': 'Target-zone Y'},
    ]}
    layers['core']['atoms'][1]['triple']['value'] = {
        'subject': {'entity_ref': 'target_x'}, 'relation': 'causes',
        'object': {'entity_ref': 'target_y'}}
    line = card['added']['layers']['evidence']['lines'][0]
    ref = {'kind': 'card', 'pointer': '/' + target_zone + '/layers/core/atoms/1'}
    line['target_ref'] = ref
    direct = ledger.target_statement(card, line)
    card[other]['layers']['core']['alternative_explanations'] = sourced([
        {'id': 'cross_zone_alt', 'claim_or_ref': {'kind': 'reference', 'ref': ref}}])
    line['target_ref'] = {'kind': 'card', 'pointer': '/' + other +
                          '/layers/core/alternative_explanations/value/0'}
    return card, other, direct


@pytest.mark.parametrize('target_zone', ['author', 'added'])
def test_cross_zone_entity_reference_matches_direct_target_and_binds_own_namespace(target_zone):
    card, outer_zone, direct = cross_zone_entity_card(target_zone)
    projection = checked_direction(card)['target_statement']
    outer = projection['targets'][outer_zone]
    assert outer['referent'] == direct
    assert 'linked_entities' not in outer
    assert outer['referent']['targets'][target_zone]['linked_entities']['target_x']['label'] == 'Target-zone X'
    history = ledger_for(card)
    assert not ledger.check(card, history)
    original_history = copy.deepcopy(history['entries'][DIRECTION])
    card[target_zone]['layers']['mechanism']['entities'][0]['label'] = 'Changed target-zone X'
    assert direction_errors(card, history)
    assert history['entries'][DIRECTION] == original_history


@pytest.mark.parametrize('target_zone', ['author', 'added'])
def test_unrelated_same_id_entities_in_outer_zone_do_not_rebind_projected_referent(target_zone):
    card, outer_zone, direct = cross_zone_entity_card(target_zone)
    entities = card[outer_zone]['layers'].setdefault('mechanism', {}).setdefault('entities', [])
    entities.extend([{'id': 'target_x', 'label': 'Unrelated outer X'},
                     {'id': 'target_y', 'label': 'Unrelated outer Y'}])
    before = checked_direction(card)
    assert before['target_statement']['targets'][outer_zone]['referent'] == direct
    assert 'linked_entities' not in before['target_statement']['targets'][outer_zone]
    history = ledger_for(card)
    entities[-2]['label'] = 'Changed unrelated outer X'
    # Even duplicate IDs in an unrelated namespace must not be resolved as this referent.
    entities.append({'id': 'target_x', 'label': 'Unrelated outer duplicate X'})
    assert checked_direction(card) == before
    assert not direction_errors(card, history)


@pytest.mark.parametrize('target_zone', ['author', 'added'])
@pytest.mark.parametrize('failure', ['unresolved', 'duplicate'])
def test_projected_referent_still_refuses_bad_entities_in_its_own_namespace(target_zone, failure):
    card, outer_zone, _ = cross_zone_entity_card(target_zone)
    entities = card[target_zone]['layers']['mechanism']['entities']
    if failure == 'unresolved':
        entities.pop(0)
    else:
        entities.append(copy.deepcopy(entities[0]))
    with pytest.raises(ValueError, match='unresolved/ambiguous linked entity'):
        checked_direction(card)
