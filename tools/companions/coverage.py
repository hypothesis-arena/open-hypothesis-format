"""Explicit bounded coverage; structure, supplied assertions and support stay separate."""
from datetime import datetime
import re

from .bindings import make_binding, nearest_parent
from .codec import canonical, digest, parse, raw_digest
from .envelope import PROFILE, reference
from .errors import ContractError, exact, require, text

STATES = ('present', 'unknown', 'unavailable', 'unprocessed', 'processing_incomplete',
          'searched_not_found', 'source_absence', 'converter_loss', 'not_supplied', 'not_applicable')
INSPECTIONS = ('not_claimed', 'not_processed', 'partial_processing', 'bounded_search',
               'bounded_source_inspected', 'access_unavailable', 'conversion_audit')


def mapping(value):
    return value if type(value) is dict else {}


def unwrap(value):
    return value['value'] if type(value) is dict and 'value' in value and (
        'src' in value or 'locator' in value) else value


def filled(value):
    value = unwrap(value)
    if value is None:
        return False
    if type(value) is str:
        return bool(value.strip())
    if type(value) is list:
        return any(filled(v) for v in value)
    return bool(value) if type(value) is dict else True


def layers(card, zone):
    return mapping(mapping(mapping(card).get(zone)).get('layers'))


def get_path(value, parts, pointer):
    for index, part in enumerate(parts):
        unwrapped = unwrap(value)
        if unwrapped is not value:
            value, pointer = unwrapped, pointer + '/value'
        if type(value) is not dict or part not in value:
            return False, None, pointer + '/' + '/'.join(parts[index:])
        value, pointer = value[part], pointer + '/' + part
    return True, value, pointer


def selection(card):
    if type(card) is not dict:
        return {'version': None, 'kind': None, 'profiles': [], 'problem': 'invalid card object'}
    kinds = {k for zone in ('author', 'added')
             if type(k := unwrap(mapping(layers(card, zone).get('core')).get('kind'))) is str}
    domain = mapping(layers(card, 'added').get('profile')).get('domain')
    profiles = [domain] if type(domain) is str else domain if type(domain) is list else []
    problem = None if len(kinds) == 1 else 'kind missing or contradictory across zones'
    if not profiles or not all(type(p) is str for p in profiles):
        problem, profiles = 'profile missing or malformed', []
    elif len(set(profiles)) != len(profiles) or ('none' in profiles and len(profiles) != 1):
        problem = 'profile selection ambiguous'
    return {'version': card.get('standard_version'),
            'kind': sorted(kinds)[0] if len(kinds) == 1 else None,
            'profiles': sorted(profiles), 'problem': problem}


def expected_requirements(document, artifact_id, context):
    policy, card = context.policy(PROFILE), document.value
    selected = selection(card)
    allowed = policy['supported_kind_profiles'].get(selected['kind'], [])
    supported = (selected['problem'] is None and selected['version'] in policy['supported_card_versions']
                 and bool(allowed) and all(p in allowed for p in selected['profiles']))
    result, not_selected, container_issues = [], [], []
    if not supported:
        return {'supported': False, 'selection': selected, 'expected': [], 'not_selected': [],
                'container_issues': [], 'reason': 'unsupported or unknown type/version/profile selection'}

    def bind(rule, instance, pointer, found, empty=False):
        parent = pointer if found and not empty else nearest_parent(document, pointer)
        slot = None if found and not empty else {
            'member': pointer, 'instance': instance, 'empty_parent': empty}
        return make_binding(document, artifact_id, 'record' if slot is None else 'slot',
                            parent, rule['path'], instance, slot)

    for rule in policy['requirements']:
        if selected['kind'] not in rule['types'] or (rule['profile'] is not None
                                                   and rule['profile'] not in selected['profiles']):
            not_selected.append({'rule': rule['id'], 'path': rule['path'],
                                 'basis': 'selected type/profile policy; no N/A assertion'})
            continue
        instances = []
        if rule['mode'] == 'aggregate':
            bound, supplied = [], False
            for zone in ('author', 'added'):
                found, value, pointer = get_path(layers(card, zone), rule['path'].removesuffix('[]').split('.'),
                                                 '/' + zone + '/layers')
                bound.append(bind(rule, '$aggregate', pointer, found))
                supplied |= found and filled(value)
            instances.append(('$aggregate', bound, supplied))
        else:
            parent, suffix = rule['path'].split('[]', 1)
            containers = []
            for zone in ('author', 'added'):
                found, raw, pointer = get_path(layers(card, zone), parent.split('.'), '/' + zone + '/layers')
                containers.append(bind(rule, '$empty', pointer, found, empty=True))
                values = unwrap(raw)
                if not found:
                    continue
                if type(values) is not list:
                    container_issues.append(pointer)
                    continue
                list_pointer = pointer + ('/value' if values is not raw else '')
                for index, item in enumerate(values):
                    instance = list_pointer + '/' + str(index)
                    exists, value, leaf = get_path(item, suffix.lstrip('.').split('.'), instance)
                    instances.append((instance, [bind(rule, instance, leaf, exists)], exists and filled(value)))
            if not instances:
                instances = [('$empty', containers, False)]
        for instance, bindings, supplied in instances:
            binding_hash = digest({'profile': PROFILE, 'policy_sha256': context.policy_digest(PROFILE),
                                   'validation_context': context.identity,
                                   'card_sha256': raw_digest(document.raw), 'path': rule['path'],
                                   'instance': instance, 'bindings': bindings})
            result.append({'id': rule['id'] + '@' + instance, 'rule': rule['id'], 'path': rule['path'],
                           'instance': instance, 'bindings': bindings, 'binding_sha256': binding_hash,
                           'supplied': bool(supplied), 'na_rule': rule['na_rule']})
    return {'supported': True, 'selection': selected, 'expected': result, 'not_selected': not_selected,
            'container_issues': sorted(set(container_issues)), 'reason': None}


def empty_component(document, artifact_id, context, *, operation, provenance, component_id='coverage'):
    """Create bound empty records. The caller must supply operation; no complete default."""
    expected = expected_requirements(document, artifact_id, context)
    bindings = {b['id']: b for e in expected['expected'] for b in e['bindings']}
    component = {'id': component_id, 'profile': PROFILE, 'policy_id': context.policy(PROFILE)['id'],
                 'policy_sha256': context.policy_digest(PROFILE), 'binding_ids': list(bindings),
                 'provenance': provenance,
                 'payload': {'card_artifact': artifact_id, 'snapshot_sha256': raw_digest(document.raw),
                             'selection': expected['selection'], 'records': [], 'operation': operation,
                             'claims': {'source_verification_refs': [], 'entailment_refs': [], 'whole_card_refs': []},
                             'assessment_assertions': []}}
    return component, list(bindings.values())


def record_for(entry, state, reason, evidence):
    return {'requirement_id': entry['id'], 'path': entry['path'], 'binding_sha256': entry['binding_sha256'],
            'state': state, 'reason': reason, 'evidence': evidence, 'query_ids': [], 'inspection': 'not_claimed',
            'scope_ref': None, 'na_rule': None, 'assertion': None, 'upstream_ref': None}


def check_record(record, entry, document, artifacts):
    exact(record, 'requirement_id path binding_sha256 state reason evidence query_ids inspection scope_ref na_rule assertion upstream_ref')
    require(record['path'] == entry['path'] and record['binding_sha256'] == entry['binding_sha256'],
            'STALE_BINDING')
    require(record['state'] in STATES and text(record['reason']), 'INVALID_DISPOSITION')
    require(type(record['evidence']) is list and 0 < len(record['evidence']) <= 20, 'COMPANION_PROVENANCE')
    for ref in record['evidence']:
        reference(ref, artifacts)
    require(len({digest(r) for r in record['evidence']}) == len(record['evidence']), 'COMPANION_PROVENANCE')
    require(type(record['query_ids']) is list and all(text(q) for q in record['query_ids'])
            and len(set(record['query_ids'])) == len(record['query_ids']), 'INVALID_DISPOSITION')
    require(record['inspection'] in INSPECTIONS, 'INVALID_DISPOSITION')
    state = record['state']
    require((state == 'present') == entry['supplied'], 'INVALID_DISPOSITION', detail='supplied/present contradiction')
    checks = {'searched_not_found': 'bounded_search', 'source_absence': 'bounded_source_inspected',
              'unavailable': 'access_unavailable', 'unprocessed': 'not_processed',
              'processing_incomplete': 'partial_processing', 'converter_loss': 'conversion_audit'}
    if state in checks:
        require(record['inspection'] == checks[state], 'INVALID_DISPOSITION')
    if state == 'searched_not_found':
        require(bool(record['query_ids']), 'INVALID_DISPOSITION')
    if state == 'converter_loss':
        reference(record['upstream_ref'], artifacts)
    else:
        require(record['upstream_ref'] is None, 'INVALID_DISPOSITION')
    if state == 'not_applicable':
        require(entry['na_rule'] is not None and record['na_rule'] == entry['na_rule'], 'INVALID_DISPOSITION')
        require(type(record['scope_ref']) is str and record['scope_ref'].startswith('/'),
                'INVALID_DISPOSITION', detail='N/A needs a non-root scope pointer')
        scope = document.resolve(record['scope_ref'])
        require(filled(scope), 'INVALID_DISPOSITION')
        if entry['na_rule'] == 'source_verified_human_author':
            require(record['scope_ref'] == '/author/layers/provenance/author_type' and type(scope) is dict
                    and scope.get('value') == 'human' and text(scope.get('locator'))
                    and record['assertion'] == 'source_asserts_human_authorship', 'INVALID_DISPOSITION')
        else:
            require(filled(mapping(mapping(mapping(document.value).get('author')).get('source')).get('language'))
                    and record['assertion'] == 'no_translation_performed', 'INVALID_DISPOSITION')
    else:
        require(record['scope_ref'] is None and record['na_rule'] is None and record['assertion'] is None,
                'INVALID_DISPOSITION')


def check_assessment(record, documents, bindings, artifacts, artifact_bytes, card_id, context):
    exact(record, 'kind state assessor role line_binding scope interval declaration_ref operation_ref')
    require(record['kind'] == 'risk_of_bias_review' and record['state'] == 'not_assessed'
            and record['role'] == 'companion_assessor' and text(record['assessor']) and text(record['scope']),
            'COMPANION_ASSESSMENT')
    ident = record['line_binding']
    require(type(ident) is str and ident in bindings, 'COMPANION_ASSESSMENT')
    bound = bindings[ident]
    require(bound['artifact'] == card_id and bound['kind'] == 'record'
            and bound['logical_path'] == 'evidence.lines[].risk_of_bias'
            and bound['instance'] == bound['pointer']
            and re.fullmatch('/added/layers/evidence/lines/(0|[1-9][0-9]*)', bound['pointer'])
            and type(documents[card_id].resolve(bound['pointer'])) is dict, 'COMPANION_ASSESSMENT')
    exact(record['interval'], 'start end')
    require(all(context.date_time(x) for x in record['interval'].values()), 'COMPANION_ASSESSMENT')
    start, end = (datetime.fromisoformat(record['interval'][k].replace('t', 'T').replace('z', 'Z').replace('Z', '+00:00'))
                  for k in ('start', 'end'))
    require(start <= end, 'COMPANION_ASSESSMENT')
    for key in ('declaration_ref', 'operation_ref'):
        ref = record[key]
        reference(ref, artifacts)
        require(ref['artifact'] in artifact_bytes, 'COMPANION_PROVENANCE', detail='assessment record must be retained')
        value = parse(artifact_bytes[ref['artifact']]).resolve(ref['selector'])
        fields = 'assessor scope interval state declaration' if key == 'declaration_ref' else 'assessor scope interval activity performed'
        exact(value, fields)
        require(all(canonical(value[k]) == canonical(record[k]) for k in ('assessor', 'scope', 'interval')),
                'COMPANION_ASSESSMENT', detail='record disagrees with named assessor/scope/interval')
        if key == 'declaration_ref':
            require(value['state'] == 'not_assessed' and text(value['declaration']), 'COMPANION_ASSESSMENT')
        else:
            require(value['activity'] == 'risk_of_bias_assessment' and value['performed'] is False,
                    'COMPANION_ASSESSMENT')
    return {'line_binding': ident, 'assessor': record['assessor'], 'state': 'not_assessed',
            'truth': 'SUPPLIED_UNVERIFIED', 'card_assessment_changed': False}


def evaluate(component, documents, bindings, artifacts, artifact_bytes, context):
    payload = component['payload']
    exact(payload, 'card_artifact snapshot_sha256 selection records operation claims assessment_assertions')
    card_id = payload['card_artifact']
    require(type(card_id) is str and card_id in documents, 'COMPANION_ARTIFACT_REQUIRED')
    document = documents[card_id]
    expected = expected_requirements(document, card_id, context)
    by_id = {e['id']: e for e in expected['expected']}
    expected_bindings = {b['id'] for e in expected['expected'] for b in e['bindings']}
    exact(payload['operation'], 'reported_status reason')
    require(payload['operation']['reported_status'] in ('complete', 'partial', 'unscorable', 'failed', 'not_started')
            and text(payload['operation']['reason']), 'COMPANION_OPERATION')
    exact(payload['claims'], 'source_verification_refs entailment_refs whole_card_refs')
    for refs in payload['claims'].values():
        require(type(refs) is list and len(refs) <= 20, 'COMPANION_PROVENANCE')
        for ref in refs:
            reference(ref, artifacts)
    require(type(payload['assessment_assertions']) is list and len(payload['assessment_assertions']) <= 100,
            'COMPANION_ASSESSMENT')
    assertions = []
    for assertion in payload['assessment_assertions']:
        assertions.append(check_assessment(assertion, documents, bindings, artifacts, artifact_bytes, card_id, context))
        expected_bindings.add(assertion['line_binding'])
    require(set(component['binding_ids']) == expected_bindings, 'COMPANION_BINDING', detail='component binding inventory differs')
    require(type(payload['records']) is list and len(payload['records']) <= 1000, 'COMPANION_LIMIT_EXCEEDED')
    stale = (payload['snapshot_sha256'] != raw_digest(document.raw)
             or canonical(payload['selection']) != canonical(expected['selection']))
    issues = [{'code': 'STALE_CONTEXT'}] if stale else []
    issues += [{'code': 'INVALID_SELECTED_CONTAINER', 'pointer': p} for p in expected['container_issues']]
    support = {r['catalogue_path']: r['coverage'] for r in context.source('mapping')['mappings']}
    valid, seen = {}, set()
    for record in payload['records']:
        if type(record) is not dict or type(record.get('requirement_id')) is not str:
            issues.append({'code': 'INVALID_RECORD'})
            continue
        ident, path = record['requirement_id'], record.get('path')
        if ident not in by_id:
            issues.append({'code': 'UNSUPPORTED_FIELD' if type(path) is str and support.get(path) in ('external', 'deferred')
                           else 'EXTRA_COVERAGE', 'requirement_id': ident})
            continue
        if ident in seen:
            issues.append({'code': 'DUPLICATE_COVERAGE', 'requirement_id': ident})
            valid.pop(ident, None)
            continue
        seen.add(ident)
        try:
            check_record(record, by_id[ident], document, artifacts)
        except ContractError as error:
            issues.append({'code': 'INVALID_DISPOSITION', 'requirement_id': ident, 'cause': error.code})
            continue
        if not stale:
            valid[ident] = record
    uncovered = sorted(set(by_id) - set(valid))
    excluded = sorted(i for i, r in valid.items() if r['state'] == 'not_applicable')
    unresolved = sorted(i for i, r in valid.items() if r['state'] not in ('present', 'not_applicable'))
    shape_errors = context.shape_errors(document.value)
    ready = expected['supported'] and not any((shape_errors, issues, uncovered, unresolved, excluded))
    added = mapping(mapping(document.value).get('added'))
    ent = mapping(added.get('integrity')).get('entailment', [])
    ent = ent if type(ent) is list else []
    return {'profile': PROFILE, 'component': component['id'],
            'structural_shape': {'schema_valid': not shape_errors, 'errors': shape_errors},
            'applicability': {'supported': expected['supported'], 'selection': expected['selection'],
                              'unknown_reason': expected['reason'], 'not_selected_by_policy': expected['not_selected'],
                              'N_A_truth': 'ASSERTED_NOT_VERIFIED'},
            'coverage': {'expected_count': len(by_id), 'applicable_denominator': len(by_id) - len(excluded),
                         'recorded_applicable': len(valid) - len(excluded), 'asserted_NA': excluded,
                         'NA_review_required': excluded, 'uncovered': uncovered, 'unresolved_values': unresolved,
                         'record_accounting': 'UNSCORABLE' if not expected['supported'] or shape_errors else
                         'ALL_RECORDED' if not uncovered and not issues else 'UNCOVERED_OR_INVALID',
                         'required_values_status': 'SUPPLIED_STRUCTURE_ONLY' if ready else 'UNRESOLVED_OR_REVIEW_REQUIRED',
                         'dispositions': {i: r['state'] for i, r in sorted(valid.items())}, 'issues': issues,
                         'outside_policy_subset_count': len(context.source('catalogue')['fields']) - 16},
            'source_verification': {'status': 'RECORDED_UNVERIFIED' if added.get('source_verification') or
                                    payload['claims']['source_verification_refs'] else 'NOT_CHECKED',
                                    'supplied_act_refs': payload['claims']['source_verification_refs']},
            'entailment_support': {'status': 'RECORDED_UNVERIFIED' if ent or payload['claims']['entailment_refs'] else 'NOT_CHECKED',
                                   'card_record_count': len(ent), 'admitted_support_records': 0,
                                   'supplied_act_refs': payload['claims']['entailment_refs']},
            'whole_card_acceptance': {'status': 'SUPPLIED_UNVERIFIED' if payload['claims']['whole_card_refs'] else 'NOT_EVALUATED',
                                      'admitted_acceptances': 0, 'supplied_act_refs': payload['claims']['whole_card_refs']},
            'operation': {**payload['operation'], 'truth': 'SUPPLIED_UNVERIFIED'},
            'assessment_assertions': assertions,
            'legacy_completeness': {'declared': mapping(added.get('completeness')).get('level')},
            'scientific_status': 'NOT_ASSESSED', 'rationale_truth': 'ASSERTED_NOT_VERIFIED',
            'resource_admission': 'NOT_EVALUATED'}
