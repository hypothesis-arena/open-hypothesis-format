"""Opt-in, source-bound research-contribution declarations; no novelty adjudication."""
import re

from .codec import canonical, parse
from .errors import exact, require, text

PROFILE = 'ohf-research-contribution/1'
ORIGINS = ('author_proposal', 'ai_addition', 'other_addition')
PATHS = {
    'proposal': ('core.statement', r'core/statement'),
    'question': ('core.uncertainties[]', r'core/uncertainties/value/(0|[1-9][0-9]*)'),
    'test': ('core.testability', r'core/testability'),
    'novelty': ('core.novelty_assessment', r'core/novelty_assessment'),
    'prediction': ('predictions[]', r'predictions/(0|[1-9][0-9]*)'),
    'result': ('evidence.lines[].result_estimate', r'evidence/lines/(0|[1-9][0-9]*)/result_estimate'),
    'reference': ('evidence.references[].identifier', r'evidence/references/(0|[1-9][0-9]*)/identifier'),
}


def unwrap(value):
    if type(value) is dict and 'value' in value and ('src' in value or 'locator' in value):
        return value['value']
    return value


def metadata(ref, artifacts, artifact_bytes):
    exact(ref, 'artifact selector')
    ident = ref['artifact']
    require(type(ident) is str and ident in artifacts
            and artifacts[ident]['role'] in ('declaration', 'source')
            and artifacts[ident]['retention'] == 'retained'
            and type(ref['selector']) is str, 'RESEARCH_METADATA_REQUIRED')
    return parse(artifact_bytes[ident]).resolve(ref['selector'])


def search_record(assessment, artifacts, artifact_bytes, context):
    ref = assessment.get('search_scope_ref')
    if ref is None:
        return None
    require(type(ref) is dict, 'RESEARCH_SEARCH_BINDING')
    exact(ref, 'kind sha256 json_pointer' if 'json_pointer' in ref else 'kind sha256')
    require(ref['kind'] == 'artifact' and type(ref['sha256']) is str, 'RESEARCH_SEARCH_BINDING')
    matches = [k for k, v in artifacts.items() if v['sha256'] == ref['sha256']
               and v['role'] in ('declaration', 'source') and v['retention'] == 'retained']
    require(len(matches) == 1, 'RESEARCH_SEARCH_BINDING', detail='one retained search artifact required')
    value = metadata({'artifact': matches[0], 'selector': ref.get('json_pointer', '')}, artifacts, artifact_bytes)
    exact(value, 'scope as_of queries coverage limitation')
    require(text(value['scope']) and text(value['limitation'])
            and value['coverage'] in ('complete_within_scope', 'partial', 'unknown')
            and type(value['queries']) is list and len(value['queries']) <= 32
            and all(text(q) for q in value['queries'])
            and type(value['as_of']) is str and context.date_time(value['as_of'])
            and value['as_of'] == assessment.get('as_of'), 'RESEARCH_SEARCH_BINDING')
    return value


def evaluate(component, documents, bindings, artifacts, artifact_bytes, context):
    payload = component['payload']
    exact(payload, 'records')
    records = payload['records']
    policy = context.policy(PROFILE)
    require(type(records) is list and 0 < len(records) <= policy['max_records'], 'RESEARCH_RECORDS')
    used, ids, results, cards = set(), set(), [], set()

    def bound(ident, role, zone=None, card=None):
        require(type(ident) is str and ident in component['binding_ids'] and ident in bindings,
                'RESEARCH_BINDING')
        b = bindings[ident]
        require(b['kind'] == 'record' and b['slot'] is None and b['instance'] == b['pointer']
                and b['logical_path'] == PATHS[role][0], 'RESEARCH_BINDING')
        require(type(b['pointer']) is str, 'RESEARCH_BINDING')
        match = re.fullmatch(r'/(author|added)/layers/' + PATHS[role][1], b['pointer'])
        require(match is not None, 'RESEARCH_BINDING')
        actual_zone = match.group(1)
        require(zone is None or zone == actual_zone, 'RESEARCH_ORIGIN')
        require(card is None or card == b['artifact'], 'RESEARCH_CARD_BINDING')
        doc = documents[b['artifact']]
        require(type(doc.value) is dict and doc.value.get('standard_version') in policy['supported_card_versions'],
                'RESEARCH_VERSION_UNSUPPORTED')
        # Numeric object keys are not list instances; resolve the actual typed container.
        parts = b['pointer'].split('/')
        for n, part in enumerate(parts):
            if part.isdigit():
                require(type(doc.resolve('/'.join(parts[:n]))) is list, 'RESEARCH_CONTAINER')
        value = unwrap(doc.resolve(b['pointer']))
        require(value is not None and (type(value) is not str or text(value)), 'RESEARCH_BINDING')
        used.add(ident); cards.add(b['artifact'])
        return value, b, actual_zone

    for row in records:
        exact(row, 'id origin proposal_binding known_results question_binding next_test_binding novelty_binding positive_prediction_binding negative_prediction_binding assertion_ref')
        require(text(row['id']) and row['id'] not in ids and row['origin'] in ORIGINS, 'RESEARCH_RECORD')
        ids.add(row['id'])
        zone = 'author' if row['origin'] == 'author_proposal' else 'added'
        proposal, pb, _ = bound(row['proposal_binding'], 'proposal', zone)
        require(text(proposal), 'RESEARCH_PROPOSAL')
        card = pb['artifact']
        assertion = metadata(row['assertion_ref'], artifacts, artifact_bytes)
        exact(assertion, 'origin actor contribution_type novelty_claim replication_justification outcome_additions')
        require(assertion['origin'] == row['origin'] and text(assertion['actor']), 'RESEARCH_ORIGIN')
        kind, claim = assertion['contribution_type'], assertion['novelty_claim']
        require(kind in ('published_result', 'new_test', 'replication')
                and claim in ('unknown', 'not_new', 'novel'), 'RESEARCH_ASSERTION')
        known = row['known_results']
        require(type(known) is list and len(known) <= policy['max_known_results'], 'RESEARCH_KNOWN_RESULTS')
        pairs = set()
        for result in known:
            exact(result, 'result_binding reference_binding')
            _, rb, _ = bound(result['result_binding'], 'result', card=card)
            identifier, cb, _ = bound(result['reference_binding'], 'reference', card=card)
            require(text(identifier), 'RESEARCH_REFERENCE')
            pair = (rb['id'], cb['id'])
            require(pair not in pairs, 'RESEARCH_KNOWN_RESULTS'); pairs.add(pair)
        question, test = row['question_binding'], row['next_test_binding']
        if question is not None:
            value, _, _ = bound(question, 'question', zone, card)
            require(type(value) is dict and text(value.get('question')), 'RESEARCH_QUESTION')
        if test is not None:
            value, _, _ = bound(test, 'test', zone, card)
            require(type(value) is dict and type(value.get('cheapest_test')) is dict,
                    'RESEARCH_NEXT_TEST')
            cheap = value['cheapest_test']
            require(cheap.get('kind') == 'literal' and text(cheap.get('text')), 'RESEARCH_NEXT_TEST',
                    detail='this profile selects an explicit literal test; references remain unsupported')
        require(kind == 'published_result' or (question is not None and test is not None), 'RESEARCH_NEXT_TEST')
        assessment, search = None, None
        if row['novelty_binding'] is not None:
            assessment, _, _ = bound(row['novelty_binding'], 'novelty', zone, card)
            require(type(assessment) is dict and assessment.get('status') in
                    ('claimed', 'bounded_search', 'expert_review', 'known_result'), 'RESEARCH_NOVELTY')
            search = search_record(assessment, artifacts, artifact_bytes, context)
        if kind == 'published_result':
            require(bool(known) and claim == 'not_new' and assessment is not None
                    and assessment['status'] == 'known_result', 'RESEARCH_PUBLISHED_RESULT')
        if claim == 'not_new':
            require(bool(known), 'RESEARCH_KNOWN_RESULTS')
        if claim == 'novel':
            require(kind == 'new_test' and assessment is not None and assessment['status'] == 'bounded_search'
                    and text(assessment.get('new_content')) and search is not None
                    and search['coverage'] == 'complete_within_scope' and bool(search['queries']),
                    'RESEARCH_NOVEL_WITHOUT_SEARCH')
        if assessment is not None and assessment['status'] == 'known_result':
            require(claim == 'not_new' and known and type(assessment.get('prior_claim_refs')) is list
                    and bool(assessment['prior_claim_refs']) and 'new_content' not in assessment,
                    'RESEARCH_PUBLISHED_RESULT')
            allowed_refs = [{'kind': 'card', 'pointer': bindings[item[key]]['pointer']}
                            for item in known for key in ('result_binding', 'reference_binding')]
            require(all(any(canonical(ref) == canonical(allowed) for allowed in allowed_refs)
                        for ref in assessment['prior_claim_refs']), 'RESEARCH_PUBLISHED_RESULT',
                    detail='prior claims must name the bound known-result or reference members')
        justification = assertion['replication_justification']
        if kind == 'replication':
            exact(justification, 'reason changed_conditions prior_result_binding')
            require(text(justification['reason']) and text(justification['changed_conditions'])
                    and any(k['result_binding'] == justification['prior_result_binding'] for k in known),
                    'RESEARCH_REPLICATION_JUSTIFICATION')
        else:
            require(justification is None, 'RESEARCH_REPLICATION_JUSTIFICATION')
        additions = assertion['outcome_additions']
        exact(additions, 'positive negative')
        outcomes = {}
        for outcome in ('positive', 'negative'):
            selected = row[outcome + '_prediction_binding']
            if selected is None:
                require(additions[outcome] is None, 'RESEARCH_OUTCOME_BINDING')
                outcomes[outcome] = {'status': 'not_supplied'}
            else:
                value, _, _ = bound(selected, 'prediction', zone, card)
                require(type(value) is dict and text(value.get('id')) and text(additions[outcome]),
                        'RESEARCH_OUTCOME_BINDING')
                outcomes[outcome] = {'status': 'asserted', 'prediction_binding': selected,
                                     'addition': additions[outcome]}
        novelty = 'unknown' if claim == 'unknown' else 'known_published' if claim == 'not_new' else 'asserted_novel_within_scope'
        results.append({'id': row['id'], 'zone': zone, 'origin': row['origin'], 'actor': assertion['actor'],
                        'contribution_type': kind, 'proposal_binding': row['proposal_binding'],
                        'known_results': known, 'question_binding': question, 'next_test_binding': test,
                        'novelty': novelty, 'search_coverage': None if search is None else search['coverage'],
                        'replication_justification': justification, 'outcomes': outcomes,
                        'assertion_ref': row['assertion_ref'], 'source_truth': 'SUPPLIED_UNVERIFIED'})
    require(used == set(component['binding_ids']), 'RESEARCH_BINDING', detail='unused/extra binding')
    return {'id': component['id'], 'profile': PROFILE, 'records': results,
            'structural_shape': [{'artifact': k, 'schema_valid': not context.shape_errors(documents[k].value)} for k in sorted(cards)],
            'scientific_content': 'NOT_ASSESSED', 'admitted_support_records': 0, 'admitted_acceptances': 0}
