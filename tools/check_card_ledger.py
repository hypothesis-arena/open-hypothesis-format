"""Check that a card's entailment records are bound to the text that was checked.

Usage: check_ledger.py CARD LEDGER [WORKDIR]

The card schema allows no extra members in added.integrity.entailment[], so the binding lives
in a ledger file next to the card (examples/ledgers/<slug>.json in the OHF repository,
WORKDIR/entailment-ledger.json during a conversion):

  {"format": "ohf-entailment-ledger/2", "canonicalisation": "...", "card_id": ..., "content_hash": ...,
   "entries": {"<pointer>|<basis>": [{"value_sha256", "passage_sha256", "checked_at", "verdict",
                                      "note_sha256"?}, ...]},
   "notes": {"<note_sha256>": "<note text>"}}

value_sha256 is the SHA-256 of the value exactly as the checker saw it, in canonical JSON
(CANONICALISATION below); passage_sha256 is the SHA-256 of the passage text the checker saw.
Each key holds the whole history of its checks, in time order: entries are only appended.
Format /1 (one entry per key) is read as lists of one.

The active checks of a key are those of the card's current value and passage. The card's
record must show the worst active verdict (no < partial < entails), and on a tie the earliest
such check that is not older than the latest assessment the value carries (else the earliest),
with its time and note. A key whose active checks disagree is DISPUTED: printed
as information, not a failure. A later 'entails' on the same text never hides an earlier 'no'.
Limit: without WORKDIR the passage of a src item is not known, and it is taken to be the passage
of the check the record shows. A check of the same value against another passage (one made
after the src was changed) is then not told apart from a check of the current passage, so a
later 'entails' with another passage hash can stand in for an earlier 'no'. With WORKDIR the
passage is read from the source and only its own checks count.

Without WORKDIR the check needs only the card and the ledger: it rebuilds every checked value
from the card, with the same rules as entailment.build, and fails on a missing or mismatched
entry, a record that shows a better verdict than the worst active check or that no active check
backs, a sourced value with no record, and a ledger made for another card or another
content_hash. The passage of a basis_quote item is the quotation in the card, so its hash is
checked too. The passage of a src item is a paragraph of a source document: with WORKDIR, those
passages are read from the downloaded sources (this needs the ohf-extractor readers next to
this file) and their hashes are checked as well. Without WORKDIR, passage binding of src items
is not checked, and the passage is taken to be the one the record's own check names; the
SHA-256 of each source document is in the card.

In an OHF 1.2 card only values whose catalogue check is `passage` are rebuilt, including each such
member of a value checked member by member; records with basis `resolution` are not ledger entries.

Runs on the repository requirements, tools/content_hash.py and spec/field-catalogue.json.
The explicitly selected child-only list gate also validates its schema fragment.
Exit 0 only when every check passes.
"""
import copy
import hashlib
import json
import os
import re
import sys
from pathlib import Path

FORMAT = 'ohf-entailment-ledger/2'
FORMATS = ('ohf-entailment-ledger/1', FORMAT)  # /1 is read as lists of one
CANONICALISATION = ('value_sha256: SHA-256 of the UTF-8 bytes of json.dumps(value, ensure_ascii=False, '
                    "sort_keys=True, separators=(',', ':')), value as given to the checker; "
                    'passage_sha256: SHA-256 of the UTF-8 bytes of the passage text as given to the checker; '
                    'note_sha256: SHA-256 of the UTF-8 bytes of the note; '
                    'target_sha256: the same canonical JSON hash of the versioned scientific target '
                    'projection, required for a direction item; '
                    'all written "sha256:<hex>"; entries keyed "<pointer>|<basis>", each a list of checks in time order')
RELEASED_CANONICALISATION = 'value_sha256: SHA-256 of the UTF-8 bytes of json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(\',\', \':\')), value as given to the checker; passage_sha256: SHA-256 of the UTF-8 bytes of the passage text as given to the checker; note_sha256: SHA-256 of the UTF-8 bytes of the note; all written "sha256:<hex>"; entries keyed "<pointer>|<basis>", each a list of checks in time order'
LEDGER_NAME = 'entailment-ledger.json'

# ------------------------------------------------------------------ the item-building rules
# entailment.py imports these, so the checker input and this check cannot drift apart.

# Fields recorded from article metadata, and evidence lines checked by exact quotation.
SKIP_PREFIXES = ('/added/layers/provenance/',)
LINE_FIELDS = ('direction', 'study_type', 'study_system')
LINE_FIELD = re.compile(r'^/added/layers/evidence/lines/(\d+)/(direction|study_type|study_system|indirectness)$')
# Judged against the target: "supports" needs an object. Indirectness is sent alone: with
# the target added, the checker read the target as a claim the passage must support.
WITH_TARGET = ('direction',)
ELEMENT_SOURCE_RECORD = re.compile(
    r'^/added/layers/(?:core/(uncertainties|alternative_explanations|opens|explains)/value/[0-9]+'
    r'|evidence/excluded/[0-9]+)$')
BIOSTASIS_SOURCE_ROOT = '/added/layers/profile/biostasis/studies/'
BIOSTASIS_PARAMETER = re.compile(
    rf'{BIOSTASIS_SOURCE_ROOT}[0-9]+/arms/[0-9]+/stages/[0-9]+/perfusion/parameters/[0-9]+')
BIOSTASIS_DERIVATION_INPUT = re.compile(
    rf'{BIOSTASIS_SOURCE_ROOT}.+/derivation/inputs/[0-9]+')
TARGET_PROJECTION_VERSIONS = ('1.4', '1.5')
CHILD_SOURCE_RELEASES = (('1.4', '1.4.2'), ('1.5', '1.5.0'))



CHILD_SOURCE_LISTS = ('uncertainties', 'alternative_explanations', 'opens', 'explains')
CHILD_SOURCE_POINTERS = tuple('/added/layers/core/' + name for name in CHILD_SOURCE_LISTS)


class SourceModeError(ValueError):
    """Structured direct-reader refusal; never infer release from the tool version."""
    def __init__(self, errors):
        self.errors = errors
        self.code = errors[0]['code']
        self.path = errors[0]['path']
        super().__init__(self.code + ': ' + self.path + ': ' + errors[0]['message'])


def source_mode_errors(card):
    """Gate only the four new src-less forms, including direct ledger callers.

    Existing parent-source forms are left to their existing admission checks.
    This gate does not assess passage support or source exhaustiveness.
    """
    if not isinstance(card, dict):
        return []
    added = card.get('added')
    if not isinstance(added, dict):
        return []
    layers = added.get('layers')
    core = layers.get('core') if isinstance(layers, dict) else None
    if not isinstance(core, dict):
        return []
    candidates = [(name, core[name]) for name in CHILD_SOURCE_LISTS
                  if isinstance(core.get(name), dict) and 'src' not in core[name]]
    if not candidates:
        return []
    from jsonschema import Draft202012Validator
    root = Path(_repo_root())
    schema_name = 'hypothesis-1.5.schema.json' if card.get('standard_version') == '1.5' else 'hypothesis-1.schema.json'
    schema = json.loads((root / 'schema' / schema_name).read_text())
    by = added.get('by')
    release = by.get('standard_release') if isinstance(by, dict) else None
    version = release.get('version') if isinstance(release, dict) else None
    # Enumerate releases deliberately. Future patches need explicit admission.
    selected = (card.get('standard_version'), version) in CHILD_SOURCE_RELEASES
    sources = added.get('sources')
    source_ids = set(sources) if isinstance(sources, dict) else set()
    errors = []
    for name, wrapper in candidates:
        path = '/added/layers/core/' + name
        if not selected:
            errors.append({'code': 'REF_SOURCE_MODE', 'path': path,
                           'message': 'Child-only list requires explicit known release 1.4.2 or 1.5.0'})
            continue
        fragment = schema['$defs']['added:core.' + name + '[]:children']
        failures = list(Draft202012Validator({'$defs': schema['$defs'], **fragment}).iter_errors(wrapper))
        if failures:
            errors.append({'code': 'REF_SOURCE_MODE', 'path': path,
                           'message': 'Child-only list must be value-only, nonempty, with every record sourced'})
            continue
        for i, record in enumerate(wrapper['value']):
            if record['src'] not in source_ids:
                errors.append({'code': 'REF_SOURCE_MODE', 'path': path + '/value/' + str(i) + '/src',
                               'message': 'Child source does not resolve to added.sources'})
    return errors


def require_source_modes(card):
    errors = source_mode_errors(card)
    if errors:
        raise SourceModeError(errors)


def _child_list_value(pointer, node):
    return (pointer in CHILD_SOURCE_POINTERS and isinstance(node, dict)
            and set(node) == {'value'} and isinstance(node['value'], list))


def _own_source_record(pointer, node):
    """These typed record forms may bind a passage without a value wrapper."""
    return isinstance(node, dict) and 'src' in node and bool(ELEMENT_SOURCE_RECORD.fullmatch(pointer))


def biostasis_source_projection(pointer, node):
    if BIOSTASIS_PARAMETER.fullmatch(pointer):
        return {key: node[key] for key in ('name', 'site', 'role') if key in node}
    if BIOSTASIS_DERIVATION_INPUT.fullmatch(pointer) and 'quote' in node:
        return node['quote']
    return None


def skip(pointer, node, biostasis=False):
    if pointer.startswith(SKIP_PREFIXES) or pointer == '/added/layers/core/first_proposed':
        return True
    # An evidence line is checked through its fields; a sourced core record is itself a value.
    return ('value' not in node and not _own_source_record(pointer, node)
            and (not biostasis or biostasis_source_projection(pointer, node) is None))


def _value(node):
    """The value of a node, looking through a source wrapper."""
    return node['value'] if isinstance(node, dict) and 'value' in node and ('src' in node or 'locator' in node) else node


def _resolve(card, pointer):
    require_source_modes(card)
    node = card
    prefix = ''
    for token in pointer.split('/')[1:]:
        token = token.replace('~1', '/').replace('~0', '~')
        if not (isinstance(node, dict) and token in node):
            node = node['value'] if _child_list_value(prefix, node) else _value(node)
        prefix += '/' + token
        node = node[int(token)] if isinstance(node, list) else node[token]
    return node


TARGET_PROJECTION = 'ohf-target-projection/1'
MAX_TARGET_REFERENCE_DEPTH = 16
MAX_TARGET_PROJECTIONS = 64
CORE_CONDITIONS = ('statement', 'kind', 'explanandum', 'scope', 'context',
                   'assumptions', 'falsification_condition')
SOURCE_METADATA = {'src', 'locator', 'basis_quote', 'paraphrase', 'assessed_at',
                   'assessed_by', 'checked_at'}


def _semantic(node, *, record=False):
    """Exclude transport at known boundaries, never by names inside scientific values."""
    if isinstance(node, dict):
        if 'value' in node and ('src' in node or 'locator' in node):
            value = copy.deepcopy(node['value'])
            return {'value': value, 'term': copy.deepcopy(node['term'])} if 'term' in node else value
        return {k: _semantic(v) for k, v in node.items()
                if not record or k not in SOURCE_METADATA}
    if isinstance(node, list):
        return [_semantic(v) for v in node]
    return node


def _records(layers, kind):
    if kind == 'atom':
        return layers.get('core', {}).get('atoms', [])
    if kind == 'prediction':
        return layers.get('predictions', [])
    if kind == 'step':
        return layers.get('mechanism', {}).get('steps', [])
    if kind == 'alternative':
        node = layers.get('core', {}).get('alternative_explanations')
        return node['value'] if _child_list_value('/added/layers/core/alternative_explanations', node) else (_value(node) or [])
    return []


def _atom_binding(layers, seeds):
    """Root-to-target ancestry and transitive local logical prerequisites/oppositions.

    Preserve every scope and override in lineage order; do not invent a flattened
    effective scope or decide that a child has correctly narrowed its parent.
    """
    atoms = {}
    for atom in _records(layers, 'atom'):
        aid = _value(atom.get('id'))
        if aid in atoms:
            raise ValueError(f'duplicate atom id in target projection: {aid!r}')
        atoms[aid] = atom

    def atom_id(ref):
        if not isinstance(ref, str) or ref not in atoms:
            raise ValueError(f'unresolved local atom in target projection: {ref!r}')
        return ref

    def ancestry(aid):
        lineage, visiting = [], set()
        while aid is not None:
            aid = atom_id(aid)
            if aid in visiting:
                raise ValueError(f'cyclic atom lineage in target projection: {aid!r}')
            visiting.add(aid)
            lineage.append(atoms[aid])
            aid = _value(atoms[aid].get('parent_ref'))
        return list(reversed(lineage))

    closure = {}
    pending = list(seeds)
    while pending:
        aid = atom_id(pending.pop())
        if aid in closure:
            continue
        for node in ancestry(aid):
            nid = atom_id(_value(node.get('id')))
            if nid in closure:
                continue
            closure[nid] = node
            for key in ('requires', 'contradicts'):
                pending.extend(_value(node.get(key)) or [])
    return {
        'lineages': [[_semantic(a, record=True) for a in ancestry(atom_id(seed))] for seed in seeds],
        'related_atoms': [_semantic(closure[aid], record=True) for aid in sorted(closure)],
    }


def _target_in_zone(card, zone, kind, node, seen, depth, budget):
    layers = card.get(zone, {}).get('layers', {})
    out = {'record': _semantic(node, record=True)}
    if kind == 'atom':
        out['atom_binding'] = _atom_binding(layers, [_value(node.get('id'))])
    elif kind == 'prediction':
        seeds = _value(node.get('derives_from_atom_refs')) or []
        out['atom_binding'] = _atom_binding(layers, seeds)
    elif kind == 'step':
        entities = layers.get('mechanism', {}).get('entities', [])
        bound = {}
        for key in ('subject_ref', 'object_ref'):
            ref = _value(node.get(key))
            if isinstance(ref, dict) and ref.get('kind') == 'card':
                bound[key] = _semantic(_resolve(card, ref['pointer']), record=True)
            else:
                matches = [e for e in entities if _value(e.get('id')) == ref]
                if len(matches) != 1:
                    raise ValueError(f'unresolved/ambiguous entity in target projection: {ref!r}')
                bound[key] = _semantic(matches[0], record=True)
        out['entities'] = bound
    elif kind == 'alternative':
        claim = _value(node.get('claim_or_ref', {}))
        if not isinstance(claim, dict) or claim.get('kind') not in ('literal', 'reference'):
            raise ValueError('unsupported alternative scientific claim shape')
        if claim['kind'] == 'reference':
            out['referent'] = target_statement(card, {'target_ref': claim.get('ref')},
                                               _seen=seen, _depth=depth + 1, _budget=budget)
    linked = {}

    def bind_entities(value):
        if isinstance(value, dict):
            if 'entity_ref' in value:
                ref = value['entity_ref']
                if isinstance(ref, dict) and ref.get('kind') == 'card':
                    entity = _resolve(card, ref['pointer'])
                    linked[canonical(ref).decode('utf-8')] = _semantic(entity, record=True)
                else:
                    matches = [e for e in layers.get('mechanism', {}).get('entities', [])
                               if _value(e.get('id')) == ref]
                    if len(matches) != 1:
                        raise ValueError(f'unresolved/ambiguous linked entity in target projection: {ref!r}')
                    linked[str(ref)] = _semantic(matches[0], record=True)
            for child in value.values():
                bind_entities(child)
        elif isinstance(value, list):
            for child in value:
                bind_entities(child)

    # A typed referent has already resolved its own zone's entity namespace.
    # Discover entities only in this target's records, not in that projection.
    bind_entities({key: value for key, value in out.items() if key != 'referent'})
    if linked:
        out['linked_entities'] = linked
    return out


def _released_target_statement(card, line):
    """What the line bears on: an atom's statement; a prediction's population, endpoint and
    direction; a mechanism step's subject, relation and object; an alternative explanation's
    claim; or the proposition's statement. A target_ref in a source wrapper (OHF 1.1) is read
    through it. A card pointer is resolved, and so is a versioned reference to this card's own
    proposition; a reference to another card has no statement in this card and is given as it stands."""
    layers = card['added']['layers']
    ref = _value(line.get('target_ref'))
    if isinstance(ref, dict) and ref.get('kind') == 'card':
        pointer = ref.get('pointer', '')
        kinds = (('atom', 'core/atoms/'), ('prediction', 'predictions/'), ('step', 'mechanism/steps/'),
                 ('alternative', 'core/alternative_explanations/'), ('proposition', 'core/statement'))
        kind = next((k for k, part in kinds if part in pointer), None)
        if kind is None:
            raise ValueError(f'evidence line {line.get("id")}: target_ref {ref!r} names no target of a known kind')
        return _released_render(card, kind, _resolve(card, pointer))
    if not isinstance(ref, str):
        return ref
    named = [('atom', a) for a in layers.get('core', {}).get('atoms', []) if _value(a.get('id')) == ref]
    named += [('prediction', pr) for pr in layers.get('predictions', []) if _value(pr.get('id')) == ref]
    named += [('step', st) for st in layers.get('mechanism', {}).get('steps', []) if _value(st.get('id')) == ref]
    named += [('alternative', al) for al in _value(layers.get('core', {}).get('alternative_explanations')) or []
              if _value(al.get('id')) == ref]
    if len(named) == 1:
        return _released_render(card, *named[0])
    if named:
        raise ValueError(f'evidence line {line.get("id")}: target_ref {ref!r} names more than one record')
    if ref in own_versions(card):  # this card's own proposition, named by its version
        return _released_render(card, 'proposition', card['author']['layers']['core']['statement'])
    if '@' in ref:  # a versioned proposition of another card: not in this card
        return ref
    raise ValueError(f'evidence line {line.get("id")}: target_ref {ref!r} names no atom, prediction, '
                     'mechanism step or alternative of this card')


def _released_render(card, kind, node):
    if kind == 'atom':
        return _value(node.get('statement'))
    if kind == 'prediction':
        return {k: _value(node[k]) for k in ('population', 'endpoint', 'direction') if k in node}
    if kind == 'step':
        entities = {_value(e.get('id')): _value(e.get('label'))
                    for e in card['added']['layers'].get('mechanism', {}).get('entities', [])}

        def entity(ref):
            ref = _value(ref)
            if isinstance(ref, dict) and ref.get('kind') == 'card':
                return _value(_resolve(card, ref['pointer']).get('label'))
            return entities.get(ref, ref)
        out = {'subject': entity(node.get('subject_ref')), 'relation': _value(node.get('relation')),
               'object': entity(node.get('object_ref'))}
        if 'sign' in node:
            out['sign'] = _value(node['sign'])
        return out
    if kind == 'alternative':
        claim = node.get('claim_or_ref', {})
        return claim.get('text') if claim.get('kind') == 'literal' else claim.get('ref')
    return _value(node)


def target_statement(card, line, *, _seen=frozenset(), _depth=0, _budget=None):
    """Versioned scientific target projection, not the former display-only summary.

    Bind complete target fields, both available zones, card identity, scientific card
    conditions and atom ancestry/dependencies. Source timestamps, budgets, locators
    and other wrapper bookkeeping do not change the scientific projection. External
    card references are explicitly unresolved, never a fabricated local statement.
    """
    require_source_modes(card)
    if card.get('standard_version') not in TARGET_PROJECTION_VERSIONS:
        return _released_target_statement(card, line)
    if _depth > MAX_TARGET_REFERENCE_DEPTH:
        raise ValueError('scientific target reference depth exceeds the bounded contract')
    if _budget is None:
        _budget = [MAX_TARGET_PROJECTIONS]
    if _budget[0] <= 0:
        raise ValueError('scientific target reference budget exceeded')
    _budget[0] -= 1
    ref = _value(line.get('target_ref'))
    layers = card['added']['layers']
    zone, kind, node = 'added', None, None
    if isinstance(ref, dict) and ref.get('kind') == 'card':
        pointer = ref.get('pointer', '')
        parts = pointer.split('/')
        if len(parts) < 4 or parts[1] not in ('author', 'added') or parts[2] != 'layers':
            raise ValueError(f'target_ref is not a scientific card pointer: {ref!r}')
        zone = parts[1]
        relative = '/'.join(parts[3:])
        kinds = (('atom', 'core/atoms/[0-9]+'), ('prediction', 'predictions/[0-9]+'),
                 ('step', 'mechanism/steps/[0-9]+'),
                 ('alternative', 'core/alternative_explanations/(?:value/)?[0-9]+'),
                 ('proposition', 'core/statement(?:/value)?'))
        kind = next((k for k, pattern in kinds if re.fullmatch(pattern, relative)), None)
        if kind is None:
            raise ValueError(f'target_ref must name a complete scientific target: {ref!r}')
        try:
            node = _resolve(card, pointer)
        except (KeyError, IndexError, TypeError):
            raise ValueError(f'unresolved local scientific target pointer: {pointer!r}') from None
    elif isinstance(ref, str):
        named = [(k, n) for k in ('atom', 'prediction', 'step', 'alternative')
                 for n in _records(layers, k) if _value(n.get('id')) == ref]
        if len(named) > 1:
            raise ValueError(f'ambiguous target_ref: {ref!r}')
        if named:
            kind, node = named[0]
        elif ref in own_versions(card):
            zone, kind = 'author', 'proposition'
            node = card['author']['layers']['core']['statement']
        elif '@' not in ref:
            raise ValueError(f'unresolved local scientific target: {ref!r}')
    if kind is None:
        return {'format': TARGET_PROJECTION, 'kind': 'external_unresolved', 'reference': ref}
    identity = (zone, kind, id(node))
    if identity in _seen:
        raise ValueError('cyclic scientific target reference')
    seen = _seen | {identity}

    contexts = {}
    for z in ('author', 'added'):
        scientific = card.get(z, {}).get('layers', {})
        core = scientific.get('core', {})
        contexts[z] = {'core': {k: _semantic(core[k]) for k in CORE_CONDITIONS if k in core},
                       'not_recorded_core_conditions': [k for k in CORE_CONDITIONS if k not in core],
                       'profile': _semantic(scientific.get('profile', {}))}
    targets = {zone: _target_in_zone(card, zone, kind, node, seen, _depth, _budget)}
    other = 'author' if zone == 'added' else 'added'
    other_layers = card.get(other, {}).get('layers', {})
    if kind == 'proposition':
        counterpart = other_layers.get('core', {}).get('statement')
        if counterpart is not None:
            targets[other] = _target_in_zone(card, other, kind, counterpart, seen, _depth, _budget)
    else:
        nid = _value(node.get('id'))
        counterparts = ([n for n in _records(other_layers, kind) if _value(n.get('id')) == nid]
                        if nid is not None else [])
        if len(counterparts) > 1:
            raise ValueError(f'ambiguous cross-zone target counterpart: {nid!r}')
        if counterparts:
            other_identity = (other, kind, id(counterparts[0]))
            if other_identity in seen:
                raise ValueError('cyclic scientific target counterpart reference')
            targets[other] = _target_in_zone(card, other, kind, counterparts[0],
                                            seen | {other_identity}, _depth, _budget)
    return {'format': TARGET_PROJECTION, 'kind': kind, 'zone': zone,
            'identity': {'card_id': card.get('id'),
                         'proposition_id': _value(card.get('identity', {}).get('proposition_id'))},
            'card_conditions': contexts, 'targets': targets}


def own_versions(card):
    """The versioned references by which a card names its own proposition."""
    identity = card.get('identity', {})
    return {f"{card.get('id')}@{card.get('version')}",
            f"{_value(identity.get('proposition_id'))}@{_value(identity.get('version'))}"}


def _unresolved_scientific_target(projection):
    """Check only typed projection edges, not arbitrary scientific data members."""
    if projection.get('kind') == 'external_unresolved':
        return True
    return any(_unresolved_scientific_target(target['referent'])
               for target in projection.get('targets', {}).values() if 'referent' in target)


# ------------------------------------------------------------------ how a value is checked (OHF 1.2)

def _catalogue_checks(version=None):
    """{catalogue path: check} from spec/field-catalogue.json of the OHF repository."""
    suffix = '-1.5' if version == '1.5' else ''
    if not hasattr(_catalogue_checks, 'rows'):
        _catalogue_checks.rows = {}
    if suffix not in _catalogue_checks.rows:
        root = _repo_root()
        rows = json.loads((Path(root) / 'spec' / f'field-catalogue{suffix}.json').read_text())['fields']
        _catalogue_checks.rows[suffix] = {row['path']: row['check'] for row in rows}
    return _catalogue_checks.rows[suffix]


def logical_path(card, pointer, *, source_modes_checked=False):
    """The catalogue path of an added-zone pointer: the zone and layers prefix, array indices
    (written `[]`) and the `value` segment of a source wrapper are dropped."""
    tokens = [t.replace('~1', '/').replace('~0', '~') for t in pointer.split('/')[1:]]
    if tokens[:2] != ['added', 'layers']:
        raise ValueError(f'{pointer}: not an added-zone pointer')
    if not source_modes_checked:
        require_source_modes(card)
    node, path, physical = card['added']['layers'], '', '/added/layers'
    for token in tokens[2:]:
        wrapper = (isinstance(node, dict) and 'value' in node and ('src' in node or 'locator' in node)) or _child_list_value(physical, node)
        if wrapper and token == 'value':
            node = node['value']
            physical += '/value'
            continue
        if isinstance(node, list):
            node, path = node[int(token)], path + '[]'
        else:
            node, path = node[token], (f'{path}.{token}' if path else token)
        physical += '/' + token
    return path


def check_class(card, pointer, *, source_modes_checked=False):
    """How the value at `pointer` is checked: 'passage', 'resolution' or 'card', from the
    catalogue row of its path or of the nearest row above it. A value whose row gives a check
    for each member is checked member by member: the whole value gets None."""
    rows = _catalogue_checks(card.get('standard_version'))
    parts = logical_path(card, pointer, source_modes_checked=source_modes_checked).split('.')
    for n in range(len(parts), 0, -1):
        head = '.'.join(parts[:n])
        check = rows.get(head, rows.get(head + '[]') if n == len(parts) else None)
        if check is None:
            continue
        if isinstance(check, dict):
            return None if n == len(parts) else check.get(parts[n].removesuffix('[]'), 'passage')
        return check
    return 'passage'


def by_member(card, pointer, *, source_modes_checked=False):
    """Members of a value that is checked member by member: {member: check}, else None."""
    path = logical_path(card, pointer, source_modes_checked=source_modes_checked)
    check = _catalogue_checks(card.get('standard_version')).get(path)
    return check if isinstance(check, dict) else None


def checks_classes(card):
    """True for a card whose values are checked by class (OHF 1.2 and later)."""
    return card.get('standard_version') not in (None, '1.0', '1.1')


def checked_value(card, pointer, node):
    """The value the checker judges. An evidence line's direction is given with what its
    target states, so that "supports" has an object."""
    m = LINE_FIELD.match(pointer)
    if m and m.group(2) in WITH_TARGET:
        line = card['added']['layers']['evidence']['lines'][int(m.group(1))]
        value = {'direction': node['value'], 'target_statement': target_statement(card, line)}
        if card.get('standard_version') in TARGET_PROJECTION_VERSIONS:
            value['evidence_conditions'] = {k: _semantic(v) for k, v in line.items()
                                             if k not in ('id', 'target_ref', 'direction')
                                             and k not in SOURCE_METADATA}
        return value
    if card.get('standard_version') == '1.5':
        projection = biostasis_source_projection(pointer, node)
        if projection is not None:
            return projection
    if _own_source_record(pointer, node):
        return _semantic(node, record=True)
    return node.get('value')


def sourced(card):
    """(pointer, node) of every added value that names a src and goes to the checker. In an
    OHF 1.2 card only values checked against a passage go to it; a value checked member by
    member gives one item for each such member, with the src of the value."""
    require_source_modes(card)
    out = []
    classes = checks_classes(card)
    biostasis = card.get('standard_version') == '1.5'

    def walk(o, p):
        if isinstance(o, dict):
            if 'src' in o and not skip(p, o, biostasis):
                members = by_member(card, p, source_modes_checked=True) if classes else None
                if members:
                    for member, check in members.items():
                        if check == 'passage' and member in (o.get('value') or {}):
                            out.append((f'{p}/value/{member}', {'value': o['value'][member], 'src': o['src']}))
                elif not classes or check_class(card, p, source_modes_checked=True) == 'passage':
                    out.append((p, o))
            for k, v in o.items():
                walk(v, f'{p}/{k}')
        elif isinstance(o, list):
            for i, v in enumerate(o):
                walk(v, f'{p}/{i}')
    walk(card['added']['layers'], '/added/layers')
    return out


def value_items(card):
    """The checker items without their src passages: dicts with pointer, basis, value, and
    either 'src' (the passage is a paragraph of a source) or 'source_passage' (a basis_quote)."""
    items = []
    for p, node in sourced(card):
        value = checked_value(card, p, node)
        items.append({'pointer': p, 'basis': 'src', 'value': value, 'src': node['src']})
        if 'basis_quote' in node:
            items.append({'pointer': p, 'basis': 'basis_quote', 'value': value, 'source_passage': node['basis_quote']})
    return items


# ------------------------------------------------------------------ hashes and the ledger

def _sha(data):
    return 'sha256:' + hashlib.sha256(data).hexdigest()


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode('utf-8')


def value_sha256(value):
    return _sha(canonical(value))


def passage_sha256(passage):
    return _sha(passage.encode('utf-8'))


def note_sha256(note):
    return _sha(note.encode('utf-8'))


def key_of(x):
    return f"{x['pointer']}|{x['basis']}"


# Worst first: a record shows the worst verdict among the checks of the same text.
RANK = {'no': 0, 'partial': 1, 'entails': 2}


def entry(item, record):
    """The ledger entry for a checker item (with its source_passage) and its record."""
    e = {'value_sha256': value_sha256(item['value']), 'passage_sha256': passage_sha256(item['source_passage']),
         'checked_at': record['checked_at'], 'verdict': record['verdict']}
    target = item['value'].get('target_statement') if isinstance(item['value'], dict) else None
    if isinstance(target, dict) and target.get('format') == TARGET_PROJECTION:
        e['target_sha256'] = value_sha256(target)
        e['target_projection'] = TARGET_PROJECTION
    if record.get('note'):
        e['note_sha256'] = note_sha256(record['note'])
    return e


def new_ledger(card, entries=None, notes=None):
    if card.get('standard_version') not in TARGET_PROJECTION_VERSIONS:
        return {'format': FORMAT, 'canonicalisation': RELEASED_CANONICALISATION, 'card_id': card['id'],
                'content_hash': card.get('content_hash'), 'entries': entries or {}, 'notes': notes or {}}
    return {'format': FORMAT, 'canonicalisation': CANONICALISATION, 'card_id': card['id'],
            'card_version': card.get('version'),
            'proposition_version': _value(card.get('identity', {}).get('version')),
            'content_hash': card.get('content_hash'), 'target_projection': TARGET_PROJECTION,
            'entries': entries or {}, 'notes': notes or {}}


def upgrade(ledger):
    """A ledger in format /2: format /1 entries become lists of one. None stays None."""
    if ledger is None or ledger.get('format') not in FORMATS:
        return ledger
    out = dict(ledger)
    entries = ledger.get('entries') or {}
    out['entries'] = {k: (list(v) if isinstance(v, list) else [v]) for k, v in entries.items()}
    out['notes'] = dict(ledger.get('notes') or {})
    out['format'] = FORMAT
    return out


def add_entry(ledger, key, e, note=None):
    """Append a check to the history of `key`, in time order, unless an identical entry is
    there. No entry is ever removed or rewritten. Returns True when it was added."""
    history = ledger['entries'].setdefault(key, [])
    if note:
        ledger['notes'][note_sha256(note)] = note
    if e in history:
        return False
    history.append(e)
    history.sort(key=lambda x: x['checked_at'])  # stable: equal times keep their order
    return True


def active(history, value_sha, passage_sha=None):
    """The checks of the value as it now stands (and of its passage, when that is known)."""
    return [e for e in history if e['value_sha256'] == value_sha
            and (passage_sha is None or e['passage_sha256'] == passage_sha)]


def choose(entries, not_before=None):
    """The check a record shows: the worst verdict; on a tie, the earliest check of that
    verdict that is not older than `not_before` (the latest assessment the value carries),
    else the earliest. The tie-break never changes the verdict shown; it keeps a record from
    predating its assessment when a later check of the same verdict exists."""
    if not entries:
        return None
    worst = min(RANK[e['verdict']] for e in entries)
    tied = sorted((e for e in entries if RANK[e['verdict']] == worst), key=lambda e: e['checked_at'])
    if not_before:
        later = [e for e in tied if e['checked_at'] >= not_before]
        if later:
            return later[0]
    return tied[0]


def latest_assessment(node):
    """The latest assessed_at inside a value node, or None."""
    times = []

    def walk(o):
        if isinstance(o, dict):
            if isinstance(o.get('assessed_at'), str):
                times.append(o['assessed_at'])
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(node)
    return max(times) if times else None


def unknown_verdicts(ledger):
    """Keys with an entry whose verdict is not one of RANK."""
    return {k for k, history in ledger['entries'].items() for e in history if e.get('verdict') not in RANK}


def disputed(entries):
    return len({e['verdict'] for e in entries}) > 1


def _kit_repo(here):
    """ohfkit.REPO when this file sits in the ohf-extractor scripts/, else None."""
    if not (here / 'ohfkit.py').exists():
        return None
    if str(here) not in sys.path:
        sys.path.insert(0, str(here))
    import ohfkit
    return ohfkit.REPO


def _repo_root():
    """The OHF repository: the parent of this file's directory when it sits in the repository's
    tools/, else OHF_REPO, else the repository the kit names."""
    here = Path(__file__).resolve().parent
    for root in (here.parent, os.environ.get('OHF_REPO'), _kit_repo(here)):
        if root and (Path(root) / 'tools' / 'content_hash.py').exists():
            return str(root)
    raise RuntimeError('the OHF repository was not found: run from it or set OHF_REPO')


def _content_hash():
    """tools/content_hash.content_hash of the OHF repository (see _repo_root)."""
    root = _repo_root()
    if root not in sys.path:
        sys.path.insert(0, root)
    from tools.content_hash import content_hash
    return content_hash


def _active_for(key, item, record, history, passages, *, projection_binding=True):
    """(active entries, error) for a card record. Without the src passage (no WORKDIR), the
    passage is taken to be the one the record's own entry was checked against."""
    vsha = value_sha256(item['value'])
    by_value = active(history, vsha)
    if not by_value:
        return [], (f'{key}: the value differs from the value that was checked (it changed after the '
                    'entailment pass: re-run the pass on it and merge)')
    target = item['value'].get('target_statement') if isinstance(item['value'], dict) else None
    if projection_binding and isinstance(target, dict) and target.get('format') == TARGET_PROJECTION:
        if _unresolved_scientific_target(target):
            return [], (f'{key}: external scientific target is unresolved; no direction check '
                        'can be bound to its unknown conditions. Retain the historical record '
                        'and resolve the versioned target through a separately admitted input.')
        target_sha = value_sha256(target)
        by_value = [e for e in by_value if e.get('target_sha256') == target_sha
                    and e.get('target_projection') == TARGET_PROJECTION]
        if not by_value:
            return [], (f'{key}: target projection binding is missing or stale; preserve the old check '
                        'and obtain a new direction check with its full context; never synthesize a '
                        'target hash for an old verdict')
    passage = item.get('source_passage', (passages or {}).get(key))
    if passage is not None:
        act = active(by_value, vsha, passage_sha256(passage))
        if not act:
            return [], (f'{key}: the passage differs from the passage that was checked (src or quotation '
                        'changed after the entailment pass: re-run the pass on it and merge)')
        return act, None
    own = [e for e in by_value if record and e['checked_at'] == record['checked_at']
           and e['verdict'] == record['verdict']]
    return (active(by_value, vsha, own[0]['passage_sha256']) if own else by_value), None


def check(card, ledger, passages=None):
    """Errors, each with how to fix it. `passages` maps "<pointer>|src" to the passage text
    read from the source documents; without it, src passages are not checked."""
    mode_errors = source_mode_errors(card)
    if mode_errors:
        return [row['code'] + ': ' + row['path'] + ': ' + row['message'] for row in mode_errors]
    errors = []
    if ledger is None:
        return [f'no entailment ledger (merge writes WORKDIR/{LEDGER_NAME}; re-run the entailment pass '
                'and merge, or carry from the previous card)']
    if ledger.get('format') not in FORMATS:
        return [f'ledger format {ledger.get("format")!r} is not one of {FORMATS} (write it with entailment.py merge)']
    led = upgrade(ledger)
    if led.get('card_id') != card.get('id'):
        errors.append(f'ledger is for card {led.get("card_id")!r}, not {card.get("id")!r} (use the ledger of this card)')
    if card.get('standard_version') in TARGET_PROJECTION_VERSIONS:
        for name, current in (('card_version', card.get('version')),
                              ('proposition_version', _value(card.get('identity', {}).get('version')))):
            if name in led and led[name] != current:
                errors.append(f'ledger {name} is not the current card version; retain historical envelope '
                              'and record explicit version lineage, never rewrite a scientific verdict')
    actual = _content_hash()(card)
    if card.get('content_hash') != actual:
        errors.append(f'card content_hash {card.get("content_hash")} is not its hash {actual} (the card changed '
                      'after it was hashed: rebuild, then carry and merge)')
    elif led.get('content_hash') != actual:
        errors.append(f'ledger content_hash {led.get("content_hash")} is not the card\'s {actual} (the card '
                      'changed after the last merge or carry: carry, re-check what changed, merge)')
    entries, notes = led['entries'], led['notes']
    bad = unknown_verdicts(led)
    for k in sorted(bad):
        errors.append(f'{k}: ledger entry with a verdict not in {sorted(RANK)} (the ledger was not written '
                      'by entailment.py merge: rebuild it from the checker outputs)')
    nodes = dict(sourced(card))
    items = {key_of(x): x for x in value_items(card)}
    records = {key_of(r): r for r in card['added']['integrity']['entailment'] if r['basis'] != 'resolution'}
    for k in items.keys() - records.keys():
        p, b = k.rsplit('|', 1)
        errors.append(f'{p} ({b}): no entailment record (run the entailment pass on it)')
    for k in records.keys() - items.keys():
        p, b = k.rsplit('|', 1)
        errors.append(f'{p} ({b}): record for a value that is not sourced (remove the record)')
    for k, r in records.items():
        history = entries.get(k) or []
        if k in bad:
            continue
        if not history:
            errors.append(f'{k}: entailment record with no ledger entry (its checked text is unknown: '
                          're-run the entailment pass on it and merge)')
            continue
        x = items.get(k)
        if x is None:
            continue
        act, err = _active_for(k, x, r, history, passages,
                               projection_binding=card.get('standard_version') in TARGET_PROJECTION_VERSIONS)
        if err:
            errors.append(err)
            continue
        worst = choose(act, latest_assessment(nodes[x['pointer']]))
        if RANK.get(r['verdict'], -1) > RANK[worst['verdict']]:
            errors.append(f"{k}: verdict {r['verdict']!r} in the card, {worst['verdict']!r} in the ledger is the "
                          f"worst check of this text, at {worst['checked_at']} (never edit a verdict by hand; "
                          'a later check does not hide an earlier one: entailment.py merge writes the record)')
            continue
        if not any(e['verdict'] == r['verdict'] and e['checked_at'] == r['checked_at'] for e in act):
            errors.append(f"{k}: no ledger entry for this text backs the record ({r['verdict']!r} checked at "
                          f"{r['checked_at']}): the record does not come from a merge of this ledger")
            continue
        if (r['verdict'], r['checked_at']) != (worst['verdict'], worst['checked_at']):
            errors.append(f"{k}: the record shows the check at {r['checked_at']}, but the rule shows the worst "
                          f"verdict, earliest on a tie (not older than its assessment): {worst['verdict']!r} at "
                          f"{worst['checked_at']} (merge or restore writes the record)")
            continue
        if 'note_sha256' in worst:
            if r.get('note') is None or note_sha256(r['note']) != worst['note_sha256']:
                errors.append(f'{k}: the note in the card is not the note of the check it shows (never edit a '
                              'note by hand)')
            elif worst['note_sha256'] not in notes:
                errors.append(f'{k}: the ledger has no text for note {worst["note_sha256"]}')
    return errors


def summary(card, ledger, passages=None):
    """(disputed keys, number of history entries, number of keys only in the history).
    A key is disputed when the checks of its current text disagree; that is information."""
    led = upgrade(ledger)
    if not led or led.get('format') != FORMAT:
        return [], 0, 0
    items = {key_of(x): x for x in value_items(card)}
    records = {key_of(r): r for r in card['added']['integrity']['entailment'] if r['basis'] != 'resolution'}
    nodes = dict(sourced(card))
    out = []
    bad = unknown_verdicts(led)
    for k, history in led['entries'].items():
        if k in items and k not in bad:
            act, err = _active_for(k, items[k], records.get(k), history, passages,
                                     projection_binding=card.get('standard_version') in TARGET_PROJECTION_VERSIONS)
            if not err and disputed(act):
                worst = choose(act, latest_assessment(nodes[items[k]['pointer']]))
                out.append(f"{k}: {', '.join(e['verdict'] + ' ' + e['checked_at'] for e in act)}; shown: "
                           f"{worst['verdict']} {worst['checked_at']}")
    n = sum(len(v) for v in led['entries'].values())
    return sorted(out), n, len(led['entries'].keys() - items.keys())


def source_passages(card, workdir):
    """Passages of the src items, read from the downloaded sources with the ohf-extractor readers."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    try:
        import entailment
    except ImportError as e:
        raise RuntimeError(f'passage binding needs the ohf-extractor readers (entailment.py next to this file): {e}')
    docs = entailment.docs_for(card, workdir)
    return {key_of(x): x['source_passage'] for x in entailment.build(card, docs) if x['basis'] == 'src'}


def load(path):
    path = Path(path)
    return json.loads(path.read_text()) if path.exists() else None


def print_summary(card, ledger, passages=None):
    keys, n, only = summary(card, ledger, passages)
    for line in keys:
        print('DISPUTED', line)
    print(f'LEDGER HISTORY {n} entries, {len(keys)} disputed keys, {only} keys only in the history')


def main(argv):
    if len(argv) not in (2, 3):
        sys.exit(__doc__)
    card = json.loads(Path(argv[0]).read_text())
    mode_errors = source_mode_errors(card)
    if mode_errors:
        print(json.dumps({'valid': False, 'errors': mode_errors}, ensure_ascii=False))
        return 1
    ledger = load(argv[1])
    passages = source_passages(card, argv[2]) if len(argv) == 3 else None
    errors = check(card, ledger, passages)
    for e in errors:
        print('FAIL', e)
    if ledger is not None and ledger.get('format') in FORMATS:
        print_summary(card, ledger, passages)
    scope = 'values, verdicts and passages' if passages is not None else 'values and verdicts (src passages not checked)'
    print('LEDGER CHECK', 'FAIL' if errors else 'PASS', len(errors), f'[{scope}]')
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
