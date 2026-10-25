"""A data or count-text mutation must make the generated summary stale."""
import json
from pathlib import Path
import shutil

import pytest

from tools import build_summary_counts

ROOT = Path(__file__).resolve().parents[1]


def test_documented_summary_counts_are_current():
    assert not build_summary_counts.check(ROOT)


@pytest.mark.parametrize('mutation', ['catalogue', 'policy', 'text'])
def test_changed_data_or_text_invalidates_summary(tmp_path, mutation):
    spec = tmp_path / 'spec'
    spec.mkdir()
    for name in ('README.md', 'field-catalogue.json', 'gap-path-policy.json'):
        shutil.copyfile(ROOT / 'spec' / name, spec / name)
    if mutation == 'catalogue':
        path = spec / 'field-catalogue.json'
        data = json.loads(path.read_text())
        data['fields'].append(dict(data['fields'][0], path='fictional.new_field'))
        path.write_text(json.dumps(data))
    elif mutation == 'policy':
        path = spec / 'gap-path-policy.json'
        data = json.loads(path.read_text())
        data['fields'].append({'path': 'fictional.new_field', 'na_allowed': 'never'})
        path.write_text(json.dumps(data))
    else:
        path = spec / 'README.md'
        before, after = path.read_text().split(' paths)', 1)
        path.write_text(before[:before.rfind('(') + 1] + '999 paths)' + after)
    assert build_summary_counts.check(tmp_path)
