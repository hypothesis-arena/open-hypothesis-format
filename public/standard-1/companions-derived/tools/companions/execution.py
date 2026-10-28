"""Explicit execution observations on the shared companion encoding and limits."""
from collections import Counter
from decimal import Decimal

from .codec import canonical, loads, raw_digest
from .errors import ContractError, exact as shape, require as _require, text

PROFILE = 'ohf-execution-provenance/1'
POLICY = 'ohf-execution-provenance-policy/1'
UNITS = ('logical_task', 'native_process', 'provider_generation', 'application_http',
         'wire_attempt', 'input_token', 'output_token')
ATTEMPT_UNITS = UNITS[1:5]
MAX_COUNT = 2**53 - 1


def require(condition, detail):
    _require(condition, 'COMPANION_EXECUTION', detail=detail)


def count(value):
    return ((type(value) is int and 0 <= value <= MAX_COUNT) or
            (type(value) is Decimal and value.is_finite() and 0 <= value <= MAX_COUNT
             and value == value.to_integral_value()))


def anchor(value):
    from .envelope import sha
    return sha(value)


def array(value, where):
    require(type(value) is list and len(value) <= 1000, where + ': bounded array required')


def refs(value, available, where):
    array(value, where)
    require(bool(value) and all(type(x) is str and x in available for x in value)
            and len(set(value)) == len(value), where + ': unambiguous provenance required')


def validate(envelope):
    """Validate one self-contained assertion snapshot; raise ContractError on failure."""
    canonical(envelope)  # Common preallocation/type/encoding bounds, before semantic traversal.
    shape(envelope, 'card_binding run provenance observations raw_sources', 'execution payload')
    require(type(envelope['card_binding']) is str and text(envelope['card_binding']), 'card binding required')
    provenance = envelope['provenance']
    array(provenance, 'provenance')
    source_ids, source_anchors = set(), set()
    for source in provenance:
        shape(source, 'id artifact selector', 'provenance')
        require(text(source['id']) and source['id'] not in source_ids, 'duplicate provenance id')
        require(text(source['artifact']) and text(source['selector']), 'immutable provenance reference required')
        key = (source['artifact'], source['selector'])
        require(key not in source_anchors, 'ambiguous duplicate provenance anchor')
        source_ids.add(source['id']); source_anchors.add(key)
    run = envelope['run']
    shape(run, 'id phase_ids outcome attempt_coverage attestation_refs attempts', 'run')
    require(text(run['id']), 'run id required')
    array(run['phase_ids'], 'phase_ids')
    require(all(text(p) and p != '*' for p in run['phase_ids'])
            and len(set(run['phase_ids'])) == len(run['phase_ids']), 'unique named phases required')
    require(run['outcome'] in ('in_progress', 'completed', 'failed', 'timed_out', 'interrupted'), 'run outcome invalid')
    require(run['attempt_coverage'] in ('complete', 'partial', 'unknown'), 'attempt coverage invalid')
    refs(run['attestation_refs'], source_ids, 'run attestation')
    array(run['attempts'], 'attempts')
    attempts, floors = {}, Counter()
    logical_ids = {phase: set() for phase in ['*'] + run['phase_ids']}
    for attempt in run['attempts']:
        shape(attempt, 'id logical_task_id unit phase kind retry_of outcome provenance_refs', 'attempt')
        require(text(attempt['id']) and attempt['id'] not in attempts
                and text(attempt['logical_task_id']), 'unique attempt/task identity required')
        require(attempt['unit'] in ATTEMPT_UNITS and attempt['phase'] in run['phase_ids'], 'typed attempt scope invalid')
        require(attempt['outcome'] in ('succeeded', 'failed', 'timed_out', 'unknown'), 'attempt outcome invalid')
        require(attempt['kind'] in ('initial', 'retry', 'fallback'), 'attempt kind invalid')
        if attempt['kind'] == 'initial':
            require(attempt['retry_of'] is None, 'initial attempt cannot retry')
        else:
            parent = attempts.get(attempt['retry_of']) if type(attempt['retry_of']) is str else None
            require(parent is not None and parent['unit'] == attempt['unit']
                    and parent['logical_task_id'] == attempt['logical_task_id'],
                    'retry/fallback needs earlier same-unit same-task attempt')
        refs(attempt['provenance_refs'], source_ids, 'attempt provenance')
        attempts[attempt['id']] = attempt
        # Failed and timed-out attempts still happened. No log-row unit conversion.
        floors[attempt['unit'], '*'] += 1
        floors[attempt['unit'], attempt['phase']] += 1
        logical_ids['*'].add(attempt['logical_task_id'])
        logical_ids[attempt['phase']].add(attempt['logical_task_id'])
    observations = envelope['observations']
    array(observations, 'observations')
    by_id, by_scope = {}, {}
    for observation in observations:
        shape(observation, 'id unit scope state value basis reason provenance_refs inputs', 'observation')
        require(text(observation['id']) and observation['id'] not in by_id, 'duplicate observation id')
        shape(observation['scope'], 'run_id phase', 'scope')
        scope = observation['scope']
        require(scope['run_id'] == run['id'] and scope['phase'] in ['*'] + run['phase_ids'], 'observation scope invalid')
        require(observation['unit'] in UNITS, 'observation unit invalid')
        key = observation['unit'], scope['phase']
        require(key not in by_scope, 'ambiguous/conflicting observation for unit/scope')
        require(observation['state'] in ('known', 'partial', 'unknown'), 'availability invalid')
        require(observation['basis'] in ('measured', 'declared', 'derived', 'unavailable'), 'basis invalid')
        require(text(observation['reason']), 'reason required even for zero')
        refs(observation['provenance_refs'], source_ids, 'observation provenance')
        array(observation['inputs'], 'derivation inputs')
        if observation['state'] == 'unknown':
            require(observation['value'] is None and observation['basis'] == 'unavailable'
                    and observation['inputs'] == [], 'unknown must be explicit null/unavailable, never zero')
        else:
            require(count(observation['value']), 'known/partial count must be a nonnegative mathematical integer')
            require(observation['basis'] != 'unavailable', 'numeric value needs an available basis')
            if observation['basis'] == 'derived':
                require(observation['state'] == 'partial' and scope['phase'] == '*'
                        and len(observation['inputs']) == 1, 'only a partial whole-run lower bound may be derived')
                source_id = observation['inputs'][0]
                source = by_id.get(source_id) if type(source_id) is str else None
                require(source is not None and source['unit'] == observation['unit']
                        and source['scope']['phase'] != '*' and source['state'] != 'unknown'
                        and observation['value'] == source['value'],
                        'derived lower bound needs one earlier same-unit phase observation')
                require(set(source['provenance_refs']) <= set(observation['provenance_refs']), 'derivation must retain source provenance')
            else:
                require(observation['inputs'] == [], 'nonderived input list must be empty')
            if observation['state'] == 'known':
                require(observation['value'] >= floors[key], 'known total conflicts with explicitly typed attempts')
                if observation['unit'] == 'logical_task':
                    require(observation['value'] >= len(logical_ids[scope['phase']]),
                            'known logical total contradicts distinct inventoried task identities')
                if run['attempt_coverage'] == 'complete' and observation['unit'] in ATTEMPT_UNITS:
                    require(observation['value'] == floors[key], 'complete inventory omits known typed attempts')
        by_id[observation['id']] = observation; by_scope[key] = observation
    for (unit, phase), observation in by_scope.items():
        whole = by_scope.get((unit, '*'))
        if phase != '*' and whole and whole['state'] == 'known' and observation['state'] != 'unknown':
            require(observation['value'] <= whole['value'], 'phase lower bound exceeds known whole-run total')
    array(envelope['raw_sources'], 'raw_sources')
    raw_ids = set()
    for raw in envelope['raw_sources']:
        shape(raw, 'provenance_id counter_fragment fragment_sha256 old_validation', 'raw source')
        require(type(raw['provenance_id']) is str and raw['provenance_id'] in source_ids and raw['provenance_id'] not in raw_ids, 'raw source provenance invalid/duplicate')
        raw_ids.add(raw['provenance_id'])
        require(type(raw['counter_fragment']) is str, 'raw counter fragment must remain verbatim text')
        require(raw['fragment_sha256'] == raw_digest(raw['counter_fragment'].encode('utf-8')), 'raw counter fragment digest mismatch')
        array(raw['old_validation'], 'old_validation')
        validation_ids = set()
        for result in raw['old_validation']:
            shape(result, 'schema_sha256 result errors', 'old validation')
            require(anchor(result['schema_sha256']) and result['result'] in ('VALID', 'INVALID', 'NOT_RUN'), 'old validation identity invalid')
            require(result['schema_sha256'] not in validation_ids, 'ambiguous old schema validation result')
            validation_ids.add(result['schema_sha256'])
            array(result['errors'], 'old validation errors')
            require(all(text(e) for e in result['errors']) and
                    ((result['result'] == 'INVALID') == bool(result['errors'])), 'old validation errors/result disagree')
    # Validation success includes representability; serialization cannot fail later
    # on a value which this same immutable snapshot has already accepted.
    canonical(envelope)


def audit_report(envelope):
    """Accounting assertion completeness only; never resource/spend/runtime admission."""
    validate(envelope)
    whole = {o['unit']: o for o in envelope['observations'] if o['scope']['phase'] == '*'}
    gaps = []
    for unit in UNITS:
        observation = whole.get(unit)
        if not observation or observation['state'] != 'known' or observation['basis'] != 'measured':
            gaps.append(unit + ': require explicitly measured known whole-run total')
    if envelope['run']['attempt_coverage'] != 'complete':
        gaps.append('attempt inventory incomplete')
    if envelope['run']['outcome'] == 'in_progress':
        gaps.append('run not finalized')
    return {'profile': PROFILE, 'accounting_complete': not gaps,
            'gaps': gaps, 'run_outcome': envelope['run']['outcome'],
            'resource_admission': 'NOT_EVALUATED', 'source_truth': 'ASSERTED_NOT_VERIFIED'}


def assert_append_only(previous, current):
    """Refuse rewriting/resetting existing evidence; refinement policy is not implemented."""
    validate(previous); validate(current)
    require(previous['card_binding'] == current['card_binding'], 'artifact changed; new association required')
    for key in ('id', 'phase_ids'):
        require(previous['run'][key] == current['run'][key], 'run/scope identity changed')
    for key in ('provenance', 'observations', 'raw_sources'):
        require(canonical(current[key][:len(previous[key])]) == canonical(previous[key]), 'existing ' + key + ' rewritten/removed/reset')
    require(canonical(current['run']['attempts'][:len(previous['run']['attempts'])]) == canonical(previous['run']['attempts']), 'attempt history rewritten/removed')
    require(set(previous['run']['attestation_refs']) <= set(current['run']['attestation_refs']), 'run attestation removed')
    if previous['run']['outcome'] != 'in_progress':
        require(previous['run']['outcome'] == current['run']['outcome'], 'final outcome rewritten')
    if previous['run']['attempt_coverage'] == 'complete':
        require(current['run']['attempt_coverage'] == 'complete', 'complete attempt coverage reset')

    if previous['run']['attempt_coverage'] == 'complete' and previous['run']['outcome'] != 'in_progress':
        require(previous['run']['attempts'] == current['run']['attempts'], 'final complete attempt inventory changed')


def evaluate(component, documents, bindings, artifacts, artifact_bytes, context):
    from .envelope import reference
    payload = component['payload']
    validate(payload)
    binding = bindings.get(payload['card_binding'])
    require(binding is not None and component['binding_ids'] == [payload['card_binding']],
            'exact selected card binding required')
    require(binding['kind'] == 'record' and binding['pointer'] == ''
            and binding['logical_path'] == '$card' and binding['instance'] == '$card'
            and type(documents[binding['artifact']].value) is dict,
            'execution must bind the complete actual card object')
    anchors = set()
    for source in payload['provenance']:
        reference({'artifact': source['artifact'], 'selector': source['selector']}, artifacts)
        key = (artifacts[source['artifact']]['sha256'], source['selector'])
        require(key not in anchors, 'ambiguous duplicate immutable provenance anchor')
        anchors.add(key)
    report_observations = []
    for observation in payload['observations']:
        # Only this profile-defined count result is normalized. Input bytes/literals stay retained.
        report_observations.append({**observation, 'value': None if observation['value'] is None
                                    else int(observation['value'])})
    errors = context.shape_errors(documents[binding['artifact']].value)
    return {'id': component['id'], 'profile': PROFILE, 'policy_id': component['policy_id'],
            'policy_sha256': component['policy_sha256'], 'card_binding': payload['card_binding'],
            'structural_shape': {'schema_valid': not errors, 'errors': errors},
            'portable_observations': {'status': 'VALID', 'observations': report_observations},
            'audited_accounting': audit_report(payload),
            'run_outcome': payload['run']['outcome'], 'resource_admission': 'NOT_EVALUATED',
            'source_truth': 'ASSERTED_NOT_VERIFIED'}
