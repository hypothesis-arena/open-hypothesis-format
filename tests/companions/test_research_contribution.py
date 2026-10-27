"""Contribution documentation on invented, immutable inputs; no model or search."""
import copy
import json
from decimal import Decimal
from pathlib import Path

from jsonschema import Draft202012Validator
import pytest

from tools.companions import codec, research
from tools.companions.api import evaluate, verify_report, source_bytes
from tools.companions.bindings import make_binding
from tools.companions.errors import ContractError
from tools.companions.retention import export_bundle, import_bundle
from tests.companions import research_fixtures as fx


def result(env, artifacts, ctx):
    return evaluate(codec.canonical(env),artifacts,ctx,required_profile=research.PROFILE)


@pytest.mark.parametrize('mode',fx.MODES)
def test_four_invented_examples_are_bound_and_do_not_admit_science(mode):
    env,artifacts,ctx = fx.saved(mode);report = result(env,artifacts,ctx)
    component = report['components'][0];row = component['records'][0]
    assert component['admitted_support_records'] == component['admitted_acceptances'] == 0
    assert component['scientific_content'] == 'NOT_ASSESSED'
    assert component['structural_shape'][0]['schema_valid']
    assert verify_report(codec.canonical(report),codec.canonical(env),artifacts,ctx,required_profile=research.PROFILE)
    assert source_bytes(codec.canonical(report),codec.canonical(env),artifacts,ctx,required_profile=research.PROFILE,artifact_id='card') == artifacts['card']
    if mode == 'published-result':assert row['novelty'] == 'known_published' and row['contribution_type'] == 'published_result'
    if mode == 'justified-replication':assert row['replication_justification']['changed_conditions'] and row['novelty'] == 'known_published'
    if mode == 'unknown-coverage':assert row['novelty'] == 'unknown' and row['search_coverage'] is None
    if mode == 'informative-outcomes':
        assert row['outcomes']['positive']['addition'] != row['outcomes']['negative']['addition']
        assert row['novelty'] == 'asserted_novel_within_scope'


@pytest.mark.parametrize('origin',['author_proposal','ai_addition','other_addition'])
def test_real_zone_binding_preserves_each_declared_origin(origin):
    env,artifacts,ctx = fx.example('unknown-coverage',origin)
    assert result(env,artifacts,ctx)['components'][0]['records'][0]['zone'] == ('author' if origin == 'author_proposal' else 'added')


def test_ai_addition_cannot_be_relabelled_as_author_even_with_rehashed_declaration():
    env,artifacts,ctx = fx.example('unknown-coverage')
    env['components'][0]['payload']['records'][0]['origin'] = 'author_proposal'
    fx.declaration_change(env,artifacts,lambda d:d.update(origin='author_proposal'))
    with pytest.raises(ContractError,match='RESEARCH_ORIGIN'):result(env,artifacts,ctx)


@pytest.mark.parametrize('change',['absent','claimed','unretained','partial','no_queries','different_date'])
def test_novel_refuses_without_exact_retained_bounded_search(change):
    env,artifacts,ctx = fx.example('informative-outcomes')
    if change in ('absent','claimed'):
        def mutate(c):
            a=c['added']['layers']['core']['novelty_assessment']['value']
            if change == 'absent':a.pop('search_scope_ref')
            else:a['status']='claimed'
        fx.card_change(env,artifacts,mutate)
    elif change == 'unretained':
        r=next(r for r in env['artifacts'] if r['id']=='search');r.update(retention='reference_only',reason='Unavailable invented search');del artifacts['search']
    else:
        search=codec.loads(artifacts['search'])
        if change=='partial':search['coverage']='partial'
        elif change=='no_queries':search['queries']=[]
        else:search['as_of']='2031-01-01T00:00:00Z'
        artifacts['search']=codec.canonical(search);r=next(r for r in env['artifacts'] if r['id']=='search');r.update(bytes=len(artifacts['search']),sha256=codec.raw_digest(artifacts['search']))
        fx.card_change(env,artifacts,lambda c:c['added']['layers']['core']['novelty_assessment']['value']['search_scope_ref'].update(sha256=r['sha256']))
    with pytest.raises(ContractError,match='RESEARCH_'):result(env,artifacts,ctx)


@pytest.mark.parametrize('value',[None,{},'',True,1,{'reason':'','changed_conditions':'','prior_result_binding':'missing'}])
def test_replication_requires_concrete_bound_justification(value):
    env,artifacts,ctx=fx.example('justified-replication')
    fx.declaration_change(env,artifacts,lambda d:d.update(replication_justification=value))
    with pytest.raises(ContractError):result(env,artifacts,ctx)


@pytest.mark.parametrize('member',['proposal_binding','question_binding','next_test_binding','novelty_binding','positive_prediction_binding','negative_prediction_binding'])
def test_missing_or_wrong_selected_instances_refuse(member):
    env,artifacts,ctx=fx.example('informative-outcomes');row=env['components'][0]['payload']['records'][0]
    row[member]='b_missing'
    with pytest.raises(ContractError):result(env,artifacts,ctx)


@pytest.mark.parametrize('container',['predictions','questions','lines','references'])
def test_numeric_objects_do_not_substitute_for_selected_arrays(container):
    env,artifacts,ctx=fx.example('justified-replication')
    def mutate(c):
        l=c['added']['layers']
        if container=='predictions':l['predictions']={'0':l['predictions'][0]}
        elif container=='questions':l['core']['uncertainties']['value']={'0':l['core']['uncertainties']['value'][0]}
        else:l['evidence'][container]={'0':l['evidence'][container][0]}
    fx.card_change(env,artifacts,mutate)
    with pytest.raises(ContractError,match='RESEARCH_CONTAINER'):result(env,artifacts,ctx)


@pytest.mark.parametrize('value',[True,1,Decimal('1.0'),'1',None,{},[]])
def test_strict_origin_and_claim_types(value):
    env,artifacts,ctx=fx.example('unknown-coverage')
    fx.declaration_change(env,artifacts,lambda d:d.update(novelty_claim=value))
    with pytest.raises(ContractError):result(env,artifacts,ctx)


def test_changed_outcome_and_cross_record_report_cannot_be_carried():
    env,artifacts,ctx=fx.example('informative-outcomes');saved=codec.canonical(result(env,artifacts,ctx))
    fx.declaration_change(env,artifacts,lambda d:d['outcome_additions'].update(negative='Different invented incremental knowledge.'))
    with pytest.raises(ContractError,match='STALE_DIAGNOSTIC'):verify_report(saved,codec.canonical(env),artifacts,ctx,required_profile=research.PROFILE)


@pytest.mark.parametrize('mode',fx.MODES)
def test_new_component_schema_and_retention_roundtrip(mode,tmp_path):
    env,artifacts,ctx=fx.saved(mode)
    schema=json.loads((Path(__file__).resolve().parents[2]/'schema/companion-envelope-1.schema.json').read_text())
    assert not list(Draft202012Validator(schema).iter_errors(env))
    export_bundle(tmp_path/'export',codec.canonical(env),artifacts,ctx,required_profile=research.PROFILE)
    restored=import_bundle(tmp_path/'export',ctx,required_profile=research.PROFILE)
    assert restored[1]==artifacts


def test_unknown_novelty_remains_unknown_even_when_prediction_is_temporally_novel():
    env,artifacts,ctx=fx.example('unknown-coverage')
    assert codec.loads(artifacts['card'])['added']['layers']['predictions'][0]['epistemic_status']['value']=='novel'
    assert result(env,artifacts,ctx)['components'][0]['records'][0]['novelty']=='unknown'


def test_author_and_ai_records_remain_separate_on_the_same_card():
    author,aa,ctx=fx.example('unknown-coverage','author_proposal');added,ab,_=fx.example('unknown-coverage')
    author_layers=codec.loads(aa['card'])['author']['layers']
    added_layers=codec.loads(ab['card'])['added']['layers']
    for env,artifacts in [(author,aa),(added,ab)]:
        fx.card_change(env,artifacts,lambda c:c.update(author={**c['author'],'layers':author_layers},added={**c['added'],'layers':added_layers}))
    assert aa['card']==ab['card']
    declaration=copy.deepcopy(next(x for x in added['artifacts'] if x['id']=='declaration'));declaration['id']='added-declaration'
    author['artifacts'].append(declaration);aa['added-declaration']=ab['declaration']
    row=added['components'][0]['payload']['records'][0];row['id']='added-contribution';row['assertion_ref']['artifact']='added-declaration'
    author['components'][0]['payload']['records'].append(row)
    existing={b['id'] for b in author['bindings']}
    author['bindings'].extend(b for b in added['bindings'] if b['id'] not in existing)
    author['components'][0]['binding_ids']=[b['id'] for b in author['bindings']]
    rows=result(author,aa,ctx)['components'][0]['records']
    assert [r['zone'] for r in rows]==['author','added']
    assert rows[0]['proposal_binding']!=rows[1]['proposal_binding']


@pytest.mark.parametrize('boundary',['origin','novel_search','replication'])
def test_required_refusal_oracles_kill_check_removal_mutants(monkeypatch,boundary):
    original=research.require
    mode='justified-replication' if boundary=='replication' else 'unknown-coverage'
    env,artifacts,ctx=fx.example(mode)
    if boundary=='origin':
        env['components'][0]['payload']['records'][0]['origin']='author_proposal'
        fx.declaration_change(env,artifacts,lambda d:d.update(origin='author_proposal'))
        code='RESEARCH_ORIGIN'
    elif boundary=='novel_search':
        fx.declaration_change(env,artifacts,lambda d:d.update(novelty_claim='novel'))
        code='RESEARCH_NOVEL_WITHOUT_SEARCH'
    else:
        fx.declaration_change(env,artifacts,lambda d:d['replication_justification'].update(reason=''))
        code='RESEARCH_REPLICATION_JUSTIFICATION'
    with pytest.raises(ContractError):result(env,artifacts,ctx)
    monkeypatch.setattr(research,'require',lambda condition,error,*args,**kw:None if error==code else original(condition,error,*args,**kw))
    with pytest.raises(AssertionError,match='required refusal was removed'):
        try:result(env,artifacts,ctx)
        except ContractError:raise AssertionError('mutant still refused the selected boundary')
        raise AssertionError('required refusal was removed')


def test_existing_cli_checks_the_explicitly_selected_component_only(tmp_path):
    import subprocess
    import sys
    root=Path(__file__).resolve().parents[2]
    env,artifacts,ctx=fx.saved('unknown-coverage')
    envelope=tmp_path/'envelope.json';envelope.write_bytes(codec.canonical(env))
    command=[sys.executable,'-B',str(root/'tools/check_companions.py'),'--require',research.PROFILE,'check',str(envelope)]
    for name,raw in artifacts.items():
        p=tmp_path/(name+'.json');p.write_bytes(raw);command.extend(['--artifact',name+'='+str(p)])
    result=subprocess.run(command,capture_output=True,timeout=30)
    assert result.returncode==0,result.stderr
    report=codec.loads(result.stdout)
    assert report['components'][0]['records'][0]['novelty']=='unknown'
    with pytest.raises(ContractError,match='REQUESTED_COMPANION_MISSING'):
        evaluate(codec.canonical(env),artifacts,ctx,required_profile='ohf-applicability-coverage/1')
