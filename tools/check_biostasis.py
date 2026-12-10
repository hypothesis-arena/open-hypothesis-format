"""Semantic checks for an admitted OHF 1.5 biostasis profile."""
from functools import lru_cache
import hashlib
import math
from pathlib import Path
import re

from check_gaps import resolve_pointer, unwrap
from strict_json import loads

ROOT = Path(__file__).resolve().parents[1]
PROFILE = '/added/layers/profile/biostasis'
REFERENCE = re.compile(r'/added/layers/evidence/references/(?:0|[1-9][0-9]*)')
SPECIAL_PARAMETERS = {'flow', 'pressure', 'po2', 'fio2', 'temperature'}
FIELD_UNITS = {
    'size': ('m',), 'mass': ('kg',), 'temperature': ('Cel',), 'storage_temperature': ('Cel',),
    'cooling_rate': ('K/min',), 'warming_rate': ('K/min',), 'duration': ('h',),
    'active_duration': ('h',), 'duration_below_tg': ('h',), 'elapsed': ('h',),
    'assessment_time': ('h',), 'perfusate_volume': ('L',), 'po2': ('Pa',),
    'fio2': ('1',), 'hematocrit': ('1',), 'p': ('1',),
    'concentration': ('%', 'mol/L', 'g/L', 'mol/kg', 'U/L'),
}
PARAMETER_DIMENSIONS = {
    'volume': 'L', 'volume_per_mass': 'L/kg', 'pressure': 'Pa',
    'inverse_time': '1/min', 'volume_per_time': 'L/min', 'time': 'h',
}
MARKER_UNITS = {
    'ph': ('1',), 'lactate': ('mol/L', 'g/L'), 'lactate_clearance': ('mol/min', 'mol/L/min', 'g/L/min', 'min', '%'),
    'po2': ('Pa',), 'pco2': ('Pa',), 'bicarbonate': ('mol/L', 'g/L'),
    'vascular_resistance': ('Pa.min/L', 'Pa.min.kg/L'), 'bile_output': ('L', 'L/min', 'L/min/kg'),
    'urine_output': ('L', 'L/min', 'L/min/kg'), 'oxygen_consumption': ('L/min', 'mol/min', 'L/min/kg', 'mol/min/kg'),
    'alt': ('U/L',), 'ast': ('U/L',), 'glucose': ('mol/L','g/L'), 'atp': ('mol/kg','mol/L'),
}
FRACTION_LIMITS = {'1': 1, '%': 100}
FLOW_OPERAND = re.compile(
    r'(?P<quantity>/stages/[0-9]+/perfusion/flow/[0-9]+/quantity)/'
    r'(?P<part>estimate|bounds/(?:lower|upper)|uncertainty/(?:amount|lower|upper))/value/number')
MASS_BOUND = {'bounds/lower': 'bounds/upper', 'bounds/upper': 'bounds/lower'}


def issue(code, path, message):
    return {'code': 'REF_BIOSTASIS_' + code, 'path': path, 'message': message}


def walk(node, pointer):
    """Yield the record and its children with RFC 6901 addresses."""
    yield pointer, node
    if isinstance(node, dict):
        for key, child in node.items():
            yield from walk(child, pointer + '/' + key.replace('~', '~0').replace('/', '~1'))
    elif isinstance(node, list):
        for i, child in enumerate(node):
            yield from walk(child, f'{pointer}/{i}')


@lru_cache(maxsize=1)
def registry():
    from ucumvert import PintUcumRegistry

    return PintUcumRegistry()


@lru_cache(maxsize=512)
def dimension(unit):
    from lark.exceptions import LarkError
    from pint.errors import PintError
    from ucumvert import InvalidUcumError, parse_ucum

    if len(unit) > 1024:
        return None
    try:
        parse_ucum(unit)
        if unit == '[pH]':
            return registry().dimensionless.dimensionality
        value = registry().from_ucum(unit)
        return getattr(value, 'dimensionality', registry().dimensionless.dimensionality)
    except (InvalidUcumError, LarkError, PintError, ArithmeticError, RecursionError, ValueError):
        return None


def term(node):
    return (unwrap(node) or {}).get('id')


def field_units(path, nodes, parameters):
    key = path.rsplit('/', 1)[-1]
    if key in FIELD_UNITS:
        return FIELD_UNITS[key]
    if key != 'quantity':
        return ()
    parent = path.removesuffix('/quantity')
    group = parent.rsplit('/', 2)[-2]
    if group == 'flow':
        return ('L/min', 'L/min/kg')
    if group == 'pressure':
        return ('Pa',)
    if group == 'parameters':
        name = nodes[parent]['name']['id']
        unit = parameters.get(name)
        return (unit,) if unit else ()
    if group == 'points':
        series = nodes[parent.rsplit('/points/', 1)[0]]
        return MARKER_UNITS.get(term(series['type']), ())
    return ()


def measurements(quantity):
    if 'estimate' in quantity:
        yield 'estimate', quantity['estimate']
    for key in ('lower', 'upper'):
        if key in quantity.get('bounds', {}):
            yield 'bounds/' + key, quantity['bounds'][key]
    for key in ('amount', 'lower', 'upper'):
        if key in quantity.get('uncertainty', {}):
            yield 'uncertainty/' + key, quantity['uncertainty'][key]


def check_quantity(path, quantity, nodes, parameters, sources, errors):
    key = path.rsplit('/', 1)[-1]
    wanted = {dimension(unit) for unit in field_units(path, nodes, parameters)}
    common_unit = None
    for part, measurement in measurements(quantity):
        address = f'{path}/{part}'
        value = measurement['value']
        unit = value['unit']
        number = value['number']
        if isinstance(number, float) and not math.isfinite(number):
            errors.append(issue('NUMBER', address + '/value/number', 'Use a finite number'))
            continue
        src = measurement.get('src')
        if src in sources and not sources[src].get('locator', '').strip():
            errors.append(issue('SOURCE_LOCATOR', address + '/src', 'A published measurement needs a source locator'))
        actual = dimension(unit)
        if actual is None or wanted and actual not in wanted or common_unit is not None and unit != common_unit:
            errors.append(issue('UNIT', address + '/value/unit',
                                'Use a valid UCUM code of the field dimension and one code for the quantity'))
        if common_unit is None:
            common_unit = unit
        if key == 'p':
            if unit != '1':
                errors.append(issue('PVALUE', address + '/value/unit', 'A p value uses UCUM 1'))
            if not 0 <= number <= 1:
                errors.append(issue('PVALUE', address + '/value/number', 'A p value is between zero and one'))
        if part != 'uncertainty/amount' and key in ('fio2', 'hematocrit'):
            if unit not in FRACTION_LIMITS or not 0 <= number <= FRACTION_LIMITS[unit]:
                errors.append(issue('FIO2' if key == 'fio2' else 'FRACTION', address + '/value/number',
                                    'Use a fraction in 1 or a percentage in % on the corresponding scale'))
        if part != 'uncertainty/amount' and FIELD_UNITS.get(key) == ('h',) and number < 0:
            errors.append(issue('TIME', address + '/value/number', 'Time cannot be negative'))
        if key == 'quantity' and '/flow/' in path and actual == dimension('L/min/kg'):
            check_normalized_flow(path, part, measurement, nodes, errors)
    for interval in ('bounds', 'uncertainty'):
        bounds = quantity.get(interval, {})
        if 'lower' in bounds and 'upper' in bounds and bounds['lower']['value']['number'] > bounds['upper']['value']['number']:
            errors.append(issue('INTERVAL', f'{path}/{interval}/upper/value/number',
                                'The upper bound must be at least the lower bound'))
    axis = quantity.get('digitization', {}).get('axis_precision')
    if axis and axis['value']['unit'] != common_unit:
        errors.append(issue('UNIT', path + '/digitization/axis_precision/value/unit',
                            'Use the same unit for axis precision and the quantity'))


def check_normalized_flow(path, part, measurement, nodes, errors):
    address = f'{path}/{part}'
    derivation = measurement.get('derivation')
    if derivation is None:
        errors.append(issue('NORMALIZED_FLOW', address, 'Normalized flow needs a derivation'))
        return
    arm = '/'.join(path.split('/')[:path.split('/').index('arms') + 2])
    targets = {row['pointer'] for row in derivation['inputs']
               if row.get('kind') == 'card' and row['pointer'] in nodes}
    mass_parts = {'estimate'}
    absolute_parts = {part}
    if part in MASS_BOUND:
        # A lower flow divided by the upper mass gives a lower normalized bound.
        mass_parts.add(MASS_BOUND[part])
        absolute_parts.add('estimate')
    has_mass = any(f'{arm}/specimen/mass/{candidate}/value/number' in targets for candidate in mass_parts)
    uncertainty = part.startswith('uncertainty/')
    normalized_kind = unwrap(nodes[path]['uncertainty']['kind']) if uncertainty else None
    has_flow = False
    for target in targets:
        if not target.startswith(arm + '/'):
            continue
        absolute = FLOW_OPERAND.fullmatch(target[len(arm):])
        if absolute is None or absolute['part'] not in absolute_parts:
            continue
        if dimension(nodes[target.removesuffix('/number')]['unit']) != dimension('L/min'):
            continue
        if uncertainty and unwrap(nodes[arm + absolute['quantity']]['uncertainty']['kind']) != normalized_kind:
            continue
        has_flow = True
        break
    if not (has_mass and has_flow):
        errors.append(issue('NORMALIZED_FLOW', address + '/derivation/inputs',
                            'Reference matching absolute flow and specimen mass components of the same arm'))


def check_derivations(nodes, sources, errors):
    numbers = {p + '/value/number': node for p, node in nodes.items() if isinstance(node, dict)
               and isinstance(node.get('value'), dict) and 'number' in node['value'] and 'unit' in node['value']
               and ('src' in node or 'derivation' in node)}
    derived = {p: n for p, n in numbers.items() if 'derivation' in n}
    edges = {p: [] for p in derived}
    for result, node in derived.items():
        root = result.removesuffix('/value/number') + '/derivation/inputs'
        for i, item in enumerate(node['derivation']['inputs']):
            pointer = f'{root}/{i}'
            if item.get('kind') == 'card':
                target = item['pointer']
                basis = numbers.get(target)
                if basis is None or ('src' in basis and not sources.get(basis['src'], {}).get('locator', '').strip()):
                    errors.append(issue('DERIVATION_REF', pointer + '/pointer',
                                        'Reference a scientific number with an attributed value or derivation'))
                elif target in derived:
                    edges[result].append((target, pointer + '/pointer'))
            elif item['src'] in sources and not sources[item['src']].get('locator', '').strip():
                errors.append(issue('DERIVATION_SOURCE', pointer + '/src', 'A source quotation needs a locator'))
    status = {}
    for start in edges:
        if start in status:
            continue
        status[start] = 'open'
        stack = [(start, iter(edges[start]))]
        while stack:
            node, children = stack[-1]
            for target, pointer in children:
                if status.get(target) == 'open':
                    errors.append(issue('DERIVATION_CYCLE', pointer, 'A derivation cannot depend on itself'))
                elif target not in status:
                    status[target] = 'open'
                    stack.append((target, iter(edges[target])))
                    break
            else:
                status[node] = 'done'
                stack.pop()


def record_ids(records, pointer, errors):
    seen = set()
    for i, record in enumerate(records):
        if 'id' not in record:
            continue
        ident = record['id']
        if ident in seen:
            errors.append(issue('DUPLICATE_ID', f'{pointer}/{i}/id', f'Duplicate ID {ident!r} in this list'))
        seen.add(ident)
    return seen


def local_reference(node, key, known, path, label, errors):
    if key in node and node[key] not in known:
        errors.append(issue(label, path + '/' + key, f'{node[key]!r} is not defined in the owning scope'))


def check_protocols(stage, path, card, gaps, errors):
    logical = path.removeprefix('/added/layers/').replace('/', '.')
    logical = re.sub(r'\.([0-9]+)(?=\.|\Z)', r'[\1]', logical)
    for i, protocol in enumerate(stage.get('protocol_refs', [])):
        address = f'{path}/protocol_refs/{i}'
        pointer = protocol['reference_ref']['pointer']
        try:
            found = REFERENCE.fullmatch(pointer) and isinstance(resolve_pointer(card, pointer), dict)
        except KeyError:
            found = False
        if not found:
            errors.append(issue('PROTOCOL_REF', address + '/reference_ref/pointer',
                                'Reference a row in added.layers.evidence.references'))
        field = protocol['field']
        if not (field.startswith(logical + '.') and field in gaps):
            errors.append(issue('PROTOCOL_GAP', address + '/field',
                                'Name a gap for an optional fact of the same stage'))


def check_records(profile, card, evidence_ids, errors):
    gaps = {row['path'] for row in card['added']['gaps']}
    for j, study in enumerate(profile.get('studies', [])):
        root = f'{PROFILE}/studies/{j}'
        arms = study.get('arms', [])
        known_arms = record_ids(arms, root + '/arms', errors)
        known_criteria = record_ids(study.get('viability_criteria', []), root + '/viability_criteria', errors)
        comparisons = study.get('comparisons', [])
        known_comparisons = record_ids(comparisons, root + '/comparisons', errors)
        for i, ref in enumerate(study.get('evidence_line_refs', [])):
            if ref not in evidence_ids:
                errors.append(issue('EVIDENCE_REF', f'{root}/evidence_line_refs/{i}', f'No evidence line {ref!r}'))
        for i, comparison in enumerate(comparisons):
            path = f'{root}/comparisons/{i}'
            for role in ('arm_ref', 'reference_arm_ref'):
                local_reference(comparison, role, known_arms, path, 'ARM_REF', errors)
            local_reference(comparison, 'reference_comparison_ref', known_comparisons - {comparison['id']},
                            path, 'COMPARISON_REF', errors)
            seen = set()
            for k, pooled in enumerate(comparison.get('pooled_arm_refs', [])):
                if pooled in seen:
                    errors.append(issue('POOLED_ARM_DUPLICATE', f'{path}/pooled_arm_refs/{k}', 'Count each arm once'))
                if pooled not in known_arms:
                    errors.append(issue('ARM_REF', f'{path}/pooled_arm_refs/{k}', f'No arm {pooled!r} in the study'))
                seen.add(pooled)
        for i, arm in enumerate(arms):
            path = f'{root}/arms/{i}'
            stages = arm.get('stages', [])
            known_stages = record_ids(stages, path + '/stages', errors)
            record_ids(arm.get('outcomes', []), path + '/outcomes', errors)
            for k, stage in enumerate(stages):
                check_protocols(stage, f'{path}/stages/{k}', card, gaps, errors)
            for k, outcome in enumerate(arm.get('outcomes', [])):
                address = f'{path}/outcomes/{k}'
                local_reference(outcome, 'stage_ref', known_stages, address, 'STAGE_REF', errors)
                local_reference(outcome, 'criteria_ref', known_criteria, address, 'CRITERIA_REF', errors)
            for k, series in enumerate(arm.get('series', [])):
                for n, point in enumerate(series['points']):
                    local_reference(point, 'stage_ref', known_stages, f'{path}/series/{k}/points/{n}', 'STAGE_REF', errors)


def check(card, evidence_ids):
    """Check local references, source chains and quantities after schema admission."""
    errors = []
    vocab = (ROOT / 'vocabularies/biostasis-1.json').read_bytes()
    if card['vocabularies']['biostasis']['sha256'] != 'sha256:' + hashlib.sha256(vocab).hexdigest():
        return [issue('PIN', '/vocabularies/biostasis/sha256', 'The pinned biostasis dictionary has different bytes')]
    parsed = loads(vocab)
    definitions = parsed.get('vocabularies', {}).get('perfusion_parameter', [])
    parameters = {row['id']: PARAMETER_DIMENSIONS[row['dimension']]
                  for row in definitions if row.get('dimension') is not None}
    # The schema admits reserved names so this error can distinguish duplicate storage from an unknown term.
    profile = card['added']['layers']['profile']['biostasis']
    nodes = dict(walk(profile, PROFILE))
    sources = card['added']['sources']
    for path, node in nodes.items():
        if not isinstance(node, dict):
            continue
        if re.search(r'/perfusion/parameters/[0-9]+$', path) and node['name']['id'] in SPECIAL_PARAMETERS:
            errors.append(issue('PARAMETER_DUPLICATE', path + '/name/id', 'Use the dedicated perfusion field'))
        if node.keys() & {'estimate', 'bounds', 'uncertainty'}:
            check_quantity(path, node, nodes, parameters, sources, errors)
    check_records(profile, card, evidence_ids, errors)
    check_derivations(nodes, sources, errors)
    return errors
