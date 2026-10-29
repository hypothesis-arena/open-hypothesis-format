"""Generate the readable field reference spec/fields.md from spec/field-reference.json."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC_CHECK = ('python tools/build_field_reference.py --check '
                '--profile public/standard-1/manifest.json')
PUBLIC_INTRO = 'Definitions, types, profiles, mappings and version rules are normative.'
PUBLIC_GUIDANCE = ('Public references are check-only; from the source repository root run '
                   + PUBLIC_CHECK)


def is_public_view(root):
    # Materialized profiles carry this inventory; it is a write-safety marker,
    # not a substitute for checking the manifest's pins. Also protect a public
    # reference copied on its own, without its inventory.
    if (root / 'spec/normative-inventory.json').exists():
        return True
    output = root / 'spec/fields.md'
    if not output.is_file():
        return False
    return any(PUBLIC_INTRO in paragraph
               for paragraph in output.read_text().split('\n\n', 2)[:2])


def label(card):
    return 'fictional card ' + card if card.startswith('fx_') else 'card ' + card


def render(catalogue, *, public=False):
    fields = catalogue['fields']
    paths = [field['path'] for field in fields]
    if not paths or len(set(paths)) != len(paths):
        raise ValueError('The field catalogue must contain unique paths')
    blocks = [
        '# Field reference',
        f'This reference lists all {len(fields)} logical catalogue paths. Each path has a short example value from the catalogue. Where a card fills the path, a longer example follows: from the example card muller-sheltering, converted from a published article, or from a fictional test card, whose values describe a fictional system and are not scientific evidence. A JSON pointer identifies each card example. An absent concept is illustrated by the card\'s explicit gap; no missing value is invented. Definitions and logical types describe the concept before provenance wrappers.',
        'Generated from [the reference data](field-reference.json) with `python tools/build_field_reference.py`. Edit the reference data and regenerate this file.',
        'The `basis` key records the catalogue\'s conceptual source family; it is not evidence for the example\'s scientific claim. Source records in each card supply that evidence.',
        'The class says how a missing value is treated. `searchable`: the value can be looked for in sources, and a gap records the search. `author_only`: only the author can state it; absence means "not declared", and no search is made. `system`: the value is assigned by the record itself; an empty value is a valid value.',
        'The check says how an added value is checked in an OHF 1.2 card. `passage`: against the paragraph its `src` names, by an entailment checker. `resolution`: against an external record, by a tool. `card`: against the card itself, by `tools/check_refs.py`; no record is written. An object gives the check of each member.',
    ]
    if public:
        blocks[1] = (
            f'This reference lists all {len(fields)} logical catalogue paths. '
            'Definitions, types, profiles, mappings and version rules are normative. '
            'Illustrations describe invented software systems, not scientific evidence. '
            'A JSON pointer binds each card illustration to the supplied synthetic card. '
            'An absent concept is illustrated by an explicit gap; missing values are not invented.')
        blocks[2] = (
            'Generated from [the reference data](field-reference.json). '
            'Public profiles are check-only: from the source repository root use `'
            + PUBLIC_CHECK + '`. Regenerate derived data and pins before sealing a new profile.')
    layer = None
    for field in fields:
        if field['layer'] != layer:
            layer = field['layer']
            blocks.append('## ' + layer)
        facts = f"Type: `{field['logical_type']}`. Vocabulary: {field['vocabulary']}. Basis: `{field['basis']}`. Class: `{field['field_class']}`."
        check = field['check']
        if isinstance(check, dict):
            facts += ' Check by member: ' + ', '.join(f'`{member}` {how}' for member, how in check.items()) + '.'
        else:
            facts += f' Check: `{check}`.'
        if 'zones' in field:
            facts += ' Zones: ' + ', '.join(f'`{zone}`' for zone in field['zones']) + '.'
        if 'since' in field:
            facts += f" Since: OHF {field['since']}."
        if 'question_part' in field:
            facts += f" Question part: `{field['question_part']}`."
        blocks.extend(['### `' + field['path'] + '`', field['definition'], facts])
        blocks.append(f"Example value: {field['example']}")
        example = field.get('card_example')
        if example is None:
            continue
        if 'gap' in example:
            blocks.append(f"Example gap from {label(example['card'])}: {example['gap']}")
        else:
            blocks.append(f"Example from {label(example['card'])} at `{example['pointer']}`:")
            blocks.append('```json\n' + json.dumps(example['value'], ensure_ascii=False, indent=2) + '\n```')
    return '\n\n'.join(blocks) + '\n'


def check(root=ROOT, *, profile=None):
    if profile is not None:
        if __package__:
            from .public_inputs import selected_view
        else:
            from public_inputs import selected_view
        with selected_view(root, profile) as view:
            catalogue = json.loads((view / 'spec/field-reference.json').read_text())
            return ([] if (view / 'spec/fields.md').read_text() == render(catalogue, public=True)
                    else ['Public field reference is stale'])
    if is_public_view(root):
        return [PUBLIC_GUIDANCE]
    catalogue = json.loads((root / 'spec/field-reference.json').read_text())
    output = root / 'spec/fields.md'
    if output.read_text() != render(catalogue):
        return ['spec/fields.md is stale; run python tools/build_field_reference.py']
    return []


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    parser.add_argument('--profile', help='Explicit pinned public input manifest; check only')
    args = parser.parse_args()
    if args.profile and not args.check:
        parser.error('A sealed public profile is check-only; regenerate before sealing')
    if args.check:
        errors = check(ROOT, profile=args.profile)
        if errors:
            raise SystemExit('\n'.join(errors))
        print('Field reference: current')
    else:
        if is_public_view(ROOT):
            parser.error(PUBLIC_GUIDANCE)
        catalogue = json.loads((ROOT / 'spec/field-reference.json').read_text())
        (ROOT / 'spec/fields.md').write_text(render(catalogue))


if __name__ == '__main__':
    main()
