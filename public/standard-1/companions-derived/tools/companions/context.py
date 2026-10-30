"""Capture and authenticate the explicitly selected immutable validation context."""
from decimal import Decimal
import json
from pathlib import Path
from types import MappingProxyType

from jsonschema import Draft202012Validator, validators

from .codec import raw_digest
from .errors import require

# Filled from the reviewed, versioned registry bytes; no latest-policy discovery.
REGISTRY_SHA256 = 'sha256:b4829e15862e9e0d99d3daf5606b6cca6a1562136ee99aed599fad8e1fd77110'
ROOT = Path(__file__).resolve().parents[2]
REGISTRY_PATH = 'spec/companion-policies/context-2.json'


class Context:
    def __init__(self, registry_bytes, sources, policies):
        require(raw_digest(registry_bytes) == REGISTRY_SHA256, 'COMPANION_CONTEXT')
        registry = json.loads(registry_bytes)
        require(type(sources) is dict and set(sources) == set(registry['source_files']),
                'COMPANION_CONTEXT', detail='exact validation source set required')
        require(type(policies) is dict and set(policies) == set(registry['profiles']),
                'COMPANION_POLICY', detail='exact policy registry required')
        for name, record in registry['source_files'].items():
            raw = sources[name]
            require(type(raw) is bytes and len(raw) == record['bytes']
                    and raw_digest(raw) == record['sha256'], 'COMPANION_CONTEXT', name)
        for profile, record in registry['profiles'].items():
            require(raw_digest(policies[profile]) == record['sha256'], 'COMPANION_POLICY', profile)
        self._registry = registry
        self._sources = MappingProxyType(dict(sources))
        self._policies = MappingProxyType(dict(policies))
        self._calendar = {'__name__': 'companion_selected_calendar'}
        exec(compile(self._sources['strict_dates'], '<pinned strict_dates>', 'exec'), self._calendar)

    @classmethod
    def from_repo(cls, root=ROOT):
        from .retention import read_regular
        root = Path(root)
        registry_bytes = read_regular(root / REGISTRY_PATH)
        require(raw_digest(registry_bytes) == REGISTRY_SHA256, 'COMPANION_CONTEXT')
        registry = json.loads(registry_bytes)
        return cls(registry_bytes,
                   {k: read_regular(root / r['path']) for k, r in registry['source_files'].items()},
                   {k: read_regular(root / r['path']) for k, r in registry['profiles'].items()})

    @property
    def identity(self):
        return {'release': self._registry['release'], 'commit': self._registry['commit'],
                'registry_sha256': REGISTRY_SHA256,
                'sources': {k: r['sha256'] for k, r in self._registry['source_files'].items()}}

    def policy(self, profile):
        require(type(profile) is str and profile in self._policies, 'COMPANION_PROFILE_UNSUPPORTED', str(profile))
        return json.loads(self._policies[profile])

    def policy_digest(self, profile):
        require(type(profile) is str and profile in self._policies, 'COMPANION_PROFILE_UNSUPPORTED', str(profile))
        return raw_digest(self._policies[profile])

    def source(self, name):
        require(type(name) is str and name in ('schema', 'catalogue', 'mapping', 'profiles', 'gap_policy'),
                'COMPANION_CONTEXT', detail='not a JSON rule source')
        return json.loads(self._sources[name])

    def shape_errors(self, card):
        checker = Draft202012Validator.TYPE_CHECKER.redefine(
            'integer', lambda _, v: type(v) is int or
            (type(v) is Decimal and v.is_finite() and v == v.to_integral_value()))
        validator = validators.extend(Draft202012Validator, type_checker=checker)(
            self.source('schema'), format_checker=self._calendar['format_checker']())
        return sorted(({'pointer': '/' + '/'.join(str(x).replace('~', '~0').replace('/', '~1')
                                                for x in e.absolute_path),
                       'validator': e.validator} for e in validator.iter_errors(card)),
                      key=lambda e: (e['pointer'], str(e['validator'])))

    def date_time(self, value):
        return self._calendar['date_time'](value)
