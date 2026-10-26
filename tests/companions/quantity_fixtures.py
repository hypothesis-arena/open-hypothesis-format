"""Invented JSON snapshots and declarations, not scientific cards or evidence."""
import copy
import hashlib
import json

DOSE = '/added/layers/predictions/0/intervention/dose/value'
LINE_DOSE = '/added/layers/evidence/lines/0/intervention/dose/value'
CONCENTRATION = '/added/layers/predictions/0/intervention/nominal_concentration/value'
LINE_CONCENTRATION = '/added/layers/evidence/lines/0/intervention/nominal_concentration/value'
HORIZON = '/added/layers/predictions/0/horizon/value'
INTERVAL = '/added/layers/evidence/lines/0/confidence_interval/value'
POINTERS = [DOSE, LINE_DOSE, CONCENTRATION, LINE_CONCENTRATION, HORIZON, INTERVAL]


def declared(value):
    return {'state': 'declared', 'value': value, 'source_ref': 'invented-declaration'}


def unknown():
    return {'state': 'unknown', 'value': None}


def context(policy, family='mass', interval=False):
    result = {key: unknown() for key in policy['context_fields']}
    values = {'substance': 'toy:agent', 'formulation': 'invented formulation', 'route': 'oral',
              'denominator_kind': 'none', 'denominator_referent': 'none',
              'time_basis': 'per_administration', 'quantity_kind': policy['quantity_kinds'][family]}
    if family in ('mass_per_mass', 'mass_per_mass_per_time'):
        values.update(denominator_kind='body_mass', denominator_referent='toy:body')
    if family == 'mass_per_volume':
        values.update(denominator_kind='solution_volume', denominator_referent='toy:solution', time_basis='as_sampled')
    if family in ('mass_per_time', 'mass_per_mass_per_time'):
        values['time_basis'] = 'per_day'
    if family == 'time':
        values.update(time_basis='elapsed_duration', time_origin='after_toy_exposure')
    if interval:
        values.update(interval_kind='confidence_interval', lower_closed=True, upper_closed=True,
                      uncertainty_kind='confidence_interval', uncertainty_level='0.95', uncertainty_method='invented method')
    for key, value in values.items():
        result[key] = declared(value)
    return result


def document():
    def wrapper(raw):
        return {'value': raw, 'src': 'invented-source-record'}
    return {'kind': 'invented_json_snapshot', 'content_hash': 'sha256:' + 'a' * 64,
            'added': {'layers': {'predictions': [{'intervention': {'dose': wrapper('1 g'),
                        'nominal_concentration': wrapper('1 mg/mL')}, 'horizon': wrapper('48 h')}],
                    'evidence': {'lines': [{'intervention': {'dose': wrapper('1000 mg'),
                        'nominal_concentration': wrapper('1 g/L')}, 'confidence_interval': wrapper('1 to 2 mg')}]}}},
            'note': 'Invented software snapshot; full card validation is not claimed.'}


def replace_value(snapshot, pointer, value):
    node = snapshot
    tokens = pointer.split('/')[1:]
    for token in tokens[:-1]:
        node = node[int(token)] if type(node) is list else node[token]
    node[tokens[-1]] = value


def encode(snapshot):
    return json.dumps(snapshot, ensure_ascii=False, separators=(',', ':'), allow_nan=False).encode('utf-8')


def case(policy, pointer=DOSE, raw=None, family='mass', interval=False):
    snapshot = document()
    if raw is not None:
        replace_value(snapshot, pointer, raw)
    artifact = encode(snapshot)
    table = json.dumps(policy['units'], ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False).encode('utf-8')
    selected_policy = json.dumps(policy, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False).encode('utf-8')
    selection = {'contract': policy['profile'], 'artifact_sha256': 'sha256:' + hashlib.sha256(artifact).hexdigest(),
                 'pointer': pointer, 'policy_sha256': 'sha256:' + hashlib.sha256(selected_policy).hexdigest(),
                 'rule_table_sha256': 'sha256:' + hashlib.sha256(table).hexdigest(),
                 'context': context(policy, family, interval),
                 'provenance': {'artifact_sha256': 'sha256:' + 'c' * 64, 'declared_by': 'fictional-supplier', 'locator': 'invented declaration 1'},
                 'declared_target_digest': 'sha256:' + 'b' * 64}
    return artifact, selection


UNHANDLED_LOGICAL = ('predictions[].system.age_at_start', 'predictions[].system.assessment_age', 'predictions[].intervention.duration', 'predictions[].intervention.measured_concentration', 'predictions[].intervention.intake', 'predictions[].intervention.systemic_exposure', 'predictions[].threshold', 'predictions[].equivalence_bounds', 'predictions[].age_window', 'evidence.lines[].system.age_at_start', 'evidence.lines[].system.assessment_age', 'evidence.lines[].intervention.duration', 'evidence.lines[].intervention.measured_concentration', 'evidence.lines[].intervention.intake', 'evidence.lines[].intervention.systemic_exposure', 'evidence.lines[].sample_size', 'evidence.lines[].result_estimate', 'profile.dose_response.x_axis', 'profile.dose_response.range')


def bundle(rows=None, comparisons=None, *, raw=None, valid_card=False):
    from tools.companions import codec, quantities
    from tools.companions.bindings import make_binding
    from tools.companions.envelope import artifact, new
    from tests.companions.fixtures import context as validation_context, card
    ctx = validation_context();policy=ctx.policy(quantities.PROFILE)
    if raw is None:
        if valid_card:
            snapshot=card('intervention_effect','ohf:intervention-pharmacology@1')
            snapshot['added']['layers']['predictions'][0]['intervention'] = document()['added']['layers']['predictions'][0]['intervention']
            raw=codec.canonical(snapshot)
        else: raw=encode(document())
    doc=codec.parse(raw)
    declaration=b'{"invented":"explicit quantity context and transformation declaration"}'
    rows=[(DOSE,'mass',False)] if rows is None else rows
    annotations,bindings=[],{}
    for index,row in enumerate(rows):
        pointer,family,interval=row
        logical,_=quantities._pointer(doc.value,pointer)
        binding=make_binding(doc,'card','value',pointer,logical,pointer)
        bindings[binding['id']]=binding
        annotations.append({'id':'q'+str(index),'value_binding':binding['id'],
                            'context':context(policy,family,interval),
                            'provenance':{'artifact':'quantity-declarations','selector':'/invented','declared_by':'fictional-supplier'},
                            'declared_target_digest':'sha256:'+'b'*64})
    component={'id':'quantities','profile':quantities.PROFILE,'policy_id':policy['id'],
               'policy_sha256':ctx.policy_digest(quantities.PROFILE),'binding_ids':list(bindings),
               'provenance':{'artifact':'quantity-declarations','selector':'/invented'},
               'payload':{'annotations':annotations,'comparisons':[] if comparisons is None else comparisons}}
    env=new(ctx,[artifact('card','card',raw,doc.value.get('standard_version')),
                 artifact('quantity-declarations','declaration',declaration)],list(bindings.values()),[component])
    return env,{'card':raw,'quantity-declarations':declaration},ctx
