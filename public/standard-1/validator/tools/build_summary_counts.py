"""Keep the specification's class/policy summary counts tied to the pinned data.

Usage: build_summary_counts.py [--check]
This changes counts only; it does not change applicability or coverage policy.
"""
import argparse
from collections import Counter
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def render(root=ROOT):
    root = Path(root)
    catalogue = json.loads((root / 'spec/field-catalogue.json').read_text())
    policy = json.loads((root / 'spec/gap-path-policy.json').read_text())
    classes = Counter(row['field_class'] for row in catalogue['fields'])
    applicability = Counter(row['na_allowed'] for row in policy['fields'])
    text = (root / 'spec/README.md').read_text()
    tick = chr(96)
    for key in ('searchable', 'author_only', 'system'):
        prefix = '**' + tick + key + tick + '** ('
        pattern = '(' + re.escape(prefix) + ')[0-9]+(' + re.escape(' paths)') + ')'
        text, matches = re.subn(pattern, lambda m: m[1] + str(classes[key]) + m[2], text)
        if matches != 1:
            raise ValueError(f'expected one field-class summary for {key}')
    for key in ('never', 'contract', 'scope'):
        suffix = ' paths, ' + tick + key + tick + '.**'
        pattern = '(' + re.escape('**') + ')[0-9]+(' + re.escape(suffix) + ')'
        text, matches = re.subn(pattern, lambda m: m[1] + str(applicability[key]) + m[2], text)
        if matches != 1:
            raise ValueError(f'expected one gap-policy summary for {key}')
    return text


def check(root=ROOT):
    root = Path(root)
    return render(root) != (root / 'spec/README.md').read_text()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    if args.check:
        stale = check()
        print('Summary counts:', 'stale' if stale else 'current')
        return 1 if stale else 0
    (ROOT / 'spec/README.md').write_text(render())
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
