"""Explicit file inventories and content-addressed companion export; no archives."""
import os
from contextlib import ExitStack
from pathlib import Path
import re
import stat

from .api import evaluate, verify_report
from .codec import BYTE_CAP, canonical, loads, raw_digest
from .errors import ContractError, exact, require


def _read_fd(fd, path):
    with os.fdopen(fd, 'rb') as stream:
        require(stat.S_ISREG(os.fstat(stream.fileno()).st_mode), 'COMPANION_FILE', str(path), 'regular file required')
        require(os.fstat(stream.fileno()).st_size <= BYTE_CAP, 'COMPANION_LIMIT_EXCEEDED', str(path))
        raw = stream.read(BYTE_CAP + 1)
        require(len(raw) <= BYTE_CAP, 'COMPANION_LIMIT_EXCEEDED', str(path))
        return raw


def read_regular(path):
    try:
        return _read_fd(os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK), path)
    except OSError as error:
        raise ContractError('COMPANION_FILE', str(path), 'file unavailable or unsafe') from error


def _read_at(root_fd, name):
    # Open each parent relative to a captured directory fd. A changed symlink
    # cannot redirect a later file read outside the selected bundle.
    with ExitStack() as stack:
        parent = root_fd
        parts = name.split('/')
        for part in parts[:-1]:
            parent = os.open(part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=parent)
            stack.callback(os.close, parent)
        return _read_fd(os.open(parts[-1], os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK,
                               dir_fd=parent), name)


def _inventory(root_fd):
    actual, directories = set(), set()
    def visit(fd, prefix=''):
        with os.scandir(fd) as entries:
            for entry in entries:
                name = prefix + entry.name
                mode = entry.stat(follow_symlinks=False).st_mode
                require(not stat.S_ISLNK(mode), 'COMPANION_EXPORT_PATH', name)
                if stat.S_ISDIR(mode):
                    require(name == 'objects', 'COMPANION_EXPORT_PATH', name)
                    directories.add(name)
                    child = os.open(entry.name, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=fd)
                    try:
                        visit(child, name + '/')
                    finally:
                        os.close(child)
                else:
                    require(stat.S_ISREG(mode), 'COMPANION_FILE', name)
                    actual.add(name)
                require(len(actual) + len(directories) <= 36, 'COMPANION_EXPORT_INVENTORY')
    visit(root_fd)
    return actual, directories


def _safe_name(name):
    return type(name) is str and (name in ('envelope.json', 'report.json')
                                  or re.fullmatch(r'objects/[0-9a-f]{64}\.bin', name) is not None)


def export_bundle(destination, envelope_bytes, artifact_bytes, context, *, required_profile):
    report = evaluate(envelope_bytes, artifact_bytes, context, required_profile=required_profile)
    files = {'envelope.json': envelope_bytes, 'report.json': canonical(report)}
    artifact_names = {}
    for ident, raw in sorted(artifact_bytes.items()):
        name = 'objects/' + raw_digest(raw)[7:] + '.bin'
        artifact_names[ident] = name
        files[name] = raw
    manifest = {'format': 'ohf-companion-export/1', 'artifacts': artifact_names,
                'files': [{'path': name, 'sha256': raw_digest(raw), 'bytes': len(raw)}
                          for name, raw in sorted(files.items())]}
    files['manifest.json'] = canonical(manifest)
    destination = Path(destination)
    try:
        destination.mkdir()  # Exclusive: never overwrite an old association/history.
        (destination / 'objects').mkdir()
        for name, raw in files.items():
            with (destination / name).open('xb') as stream:
                stream.write(raw)
    except OSError as error:
        raise ContractError('COMPANION_FILE', str(destination), 'export did not complete') from error
    return manifest


def import_bundle(directory, context, *, required_profile):
    directory = Path(directory)
    try:
        root_fd = os.open(directory, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    except OSError as error:
        raise ContractError('COMPANION_FILE', str(directory), 'bundle unavailable') from error
    try:
        manifest = loads(_read_at(root_fd, 'manifest.json'))
        exact(manifest, 'format artifacts files')
        require(manifest['format'] == 'ohf-companion-export/1'
                and type(manifest['files']) is list and len(manifest['files']) <= 34
                and type(manifest['artifacts']) is dict, 'COMPANION_EXPORT')
        inventory = {}
        for record in manifest['files']:
            exact(record, 'path sha256 bytes')
            name = record['path']
            require(_safe_name(name) and name not in inventory, 'COMPANION_EXPORT_PATH')
            require(type(record['bytes']) is int and 0 <= record['bytes'] <= BYTE_CAP, 'COMPANION_EXPORT')
            inventory[name] = record
        require('envelope.json' in inventory and 'report.json' in inventory, 'COMPANION_EXPORT')
        actual, directories = _inventory(root_fd)
        require(actual == set(inventory) | {'manifest.json'} and directories == {'objects'},
                'COMPANION_EXPORT_INVENTORY', detail='extra/missing files or file-kind mismatch')
        captured = {}
        for name, record in inventory.items():
            raw = _read_at(root_fd, name)
            require(len(raw) == record['bytes'] and raw_digest(raw) == record['sha256'], 'COMPANION_EXPORT_DIGEST', name)
            if name.startswith('objects/'):
                require(name[8:-4] == raw_digest(raw)[7:], 'COMPANION_EXPORT_DIGEST', name)
            captured[name] = raw
        require(all(type(k) is str and type(v) is str and v.startswith('objects/') and v in captured
                    for k, v in manifest['artifacts'].items()), 'COMPANION_EXPORT')
        require(set(manifest['artifacts'].values()) == {n for n in inventory if n.startswith('objects/')},
                'COMPANION_EXPORT_INVENTORY')
        artifacts = {k: captured[v] for k, v in manifest['artifacts'].items()}
        verify_report(captured['report.json'], captured['envelope.json'], artifacts, context,
                      required_profile=required_profile)
        return captured['envelope.json'], artifacts, captured['report.json']
    except OSError as error:
        raise ContractError('COMPANION_FILE', str(directory), 'bundle unavailable') from error
    finally:
        os.close(root_fd)
