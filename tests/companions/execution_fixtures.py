"""Invented interface fixtures; no real run, source, card, model or network activity."""
import copy
import hashlib

from tools.companions.execution import UNITS


def observation(unit='application_http', value=0, state='known', basis='measured', phase='*', ident=None):
    return {'id': ident or unit + ':' + phase, 'unit': unit,
            'scope': {'run_id': 'invented-run', 'phase': phase}, 'state': state,
            'value': value, 'basis': basis, 'reason': 'Invented fixture observation, not real accounting',
            'provenance_refs': ['invented-anchor'], 'inputs': []}


def envelope():
    return {'card_binding': 'assigned-by-actual-card-binding',
            'run': {'id': 'invented-run', 'phase_ids': ['search', 'extract'],
                    'outcome': 'completed', 'attempt_coverage': 'unknown',
                    'attestation_refs': ['invented-anchor'], 'attempts': []},
            'provenance': [{'id': 'invented-anchor', 'artifact': 'declarations',
                            'selector': '/invented/usage-or-unavailability-declaration'}],
            'observations': [], 'raw_sources': []}


def unknown_with_phase():
    result = envelope()
    result['observations'] = [
        observation(value=None, state='unknown', basis='unavailable'),
        observation(value=6, phase='search'),
    ]
    return result


def raw_unavailable(schema_sha256):
    result = unknown_with_phase()
    raw = '{"model_calls": null, "http_requests": null, "input_tokens": null, "output_tokens": null}'
    result['raw_sources'] = [{'provenance_id': 'invented-anchor', 'counter_fragment': raw,
        'fragment_sha256': 'sha256:' + hashlib.sha256(raw.encode()).hexdigest(),
        'old_validation': [{'schema_sha256': schema_sha256, 'result': 'INVALID',
                            'errors': ['Invented old budget: null model_calls/http_requests rejected']}]}]
    return result


def complete_zero():
    result = envelope()
    result['run']['attempt_coverage'] = 'complete'
    result['observations'] = [observation(unit=unit) for unit in UNITS]
    return result


def retry_fixture():
    result = envelope()
    result['run']['outcome'] = 'failed'
    result['run']['attempt_coverage'] = 'complete'
    first = {'id': 'attempt1', 'logical_task_id': 'task1', 'unit': 'provider_generation',
             'phase': 'extract', 'kind': 'initial', 'retry_of': None,
             'outcome': 'timed_out', 'provenance_refs': ['invented-anchor']}
    second = copy.deepcopy(first)
    second.update(id='attempt2', kind='retry', retry_of='attempt1', outcome='failed')
    result['run']['attempts'] = [first, second]
    result['observations'] = [observation('logical_task', 1), observation('provider_generation', 2),
                              observation('native_process', None, 'unknown', 'unavailable'),
                              observation('application_http', None, 'unknown', 'unavailable')]
    return result


def execution_bundle(payload=None, card_value=None, card_wire=None):
    from tools.companions.bindings import make_binding
    from tools.companions.codec import canonical, parse
    from tools.companions.envelope import artifact, new
    from tools.companions.execution import PROFILE
    from tests.companions.fixtures import card, context
    ctx = context()
    raw = canonical(card() if card_value is None else card_value) if card_wire is None else card_wire
    doc = parse(raw)
    binding = make_binding(doc, 'card', 'record', '', '$card', '$card')
    payload = copy.deepcopy(envelope() if payload is None else payload)
    payload['card_binding'] = binding['id']
    declaration = b'{"invented":"explicit accounting assertion; no real execution"}'
    component = {'id': 'execution', 'profile': PROFILE, 'policy_id': ctx.policy(PROFILE)['id'],
                 'policy_sha256': ctx.policy_digest(PROFILE), 'binding_ids': [binding['id']],
                 'provenance': {'artifact': 'declarations', 'selector': '/invented'}, 'payload': payload}
    env = new(ctx, [artifact('card', 'card', raw, doc.value.get('standard_version')),
                    artifact('declarations', 'declaration', declaration)], [binding], [component])
    return env, {'card': raw, 'declarations': declaration}, ctx
