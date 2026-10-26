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


@pytest.fixture
def receipts(tmp_path):
    association = {"pair": {"extractor_commit": "e" * 40}, "rules_sha256": "sha256:" + "a" * 64}
    (tmp_path / "association.json").write_text(json.dumps(association))
    for name in pair.BATCHES:
        folder = tmp_path / name
        folder.mkdir()
        result = {"pair": {**association["pair"], "rules_sha256": association["rules_sha256"]},
                  "exit_code": 0, "source_pins_exact": True, "guard_violations": [],
                  "seconds": 1, "scenario": None}
        (folder / "RESULT.json").write_text(json.dumps(result))
    folder = tmp_path / "scenario/scenario"
    folder.mkdir()
    (folder / "CI-RESULT.json").write_text(json.dumps({"status": "PASS_SYNTHETIC_NATIVE_PROFILE"}))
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
