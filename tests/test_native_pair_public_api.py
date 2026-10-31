"""Full invented snapshot binding through the pure public validator API."""
import json
from pathlib import Path

import pytest

from tools.native_pair_validation import Validator, PairError, BATCHES, MANIFEST, sha


@pytest.fixture
def snapshots(tmp_path):
    standard, extractor = tmp_path / 'standard', tmp_path / 'extractor'
    sc, st, ec, et = 'a' * 40, 'b' * 40, 'c' * 40, 'd' * 40
    wire = lambda obj: json.dumps(obj, sort_keys=True, separators=(',', ':')).encode()
    definition = {'id': 'ohf-native-relational@1', 'epoch': 2,
                  'target_projection': 'ohf-target-projection/1',
                  'checker_binding': 'ohf-native-checker-binding/1',
                  'standard_release': '1.4.2', 'dependencies': {}}
    sf = {'VERSION': b'1.4.2\n', 'schema/hypothesis-1.schema.json': b'{}',
          'spec/renderer-profiles/native-relational-4.json': wire(definition)}
    pins = {name: sha(raw) for name, raw in sf.items()}
    ef = {'SKILL.md': b'Invented producer rules; no checker ran.\n',
          'references/native-profile-dependencies-4.json': wire({'standard_commit': sc, 'files': pins}),
          'scripts/tool.py': b'# invented producer\n',
          'scripts/tests/native_profile_ci_driver.py': b'# invented receipt recipe\n'}
    ef['references/native-profile-dependencies.json'] = wire({'standard_commit': 'e' * 40, 'files': pins})
    sf['spec/renderer-profiles/native-relational-1.json'] = wire({
        **definition, 'dependencies': {'schema/hypothesis-1.schema.json': 'sha256:' + '0' * 64}})
    selected = ['SKILL.md'] + sorted(name for name in ef if name.startswith('references/')) + ['scripts/tool.py']
    rules = sha(''.join(name + ' ' + sha(ef[name]) + '\n' for name in selected).encode())
    manifest = {'format': 'ohf-renderer-pair-association/1',
        'standard': {'repository': 'open-hypothesis-format', 'normative_commit': sc,
                     'normative_tree': st, 'version': '1.4.2', 'files': pins},
        'extractor': {'repository': 'synthetic-extractor', 'commit': ec, 'tree': et,
                      'rules_sha256': rules, 'files': {name: sha(ef[name]) for name in (
                          'references/native-profile-dependencies-4.json', 'scripts/tests/native_profile_ci_driver.py')}},
        'selector': {'id': definition['id'], 'epoch': 2, 'definition_sha256': sha(wire(definition))},
        'recipe': 'scripts/tests/native_profile_ci_driver.py', 'batches': BATCHES,
        'target_projection_api': definition['target_projection'], 'native_binding': definition['checker_binding'],
        'validation_entrypoint': 'native_profile.validate_files -> validate_bundle'}
    sf[MANIFEST] = wire(manifest)
    reference_manifest = json.loads(wire(manifest))
    reference_manifest['extractor']['commit'] = 'f' * 40
    sf['tests/fixtures/fictional/paired-public-contract.json'] = wire(reference_manifest)
    for root, files in ((standard, sf), (extractor, ef)):
        for name, raw in files.items():
            path = root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(raw)
    dirty = set()
    def reader(root, *args):
        files, commit, tree = (sf, sc, st) if root == standard else (ef, ec, et)
        if args == ('rev-parse', 'HEAD'):
            return commit.encode()
        if args in (('rev-parse', 'HEAD^{tree}'), ('rev-parse', commit + '^{tree}')):
            return tree.encode()
        if args == ('status', '--porcelain=v1', '--untracked-files=no'):
            return b'M changed' if root in dirty else b''
        if args == ('ls-tree', '-r', '--name-only', commit):
            return '\n'.join(sorted(files)).encode()
        if args == ('merge-base', '--is-ancestor', sc, sc):
            return b''
        if len(args) == 2 and args[0] == 'show' and args[1].startswith(commit + ':'):
            return files[args[1][41:]]
        raise AssertionError('Unexpected snapshot query: ' + repr(args))
    reader.files = {standard: sf, extractor: ef}
    reader.wire = wire
    return standard, extractor, sc, rules, manifest, dirty, reader


def test_full_public_snapshot_verification_has_a_real_positive(snapshots):
    standard, extractor, commit, rules, manifest, dirty, reader = snapshots
    heads, result = Validator(reader).verify(standard, extractor, commit)
    assert result['pair'] == heads
    assert result['rules_sha256'] == rules
    assert result['batches'] == BATCHES
    assert result['selector'] == manifest['selector']


@pytest.mark.parametrize('mutation', ['working', 'dirty', 'extra_rule', 'selector', 'recipe', 'driver', 'dependency'])
def test_full_public_snapshot_verification_refuses_distinguishing_mutations(snapshots, mutation):
    standard, extractor, commit, rules, manifest, dirty, reader = snapshots
    if mutation == 'working':
        (standard / 'VERSION').write_bytes(b'1.4.2\nchanged')
    elif mutation == 'dirty':
        dirty.add(standard)
    elif mutation == 'extra_rule':
        (extractor / 'references/extra.json').write_bytes(b'{}')
    elif mutation == 'driver':
        (extractor / 'scripts/tests/native_profile_ci_driver.py').write_bytes(b'# changed')
    else:
        if mutation == 'selector':
            manifest['selector']['definition_sha256'] = 'sha256:' + '0' * 64
        elif mutation == 'recipe':
            manifest['recipe'] = 'different.py'
        else:
            manifest['standard']['files']['VERSION'] = 'sha256:' + '0' * 64
        (standard / MANIFEST).write_text(json.dumps(manifest))
    with pytest.raises(PairError):
        Validator(reader).verify(standard, extractor, commit)


def test_selected_dependency_record_requires_the_bound_standard_snapshot(snapshots):
    standard, extractor, commit, rules, manifest, dirty, reader = snapshots
    ef = reader.files[extractor]
    selected = 'references/native-profile-dependencies-4.json'
    ef[selected] = ef['references/native-profile-dependencies.json']
    (extractor / selected).write_bytes(ef[selected])
    manifest['extractor']['files'][selected] = sha(ef[selected])
    manifest['extractor']['rules_sha256'] = Validator(reader).rules_hash(extractor, manifest['extractor']['commit'])
    raw = reader.wire(manifest)
    reader.files[standard][MANIFEST] = raw
    (standard / MANIFEST).write_bytes(raw)
    with pytest.raises(PairError, match='^producer normative dependencies differ$'):
        Validator(reader).verify(standard, extractor, commit)


def test_selected_definition_requires_the_bound_dependency_set(snapshots):
    standard, extractor, commit, rules, manifest, dirty, reader = snapshots
    sf, ef = reader.files[standard], reader.files[extractor]
    selected = 'spec/renderer-profiles/native-relational-4.json'
    sf[selected] = sf['spec/renderer-profiles/native-relational-1.json']
    (standard / selected).write_bytes(sf[selected])
    manifest['standard']['files'][selected] = sha(sf[selected])
    deps = 'references/native-profile-dependencies-4.json'
    ef[deps] = reader.wire({'standard_commit': commit, 'files': manifest['standard']['files']})
    (extractor / deps).write_bytes(ef[deps])
    manifest['extractor']['files'][deps] = sha(ef[deps])
    manifest['extractor']['rules_sha256'] = Validator(reader).rules_hash(extractor, manifest['extractor']['commit'])
    raw = reader.wire(manifest)
    sf[MANIFEST] = raw
    (standard / MANIFEST).write_bytes(raw)
    with pytest.raises(PairError, match='^profile definition association differs$'):
        Validator(reader).verify(standard, extractor, commit)


def test_ci_preflight_selects_the_same_bound_successor_records(snapshots, monkeypatch):
    import importlib.util
    from types import SimpleNamespace

    standard, extractor, commit, rules, manifest, dirty, reader = snapshots
    source = Path(__file__).resolve().parents[1] / '.forgejo/scripts/verify_native_pair.py'
    spec = importlib.util.spec_from_file_location('selected_ci_pair', source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    manifest['standard']['repository'] = 'ol/open-hypothesis-format'
    manifest['extractor']['repository'] = 'ol/ohf-extractor'
    raw = reader.wire(manifest)
    reader.files[standard][module.MANIFEST] = raw
    path = standard / module.MANIFEST
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(raw)
    reference = json.loads(raw)
    reference['extractor']['commit'] = 'f' * 40
    reference_path = standard / 'spec/renderer-profile-associations/native-relational-1.json'
    reference_path.write_bytes(reader.wire(reference))
    reader.files[standard][reference_path.relative_to(standard).as_posix()] = reader.wire(reference)
    monkeypatch.setattr(module, 'git', reader)
    def ancestor(command, *, check):
        assert command == ['git', '-C', str(standard), 'merge-base', '--is-ancestor', commit, commit]
        assert check is True
        return SimpleNamespace(returncode=0)
    monkeypatch.setattr(module.subprocess, 'run', ancestor)
    heads, result = module.verify(standard, extractor, commit)
    assert result['pair'] == heads and result['rules_sha256'] == rules

def test_public_contract_selection_matches_repository_release_and_native_selector():
    from tests.test_association_selection import load_helper

    root = Path(__file__).resolve().parents[1]
    release = (root / 'VERSION').read_text().strip()
    selected = json.loads((root / load_helper().MANIFEST).read_bytes())
    definition = json.loads((root / 'spec/renderer-profiles/native-relational-4.json').read_bytes())
    contract = json.loads((root / MANIFEST).read_bytes())
    assert contract['standard']['version'] == release
    assert definition['standard_release'] == release
    # This source candidate retains association3 until the coordinated E successor.
    assert selected['standard']['version'] == '1.4.1'
    canonical = json.dumps(definition, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode()
    assert selected['selector'] != contract['selector']  # retained association is not a new pair claim
    assert contract['selector']['definition_sha256'] == sha(canonical)
    # This also checks the constructor default, rather than supplying a self-consistent override.
    assert Validator(lambda *args: None).MANIFEST == MANIFEST


@pytest.mark.parametrize('field', ['manifest_version', 'VERSION'])
def test_public_snapshot_refuses_retained_release_before_profile_validation(snapshots, field):
    standard, extractor, commit, rules, manifest, dirty, reader = snapshots
    if field == 'manifest_version':
        manifest['standard']['version'] = '1.4.0'
    else:
        # One semantic mutation; rebind its digest closure to reach the version guard.
        sf, ef = reader.files[standard], reader.files[extractor]
        sf['VERSION'] = b'1.4.0\n'
        (standard / 'VERSION').write_bytes(sf['VERSION'])
        manifest['standard']['files']['VERSION'] = sha(sf['VERSION'])
        deps = 'references/native-profile-dependencies-4.json'
        ef[deps] = reader.wire({'standard_commit': commit,
                               'files': manifest['standard']['files']})
        (extractor / deps).write_bytes(ef[deps])
        manifest['extractor']['files'][deps] = sha(ef[deps])
        manifest['extractor']['rules_sha256'] = Validator(reader).rules_hash(
            extractor, manifest['extractor']['commit'])
    raw = reader.wire(manifest)
    reader.files[standard][MANIFEST] = raw
    (standard / MANIFEST).write_bytes(raw)
    with pytest.raises(PairError, match='^standard version differs$'):
        Validator(reader).verify(standard, extractor, commit)
