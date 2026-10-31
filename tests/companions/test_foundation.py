"""Invented boundary oracles for the common wire contract and raw bindings."""
import copy
from decimal import Decimal
import json
from pathlib import Path
import sys

import pytest

from tools.companions import codec, envelope
from tools.companions.api import evaluate, source_bytes, verify_report
from tools.companions.context import Context, REGISTRY_PATH
from tools.companions.errors import ContractError
from tools.companions.retention import export_bundle, import_bundle, read_regular
from tests.companions.fixtures import bundle, card, context

PROFILE = envelope.PROFILE


def check(env, artifacts, ctx):
    return evaluate(codec.canonical(env), artifacts, ctx, required_profile=PROFILE)


@pytest.mark.parametrize('source,expected', [
    ('null', 'null'), ('true', 'true'), ('1', '1'), ('-0', '0'),
    ('1.0', '1.0e0'), ('1e0', '1.0e0'), ('-0.0', '-0.0e0'),
    ('-0.0e-100', '-0.0e0'),
    ('0.00001', '1.0e-5'), ('123.4500', '1.2345e2'),
    ('1e-100', '1.0e-100'), ('9.99e100', '9.99e100'),
    ('1.' + '2' * 127, '1.' + '2' * 127 + 'e0'),
    ('9' * 128, '9' * 128)])
def test_exact_numeric_domain_roundtrip(source, expected):
    result = codec.canonical(codec.loads(source.encode()))
    assert result == expected.encode()
    assert codec.canonical(codec.loads(result)) == result


@pytest.mark.parametrize('raw', [b'1e5000', b'1e101', b'1e-101', b'1.' + b'1' * 128,
                               b'9' * 129, b'9' * 5000, b'NaN', b'Infinity', b'01', b'1.',
                               b'{"x":1,"x":2}', b'"\\ud800"', b'"\\udfff"', b'"\xff"',
                               b'"\\v"', b'[1,]', b'{"a":}', b'true false'])
def test_expected_parse_errors_are_structured(raw):
    before = sys.get_int_max_str_digits()
    with pytest.raises(ContractError):
        codec.loads(raw)
    assert sys.get_int_max_str_digits() == before


@pytest.mark.parametrize('value', [float('nan'), 1.0, Decimal('1e5000'), chr(0xD800), {1: 'x'}])
def test_host_float_nonfinite_surrogate_and_nonstring_key_refuse(value):
    with pytest.raises(ContractError):
        codec.canonical(value)


@pytest.mark.parametrize('value,hex_bytes', [
    ('\n', '225c6e22'), ('\\', '225c5c22'), ('"', '225c2222'),
    ('\b\t\f\r', '225c625c745c665c7222'), (chr(0), '225c753030303022'),
    ('/é' + chr(0x2028) + chr(0x1F600), '222fc3a9e280a8f09f988022')])
def test_literal_wire_escape_vectors(value, hex_bytes):
    expected = bytes.fromhex(hex_bytes)
    assert codec.canonical(value) == expected
    assert codec.loads(expected) == value


def test_bool_int_decimal_and_string_are_distinct_and_key_order_is_not():
    assert len({codec.digest(x) for x in [False, 0, Decimal('0.0'), '0']}) == 4
    assert codec.canonical({'b': 1, 'a': 2}) == codec.canonical({'a': 2, 'b': 1})


@pytest.mark.parametrize('depth', [32, 33])
def test_depth_bound_before_encoding_and_parsing(depth):
    value = 0
    for _ in range(depth):
        value = [value]
    if depth == 32:
        assert codec.loads(codec.canonical(value)) == value
    else:
        for operation in (lambda: codec.canonical(value), lambda: codec.loads(b'[' * depth + b'0' + b']' * depth)):
            with pytest.raises(ContractError, match='LIMIT'):
                operation()


def test_exact_node_and_member_caps():
    near = [[0] * 19 for _ in range(999)] + [[0] * 18]  # exactly20,000 nodes
    assert codec.loads(codec.canonical(near)) == near
    for value in (near[:-1] + [[0] * 19], list(range(1001)), {str(i): 0 for i in range(1001)}):
        with pytest.raises(ContractError, match='LIMIT'):
            codec.canonical(value)
    with pytest.raises(ContractError, match='LIMIT'):
        codec.loads(b'[' + b','.join([b'0'] * 1001) + b']')


def test_exact_utf8_and_aggregate_output_byte_caps_before_serializer(monkeypatch):
    assert codec.loads(codec.canonical('é' * 32768)) == 'é' * 32768
    with pytest.raises(ContractError, match='LIMIT'):
        codec.canonical('é' * 32769)
    exact = ['x' * 65536] * 15 + ['x' * 65487]
    assert len(codec.canonical(exact)) == codec.BYTE_CAP
    assert codec.loads(codec.canonical(exact)) == exact
    with pytest.raises(ContractError, match='LIMIT'):
        codec.loads(b' ' + codec.canonical(exact))
    def serializer_poison(*args, **kwargs):
        raise RuntimeError('serializer reached before aggregate preflight')
    monkeypatch.setattr(codec.json, 'dumps', serializer_poison)
    with pytest.raises(ContractError, match='LIMIT'):
        codec.canonical(['x' * 65536] * 16)
    with pytest.raises(RuntimeError, match='serializer reached'):
        codec.canonical('small')  # programming failures are not masked


def test_repeated_references_count_and_cycles_refuse():
    shared = ['x' * 60000]
    with pytest.raises(ContractError, match='LIMIT'):
        codec.canonical([shared] * 30)
    loop = []
    loop.append(loop)
    with pytest.raises(ContractError, match='CYCLE'):
        codec.canonical(loop)


def test_raw_token_pointers_preserve_unicode_numbers_and_canonical_indices():
    raw = '{"é/": [1.000, {"~":"\\u0061"}]}'.encode()
    doc = codec.parse(raw)
    assert doc.token('/é~1/0') == b'1.000'
    assert doc.token('/é~1/1/~0') == b'"\\u0061"'
    assert doc.resolve('/é~1/1/~0') == 'a'
    for pointer in ('/é~1/00', '/é~/0', '/é~1/-1', '/é~1/1/~'):
        with pytest.raises(ContractError):
            doc.resolve(pointer)


def test_context_checks_actual_source_and_policy_bytes_before_use():
    ctx = context()
    root = Path(__file__).resolve().parents[2]
    registry_bytes = (root / REGISTRY_PATH).read_bytes()
    sources, policies = dict(ctx._sources), dict(ctx._policies)
    for name in ('schema', 'catalogue', 'mapping', 'profiles', 'gap_policy', 'validator', 'strict_dates'):
        changed = {**sources, name: b'{}'}
        with pytest.raises(ContractError, match='CONTEXT'):
            Context(registry_bytes, changed, policies)
    with pytest.raises(ContractError, match='POLICY'):
        Context(registry_bytes, sources, {PROFILE: b'{}'})
    assert 'CHANGELOG' not in registry_bytes.decode()
    assert ctx.identity['release'] == '1.4.2'
    assert ctx.source('schema')['properties']['standard_version']['enum'][-1] == '1.4'


@pytest.mark.parametrize('mutation', ['card_bytes', 'token', 'version', 'slot', 'profile', 'policy', 'missing_component',
                                    'extra_artifact', 'bool_size', 'unknown_size', 'format', 'encoding', 'limits', 'old_policy_id'])
def test_binding_version_inventory_and_capability_mutations_refuse(mutation):
    env, artifacts, ctx = bundle()
    if mutation == 'card_bytes':
        artifacts['card'] += b' '
    elif mutation == 'token':
        env['bindings'][0]['token_sha256'] = 'sha256:' + '0' * 64
    elif mutation == 'version':
        env['artifacts'][0]['declared_version'] = '1.3'
    elif mutation == 'slot':
        next(b for b in env['bindings'] if b['kind'] == 'slot')['slot']['member'] = '/fabricated'
    elif mutation == 'profile':
        env['components'][0]['profile'] = 'ohf-domain-intervention-selection/1'
    elif mutation == 'policy':
        env['components'][0]['policy_sha256'] = 'sha256:' + '0' * 64
    elif mutation == 'missing_component':
        env['components'] = []
    elif mutation == 'extra_artifact':
        artifacts['unclaimed'] = b'{}'
    elif mutation == 'bool_size':
        env['artifacts'][0]['bytes'] = True
    elif mutation == 'unknown_size':
        env['artifacts'][0]['bytes'] = None
    elif mutation == 'format':
        env['format'] = 'ohf-companion-envelope/proposed-1'
    elif mutation == 'encoding':
        env['canonicalization'] = 'unselected-json'
    elif mutation == 'limits':
        env['limits'] = 'larger-unselected-limits'
    else:
        env['components'][0]['policy_id'] = 'ohf-applicability-policy/proposed-1'
    with pytest.raises(ContractError):
        check(env, artifacts, ctx)


def test_semantic_alias_poison_stale_report_and_exact_raw_recovery():
    env, artifacts, ctx = bundle()
    wire = codec.canonical(env)
    result = check(env, artifacts, ctx)
    assert verify_report(codec.canonical(result), wire, artifacts, ctx, required_profile=PROFILE)
    assert source_bytes(codec.canonical(result), wire, artifacts, ctx,
                        required_profile=PROFILE, artifact_id='card') == artifacts['card']
    for replacement in (False, Decimal('0.0'), '0'):
        poison = copy.deepcopy(result)
        poison['components'][0]['entailment_support']['admitted_support_records'] = replacement
        with pytest.raises(ContractError, match='STALE'):
            verify_report(codec.canonical(poison), wire, artifacts, ctx, required_profile=PROFILE)
    changed = copy.deepcopy(env)
    changed['components'][0]['payload']['operation']['reported_status'] = 'partial'
    with pytest.raises(ContractError, match='STALE'):
        verify_report(codec.canonical(result), codec.canonical(changed), artifacts, ctx, required_profile=PROFILE)


def test_actual_distinct_byte_sum_and_dedup_not_unrelated_envelope_sum():
    env, artifacts, ctx = bundle()
    original = artifacts['card']
    alias = envelope.artifact('same_bytes', 'history', original)
    env['artifacts'].append(alias)
    artifacts['same_bytes'] = original
    check(env, artifacts, ctx)
    for ident in ('large_a', 'large_b'):
        raw = ident.encode() * 80000
        env['artifacts'].append(envelope.artifact(ident, 'history', raw))
        artifacts[ident] = raw
    with pytest.raises(ContractError, match='distinct retained'):
        check(env, artifacts, ctx)


@pytest.mark.parametrize('declared_bytes', [10, 2 * codec.BYTE_CAP])
def test_reference_only_is_unverified_and_never_complete_retention(declared_bytes):
    env, artifacts, ctx = bundle()
    env['artifacts'].append({'id': 'unavailable_history', 'role': 'history', 'sha256': 'sha256:' + '3' * 64,
                             'bytes': declared_bytes, 'retention': 'reference_only', 'reason': 'Not retained',
                             'declared_version': None, 'release': None})
    result = check(env, artifacts, ctx)
    assert result['retention'] == {'status': 'INCOMPLETE', 'reference_only': ['unavailable_history']}
    with pytest.raises(ContractError, match='RETENTION'):
        evaluate(codec.canonical(env), artifacts, ctx, required_profile=PROFILE, require_retention=True)


@pytest.mark.parametrize('mutation', ['extra', 'missing', 'digest', 'traversal', 'absolute', 'symlink', 'directory', 'report_directory', 'duplicate'])
def test_export_inventory_paths_digest_and_file_kinds(mutation, tmp_path):
    env, artifacts, ctx = bundle()
    destination = tmp_path / 'bundle'
    manifest = export_bundle(destination, codec.canonical(env), artifacts, ctx, required_profile=PROFILE)
    wire, recovered, report = import_bundle(destination, ctx, required_profile=PROFILE)
    assert wire == codec.canonical(env) and recovered == artifacts
    target = destination / manifest['artifacts']['card']
    if mutation == 'extra':
        (destination / 'extra').write_bytes(b'unclaimed')
    elif mutation == 'missing':
        target.unlink()
    elif mutation == 'digest':
        target.write_bytes(b'{}')
    elif mutation in ('traversal', 'absolute'):
        manifest['files'][0]['path'] = '../canary' if mutation == 'traversal' else '/tmp/canary'
    elif mutation == 'symlink':
        target.unlink()
        target.symlink_to(tmp_path / 'canary')
    elif mutation in ('directory', 'report_directory'):
        if mutation == 'report_directory':
            target = destination / 'report.json'
        target.unlink()
        target.mkdir()
    else:
        manifest['files'].append(manifest['files'][0])
    (destination / 'manifest.json').write_bytes(codec.canonical(manifest))
    with pytest.raises(ContractError):
        import_bundle(destination, ctx, required_profile=PROFILE)


def test_regular_file_refusals(tmp_path):
    with pytest.raises(ContractError):
        read_regular(tmp_path)
    with pytest.raises(ContractError):
        read_regular(tmp_path / 'missing')
