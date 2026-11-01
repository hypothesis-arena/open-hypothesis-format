"""The public example exercises child-only admission using an existing reading."""
import copy
import json
from pathlib import Path
import subprocess
import sys

import pytest

from tools import check_ledger, check_refs

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / 'examples/cards/muller-child-sourced.json'
BASE = ROOT / 'examples/cards/muller-sheltering.json'
POINTER = '/added/layers/core/opens'


def example():
    return json.loads(EXAMPLE.read_text())


def test_public_example_selects_142_and_has_only_child_passage_items():
    card = example()
    assert card['standard_version'] == '1.4'
    assert card['added']['by']['standard_release']['version'] == '1.4.2'
    wrapper = card['added']['layers']['core']['opens']
    assert set(wrapper) == {'value'}
    assert len(wrapper['value']) == 2
    for child in wrapper['value']:
        assert child['src'] in card['added']['sources']
        assert card['added']['sources'][child['src']]['locator'].strip()
    assert check_ledger.source_mode_errors(card) == []
    items = [row for row in check_ledger.value_items(card)
             if row['pointer'].startswith(POINTER)]
    assert [(row['pointer'], row['src']) for row in items] == [
        (POINTER + '/value/0', 'conclusion'),
        (POINTER + '/value/1', 'conclusion'),
    ]
    assert check_refs.check(card)['valid'] is True


@pytest.mark.parametrize('mutation', ['retained-release', 'missing-child-src', 'unresolved-child-src'])
def test_public_example_source_mode_refuses_incomplete_or_old_selection(mutation):
    card = example()
    child = card['added']['layers']['core']['opens']['value'][0]
    if mutation == 'retained-release':
        card['added']['by']['standard_release']['version'] = '1.4.1'
    elif mutation == 'missing-child-src':
        del child['src']
    else:
        child['src'] = 'absent-source'
    errors = check_ledger.source_mode_errors(card)
    assert errors and all(row['code'] == 'REF_SOURCE_MODE' for row in errors)
    assert check_refs.check(card)['valid'] is False


def test_public_example_retains_scientific_values_without_new_verdicts():
    card = example()
    base = json.loads(BASE.read_text())
    assert card['author'] == base['author']
    assert card['added']['sources'] == base['added']['sources']
    layers = copy.deepcopy(card['added']['layers'])
    wrapper = layers['core']['opens']
    for child in wrapper['value']:
        assert child.pop('src') == base['added']['layers']['core']['opens']['src']
    wrapper['src'] = base['added']['layers']['core']['opens']['src']
    assert layers['profile']['domain'] == ['none']
    layers['profile']['domain'] = 'none'
    assert layers == base['added']['layers']
    original_records = base['added']['integrity']['entailment']
    assert len(original_records) - len(card['added']['integrity']['entailment']) == 6
    assert all(row in original_records for row in card['added']['integrity']['entailment'])
    assert not any(row['pointer'].startswith(POINTER)
                   for row in card['added']['integrity']['entailment'])
    assert card['added']['by']['model'] == 'none'
    fields = ('model_calls', 'http_requests', 'input_tokens', 'output_tokens')
    assert all(card['added']['budget'][name] is None for name in fields)
    assert card['added']['budget']['unknown_reasons'] == {
        name: 'count_origin_unestablished' for name in fields
    }


def test_public_example_is_reproducible(tmp_path):
    target = tmp_path / 'card.json'
    result = subprocess.run([
        sys.executable, '-B',
        str(ROOT / 'examples/converters/ohf-child-sourced-example-1.0.0/produce.py'),
        str(target),
    ], capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    assert target.read_bytes() == EXAMPLE.read_bytes()
