"""Resolve an explicitly selected, pinned public input view; never fall back."""
import hashlib
import json
import math
from pathlib import Path, PurePosixPath
import re
import tempfile
from contextlib import contextmanager

ROOT = Path(__file__).resolve().parents[1]
PUBLIC_PROFILE = 'public/standard-1/manifest.json'


class ProfileError(ValueError):
    pass


def digest(raw):
    return 'sha256:' + hashlib.sha256(raw).hexdigest()


def strict(raw):
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ProfileError('Duplicate profile member: ' + key)
            result[key] = value
        return result
    def finite(value):
        result = float(value)
        if not math.isfinite(result):
            fail('Nonfinite JSON number')
        return result
    return json.loads(raw.decode('utf-8'), object_pairs_hook=pairs, parse_float=finite,
                      parse_constant=lambda value: fail('Nonfinite JSON: ' + value))


def fail(message):
    raise ProfileError(message)


def safe_name(name):
    if type(name) is not str or not name or '\\' in name or '\0' in name:
        fail('Invalid profile path')
    path = PurePosixPath(name)
    if path.is_absolute() or '..' in path.parts or path.as_posix() != name:
        fail('Unsafe profile path: ' + name)
    return path


def regular(root, name):
    path = Path(root)
    if path.is_symlink():
        fail('Symlink input root')
    for part in safe_name(name).parts:
        path = path / part
        if path.is_symlink():
            fail('Symlink input: ' + name)
    if not path.is_file():
        fail('Missing regular profile input: ' + name)
    return path.read_bytes()


class InputProfile:
    """A complete logical-path map. Reading an undeclared input always refuses."""
    def __init__(self, root, manifest):
        self.root = Path(root)
        self.manifest_path = manifest
        self.raw = regular(self.root, manifest)
        self.manifest = strict(self.raw)
        data = self.manifest
        if (type(data) is not dict or data.keys() != {
                'format', 'id', 'standard_version', 'normative_inventory_sha256',
                'artifacts', 'limits'} or data['format'] != 'ohf-public-input-profile/1'
                or data['id'] != 'ohf-public-standard@1' or data['standard_version'] != '1.4'
                or type(data['artifacts']) is not dict or not data['artifacts']):
            fail('Unsupported public input profile')
        self.artifacts = data['artifacts']
        paths = set()
        for logical, record in self.artifacts.items():
            safe_name(logical)
            if (type(record) is not dict or record.keys() != {
                    'path', 'sha256', 'bytes', 'role', 'origin'}
                    or type(record['bytes']) is not int or record['bytes'] < 0
                    or type(record['sha256']) is not str
                    or not re.fullmatch('sha256:[0-9a-f]{64}', record['sha256'])
                    or record['role'] not in ('normative', 'synthetic', 'derived', 'validator')
                    or type(record['origin']) is not dict):
                fail('Invalid artifact record: ' + logical)
            safe_name(record['path'])
            if record['path'] in paths:
                fail('Duplicate physical input path')
            paths.add(record['path'])
            self.read(logical)
        names = sorted(self.artifacts)
        if any(a.startswith(b + '/') for a in names for b in names if a != b):
            fail('File/directory alias in profile')

    def read(self, logical):
        if logical not in self.artifacts:
            fail('Undeclared public input: ' + logical)
        record = self.artifacts[logical]
        raw = regular(self.root, record['path'])
        if len(raw) != record['bytes'] or digest(raw) != record['sha256']:
            fail('Public input pin differs: ' + logical)
        return raw

    def materialize(self, destination):
        """Create a new view from sealed bytes. Existing destinations are refused."""
        destination = Path(destination)
        if destination.exists() or destination.is_symlink():
            fail('Public view destination already exists')
        # Verify the complete set before writing any member.
        raw = {name: self.read(name) for name in self.artifacts}
        destination.mkdir(mode=0o700)
        for name, data in raw.items():
            path = destination / name
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open('xb') as output:
                output.write(data)
        return destination


@contextmanager
def selected_view(root, profile):
    if profile is None:
        yield Path(root)
        return
    inputs = InputProfile(root, profile)
    with tempfile.TemporaryDirectory(prefix='ohf-public-inputs-') as directory:
        yield inputs.materialize(Path(directory) / 'view')
