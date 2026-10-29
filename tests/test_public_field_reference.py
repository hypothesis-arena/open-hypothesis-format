"""Public reference guidance must preserve the selected bytes on refusal."""
import importlib.util
import json
from pathlib import Path
import sys

import pytest

from tools.public_inputs import InputProfile

ROOT = Path(__file__).resolve().parents[1]
PROFILE = 'public/standard-1/manifest.json'
PUBLIC_CHECK = ('python tools/build_field_reference.py --check '
                '--profile public/standard-1/manifest.json')
spec = importlib.util.spec_from_file_location(
    'tools.public_field_reference', ROOT / 'tools/build_field_reference.py')
reference = importlib.util.module_from_spec(spec)
spec.loader.exec_module(reference)


def snapshot(root):
    return {str(p.relative_to(root)): p.read_bytes()
            for p in root.rglob('*') if p.is_file()}


def invoke(monkeypatch, root, *args):
    monkeypatch.setattr(reference, 'ROOT', root)
    # The API's default root was bound on import; point it at the same test root.
    monkeypatch.setattr(reference.check, '__defaults__', (root,))
    monkeypatch.setattr(sys, 'argv', ['build_field_reference.py', *args])
    reference.main()


@pytest.fixture
def public_view(tmp_path):
    return InputProfile(ROOT, PROFILE).materialize(tmp_path / 'view')


def test_generic_public_check_names_explicit_profile(monkeypatch, public_view):
    before = snapshot(public_view)
    with pytest.raises(SystemExit) as error:
        invoke(monkeypatch, public_view, '--check')
    assert PUBLIC_CHECK in str(error.value)
    assert 'source repository root' in str(error.value)
    assert 'is stale; run python tools/build_field_reference.py' not in str(error.value)
    assert snapshot(public_view) == before


@pytest.mark.parametrize('marker', ['inventory', 'introduction', 'both'])
def test_default_public_write_refuses_without_changing_bytes(
        monkeypatch, public_view, capsys, marker):
    output = public_view / 'spec/fields.md'
    if marker == 'introduction':
        (public_view / 'spec/normative-inventory.json').unlink()
    elif marker == 'inventory':
        # Even an already-damaged introduction cannot authorize a default write.
        output.write_text('# Field reference\n\nAltered introduction.\n')
    before = output.read_bytes()
    view_before = snapshot(public_view)
    with pytest.raises(SystemExit) as error:
        invoke(monkeypatch, public_view)
    # Check the actual bytes first: an exit alone is not a safe refusal.
    assert output.read_bytes() == before
    assert snapshot(public_view) == view_before
    assert error.value.code == 2
    message = capsys.readouterr().err
    assert 'check-only' in message
    assert PUBLIC_CHECK in message


def test_public_generated_guidance_is_explicit_and_check_only(public_view):
    text = (public_view / 'spec/fields.md').read_text()
    guidance = text.split('\n\n')[2]
    assert f'`{PUBLIC_CHECK}`' in guidance
    assert 'check-only' in guidance
    assert '`python tools/build_field_reference.py`' not in guidance
    assert 'before sealing a new profile' in guidance


def test_explicit_public_check_retains_pin_verification(monkeypatch, tmp_path):
    inputs = InputProfile(ROOT, PROFILE)
    selected = tmp_path / 'selected'
    selected.mkdir()
    paths = {PROFILE: inputs.raw}
    paths.update({record['path']: inputs.read(name)
                  for name, record in inputs.artifacts.items()})
    for name, raw in paths.items():
        path = selected / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(raw)
    before = snapshot(selected)
    invoke(monkeypatch, selected, '--check', '--profile', PROFILE)
    assert snapshot(selected) == before
    output = selected / inputs.artifacts['spec/fields.md']['path']
    output.write_bytes(output.read_bytes() + b'\nChanged selected input.\n')
    with pytest.raises(ValueError, match='Public input pin differs: spec/fields.md'):
        invoke(monkeypatch, selected, '--check', '--profile', PROFILE)


def test_explicit_profile_write_stays_forbidden(monkeypatch, public_view, capsys):
    before = snapshot(public_view)
    with pytest.raises(SystemExit) as error:
        invoke(monkeypatch, public_view, '--profile', PROFILE)
    assert snapshot(public_view) == before
    assert error.value.code == 2
    assert 'A sealed public profile is check-only' in capsys.readouterr().err


def test_default_write_and_check_outside_public_view(monkeypatch, tmp_path):
    directory = tmp_path / 'spec'
    directory.mkdir()
    catalogue = {'fields': [{
        'layer': 'Invented layer', 'path': 'core.statement',
        'definition': 'An invented statement.', 'logical_type': 'Text',
        'vocabulary': 'Text', 'example': 'Invented', 'basis': 'ohf',
        'field_class': 'author_only', 'check': 'passage',
    }]}
    (directory / 'field-reference.json').write_text(json.dumps(catalogue))
    invoke(monkeypatch, tmp_path)
    output = directory / 'fields.md'
    expected = output.read_bytes()
    assert output.read_text().split('\n\n')[2] == (
        'Generated from [the reference data](field-reference.json) with '
        '`python tools/build_field_reference.py`. Edit the reference data and regenerate this file.')
    invoke(monkeypatch, tmp_path, '--check')
    output.write_text('Stale default reference.\n')
    with pytest.raises(SystemExit, match='spec/fields.md is stale; run python tools/build_field_reference.py'):
        invoke(monkeypatch, tmp_path, '--check')
    invoke(monkeypatch, tmp_path)
    assert output.read_bytes() == expected
