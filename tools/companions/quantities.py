"""Selected source-text quantities, exact rational transformations and five result channels."""
import copy
from fractions import Fraction
import re

from .codec import canonical, digest, raw_digest as _bytes_digest, parse, BYTE_CAP
from .errors import ContractError, exact, require, text

CONTRACT = 'ohf-quantity-annotation/1'
PROFILE = CONTRACT
POLICY_SHA256 = 'sha256:307cbdaac2baf55da4c0a3da6d8a14694ec4bb3319206ed6222fad391b87c2e8'
NUMBER = r'[+-]?[0-9]+(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?'
MAX_BYTES = BYTE_CAP


def _artifact(artifact):
    document = parse(artifact)
    if type(document.value) is not dict:
        _fail('artifact_shape', 'source snapshot must be an object')
    return artifact.decode('utf-8'), document.value


def _fail(code, message):
    raise ContractError(code, detail=message)


def _fraction_bound(value):
    if abs(value.numerator) >= 10 ** 512 or value.denominator >= 10 ** 512:
        _fail('numeric_expansion', 'a reduced component exceeds 512 digits')
    return value


def _number(token):
    if type(token) is not str:
        _fail('numeric_type', 'numeric tokens must be strings')
    match = re.fullmatch(r'([+-]?)([0-9]+)(?:\.([0-9]+))?(?:[eE]([+-]?[0-9]+))?', token)
    if match is None:
        _fail('numeric_syntax', 'expected a finite decimal token')
    sign, whole, fractional, exponent = match.groups()
    fractional = fractional or ''
    if len(whole) + len(fractional) > 128:
        _fail('numeric_coefficient', 'coefficient exceeds 128 written digits')
    exp = 0
    if exponent is not None:
        negative = exponent.startswith('-')
        compact = exponent.lstrip('+-').lstrip('0') or '0'
        if len(compact) > 3:
            _fail('numeric_exponent', 'exponent magnitude exceeds 100')
        exp = int(compact) * (-1 if negative else 1)
        if abs(exp) > 100:
            _fail('numeric_exponent', 'exponent magnitude exceeds 100')
    coefficient = int(whole + fractional) * (-1 if sign == '-' else 1)
    power = exp - len(fractional)
    value = Fraction(coefficient * 10 ** power, 1) if power >= 0 else Fraction(coefficient, 10 ** (-power))
    return _fraction_bound(value)


def _rational(value):
    value = _fraction_bound(value)
    return {'n': str(value.numerator), 'd': str(value.denominator)}


def _from_rational(value):
    _shape(value, ('n', 'd'))
    for key in ('n', 'd'):
        token = value[key]
        if type(token) is not str or not re.fullmatch(r'-?(?:0|[1-9][0-9]*)', token) or len(token.lstrip('-')) > 512:
            _fail('rational_domain', 'expected a bounded integer component string')
    if int(value['d']) <= 0:
        _fail('rational_domain', 'denominator must be positive')
    out = Fraction(int(value['n']), int(value['d']))
    if _rational(out) != value:
        _fail('rational_domain', 'components must be reduced and canonical')
    return out


def _shape(value, required, optional=()):
    if type(value) is not dict or not set(required) <= value.keys() or value.keys() - set(required) - set(optional):
        _fail('shape', 'missing or unsupported object members')


def _text(value):
    if type(value) is not str or not value.strip():
        _fail('text', 'a supplied nonblank string is required')


def _hash(value):
    if type(value) is not str or not re.fullmatch(r'sha256:[0-9a-f]{64}', value):
        _fail('identity', 'a SHA-256 identity is required')


def _policy(policy):
    if digest(policy) != POLICY_SHA256:
        _fail('selection', 'unsupported or changed policy')


def _pointer(document, pointer):
    if type(pointer) is not str:
        _fail('pointer', 'member pointer must be a string')
    logical = None
    match = re.fullmatch(r'/added/layers/predictions/(0|[1-9][0-9]*)/intervention/(dose|nominal_concentration)/value', pointer)
    if match:
        logical = 'predictions[].intervention.' + match[2]
    match = re.fullmatch(r'/added/layers/evidence/lines/(0|[1-9][0-9]*)/intervention/(dose|nominal_concentration)/value', pointer)
    if match:
        logical = 'evidence.lines[].intervention.' + match[2]
    if re.fullmatch(r'/added/layers/predictions/(0|[1-9][0-9]*)/horizon/value', pointer):
        logical = 'predictions[].horizon'
    if re.fullmatch(r'/added/layers/evidence/lines/(0|[1-9][0-9]*)/confidence_interval/value', pointer):
        logical = 'evidence.lines[].confidence_interval'
    if logical is None:
        _fail('unsupported_path', 'only six selected added-zone paths are handled')
    node = document
    tokens = pointer.split('/')[1:-1]
    array_position = 3 if tokens[2] == 'predictions' else 4
    for position, token in enumerate(tokens):
        if position == array_position:
            if type(node) is not list:
                _fail('selected_container', 'selected indices require an array')
            if len(token) > 5 or int(token) >= len(node):
                _fail('pointer', 'array index is unresolved or outside the domain')
            node = node[int(token)]
        else:
            if type(node) is not dict:
                _fail('selected_container', 'selected named members require an object')
            if token not in node:
                _fail('pointer', 'member pointer does not resolve')
            node = node[token]
    _shape(node, ('value', 'src'), ('paraphrase', 'basis_quote'))
    _text(node['src'])
    if ('paraphrase' in node) != ('basis_quote' in node):
        _fail('wrapper', 'paraphrase and its basis must be supplied together')
    if 'paraphrase' in node:
        if node['paraphrase'] is not True:
            _fail('wrapper', 'paraphrase marker must be exactly true')
        _text(node['basis_quote'])
    if type(node['value']) is not str:
        _fail('unsupported_subform', 'only the selected source-text branch is normalized')
    _text(node['value'])
    return logical, node


def _units(expression, policy):
    pieces = expression.split('/')
    if len(pieces) > 3 or not pieces or pieces[0] not in policy['units']:
        _fail('unsupported_unit', 'unit expression is outside the closed table or grammar')
    first = policy['units'][pieces[0]]
    factor = _from_rational(first['factor'])
    dimensions = [first['dimension']]
    denominators = []
    for token in pieces[1:]:
        match = re.fullmatch(r'(?:((' + NUMBER + r')))?([A-Za-zµμ]+)', token)
        if match is None:
            _fail('unsupported_unit', 'denominator is outside the selected grammar')
        magnitude_text = match[1] or '1'
        unit = match[3]
        if unit not in policy['units']:
            _fail('unsupported_unit', 'unit spelling is not selected')
        magnitude = _number(magnitude_text)
        if magnitude <= 0:
            _fail('denominator', 'explicit denominator magnitude must be positive')
        row = policy['units'][unit]
        dimensions.append(row['dimension'])
        factor = _fraction_bound(factor / _fraction_bound(magnitude * _from_rational(row['factor'])))
        denominators.append({'unit': unit, 'dimension': row['dimension'], 'magnitude': _rational(magnitude),
                             'magnitude_basis': 'explicit_literal' if match[1] else 'explicit_unit_reciprocal'})
    shapes = {('mass',): 'mass', ('time',): 'time', ('mass', 'mass'): 'mass_per_mass',
              ('mass', 'volume'): 'mass_per_volume', ('mass', 'time'): 'mass_per_time',
              ('mass', 'mass', 'time'): 'mass_per_mass_per_time'}
    family = shapes.get(tuple(dimensions))
    if family is None:
        _fail('unsupported_dimension', 'compound dimensions are outside this selected policy')
    base = '/'.join(policy['grammar']['unit_base'][dimension] for dimension in dimensions)
    return factor, family, base, denominators


def _literal(raw, policy):
    parsed = raw.strip(' \t\r\n')
    interval = re.fullmatch('(' + NUMBER + r')[ \t]+to[ \t]+(' + NUMBER + r')[ \t]+([^ \t\r\n]+)', parsed)
    point = re.fullmatch('(' + NUMBER + r')[ \t]+([^ \t\r\n]+)', parsed)
    if interval:
        tokens, expression, form = [interval[1], interval[2]], interval[3], 'range'
    elif point:
        tokens, expression, form = [point[1]], point[2], 'point'
    else:
        _fail('unsupported_literal', 'expected the complete listed scalar or finite-range grammar')
    values = [_number(token) for token in tokens]
    if form == 'range' and values[0] > values[1]:
        _fail('reversed_interval', 'source endpoints are not reordered')
    factor, family, base, denominators = _units(expression, policy)
    return {'status': 'exact', 'form': form, 'number_count': len(values), 'numeric_tokens': tokens,
            'original_values': [_rational(value) for value in values],
            'values': [_rational(_fraction_bound(value * factor)) for value in values],
            'unit_expression': expression, 'base_expression': base, 'factor': _rational(factor),
            'denominators': denominators, 'family': family}


def _validate_context(context, policy):
    if type(context) is not dict or context.keys() - set(policy['context_fields']):
        _fail('context_shape', 'unsupported context keys')
    for key, item in context.items():
        if item is None:
            continue
        _shape(item, ('state', 'value'), ('source_ref',))
        if item['state'] not in ('declared', 'unknown'):
            _fail('context_state', 'context must explicitly declare a value or unknown')
        if item['state'] == 'unknown':
            if item['value'] is not None:
                _fail('context_state', 'unknown does not carry a substituted value')
        elif key in policy['closure_fields']:
            if type(item['value']) is not bool:
                _fail('context_type', 'declared endpoint closure must be boolean')
        else:
            _text(item['value'])
        if 'source_ref' in item:
            _text(item['source_ref'])


def _known(context, key, policy):
    item = context.get(key)
    if item is None or item['state'] != 'declared':
        return False
    value = item['value']
    return type(value) is bool or value.strip().casefold() not in policy['unknown_markers']


def _context_evaluation(context, purpose, logical, conversion, policy):
    required = list(policy['comparison_context'][purpose])
    if logical == 'predictions[].horizon':
        required += policy['horizon_extra_context']
    missing = [key for key in required if not _known(context, key, policy)]
    inconsistent = []
    expected_form = 'point' if purpose == 'literal_value' else 'range'
    if conversion['form'] != expected_form:
        inconsistent.append('unsupported_form_for_purpose')
    if _known(context, 'quantity_kind', policy) and context['quantity_kind']['value'] != policy['quantity_kinds'][conversion['family']]:
        inconsistent.append('quantity_kind_dimension_mismatch')
    non_time = [row for row in conversion['denominators'] if row['dimension'] != 'time']
    for key in ('denominator_kind', 'denominator_referent'):
        if _known(context, key, policy):
            none = context[key]['value'] == 'none'
            if bool(non_time) == none:
                inconsistent.append('denominator_context_mismatch')
    time = [row for row in conversion['denominators'] if row['dimension'] == 'time']
    if time and _known(context, 'time_basis', policy):
        if context['time_basis']['value'] != policy['time_basis_by_rate_unit'][time[0]['unit']]:
            inconsistent.append('rate_time_basis_mismatch')
    if logical == 'predictions[].horizon' and _known(context, 'time_basis', policy) and context['time_basis']['value'] != 'elapsed_duration':
        inconsistent.append('duration_time_basis_mismatch')
    if logical == 'evidence.lines[].confidence_interval' and 'interval_kind' in required and _known(context, 'interval_kind', policy):
        if context['interval_kind']['value'] != 'confidence_interval':
            inconsistent.append('confidence_interval_kind_mismatch')
    if purpose == 'uncertainty_summary' and all(_known(context, key, policy) for key in ('interval_kind', 'uncertainty_kind')):
        if context['interval_kind']['value'] != context['uncertainty_kind']['value']:
            inconsistent.append('uncertainty_interval_kind_mismatch')
    return {'status': 'unscorable' if missing or inconsistent else 'declared', 'required': required,
            'missing_or_unknown': missing, 'inconsistent': sorted(set(inconsistent))}


def _finish(core):
    core['report_id'] = digest(core)
    canonical(core)
    return core


def normalize(artifact, selection, policy):
    """Annotate only a resolved selected source literal; never rewrite the artifact."""
    _policy(policy)
    canonical(selection)
    _shape(selection, ('contract', 'artifact_sha256', 'pointer', 'policy_sha256', 'rule_table_sha256',
                       'context', 'provenance', 'declared_target_digest'))
    if selection['contract'] != CONTRACT or selection['policy_sha256'] != POLICY_SHA256 or selection['rule_table_sha256'] != digest(policy['units']):
        _fail('selection', 'contract, policy and unit table must be explicitly selected')
    _hash(selection['artifact_sha256'])
    if type(artifact) is not bytes or len(artifact) > MAX_BYTES:
        _fail('artifact_domain', 'bounded immutable artifact bytes required')
    if _bytes_digest(artifact) != selection['artifact_sha256']:
        _fail('artifact_identity', 'supplied artifact bytes do not match the selected digest')
    text, document = _artifact(artifact)
    logical, wrapper = _pointer(document, selection['pointer'])
    conversion = _literal(wrapper['value'], policy)
    if conversion['family'] not in policy['paths'][logical]:
        _fail('unsupported_dimension', 'unit family is outside the selected path subset')
    if logical == 'evidence.lines[].confidence_interval' and conversion['form'] != 'range':
        _fail('unsupported_subform', 'confidence interval normalization requires a finite source-text range')
    _validate_context(selection['context'], policy)
    provenance = selection['provenance']
    _shape(provenance, ('artifact_sha256', 'declared_by', 'locator'))
    _hash(provenance['artifact_sha256']);_text(provenance['declared_by']);_text(provenance['locator'])
    if selection['declared_target_digest'] is not None:
        _hash(selection['declared_target_digest'])
    content_hash = document.get('content_hash')
    if content_hash is not None:
        _hash(content_hash)
    evaluations = {purpose: _context_evaluation(selection['context'], purpose, logical, conversion, policy)
                   for purpose in policy['comparison_context']}
    uncertain = {key: copy.deepcopy(selection['context'].get(key)) for key in
                 ('interval_kind', 'lower_closed', 'upper_closed', 'uncertainty_kind', 'uncertainty_level', 'uncertainty_method')}
    core = {'contract': CONTRACT, 'status': 'ANNOTATED',
            'input': {'artifact_sha256': selection['artifact_sha256'], 'selection': copy.deepcopy(selection)},
            'identities': {'artifact_sha256': selection['artifact_sha256'],
                           'raw_text_sha256': _bytes_digest(wrapper['value'].encode('utf-8')),
                           'content_hash': content_hash, 'declared_target_digest': selection['declared_target_digest'],
                           'content_hash_assessment': 'supplied_not_recomputed',
                           'target_digest_assessment': 'not_verified'},
            'raw': {'value': wrapper['value'], 'wrapper': copy.deepcopy(wrapper)},
            'derivation': {'method': 'strict_source_literal/1', 'policy_sha256': POLICY_SHA256,
                           'rule_table_sha256': selection['rule_table_sha256'], 'provenance': copy.deepcopy(provenance)},
            'channels': {'binding': {'status': 'matched', 'pointer': selection['pointer'], 'logical_path': logical},
                         'conversion': conversion,
                         'dimension': {'status': 'typed', 'family': conversion['family']},
                         'context': {'status': 'supplied_unverified', 'by_purpose': evaluations},
                         'uncertainty': {'status': 'not_inferred', 'declarations': uncertain}},
            'source_truth': 'not_verified', 'scientific_comparability': 'not_assessed',
            'canonical_card_validation': 'not_performed', 'actual_checker_invocations': 0}
    return _finish(core)


def verify_annotation(annotation, artifact, selection, policy):
    if canonical(annotation) != canonical(normalize(artifact, selection, policy)):
        _fail('stale_annotation', 'annotation differs from exact recomputation')
    return True


def _verified_embedded(annotation, policy, artifacts):
    canonical(annotation)
    if type(annotation) is not dict or 'input' not in annotation:
        _fail('annotation_shape', 'expected a retained input reference')
    _shape(annotation['input'], ('artifact_sha256', 'selection'))
    ident = annotation['input']['artifact_sha256']
    if type(ident) is not str or type(artifacts) is not dict or ident not in artifacts:
        _fail('artifact_identity', 'actual retained artifact bytes are required')
    artifact = artifacts[ident]
    verify_annotation(annotation, artifact, annotation['input']['selection'], policy)
    return artifact


def source_bytes(annotation, policy, artifacts):
    """Recover supplied retained bytes; no embedded copy, fetch or regeneration."""
    return _verified_embedded(annotation, policy, artifacts)


def _relation(left, right):
    return 'less' if left < right else ('greater' if left > right else 'equal')


def compare(left, right, purpose, policy, artifacts):
    _policy(policy)
    if type(purpose) is not str or purpose not in policy['comparison_context']:
        _fail('purpose', 'one of three explicit comparison purposes is required')
    _verified_embedded(left, policy, artifacts);_verified_embedded(right, policy, artifacts)
    lc, rc = left['channels']['conversion'], right['channels']['conversion']
    dimension = {'status': 'compatible' if lc['family'] == rc['family'] else 'incompatible',
                 'left': lc['family'], 'right': rc['family']}
    le = left['channels']['context']['by_purpose'][purpose]
    re = right['channels']['context']['by_purpose'][purpose]
    left_context = left['input']['selection']['context'];right_context = right['input']['selection']['context']
    required = list(dict.fromkeys(le['required'] + re['required']))
    missing = [key for key in required if not _known(left_context, key, policy) or not _known(right_context, key, policy)]
    differing = [key for key in required if key not in missing and canonical(left_context[key]['value']) != canonical(right_context[key]['value'])]
    context = {'status': 'unscorable' if missing or le['status'] != 'declared' or re['status'] != 'declared' else ('mismatch' if differing else 'matched'),
               'required': required, 'missing_or_unknown': missing, 'differing': differing,
               'left_constraints': le['inconsistent'], 'right_constraints': re['inconsistent'],
               'basis': 'supplied_unverified_declarations'}
    uncertainty_keys = ['interval_kind', 'lower_closed', 'upper_closed', 'uncertainty_kind', 'uncertainty_level', 'uncertainty_method']
    unknown = [key for key in uncertainty_keys if not _known(left_context, key, policy) or not _known(right_context, key, policy)]
    uncertainty_difference = [key for key in uncertainty_keys if key not in unknown and canonical(left_context[key]['value']) != canonical(right_context[key]['value'])]
    uncertainty = {'status': 'unscorable' if unknown else ('mismatch' if uncertainty_difference else 'matched_declared'),
                   'missing_or_unknown': unknown, 'differing': uncertainty_difference, 'source_truth': 'not_verified'}
    conversion = {'status': 'exact_inputs', 'left_values': copy.deepcopy(lc['values']), 'right_values': copy.deepcopy(rc['values']),
                  'numeric_relation': None, 'bound_relations': None}
    eligible = dimension['status'] == 'compatible' and context['status'] == 'matched'
    if purpose == 'uncertainty_summary':
        eligible = eligible and uncertainty['status'] == 'matched_declared'
    if eligible:
        left_values = [_from_rational(value) for value in lc['values']]
        right_values = [_from_rational(value) for value in rc['values']]
        if purpose == 'literal_value':
            conversion['numeric_relation'] = _relation(left_values[0], right_values[0])
        else:
            conversion['bound_relations'] = {'lower': _relation(left_values[0], right_values[0]),
                                             'upper': _relation(left_values[1], right_values[1])}
            conversion['numeric_relation'] = 'equal_bounds' if left_values == right_values else 'different_bounds'
    core = {'contract': CONTRACT, 'status': 'COMPARED', 'purpose': purpose,
            'inputs': {'left_report_id': left['report_id'], 'right_report_id': right['report_id'], 'policy_sha256': POLICY_SHA256},
            'channels': {'binding': {'status': 'matched_embedded_annotations'}, 'conversion': conversion,
                         'dimension': dimension, 'context': context, 'uncertainty': uncertainty},
            'scientific_comparability': 'not_assessed', 'source_truth': 'not_verified', 'actual_checker_invocations': 0}
    return _finish(core)


def verify_comparison(report, left, right, purpose, policy, artifacts):
    if canonical(report) != canonical(compare(left, right, purpose, policy, artifacts)):
        _fail('stale_comparison', 'comparison differs from the exact selected inputs')
    return True


def evaluate(component, documents, bindings, artifacts, artifact_bytes, context):
    from .envelope import reference, sha
    payload = component['payload']
    exact(payload, 'annotations comparisons')
    require(type(payload['annotations']) is list and 0 < len(payload['annotations']) <= 512,
            'COMPANION_QUANTITY', detail='explicit bounded annotations required')
    require(type(payload['comparisons']) is list and len(payload['comparisons']) <= 512,
            'COMPANION_QUANTITY', detail='bounded comparisons required')
    policy = context.policy(PROFILE)
    result, seen, selected = {}, set(), set()
    for row in payload['annotations']:
        exact(row, 'id value_binding context provenance declared_target_digest')
        require(text(row['id']) and row['id'] not in result, 'COMPANION_QUANTITY', detail='duplicate annotation id')
        require(type(row['value_binding']) is str and row['value_binding'] in bindings,
                'COMPANION_BINDING')
        b = bindings[row['value_binding']]
        require(b['kind'] == 'value' and b['instance'] == b['pointer'], 'COMPANION_BINDING')
        document = documents[b['artifact']]
        logical, wrapper = _pointer(document.value, b['pointer'])
        require(b['logical_path'] == logical, 'COMPANION_BINDING', detail='selected logical member differs')
        provenance = row['provenance']
        exact(provenance, 'artifact selector declared_by')
        reference({k:provenance[k] for k in ('artifact', 'selector')}, artifacts)
        require(text(provenance['declared_by']), 'COMPANION_PROVENANCE')
        require(row['declared_target_digest'] is None or sha(row['declared_target_digest']),
                'COMPANION_QUANTITY', detail='unverified target label must be a digest or null')
        selection = {'contract': CONTRACT, 'artifact_sha256': artifacts[b['artifact']]['sha256'],
                     'pointer': b['pointer'], 'policy_sha256': context.policy_digest(PROFILE),
                     'rule_table_sha256': digest(policy['units']), 'context': row['context'],
                     'provenance': {'artifact_sha256': artifacts[provenance['artifact']]['sha256'],
                                    'declared_by': provenance['declared_by'], 'locator': provenance['selector']},
                     'declared_target_digest': row['declared_target_digest']}
        annotation = normalize(artifact_bytes[b['artifact']], selection, policy)
        result[row['id']] = {'id': row['id'], 'binding_id': b['id'], 'annotation': annotation}
        seen.add(b['id']); selected.add(b['artifact'])
    require(seen == set(component['binding_ids']), 'COMPANION_BINDING', detail='extra or missing component binding')
    captured = {_bytes_digest(raw):raw for raw in artifact_bytes.values()}
    comparisons, ids = [], set()
    for row in payload['comparisons']:
        exact(row, 'id left right purpose')
        require(text(row['id']) and row['id'] not in ids and type(row['left']) is str
                and type(row['right']) is str and row['left'] in result and row['right'] in result,
                'COMPANION_QUANTITY', detail='unique comparison and two selected annotation ids required')
        ids.add(row['id'])
        comparisons.append({'id': row['id'], 'comparison': compare(result[row['left']]['annotation'],
                            result[row['right']]['annotation'], row['purpose'], policy, captured)})
    shapes = []
    for ident in sorted(selected):
        errors = context.shape_errors(documents[ident].value)
        shapes.append({'artifact':ident, 'schema_valid':not errors, 'errors':errors})
    return {'id':component['id'], 'profile':PROFILE, 'policy_id':component['policy_id'],
            'policy_sha256':component['policy_sha256'], 'structural_shape':shapes,
            'annotations':list(result.values()), 'comparisons':comparisons,
            'source_truth':'ASSERTED_NOT_VERIFIED', 'scientific_comparability':'NOT_ASSESSED',
            'admitted_support_records':0, 'admitted_acceptances':0, 'resource_admission':'NOT_EVALUATED'}
