"""Invented public inputs retain the complete normative Standard contract."""
import copy
import importlib.util
import json
from pathlib import Path
import socket
import sys
import types

import pytest

from tools import build_field_reference, check_mapping
from tools.content_hash import content_hash
from tools.converter_hash import converter_hash, pin_errors
from tools.public_inputs import InputProfile, ProfileError, PUBLIC_PROFILE, digest
from tools.validate import validation_errors
from tools.check_refs import check as refs
from tools.check_gaps import check as check_gaps

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / 'public/standard-1'
# These validators gained format 1.5 support. Their released public copies
# retain the bytes pinned when the format 1.4 public view was assembled.
RELEASED_VALIDATOR_PINS = {
    'tools/check_gaps.py': 'sha256:92a2a4dda2c1a727d1fa9ff486a0680fc93fab0883e3aa9c6aef1d3df211f027',
    'tools/check_ledger.py': 'sha256:add24440e8c0782ec22e23b5f89c590e0c0208f9964ee45a3069cf6e4dc11720',
    'tools/check_mapping.py': 'sha256:a0d06c551eccdbf823746f470f23de9036f4cb5e1059f1e9f7f84fbfc71cbaa8',
    'tools/check_refs.py': 'sha256:045f071fb88a7b4a0e2b42e852ad01bf19ee267983e892ba3e2b117233525c82',
    'tools/validate.py': 'sha256:28537b1db90aad1fe8c5d37dbf853e3a7e53419f07124d96f31b87528fb66194',
}


@pytest.fixture(autouse=True)
def offline(monkeypatch):
    def denied(*args, **kwargs):
        pytest.fail('Public input tests attempted network access')
    monkeypatch.setattr(socket.socket, 'connect', denied)
    monkeypatch.setattr(socket, 'getaddrinfo', denied)


def profile():
    return InputProfile(ROOT, PUBLIC_PROFILE)


def gaps(card):
    inputs = profile()
    read = lambda name: json.loads(inputs.read(name))
    return check_gaps(card, read('spec/gap-path-policy.json'),
                      read('spec/field-catalogue.json'), read('spec/mapping.json'),
                      read('vocabularies/profiles-2.json'), read('schema/hypothesis-1.schema.json'))


def test_all_normative_rows_and_metadata_are_retained():
    old = json.loads((ROOT / 'spec/field-catalogue.json').read_bytes())
    new = json.loads(profile().read('spec/field-catalogue.json'))
    inventory = json.loads(profile().read('spec/normative-inventory.json'))
    normative = lambda rows: [{k: v for k, v in row.items() if k != 'example'} for row in rows]
    assert len(new['fields']) == inventory['field_count'] == 220
    assert normative(new['fields']) == normative(old['fields']) == inventory['fields']
    assert {k: v for k, v in new.items() if k != 'fields'} == inventory['catalogue_metadata']
    assert len({row['path'] for row in new['fields']}) == 220
    assert profile().manifest['normative_inventory_sha256'] == digest(
        profile().read('spec/normative-inventory.json'))


def test_mapping_and_reference_use_the_explicit_view():
    assert check_mapping.check(profile=PUBLIC_PROFILE) == 220
    assert build_field_reference.check(profile=PUBLIC_PROFILE) == []
    # Ordinary callers retain the scientific/default input paths and bytes.
    assert check_mapping.check() == 220
    assert build_field_reference.check() == []


def test_reference_preserves_every_normative_member():
    cat = json.loads(profile().read('spec/field-catalogue.json'))['fields']
    ref = json.loads(profile().read('spec/field-reference.json'))['fields']
    old = json.loads((ROOT / 'spec/field-reference.json').read_bytes())['fields']
    strip = lambda rows: [{k: v for k, v in row.items() if k not in ('example', 'card_example')} for row in rows]
    assert strip(ref) == strip(old) == strip(cat)
    assert [{k: v for k, v in row.items() if k != 'card_example'} for row in ref] == cat
    cards = {'fx_public_switch': 'switch', 'fx_public_counter': 'counter'}
    for row in ref:
        example = row.get('card_example')
        if not example:
            continue
        card = json.loads(profile().read('examples/cards/toy-' + cards[example['card']] + '.json'))
        if 'pointer' in example:
            value = card
            for token in example['pointer'].split('/')[1:]:
                value = value[token]
            assert value == example['value']
        else:
            assert any(example['gap'].startswith('`' + gap['path'] + '`') for gap in card['added']['gaps'])


@pytest.mark.parametrize('name', ['switch', 'counter'])
def test_truthful_producer_schema_hash_source_gap_and_no_scientific_claim(name):
    inputs = profile()
    card = json.loads(inputs.read('examples/cards/toy-' + name + '.json'))
    schema = json.loads(inputs.read('schema/hypothesis-1.schema.json'))
    assert validation_errors(schema, card) == []
    assert pin_errors(card) == []
    assert card['content_hash'] == content_hash(card)
    assert refs(card)['errors'] == []
    assert refs(card)['completeness']['computed'] is None
    assert gaps(card)['valid'] is True
    assert card['author']['source']['source_text_sha256'] == digest(
        inputs.read('examples/sources/toy-' + name + '.json'))
    assert card['added']['source_verification']['status'] == 'not_refetchable'
    assert card['added']['budget']['model_calls'] == card['added']['budget']['http_requests'] == 0
    assert card['author']['layers']['core']['statement']['value'] == card['added']['layers']['core']['statement']['value']
    assert not card['added'].get('integrity')
    directory = ROOT / 'examples/converters/public-fixture-builder-1.0.0'
    producer = types.ModuleType('public_toy_producer')
    exec(compile((directory / 'produce.py').read_bytes(), '<public fixture producer>', 'exec'), producer.__dict__)
    assert producer.produce(inputs.read('examples/sources/toy-' + name + '.json'),
                            converter_hash=converter_hash(directory),
                            vocabularies=card['vocabularies'], content_hash=content_hash) == card


def test_converter_pin_is_portable_and_has_no_generated_rule_members(tmp_path):
    source = ROOT / 'examples/converters/public-fixture-builder-1.0.0'
    assert sorted(p.name for p in source.iterdir()) == ['RULES.md', 'produce.py']
    other = tmp_path / 'rules'
    other.mkdir()
    for path in source.iterdir():
        (other / path.name).write_bytes(path.read_bytes())
    assert converter_hash(other) == converter_hash(source)


@pytest.mark.parametrize('name', ['switch', 'counter'])
def test_public_cards_keep_quote_locator_target_and_cross_version_refusals(name):
    from tools import check_ledger
    card = json.loads(profile().read('examples/cards/toy-' + name + '.json'))
    source = json.loads(profile().read('examples/sources/toy-' + name + '.json'))
    line = card['added']['layers']['evidence']['lines'][0]
    assert line['quote'] == source['statement']
    assert card['added']['sources'][line['src']]['locator'] == 'JSON:/statement'
    assert refs(card)['errors'] == []
    target = check_ledger.target_statement(card, line)
    assert target
    if name == 'counter':
        assert target['format'] == 'ohf-target-projection/1'
        changed = copy.deepcopy(card)
        changed['added']['layers']['core']['scope']['value'] = 'Different invented scope'
        assert check_ledger.value_sha256(check_ledger.target_statement(changed, line)) != check_ledger.value_sha256(target)
    changed = copy.deepcopy(card)
    ref = changed['added']['layers']['evidence']['lines'][0]['target_ref']
    if type(ref) is dict:
        ref['value'] = 'missing_toy_prediction'
    else:
        changed['added']['layers']['evidence']['lines'][0]['target_ref'] = 'missing_toy_prediction'
    assert refs(changed)['errors']
    changed = copy.deepcopy(card)
    changed['added']['layers']['evidence']['lines'][0]['direction']['value'] = []
    assert validation_errors(json.loads(profile().read('schema/hypothesis-1.schema.json')), changed)


@pytest.mark.parametrize('name', ['switch', 'counter'])
def test_unchecked_cards_do_not_gain_ledger_acceptance_and_foreign_ledger_refuses(name):
    from tools import check_ledger
    card = json.loads(profile().read('examples/cards/toy-' + name + '.json'))
    assert check_ledger.check(card, None)
    # The low-level ledger reader expects a card with records. Inject one
    # explicitly fake negative record in memory, never into the produced card.
    card['added']['integrity'] = {'entailment': [{
        'pointer': '/added/layers/core/statement', 'basis': 'src', 'verdict': 'no',
        'checker': {'kind': 'model', 'name': 'invented-negative-record-not-executed',
                    'version': '1.0.0', 'prompt_sha256': digest(b'invented fake checker; never executed')},
        'checked_at': '2026-01-02T00:00:00Z', 'note': 'Injected format control only; no checker ran.'}]}
    if card['standard_version'] == '1.1':
        del card['added']['integrity']['entailment'][0]['checker']['kind']
    card['content_hash'] = content_hash(card)
    assert validation_errors(json.loads(profile().read('schema/hypothesis-1.schema.json')), card) == []
    ledger = {'format': check_ledger.FORMAT, 'canonicalisation': check_ledger.CANONICALISATION,
              'card_id': card['id'], 'content_hash': card['content_hash'], 'entries': {}, 'notes': {}}
    assert check_ledger.check(card, ledger)  # No checker ran; missing checks remain missing.
    ledger['card_id'] = 'h_other_invented_card'
    assert any('not' in error and 'card' in error for error in check_ledger.check(card, ledger))
    ledger['card_id'] = card['id']
    ledger['content_hash'] = 'sha256:' + '0' * 64
    assert any('content_hash' in error for error in check_ledger.check(card, ledger))


@pytest.mark.parametrize('mutation', ['statement', 'source', 'converter', 'gap', 'selector'])
def test_cards_have_meaningful_mutation_controls(mutation):
    inputs = profile()
    card = json.loads(inputs.read('examples/cards/toy-counter.json'))
    if mutation == 'statement':
        card['author']['layers']['core']['statement']['value'] += ' changed'
        assert content_hash(card) != card['content_hash']
    elif mutation == 'source':
        assert digest(inputs.read('examples/sources/toy-counter.json') + b' ') != card['author']['source']['source_text_sha256']
    elif mutation == 'converter':
        card['added']['by']['converter_hash'] = 'sha256:' + '0' * 64
        assert pin_errors(card)
    elif mutation == 'gap':
        card['added']['gaps'][0]['path'] = 'nonexistent.field'
        assert not gaps(card)['valid']
    else:
        card['standard_version'] = '99.0'
        assert validation_errors(json.loads(inputs.read('schema/hypothesis-1.schema.json')), card)


def test_public_renderer_dependency_pins_and_new_selector():
    inputs = profile()
    definition = json.loads(inputs.read('spec/renderer-profiles/native-relational-4.json'))
    old = json.loads((ROOT / 'spec/renderer-profiles/native-relational-4.json').read_bytes())
    assert {k: v for k, v in definition.items() if k != 'dependencies'} == {
        k: v for k, v in old.items() if k != 'dependencies'}
    for name, pin in definition['dependencies'].items():
        assert digest(inputs.read(name)) == pin
    selector = json.loads(inputs.read('examples/public-renderer-selector.json'))
    assert selector == {'id': definition['id'], 'epoch': definition['epoch'],
                        'definition_sha256': digest(json.dumps(definition, ensure_ascii=False,
                            sort_keys=True, separators=(',', ':')).encode())}
    assert selector['definition_sha256'] != digest(json.dumps(old, ensure_ascii=False,
        sort_keys=True, separators=(',', ':')).encode())
    assert 'spec/renderer-profile-associations/native-relational-1.json' not in inputs.artifacts


def test_copied_validator_is_identical_and_reads_only_public_view(tmp_path, monkeypatch):
    inputs = profile()
    view = inputs.materialize(tmp_path / 'view')
    for logical, record in inputs.artifacts.items():
        if record['role'] == 'validator' and record['origin']['kind'] == 'byte_identical_copy':
            raw = inputs.read(logical)
            if logical in RELEASED_VALIDATOR_PINS:
                assert digest(raw) == RELEASED_VALIDATOR_PINS[logical]
            else:
                assert raw == (ROOT / record['origin']['source_path']).read_bytes()
            assert digest(raw) == record['origin']['source_sha256']
    spec = importlib.util.spec_from_file_location('public_view_ledger', view / 'tools/check_ledger.py')
    checker = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(checker)
    assert Path(checker._repo_root()) == view
    card = {'standard_version': '1.4', 'added': {'layers': {'core': {'statement': {'value': 'Invented', 'src': 'p1'}}}}}
    assert checker.check_class(card, '/added/layers/core/statement') == 'passage'
    # An unavailable public catalogue cannot be rescued from the private root.
    (view / 'spec/field-catalogue.json').unlink()
    del checker._catalogue_checks.rows
    with pytest.raises(FileNotFoundError):
        checker.check_class(card, '/added/layers/core/statement')


def test_companion_registry_is_rebound_but_default_context_is_not_changed():
    inputs = profile()
    registry = json.loads(inputs.read('spec/companion-policies/context-4.json'))
    for record in registry['source_files'].values():
        raw = inputs.read(record['path'])
        assert (record['sha256'], record['bytes']) == (digest(raw), len(raw))
    for record in registry['profiles'].values():
        assert digest(inputs.read(record['path'])) == record['sha256']
    from tools.companions.context import Context
    from tools.companions.errors import ContractError
    with pytest.raises(ContractError, match='COMPANION_CONTEXT'):
        Context(inputs.read('spec/companion-policies/context-4.json'), {}, {})
    assert Context.from_repo(ROOT).identity['registry_sha256'] != digest(
        inputs.read('spec/companion-policies/context-4.json'))


@pytest.fixture
def public_companions(tmp_path):
    view = profile().materialize(tmp_path / 'public-companions')
    name = 'p3_selected_public_tools'
    spec = importlib.util.spec_from_file_location(name, view / 'tools/__init__.py',
                                                 submodule_search_locations=[str(view / 'tools')])
    package = importlib.util.module_from_spec(spec)
    sys.modules[name] = package
    spec.loader.exec_module(package)
    modules = {part: importlib.import_module(name + '.companions.' + part) for part in
               ('context', 'api', 'coverage', 'codec', 'envelope')}
    yield view, modules
    for module in list(sys.modules):
        if module == name or module.startswith(name + '.'):
            del sys.modules[module]


def test_companion_derivative_has_only_the_named_constant_change(public_companions):
    view, modules = public_companions
    inputs = profile()
    for source in (ROOT / 'tools/companions').glob('*.py'):
        logical = source.relative_to(ROOT).as_posix()
        public = inputs.read(logical)
        old = source.read_bytes()
        if source.name == 'context.py':
            replacements = inputs.artifacts[logical]['origin']['replacements']
            assert replacements.keys() == {'REGISTRY_SHA256'}
            before, after = (replacements['REGISTRY_SHA256'][key].encode() for key in ('from', 'to'))
            assert old.count(before) == public.count(after) == 1
            assert public.replace(after, before) == old
        else:
            assert public == old
    identity = modules['api'].implementation_source()
    from tools.companions.api import implementation_source
    original = implementation_source()
    assert identity['sha256'] != original['sha256']
    assert {key for key in identity['files'] if identity['files'][key] != original['files'][key]} == {'tools/companions/context.py'}
    assert all(digest(inputs.read(name)) == value for name, value in identity['files'].items())


def test_public_companion_accepts_only_the_selected_registry_and_exact_bytes(public_companions):
    view, modules = public_companions
    Context = modules['context'].Context
    context = Context.from_repo(view)
    assert context.identity['registry_sha256'] == digest(profile().read('spec/companion-policies/context-4.json'))
    assert len(context.source('catalogue')['fields']) == 220
    with pytest.raises(ValueError, match='COMPANION_CONTEXT'):
        Context((ROOT / 'spec/companion-policies/context-4.json').read_bytes(), {}, {})
    (view / 'spec/field-catalogue.json').unlink()
    with pytest.raises(ValueError, match='COMPANION'):
        Context.from_repo(view)


def test_public_companion_full_api_checks_an_invented_envelope_and_refuses_mutation(public_companions):
    view, modules = public_companions
    ctx = modules['context'].Context.from_repo(view)
    coverage, codec, envelope, api = (modules[k] for k in ('coverage', 'codec', 'envelope', 'api'))
    raw = profile().read('examples/cards/toy-counter.json')
    doc = codec.parse(raw)
    declaration = b'{"coverage":"Invented structural supply assertions; no scientific support."}'
    evidence = {'artifact': 'declarations', 'selector': '/coverage'}
    component, bindings = coverage.empty_component(doc, 'card', ctx,
        operation={'reported_status': 'complete', 'reason': 'Invented serialization assertion'},
        provenance=evidence)
    expected = coverage.expected_requirements(doc, 'card', ctx)
    for requirement in expected['expected']:
        component['payload']['records'].append(coverage.record_for(requirement,
            'present' if requirement['supplied'] else 'not_supplied',
            'Invented structural assertion, not source truth.', [evidence]))
    env = envelope.new(ctx, [envelope.artifact('card', 'card', raw, '1.4', None),
                             envelope.artifact('declarations', 'declaration', declaration)],
                       bindings, [component])
    artifacts = {'card': raw, 'declarations': declaration}
    result = api.evaluate(codec.canonical(env), artifacts, ctx, required_profile=envelope.PROFILE)
    assert result['validation_context'] == ctx.identity
    assert result['implementation_source'] == api.implementation_source()
    assert result['components'][0]['scientific_status'] == 'NOT_ASSESSED'
    with pytest.raises(ValueError, match='COMPANION_ARTIFACT'):
        api.evaluate(codec.canonical(env), {**artifacts, 'card': raw + b' '}, ctx,
                     required_profile=envelope.PROFILE)


def mutated_profile(tmp_path, mutation):
    data = copy.deepcopy(profile().manifest)
    mutation(data)
    # Absolute roots are deliberately explicit; only the temporary manifest is new.
    name = 'manifest.json'
    (tmp_path / name).write_text(json.dumps(data))
    for record in data.get('artifacts', {}).values():
        if type(record) is dict and type(record.get('path')) is str and '..' not in record['path']:
            source = ROOT / record['path']
            target = tmp_path / record['path']
            if source.is_file() and not target.exists():
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(source.read_bytes())
    return name


@pytest.mark.parametrize('mutation', ['digest', 'missing', 'duplicate_path', 'unsafe', 'extra', 'count_type'])
def test_profile_failure_is_closed_without_fallback(tmp_path, mutation):
    def change(data):
        row = data['artifacts']['spec/field-catalogue.json']
        if mutation == 'digest':
            row['sha256'] = 'sha256:' + '0' * 64
        elif mutation == 'missing':
            row['path'] = 'missing.json'
        elif mutation == 'duplicate_path':
            data['artifacts']['alias.json'] = dict(row)
        elif mutation == 'unsafe':
            row['path'] = '../escape'
        elif mutation == 'extra':
            row['unknown'] = True
        else:
            row['bytes'] = True
    name = mutated_profile(tmp_path, change)
    with pytest.raises(ProfileError):
        InputProfile(tmp_path, name)


def test_undeclared_input_symlink_existing_destination_and_tampering_refuse(tmp_path):
    inputs = profile()
    with pytest.raises(ProfileError, match='Undeclared'):
        inputs.read('examples/cards/intermittent-rapamycin-mtorc2.json')
    with pytest.raises(ProfileError, match='already exists'):
        inputs.materialize(tmp_path)
    name = mutated_profile(tmp_path, lambda data: None)
    row = inputs.artifacts['spec/field-catalogue.json']
    target = tmp_path / row['path']
    target.write_bytes(target.read_bytes() + b' ')
    with pytest.raises(ProfileError, match='pin differs'):
        InputProfile(tmp_path, name)
    target.unlink()
    target.symlink_to(ROOT / row['path'])
    with pytest.raises(ProfileError, match='Symlink'):
        InputProfile(tmp_path, name)


@pytest.mark.parametrize('consumer', ['mapping', 'reference'])
def test_explicit_consumer_cannot_silently_read_valid_default_inputs(tmp_path, consumer):
    name = mutated_profile(tmp_path, lambda data: None)
    manifest = json.loads((tmp_path / name).read_bytes())
    # Supply a valid default beside a deliberately invalid, correctly re-pinned
    # public input. A caller that ignores the selection would incorrectly pass.
    for relative in ('spec/field-catalogue.json', 'spec/field-reference.json', 'spec/fields.md'):
        target = tmp_path / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes((ROOT / relative).read_bytes())
    logical = 'spec/field-catalogue.json' if consumer == 'mapping' else 'spec/fields.md'
    record = manifest['artifacts'][logical]
    target = tmp_path / record['path']
    if consumer == 'mapping':
        value = json.loads(target.read_bytes())
        value['fields'].pop()
        target.write_text(json.dumps(value))
    else:
        target.write_bytes(target.read_bytes() + b'Stale invented documentation.\n')
    record['sha256'], record['bytes'] = digest(target.read_bytes()), target.stat().st_size
    (tmp_path / name).write_text(json.dumps(manifest))
    if consumer == 'mapping':
        with pytest.raises(ValueError, match='cover every catalogue path'):
            check_mapping.check(tmp_path, profile=name)
        assert check_mapping.check(tmp_path) == 220
    else:
        assert build_field_reference.check(tmp_path, profile=name) == ['Public field reference is stale']
        assert build_field_reference.check(tmp_path) == []


def test_logical_file_directory_alias_refuses_after_valid_input_reads(tmp_path):
    first, second = b'{"invented":1}', b'{"invented":2}'
    def change(data):
        for logical, physical, raw in (
                ('X', 'alias-source-one.json', first),
                ('X/Y', 'alias-source-two.json', second)):
            data['artifacts'][logical] = {
                'path': physical, 'sha256': digest(raw), 'bytes': len(raw),
                'role': 'synthetic', 'origin': {'kind': 'invented_alias_control'}}
    name = mutated_profile(tmp_path, change)
    (tmp_path / 'alias-source-one.json').write_bytes(first)
    (tmp_path / 'alias-source-two.json').write_bytes(second)
    # Identical valid bytes and distinct physical files pass when the logical
    # names are siblings. Only X + X/Y introduces the directory alias.
    sibling = json.loads((tmp_path / name).read_bytes())
    sibling['artifacts']['Y'] = sibling['artifacts'].pop('X/Y')
    (tmp_path / 'siblings.json').write_text(json.dumps(sibling))
    control = InputProfile(tmp_path, 'siblings.json')
    assert control.read('X') == first and control.read('Y') == second
    with pytest.raises(ProfileError, match='File/directory alias'):
        InputProfile(tmp_path, name)


def complete_registry_inputs(registry_bytes, root):
    registry = json.loads(registry_bytes)
    sources = {key: (root / record['path']).read_bytes()
               for key, record in registry['source_files'].items()}
    policies = {key: (root / record['path']).read_bytes()
                for key, record in registry['profiles'].items()}
    return sources, policies


@pytest.mark.parametrize('entrypoint', ['constructor', 'from_repo'])
@pytest.mark.parametrize('foreign', ['private', 'tampered_public'])
def test_derived_context_digest_refusal_has_complete_matching_inputs(
        public_companions, entrypoint, foreign):
    view, modules = public_companions
    Context = modules['context'].Context
    public = (view / 'spec/companion-policies/context-4.json').read_bytes()
    sources, policies = complete_registry_inputs(public, view)
    accepted = Context(public, sources, policies)
    assert accepted.identity['registry_sha256'] == digest(public)
    assert Context.from_repo(view).identity == accepted.identity
    if foreign == 'private':
        wrong_root = ROOT
        wrong = (ROOT / 'spec/companion-policies/context-4.json').read_bytes()
    else:
        wrong_root = view
        changed = json.loads(public)
        changed['release'] = 'invented-tampered-release'
        wrong = json.dumps(changed).encode()
        (view / 'spec/companion-policies/context-4.json').write_bytes(wrong)
    # Every remaining source/policy digest matches this registry. Empty maps or
    # mismatched public/private catalogues must not mask a missing digest gate.
    sources, policies = complete_registry_inputs(wrong, wrong_root)
    assert digest(wrong) != digest(public)
    with pytest.raises(ValueError, match='COMPANION_CONTEXT') as failure:
        if entrypoint == 'constructor':
            Context(wrong, sources, policies)
        else:
            Context.from_repo(wrong_root)
    assert failure.value.code == 'COMPANION_CONTEXT'


def test_original_context_rejects_public_registry_with_complete_inputs(public_companions):
    from tools.companions.context import Context
    view, _ = public_companions
    private = (ROOT / 'spec/companion-policies/context-4.json').read_bytes()
    sources, policies = complete_registry_inputs(private, ROOT)
    assert Context(private, sources, policies).identity == Context.from_repo(ROOT).identity
    public = (view / 'spec/companion-policies/context-4.json').read_bytes()
    sources, policies = complete_registry_inputs(public, view)
    with pytest.raises(ValueError, match='COMPANION_CONTEXT') as failure:
        Context(public, sources, policies)
    assert failure.value.code == 'COMPANION_CONTEXT'
