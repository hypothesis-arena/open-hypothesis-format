"""Construct invented format examples from caller-supplied local JSON bytes.

No source is fetched and no checker is run. The caller supplies the digest of
this complete rules directory, computed by tools.converter_hash.converter_hash.
"""
import hashlib
import json

TIME = '2026-01-01T00:00:00Z'


def produce(raw, *, converter_hash, vocabularies, content_hash):
    source = json.loads(raw.decode('utf-8'))
    if (type(source) is not dict or source.keys() != {'name', 'standard_version', 'statement', 'kind', 'scope'}
            or source['name'] not in ('switch', 'counter')
            or source['standard_version'] not in ('1.1', '1.4')
            or type(source['statement']) is not str or not source['statement']
            or source['kind'] != 'association' or source['scope'] != 'Invented blue panels only.'):
        raise ValueError('Unsupported invented source')
    name = source['name']
    source_hash = 'sha256:' + hashlib.sha256(raw).hexdigest()
    identifier = 'h_public-toy-' + name
    layers = lambda: {'core': {}, 'mechanism': {}, 'predictions': [], 'evidence': {},
                      'provenance': {}, 'profile': {}, 'appendix': {}}
    author_layers, added_layers = layers(), layers()
    author_layers['core']['statement'] = {'value': source['statement'], 'locator': 'JSON:/statement'}
    author_layers['core']['kind'] = {'value': source['kind'], 'locator': 'JSON:/kind'}
    wrap = lambda value, src='p1': {'value': value, 'src': src}
    added_layers['core'] = {
        'statement': wrap(source['statement']), 'kind': wrap(source['kind']),
        'scope': wrap(source['scope'], 'p2'),
        'atoms': [{'id': 'a_toy', 'statement': wrap(source['statement']),
                   'claim_type': wrap('association'),
                   'modality': {**wrap('proposed'), 'basis_quote': source['statement']},
                   'role': wrap('core')}]}
    added_layers['predictions'] = [{
        'id': 'pr_toy', 'population': wrap('Invented blue panels', 'p2'),
        'endpoint': wrap('display counter', 'p2'), 'direction': wrap('increase', 'p2'),
        'horizon': wrap('one invented tick', 'p2'),
        'derives_from_atom_refs': wrap(['a_toy'], 'p2')}]
    # The narrative source is invented data. No entailment record is produced:
    # these fields exist to exercise binding and refusal rules, not support.
    target = wrap('pr_toy') if source['standard_version'] == '1.1' else 'pr_toy'
    added_layers['evidence'] = {'lines': [{
        'id': 'e_toy', 'target_ref': target, 'src': 'p1', 'quote': source['statement'],
        'direction': wrap('supports'), 'study_type': wrap('invented format control'),
        'sample_size': wrap(2),
        'indirectness': {**wrap({'system': 'some', 'endpoint': 'none', 'intervention': 'none', 'comparison': 'none'}),
                         'assessment': {'assessor': 'Invented format control; not a scientific assessment',
                                        'assessed_at': TIME,
                                        'evidence_ref': {'kind': 'artifact', 'sha256': source_hash}}}}]}
    added_layers['profile']['domain'] = ['none'] if source['standard_version'] == '1.4' else 'none'
    card = {
        'schema': 'ohf:hypothesis@1', 'id': identifier, 'version': 1,
        'standard_version': source['standard_version'], 'vocabularies': vocabularies,
        'identity': {'proposition_id': identifier, 'version': 1, 'lifecycle': 'fixture'},
        'author': {
            'source': {'kind': 'synthetic_software_fixture',
                       'citation': 'Invented ' + name + ' software example; not scientific evidence.',
                       'url': 'https://example.invalid/public-toy-' + name + '.json',
                       'license': 'CC0-1.0', 'rights_basis': 'Authored software fixture; no third-party text.',
                       'retrieved_at': TIME, 'source_text_sha256': source_hash, 'language': 'en'},
            'generator': {'kind': 'human', 'system': None, 'system_version': None, 'model': None},
            'generation': {'run_id': None, 'generated': None, 'submitted': None, 'submits_all': None},
            'submitted_at': TIME, 'layers': author_layers},
        'added': {
            'by': {'converter': 'public-fixture-builder', 'converter_version': '1.0.0',
                   'converter_hash': converter_hash, 'model': 'none'},
            'produced_by': {'kind': 'submitter', 'pipeline': {'name': 'public-fixture-builder', 'version': '1.0.0'}},
            'source_verification': {'status': 'not_refetchable',
                                    'reason': 'Local invented JSON fixture; no HTTP or source verification performed.'},
            'at': TIME, 'cutoff_date': None, 'layers': added_layers,
            'gaps': [{'path': 'core.explanandum', 'disposition': 'not_supplied',
                      'reason': 'The invented source supplies no explanandum.',
                      'query_ids': [], 'inspected_artifacts': []}],
            'completeness': {'level': 'accepted', 'layers_present': ['core'],
                             'missing_for_next': ['source bytes: local fixture was not refetched.',
                                                  'comparable prediction: the source supplies no prediction.']},
            'sources': {key: {'source': 'https://example.invalid/public-toy-' + name + '.json',
                             'locator': 'JSON:/' + field, 'accessed_at': TIME,
                             'tool': 'Local invented fixture binding; no source reader or HTTP'}
                        for key, field in (('p1', 'statement'), ('p2', 'scope'))},
            'budget': {'model_calls': 0, 'http_requests': 0,
                                     'input_tokens': None, 'output_tokens': None}},
        'facets': {'topic': ['invented software example'], 'source_class': 'synthetic_software_fixture'}}
    card['content_hash'] = content_hash(card)
    return card
