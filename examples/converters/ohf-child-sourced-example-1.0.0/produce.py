"""Re-serialize an existing reading as a child-sourced 1.4.2 example."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'tools'))
from content_hash import content_hash  # noqa: E402
from converter_hash import converter_hash  # noqa: E402

BASE = ROOT / 'examples/cards/muller-sheltering.json'
BASE_SHA256 = '360ab61aea8931ed129cfb164d79e886bcfd79ecf1c06ea6d7a46b1d0d95eb53'
REMOVED_RECORDS = {
    '/added/layers/core/opens',
    '/added/layers/predictions/0/derives_from_atom_refs',
    '/added/layers/predictions/1/known_result_ref',
    '/added/layers/predictions/1/derives_from_atom_refs',
    '/added/layers/predictions/2/known_result_ref',
    '/added/layers/predictions/2/derives_from_atom_refs',
}


def produce():
    raw = BASE.read_bytes()
    if hashlib.sha256(raw).hexdigest() != BASE_SHA256:
        raise ValueError('The retained source example differs from its pin')
    card = json.loads(raw)
    card.update(id='h_muller-sheltering-child-sourced', version=1,
                standard_version='1.4')
    added = card['added']
    wrapper = added['layers']['core']['opens']
    source = wrapper.pop('src')
    for child in wrapper['value']:
        child['src'] = source
    added['layers']['profile']['domain'] = ['none']
    terms = ROOT / 'vocabularies/terms-1.json'
    card['vocabularies']['terms'] = {
        'id': 'ohf:terms@1',
        'sha256': 'sha256:' + hashlib.sha256(terms.read_bytes()).hexdigest(),
    }
    added['integrity']['entailment'] = [
        row for row in added['integrity']['entailment']
        if row['pointer'] not in REMOVED_RECORDS
    ]
    added['by'] = {
        'converter': 'ohf-child-sourced-example',
        'converter_version': '1.0.0',
        'converter_hash': converter_hash(Path(__file__).resolve().parent),
        'model': 'none',
        'standard_release': {
            'version': '1.4.2',
            'commit': '0b1498d23b9ee287100cd48e4f3af54f9039d041',
        },
    }
    added['produced_by']['pipeline'] = {
        'name': 'ohf-child-sourced-example', 'version': '1.0.0',
    }
    added['at'] = '2026-11-01T13:20:16Z'
    totals = ('model_calls', 'http_requests', 'input_tokens', 'output_tokens')
    added['budget'] = {name: None for name in totals}
    added['budget']['unknown_reasons'] = {
        name: 'count_origin_unestablished' for name in totals
    }
    card['content_hash'] = content_hash(card)
    return card


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    args.output.write_text(json.dumps(produce(), ensure_ascii=False, indent=2) + '\n')
