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
                  'standard_release': '1.4.0', 'dependencies': {}}
    sf = {'VERSION': b'1.4.0\n', 'schema/hypothesis-1.schema.json': b'{}',
          'spec/renderer-profiles/native-relational-1.json': wire(definition)}
    pins = {name: sha(raw) for name, raw in sf.items()}
    ef = {'SKILL.md': b'Invented producer rules; no checker ran.\n',
          'references/native-profile-dependencies.json': wire({'standard_commit': sc, 'files': pins}),
          'scripts/tool.py': b'# invented producer\n',
          'scripts/tests/native_profile_ci_driver.py': b'# invented receipt recipe\n'}
    selected = ['SKILL.md', 'references/native-profile-dependencies.json', 'scripts/tool.py']
    rules = sha(''.join(name + ' ' + sha(ef[name]) + '\n' for name in selected).encode())
    manifest = {'format': 'ohf-renderer-pair-association/1',
        'standard': {'repository': 'open-hypothesis-format', 'normative_commit': sc,
                     'normative_tree': st, 'version': '1.4.0', 'files': pins},
        'extractor': {'repository': 'synthetic-extractor', 'commit': ec, 'tree': et,
                      'rules_sha256': rules, 'files': {name: sha(ef[name]) for name in (
                          'references/native-profile-dependencies.json', 'scripts/tests/native_profile_ci_driver.py')}},
        'selector': {'id': definition['id'], 'epoch': 2, 'definition_sha256': sha(wire(definition))},
        'recipe': 'scripts/tests/native_profile_ci_driver.py', 'batches': BATCHES,
        'target_projection_api': definition['target_projection'], 'native_binding': definition['checker_binding'],
        'validation_entrypoint': 'native_profile.validate_files -> validate_bundle'}
    sf[MANIFEST] = wire(manifest)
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
        (standard / 'VERSION').write_bytes(b'1.4.0\nchanged')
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
