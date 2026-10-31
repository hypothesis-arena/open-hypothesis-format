"""The workflow selects the new association when the retained one is present."""
import importlib.util
from pathlib import Path
from types import SimpleNamespace

from tests.test_native_pair_public_api import snapshots

ROOT = Path(__file__).resolve().parents[1]
CURRENT = 'spec/renderer-profile-associations/native-relational-4.json'
RETAINED = 'spec/renderer-profile-associations/native-relational-3.json'


def load_helper():
    source = ROOT / '.forgejo/scripts/verify_native_pair.py'
    spec = importlib.util.spec_from_file_location('association_selection_helper', source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_new_context_selects_association4_with_retained_association3_present(snapshots, monkeypatch):
    standard, extractor, commit, rules, manifest, dirty, reader = snapshots
    helper = load_helper()
    manifest['standard']['repository'] = 'ol/open-hypothesis-format'
    manifest['extractor']['repository'] = 'ol/ohf-extractor'
    current = reader.wire(manifest)
    retained = helper.load(current)
    retained['standard']['version'] = '1.4.0'
    retained['extractor']['commit'] = 'f' * 40
    for name, raw in [(CURRENT, current), (RETAINED, reader.wire(retained))]:
        reader.files[standard][name] = raw
        physical = standard / name
        physical.parent.mkdir(parents=True, exist_ok=True)
        physical.write_bytes(raw)
    retained_bytes = (standard / RETAINED).read_bytes()
    monkeypatch.setattr(helper, 'git', reader)

    def ancestor(command, *, check):
        assert command == ['git', '-C', str(standard), 'merge-base', '--is-ancestor', commit, commit]
        assert check is True
        return SimpleNamespace(returncode=0)

    monkeypatch.setattr(helper.subprocess, 'run', ancestor)
    original_read = helper.read_file
    reads = []

    def traced_read(root, name):
        reads.append((root, name))
        return original_read(root, name)

    monkeypatch.setattr(helper, 'read_file', traced_read)
    refused = None
    try:
        heads, receipt = helper.verify(standard, extractor, commit)
    except helper.PairError as error:
        refused = str(error)
    assert refused is None, ('the new context did not select its association', refused)
    assert receipt['pair'] == heads
    assert receipt['pair']['extractor_commit'] == manifest['extractor']['commit']
    assert receipt['rules_sha256'] == rules
    assert (standard, CURRENT) in reads
    assert (standard, RETAINED) not in reads
    assert (standard / RETAINED).read_bytes() == retained_bytes


def test_workflow_uses_each_pinned_batch_aggregate_wall_budget():
    """Textual wiring check; actual paired CI proves execution and receipt validity."""
    import json
    import re

    expected = ['driver', 'schema-context', 'proofs-history', 'types-loader',
                'epoch2', 'io', 'scenario']
    association = json.loads((ROOT / CURRENT).read_text())
    assert association['batches'] == expected
    workflow = (ROOT / '.forgejo/workflows/check.yml').read_text()
    loops = re.findall(r'for batch in ([^;\n]+); do\n(.*?)\n\s*done', workflow, re.S)
    assert len(loops) == 1
    names, body = loops[0]
    assert names.split() == expected
    driver = 'extractor-pair/scripts/tests/native_profile_ci_driver.py'
    query = f'wall_budget=$(.pair-venv/bin/python -I -B {driver} --wall-budget "$batch")'
    invocation = f'timeout "${{wall_budget}}s" nice -n 15 .pair-venv/bin/python -I -B {driver}'
    assert body.count(query) == 1
    assert body.count(invocation) == 1
    assert body.index(query) < body.index(invocation)
    assert '--batch "$batch"' in body
    assert 'timeout 240' not in body
