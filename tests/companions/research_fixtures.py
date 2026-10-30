"""Four invented contribution examples, using existing card fields and bindings."""
import copy
import json
from pathlib import Path

from tools.companions import codec, research
from tools.companions.bindings import make_binding
from tools.companions.envelope import artifact, new
from tests.companions.fixtures import card, context

MODES = ('published-result', 'justified-replication', 'unknown-coverage', 'informative-outcomes')


def example(mode, origin='ai_addition'):
    assert mode in MODES
    ctx = context(); zone = 'author' if origin == 'author_proposal' else 'added'
    c = card(); layers = c[zone]['layers']
    def wrap(v):return {'value': v, 'locator' if zone == 'author' else 'src': 'invented'}
    layers['core']['statement'] = wrap('Invented proposal: a toy perturbation changes a toy marker.')
    layers['core']['uncertainties'] = wrap([{'id': 'q_toy', 'question': 'Does the toy response persist after washout?',
                                           'consequence': 'The durable-action interpretation remains unresolved.'}])
    layers['core']['testability'] = wrap({'in_principle': 'testable', 'in_practice': 'feasible_now',
                                         'justification': 'An invented bench assay is available.',
                                         'cheapest_test': {'kind': 'literal', 'text': 'Run a blinded toy washout assay.'}})
    if zone == 'author':
        prediction = copy.deepcopy(c['added']['layers']['predictions'][0])
        def author_value(v):
            if type(v) is dict:return {('locator' if k == 'src' else k):author_value(x) for k,x in v.items()}
            if type(v) is list:return [author_value(x) for x in v]
            return v
        layers['predictions'] = [author_value(prediction)]
    layers['evidence'] = {'lines': [{'id': 'l_known', 'result_estimate': wrap({'reported': 'Invented earlier assay found a toy response.',
                            'measure': 'toy marker', 'contrast': 'toy treatment versus control', 'scale': 'toy assay units'})}],
                          'references': [{'identifier': wrap('urn:invented:published-toy-result')} ]}
    search = {'scope': 'Invented toy-library records only', 'as_of': '2030-01-01T00:00:00Z',
              'queries': ['toy response washout'], 'coverage': 'complete_within_scope',
              'limitation': 'Invented metadata only; not a literature search or novelty proof.'}
    search_bytes = codec.canonical(search)
    novelty = {'status': 'known_result' if mode == 'published-result' else 'bounded_search',
               'as_of': search['as_of'], 'search_scope_ref': {'kind': 'artifact', 'sha256': codec.raw_digest(search_bytes)}}
    prefix = '/' + zone + '/layers'
    if mode == 'published-result':
        novelty['prior_claim_refs'] = [{'kind': 'card', 'pointer': prefix + '/evidence/lines/0/result_estimate'}]
    else:
        novelty['new_content'] = 'An invented prospective washout test, not an observed result.'
    if mode != 'unknown-coverage':
        layers['core']['novelty_assessment'] = wrap(novelty)
    raw = codec.canonical(c); doc = codec.parse(raw); bindings = []
    def bind(role, suffix):
        ptr = prefix + suffix
        b = make_binding(doc, 'card', 'record', ptr, research.PATHS[role][0], ptr)
        if b not in bindings:bindings.append(b)
        return b['id']
    known = {'result_binding': bind('result','/evidence/lines/0/result_estimate'),
             'reference_binding': bind('reference','/evidence/references/0/identifier')}
    row = {'id': 'contribution', 'origin': origin, 'proposal_binding': bind('proposal','/core/statement'),
           'known_results': [known] if mode in ('published-result','justified-replication') else [],
           'question_binding': bind('question','/core/uncertainties/value/0'),
           'next_test_binding': bind('test','/core/testability'),
           'novelty_binding': bind('novelty','/core/novelty_assessment') if mode != 'unknown-coverage' else None,
           'positive_prediction_binding': bind('prediction','/predictions/0'),
           'negative_prediction_binding': bind('prediction','/predictions/0'),
           'assertion_ref': {'artifact': 'declaration', 'selector': '/contribution'}}
    # Unknown coverage examples need no unrelated known-result bindings.
    used = {v for k,v in row.items() if k.endswith('_binding')}
    used.update(v for x in row['known_results'] for v in x.values())
    bindings = [b for b in bindings if b['id'] in used]
    declaration = {'origin': origin, 'actor': 'invented author' if zone == 'author' else 'invented assistant',
                   'contribution_type': 'published_result' if mode == 'published-result' else 'replication' if mode == 'justified-replication' else 'new_test',
                   'novelty_claim': 'not_new' if mode in ('published-result','justified-replication') else 'unknown' if mode == 'unknown-coverage' else 'novel',
                   'replication_justification': {'reason': 'The earlier toy assay used a single unblinded site.',
                       'changed_conditions': 'Repeat blinded at a separate toy site with the same endpoint.',
                       'prior_result_binding': known['result_binding']} if mode == 'justified-replication' else None,
                   'outcome_additions': {'positive': 'A persisting response would distinguish durable from transient toy action.',
                                        'negative': 'Loss after washout would bound the toy claim to ongoing exposure.'}}
    declaration_bytes = codec.canonical({'contribution': declaration})
    artifacts = {'card': raw, 'declaration': declaration_bytes}
    if mode != 'unknown-coverage':artifacts['search'] = search_bytes
    records = [artifact(k,'card' if k == 'card' else 'declaration',v,'1.4' if k == 'card' else None) for k,v in artifacts.items()]
    comp = {'id':'research','profile':research.PROFILE,'policy_id':ctx.policy(research.PROFILE)['id'],
            'policy_sha256':ctx.policy_digest(research.PROFILE),'binding_ids':[b['id'] for b in bindings],
            'provenance':{'artifact':'declaration','selector':'/contribution'},'payload':{'records':[row]}}
    return new(ctx,records,bindings,[comp]), artifacts, ctx


def saved(mode):
    data = json.loads((Path(__file__).with_name('fixtures') / ('research-' + mode + '-2.json')).read_bytes())
    return data['envelope'], {k:v.encode('utf-8') for k,v in data['artifacts'].items()}, context()


def declaration_change(env, artifacts, change):
    data = codec.loads(artifacts['declaration']);change(data['contribution'])
    artifacts['declaration'] = codec.canonical(data)
    record = next(r for r in env['artifacts'] if r['id'] == 'declaration')
    record.update(bytes=len(artifacts['declaration']),sha256=codec.raw_digest(artifacts['declaration']))


def card_change(env, artifacts, change):
    card_value = codec.loads(artifacts['card']);change(card_value)
    raw = codec.canonical(card_value);artifacts['card'] = raw
    record = next(r for r in env['artifacts'] if r['id'] == 'card')
    record.update(bytes=len(raw),sha256=codec.raw_digest(raw),declared_version=card_value['standard_version'])
    replacements = {}
    for i,b in enumerate(env['bindings']):
        new_b = make_binding(codec.parse(raw),'card',b['kind'],b['pointer'],b['logical_path'],b['instance'],b['slot'])
        replacements[b['id']] = new_b['id'];env['bindings'][i] = new_b
    def swap(x):
        if type(x) is str:return replacements.get(x,x)
        if type(x) is list:return [swap(v) for v in x]
        if type(x) is dict:return {k:swap(v) for k,v in x.items()}
        return x
    env['components'] = swap(env['components'])
