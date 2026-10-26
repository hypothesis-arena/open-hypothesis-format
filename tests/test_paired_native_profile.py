"""Invented checkout and receipt controls for the CI association verifier."""
import importlib.util
import json
from pathlib import Path
import subprocess

import pytest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "pair_verifier", ROOT / ".forgejo/scripts/verify_native_pair.py")
pair = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(pair)


@pytest.fixture
def repository(tmp_path):
    root = tmp_path / "invented"
    root.mkdir()
    for name, content in {"SKILL.md": b"invented", "references/nested/rule.json": b"{}",
                          "scripts/rule.py": b"# invented\n"}.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    subprocess.run(["git", "-C", str(root), "add", "."], check=True)
    subprocess.run(["git", "-C", str(root), "-c", "user.name=Invented",
                    "-c", "user.email=invented@example.invalid", "commit", "-qm", "fixture"], check=True)
    return root, pair.git(root, "rev-parse", "HEAD").decode().strip()


def test_exact_checkout_and_reproducible_rules(repository):
    root, commit = repository
    assert pair.checkout(root, commit)[0] == commit
    names = ["SKILL.md", "references/nested/rule.json", "scripts/rule.py"]
    expected = pair.sha("".join(n + " " + pair.sha((root/n).read_bytes()) + "\n"
                                for n in names).encode())
    assert pair.rules_hash(root, commit) == expected
    # An untracked report is outside the producer rules inventory.
    (root / "report.txt").write_text("invented output")
    assert pair.rules_hash(root, commit) == expected


@pytest.mark.parametrize("change", ["commit", "tree", "working", "index", "rule", "extra_rule"])
def test_wrong_identity_or_rule_refuses(repository, change):
    root, commit = repository
    if change == "commit":
        with pytest.raises(pair.PairError):
            pair.checkout(root, "0" * 40)
    elif change == "tree":
        with pytest.raises(pair.PairError):
            pair.checkout(root, commit, "0" * 40)
    elif change in ("working", "index"):
        (root / "SKILL.md").write_bytes(b"changed")
        if change == "index":
            pair.git(root, "add", "SKILL.md")
        with pytest.raises(pair.PairError):
            pair.checkout(root, commit)
    else:
        (root / ("SKILL.md" if change == "rule" else "references/extra.json")).write_bytes(b"changed")
        with pytest.raises(pair.PairError):
            pair.rules_hash(root, commit)


@pytest.mark.parametrize("name", ["../escape", "/absolute", "references/../SKILL.md", "./SKILL.md"])
def test_unsafe_paths_refuse(tmp_path, name):
    with pytest.raises(pair.PairError):
        pair.read_file(tmp_path, name)


def test_symlink_and_pin_mismatch_refuse(repository):
    root, commit = repository
    (root / "alias").symlink_to(root / "SKILL.md")
    with pytest.raises(pair.PairError):
        pair.read_file(root, "alias")
    with pytest.raises(pair.PairError):
        pair.verify_files(root, commit, {"SKILL.md": pair.sha(b"wrong")})
    pair.verify_files(root, commit, {"SKILL.md": pair.sha(b"invented")})


def test_duplicate_manifest_refuses():
    with pytest.raises(pair.PairError):
        pair.load(b'{"epoch":2,"epoch":2}')


def write_json(path, value):
    path.write_text(json.dumps(value, sort_keys=True) + "\n")


@pytest.fixture
def receipts(tmp_path):
    # Complete invented report/IO serialization, not a scientific card or run.
    manifest = json.loads((ROOT / pair.MANIFEST).read_text())
    association = {"pair": {"extractor_commit": manifest["extractor"]["commit"],
                             "extractor_tree": manifest["extractor"]["tree"],
                             "standard_commit": "a" * 40, "standard_tree": "b" * 40},
                   "rules_sha256": manifest["extractor"]["rules_sha256"],
                   "selector": manifest["selector"], "normative_base": manifest["standard"]["normative_commit"],
                   "normative_files": manifest["standard"]["files"],
                   "validation_entrypoint": manifest["validation_entrypoint"]}
    write_json(tmp_path / "association.json", association)
    selected_pair = {**association["pair"], "rules_sha256": association["rules_sha256"]}
    selector = association["selector"]
    scenario_summary = {"status": "PASS_SYNTHETIC_NATIVE_PROFILE", "pair": selected_pair,
                        "validation_entrypoint": manifest["validation_entrypoint"],
                        "selector": selector, "schema_valid": True, "native_binding_valid": True,
                        "bare_reader_status": "UNSUPPORTED_NATIVE_VALUES", "bare_error_count": 4,
                        "scientific_acceptance": False}
    for name in pair.BATCHES:
        folder = tmp_path / name
        folder.mkdir()
        result = {"pair": selected_pair, "exit_code": 0, "source_pins_exact": True,
                  "guard_violations": [], "seconds": 1,
                  "scenario": scenario_summary if name == "scenario" else None}
        write_json(folder / "RESULT.json", result)
    folder = tmp_path / "scenario/scenario"
    folder.mkdir()
    (folder / "card.json").write_bytes(b'{"invented_report_control":true}')
    (folder / "source.xml").write_bytes(b'<article><p>Invented report control.</p></article>')
    write_json(folder / "selector.json", selector)
    (folder / "check.json").write_bytes(b'invented frozen input')
    (folder / "check.json.request").write_bytes(b'invented request')
    (folder / "check-result.json").write_bytes(b'invented fake result')
    input_binding = {"input_sha256": pair.sha((folder / "check.json").read_bytes()),
                     "request_sha256": pair.sha((folder / "check.json.request").read_bytes()),
                     "configuration": {"ci_pair": selected_pair, "renderer_profile": selector}}
    write_json(folder / "check.json.binding.json", input_binding)
    dispatch = {"input_binding_sha256": pair.sha((folder / "check.json.binding.json").read_bytes()),
                "request_sha256": input_binding["request_sha256"]}
    write_json(folder / "check.json.dispatch.json", dispatch)
    result_binding = {**dispatch, "dispatch_sha256": pair.sha((folder / "check.json.dispatch.json").read_bytes()),
                      "result_sha256": pair.sha((folder / "check-result.json").read_bytes())}
    write_json(folder / "check-result.json.binding.json", result_binding)
    contract = {"standard_commit": association["normative_base"], "converter_rules_sha256": association["rules_sha256"],
                "definition_sha256": selector["definition_sha256"],
                "schema_sha256": association["normative_files"]["schema/hypothesis-1.schema.json"]}
    ledger = {"checker_io_proofs": {pair.sha((folder / "check-result.json.binding.json").read_bytes()):
                                   {"input": input_binding, "dispatch": dispatch, "result": result_binding}},
              "profile_contract": contract, "renderer_profile": selector}
    write_json(folder / "ledger.json", ledger)
    validation = {"entrypoint": "native_profile.validate_bundle/1", "status": "PASS", "schema_valid": True,
                  "native_binding_valid": True, "scientific_truth_evaluated": False, "checker_evidence": "synthetic_fake_only",
                  "errors": [], "warnings": [], "review_required": [], "completeness": {}, "profile": selector,
                  "item_count": 1, "card_conditions": [], "profile_contract": contract}
    receipt = {"format": "ohf-native-profile-ci-result/1", "status": "PASS_SYNTHETIC_NATIVE_PROFILE",
               "pair": selected_pair, "pair_identity_source": "asserted by trusted CI after checkout verification",
               "normative_base": association["normative_base"], "validation": validation,
               "bare_reader_status": "UNSUPPORTED_NATIVE_VALUES",
               "bare_errors": ["/added/layers/evidence/lines/0/" + field + "|src: invented mismatch"
                               for field in ("direction", "indirectness", "sample_size", "endpoint_kind")],
               "item_count": 1, "scientific_acceptance": False,
               "accounting_scope": "invented source and injected fake checker only; no model or HTTP",
               "model_calls": 0, "http_requests": 0,
               "files": {name: pair.sha((folder / name).read_bytes())
                         for name in ("card.json", "ledger.json", "selector.json", "source.xml")}}
    write_json(folder / "CI-RESULT.json", receipt)
    return tmp_path


def test_all_seven_batches_and_scenario_are_reported(receipts):
    result = pair.summarize(receipts)
    assert list(result["batches"]) == pair.BATCHES
    assert "CI-RESULT.json" in result["scenario_files"]


@pytest.mark.parametrize("change", ["failure", "changed_source", "guard", "wrong_pair", "missing_batch", "scenario"])
def test_incomplete_or_failed_receipt_cannot_be_reported_as_success(receipts, change):
    p = receipts / "epoch2/RESULT.json"
    result = json.loads(p.read_text())
    if change == "missing_batch":
        p.unlink()
    elif change == "scenario":
        (receipts / "scenario/scenario/CI-RESULT.json").write_text('{"status":"REFUSED"}')
    else:
        if change == "failure":
            result["exit_code"] = 97
        elif change == "changed_source":
            result["source_pins_exact"] = False
        elif change == "guard":
            result["guard_violations"] = ["network"]
        else:
            result["pair"]["extractor_commit"] = "f" * 40
        p.write_text(json.dumps(result))
    with pytest.raises((pair.PairError, FileNotFoundError)):
        pair.summarize(receipts)


@pytest.mark.parametrize("replacement", [True, 2.0])
def test_selector_aliases_refuse_before_checkout(tmp_path, replacement):
    manifest = json.loads((ROOT / pair.MANIFEST).read_text())
    manifest["selector"]["epoch"] = replacement
    p = tmp_path / pair.MANIFEST
    p.parent.mkdir(parents=True)
    p.write_text(json.dumps(manifest))
    with pytest.raises(pair.PairError, match="selector"):
        pair.verify(tmp_path, tmp_path, "a" * 40)


@pytest.mark.parametrize("change", ["foreign_E", "foreign_S", "false_schema", "false_native",
                                    "mutated_card", "mutated_source", "missing_ledger", "minimal_status"])
def test_original_eight_bad_scenario_admissions_refuse(receipts, change):
    folder = receipts / "scenario/scenario"
    p = folder / "CI-RESULT.json"
    value = json.loads(p.read_text())
    if change.startswith("foreign_"):
        value["pair"]["extractor_commit" if change == "foreign_E" else "standard_commit"] = "f" * 40
    elif change.startswith("false_"):
        value["validation"]["schema_valid" if change == "false_schema" else "native_binding_valid"] = False
    elif change in ("mutated_card", "mutated_source"):
        (folder / ("card.json" if change == "mutated_card" else "source.xml")).write_bytes(b'invented mutation')
    elif change == "missing_ledger":
        (folder / "ledger.json").unlink()
    else:
        value = {"status": "PASS_SYNTHETIC_NATIVE_PROFILE"}
    write_json(p, value)
    with pytest.raises(pair.PairError):
        pair.summarize(receipts)


@pytest.mark.parametrize("change", ["wrong_selector", "selector_float", "selector_file", "schema_integer",
                                    "native_integer", "batch_summary", "validation_status", "errors",
                                    "wrong_rules", "wrong_epoch_base", "missing_validation_field",
                                    "extra_file", "extra_directory", "missing_proof", "symlink", "directory_symlink",
                                    "traversal_key", "absolute_key", "wrong_digest", "extra_digest", "missing_digest",
                                    "mutated_input", "mutated_request", "mutated_result", "mutated_input_binding",
                                    "mutated_result_binding", "mutated_dispatch"])
def test_receipt_selection_flags_closed_inventory_and_proof_files_refuse(receipts, change, tmp_path):
    folder = receipts / "scenario/scenario"
    p = folder / "CI-RESULT.json"
    value = json.loads(p.read_text())
    if change == "wrong_selector":
        value["validation"]["profile"]["id"] = "unknown"
    elif change == "selector_float":
        value["validation"]["profile"]["epoch"] = 2.0
    elif change == "selector_file":
        write_json(folder / "selector.json", {"id": "unknown"})
        value["files"]["selector.json"] = pair.sha((folder / "selector.json").read_bytes())
    elif change in ("schema_integer", "native_integer"):
        value["validation"]["schema_valid" if change == "schema_integer" else "native_binding_valid"] = 1
    elif change == "batch_summary":
        bp = receipts / "scenario/RESULT.json"
        batch = json.loads(bp.read_text())
        batch["scenario"]["pair"]["standard_commit"] = "f" * 40
        write_json(bp, batch)
    elif change == "validation_status":
        value["validation"]["status"] = "REFUSED"
    elif change == "errors":
        value["validation"]["errors"] = ["invented failure"]
    elif change == "wrong_rules":
        value["pair"]["rules_sha256"] = "sha256:" + "f" * 64
    elif change == "wrong_epoch_base":
        value["normative_base"] = "f" * 40
    elif change == "missing_validation_field":
        del value["validation"]["completeness"]
    elif change == "extra_file":
        (folder / "extra.json").write_bytes(b'{}')
    elif change == "extra_directory":
        (folder / "extra").mkdir()
    elif change == "missing_proof":
        (folder / "check.json.request").unlink()
    elif change == "symlink":
        (receipts / "outside").write_bytes((folder / "source.xml").read_bytes())
        (folder / "source.xml").unlink()
        (folder / "source.xml").symlink_to(receipts / "outside")
    elif change == "directory_symlink":
        folder.rename(receipts / "saved")
        folder.symlink_to(receipts / "saved", target_is_directory=True)
    elif change in ("traversal_key", "absolute_key"):
        value["files"]["../source.xml" if change == "traversal_key" else "/source.xml"] = value["files"].pop("source.xml")
    elif change == "wrong_digest":
        value["files"]["source.xml"] = "sha256:" + "0" * 64
    elif change == "extra_digest":
        value["files"]["check.json"] = pair.sha((folder / "check.json").read_bytes())
    elif change == "missing_digest":
        del value["files"]["source.xml"]
    else:
        names = {"mutated_input": "check.json", "mutated_request": "check.json.request",
                 "mutated_result": "check-result.json", "mutated_input_binding": "check.json.binding.json",
                 "mutated_result_binding": "check-result.json.binding.json", "mutated_dispatch": "check.json.dispatch.json"}
        target = folder / names[change]
        target.write_bytes(target.read_bytes() + b" ")
    write_json(p, value)
    with pytest.raises(pair.PairError):
        pair.summarize(receipts)


def test_profile_contract_rules_comparison_has_an_isolated_negative_control(receipts):
    folder = receipts / "scenario/scenario"
    receipt_path = folder / "CI-RESULT.json"
    receipt = json.loads(receipt_path.read_text())
    ledger_path = folder / "ledger.json"
    ledger = json.loads(ledger_path.read_text())
    # Keep the receipt/ledger contract and saved-ledger digest consistent, so
    # only the comparison with the association rules detects this contradiction.
    wrong_rules = "sha256:" + "f" * 64
    ledger["profile_contract"]["converter_rules_sha256"] = wrong_rules
    receipt["validation"]["profile_contract"]["converter_rules_sha256"] = wrong_rules
    write_json(ledger_path, ledger)
    receipt["files"]["ledger.json"] = pair.sha(ledger_path.read_bytes())
    write_json(receipt_path, receipt)
    with pytest.raises(pair.PairError, match="profile contract differs"):
        pair.summarize(receipts)


@pytest.mark.parametrize("name", [
    "scenario/RESULT.json", "epoch2/RESULT.json",
    "scenario/scenario/CI-RESULT.json", "scenario/scenario/card.json",
    "scenario/scenario/ledger.json", "scenario/scenario/selector.json",
    "scenario/scenario/source.xml", "scenario/scenario/check.json",
    "scenario/scenario/check.json.request", "scenario/scenario/check.json.binding.json",
    "scenario/scenario/check-result.json", "scenario/scenario/check-result.json.binding.json",
    "scenario/scenario/check.json.dispatch.json",
])
def test_directory_replacing_a_result_or_scenario_file_is_a_pair_error(receipts, name):
    path = receipts / name
    path.unlink()
    path.mkdir()
    with pytest.raises(pair.PairError):
        pair.summarize(receipts)


def test_direct_file_reader_refuses_a_directory(tmp_path):
    (tmp_path / "record.json").mkdir()
    with pytest.raises(pair.PairError, match="directory where a file is required"):
        pair.read_file(tmp_path, "record.json")


@pytest.mark.parametrize("change", ["legacy_digest", "working_bytes", "committed_bytes"])
def test_ci_driver_pin_requires_matching_working_and_committed_bytes(tmp_path, monkeypatch, change):
    """An invented recipe is checked as bytes, never imported or executed."""
    recipe = "scripts/tests/native_profile_ci_driver.py"
    manifest = json.loads((ROOT / pair.MANIFEST).read_text())
    assert recipe in manifest["extractor"]["files"]
    current = b"# Invented normalized-load CI recipe.\n"
    legacy = b"# Invented fixed-load CI recipe.\n"
    path = tmp_path / recipe
    path.parent.mkdir(parents=True)
    path.write_bytes(current)
    commit = "d" * 40
    committed = current
    calls = []

    def git_snapshot(root, *args):
        assert root == tmp_path
        assert args == ("show", commit + ":" + recipe)
        calls.append(args)
        return committed

    def no_process(*args, **kwargs):
        raise AssertionError("invented pin control must not dispatch a process")

    monkeypatch.setattr(pair, "git", git_snapshot)
    monkeypatch.setattr(pair.subprocess, "check_output", no_process)
    pins = {recipe: pair.sha(current)}
    pair.verify_files(tmp_path, commit, pins)
    assert len(calls) == 1
    if change == "legacy_digest":
        pins = {recipe: pair.sha(legacy)}
    elif change == "working_bytes":
        path.write_bytes(current + b"# Invented edit.\n")
    else:
        committed = legacy
    with pytest.raises(pair.PairError, match="dependency differs: " + recipe):
        pair.verify_files(tmp_path, commit, pins)
    assert len(calls) == (2 if change == "committed_bytes" else 1)
