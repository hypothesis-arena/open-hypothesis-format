"""Verify an exact renderer association before importing producer code."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import subprocess

MANIFEST = "spec/renderer-profile-associations/native-relational-2.json"
BATCHES = ["driver", "schema-context", "proofs-history", "types-loader", "epoch2", "io", "scenario"]


class PairError(ValueError):
    pass


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args])


def sha(raw):
    return "sha256:" + hashlib.sha256(raw).hexdigest()


def load(raw):
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise PairError("duplicate association member: " + key)
            result[key] = value
        return result
    return json.loads(raw, object_pairs_hook=pairs)


def read_file(root, name):
    path = PurePosixPath(name)
    if not name or path.is_absolute() or ".." in path.parts or path.as_posix() != name:
        raise PairError("unsafe association path")
    target = root
    for part in path.parts:
        target = target / part
        if target.is_symlink():
            raise PairError("symlink dependency: " + name)
    if target.is_dir():
        raise PairError("directory where a file is required: " + name)
    return target.read_bytes()


def verify_files(root, commit, pins):
    if type(pins) is not dict or not pins:
        raise PairError("empty dependency pins")
    for name, expected in pins.items():
        if type(expected) is not str or not re.fullmatch(r"sha256:[0-9a-f]{64}", expected):
            raise PairError("invalid dependency digest")
        actual = read_file(root, name)
        if sha(actual) != expected or sha(git(root, "show", commit + ":" + name)) != expected:
            raise PairError("dependency differs: " + name)


def checkout(root, expected, tree=None):
    if type(expected) is not str or not re.fullmatch(r"[0-9a-f]{40}", expected):
        raise PairError("exact Git commit required")
    actual = git(root, "rev-parse", "HEAD").decode().strip()
    actual_tree = git(root, "rev-parse", "HEAD^{tree}").decode().strip()
    if actual != expected or (tree is not None and actual_tree != tree):
        raise PairError("checkout identity differs")
    if git(root, "status", "--porcelain=v1", "--untracked-files=no").strip():
        raise PairError("tracked checkout is dirty")
    return actual, actual_tree


def rules_hash(root, commit):
    names = git(root, "ls-tree", "-r", "--name-only", commit).decode().splitlines()
    selected = (["SKILL.md"] + sorted(n for n in names if n.startswith("references/"))
                + sorted(n for n in names if n.startswith("scripts/")
                         and n.count("/") == 1 and n.endswith(".py")))
    actual_names = (["SKILL.md"] + sorted(p.relative_to(root).as_posix()
                    for p in (root / "references").rglob("*") if p.is_file())
                    + sorted(p.relative_to(root).as_posix() for p in (root / "scripts").glob("*.py")))
    if actual_names != selected:
        raise PairError("rules inventory differs")
    listing = []
    for name in selected:
        raw = read_file(root, name)
        if raw != git(root, "show", commit + ":" + name):
            raise PairError("rules bytes differ: " + name)
        listing.append(name + " " + sha(raw) + "\n")
    return sha("".join(listing).encode())


def verify(standard, extractor, expected_standard, server=None):
    standard, extractor = Path(standard).resolve(), Path(extractor).resolve()
    m = load(read_file(standard, MANIFEST))
    if m["format"] != "ohf-renderer-pair-association/1" or m["batches"] != BATCHES:
        raise PairError("unsupported association recipe")
    s, e = m["standard"], m["extractor"]
    if s["repository"] != "ol/open-hypothesis-format" or e["repository"] != "ol/ohf-extractor":
        raise PairError("unexpected repository")
    if m["recipe"] != "scripts/tests/native_profile_ci_driver.py" or m["validation_entrypoint"] != "native_profile.validate_files -> validate_bundle":
        raise PairError("unexpected producer entrypoint")
    selector = m["selector"]
    if (selector.keys() != {"id", "epoch", "definition_sha256"}
            or selector["id"] != "ohf-native-relational@1"
            or type(selector["epoch"]) is not int or selector["epoch"] != 2):
        raise PairError("unsupported selector")
    sc, st = checkout(standard, expected_standard)
    ec, et = checkout(extractor, e["commit"], e["tree"])
    base_tree = git(standard, "rev-parse", s["normative_commit"] + "^{tree}").decode().strip()
    if base_tree != s["normative_tree"]:
        raise PairError("normative base tree differs")
    subprocess.run(["git", "-C", str(standard), "merge-base", "--is-ancestor",
                    s["normative_commit"], sc], check=True)
    if server is not None:
        for root, repository in ((standard, s["repository"]), (extractor, e["repository"])):
            origin = git(root, "remote", "get-url", "origin").decode().strip().removesuffix(".git")
            if origin != server.rstrip("/") + "/" + repository:
                raise PairError("checkout origin differs")
    verify_files(standard, s["normative_commit"], s["files"])
    verify_files(extractor, ec, e["files"])
    deps = load(read_file(extractor, "references/native-profile-dependencies-3.json"))
    if deps["standard_commit"] != s["normative_commit"] or any(
            s["files"].get(name) != digest for name, digest in deps["files"].items()):
        raise PairError("producer normative dependencies differ")
    if s["version"] != "1.4.1" or read_file(standard, "VERSION") != b"1.4.1\n":
        raise PairError("standard version differs")
    definition = load(read_file(standard, "spec/renderer-profiles/native-relational-3.json"))
    if (definition["id"] != selector["id"] or definition["epoch"] != selector["epoch"]
            or definition["target_projection"] != m["target_projection_api"]
            or definition["checker_binding"] != m["native_binding"]
            or definition["standard_release"] != s["version"]
            or any(s["files"].get(name) != digest for name, digest in definition["dependencies"].items())):
        raise PairError("profile definition association differs")
    # This definition contains only strings, integers, arrays and objects. Its
    # canonical JSON is the same sorted compact UTF-8 used by value_sha256.
    canonical_definition = json.dumps(definition, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()
    if sha(canonical_definition) != selector["definition_sha256"]:
        raise PairError("canonical definition differs")
    if rules_hash(extractor, ec) != e["rules_sha256"]:
        raise PairError("producer rules differ")
    heads = {"extractor_commit": ec, "extractor_tree": et, "standard_commit": sc, "standard_tree": st}
    return heads, {"pair": heads, "rules_sha256": e["rules_sha256"], "selector": selector,
                   "normative_base": s["normative_commit"], "normative_files": s["files"],
                   "validation_entrypoint": m["validation_entrypoint"], "batches": BATCHES}


def exact(left, right):
    """JSON identity preserves booleans, integers and floating representations."""
    return json.dumps(left, sort_keys=True, separators=(",", ":")) == json.dumps(
        right, sort_keys=True, separators=(",", ":"))


def scenario_evidence(output, association, batch):
    scenario = output / "scenario" / "scenario"
    data_names = {"card.json", "ledger.json", "selector.json", "source.xml"}
    proof_names = {"check.json": "input_sha256", "check.json.request": "request_sha256",
                   "check.json.binding.json": "input_binding_sha256",
                   "check-result.json": "result_sha256",
                   "check-result.json.binding.json": "result_binding_sha256",
                   "check.json.dispatch.json": "dispatch_sha256"}
    names = data_names | proof_names.keys() | {"CI-RESULT.json"}
    if (set(p.name for p in scenario.iterdir()) != names
            or any(p.is_symlink() or not p.is_file() for p in scenario.iterdir())):
        raise PairError("scenario file inventory differs")
    raw = {name: read_file(output, "scenario/scenario/" + name) for name in names}
    receipt = load(raw["CI-RESULT.json"])
    required = {"format", "status", "pair", "pair_identity_source", "normative_base", "validation",
                "bare_reader_status", "bare_errors", "item_count", "scientific_acceptance",
                "accounting_scope", "model_calls", "http_requests", "files"}
    if type(receipt) is not dict or receipt.keys() != required:
        raise PairError("incomplete scenario receipt")
    expected_pair = {**association["pair"], "rules_sha256": association["rules_sha256"]}
    selector = association["selector"]
    if (receipt["format"] != "ohf-native-profile-ci-result/1"
            or receipt["status"] != "PASS_SYNTHETIC_NATIVE_PROFILE"
            or not exact(receipt["pair"], expected_pair)
            or receipt["normative_base"] != association["normative_base"]
            or receipt["scientific_acceptance"] is not False
            or type(receipt["model_calls"]) is not int or receipt["model_calls"] != 0
            or type(receipt["http_requests"]) is not int or receipt["http_requests"] != 0
            or receipt["pair_identity_source"] != "asserted by trusted CI after checkout verification"
            or receipt["accounting_scope"] != "invented source and injected fake checker only; no model or HTTP"):
        raise PairError("scenario receipt identity differs")
    validation = receipt["validation"]
    validation_keys = {"entrypoint", "status", "schema_valid", "native_binding_valid",
                       "scientific_truth_evaluated", "checker_evidence", "errors", "warnings",
                       "review_required", "completeness", "profile", "item_count",
                       "card_conditions", "profile_contract"}
    if (type(validation) is not dict or validation.keys() != validation_keys
            or validation["entrypoint"] != "native_profile.validate_bundle/1"
            or validation["status"] != "PASS" or validation["schema_valid"] is not True
            or validation["native_binding_valid"] is not True
            or validation["scientific_truth_evaluated"] is not False
            or validation["checker_evidence"] != "synthetic_fake_only"
            or validation["errors"] != [] or not exact(validation["profile"], selector)
            or type(receipt["item_count"]) is not int or receipt["item_count"] <= 0
            or not exact(validation["item_count"], receipt["item_count"])):
        raise PairError("scenario validation differs")
    expected_batch = {"status": receipt["status"], "pair": expected_pair,
                      "validation_entrypoint": association["validation_entrypoint"],
                      "selector": selector, "schema_valid": True, "native_binding_valid": True,
                      "bare_reader_status": "UNSUPPORTED_NATIVE_VALUES", "bare_error_count": 4,
                      "scientific_acceptance": False}
    bare = receipt["bare_errors"]
    fields = ("direction", "indirectness", "sample_size", "endpoint_kind")
    if (not exact(batch, expected_batch) or receipt["bare_reader_status"] != expected_batch["bare_reader_status"]
            or type(bare) is not list or len(bare) != 4
            or any(type(e) is not str for e in bare)
            or any(sum(e.startswith("/added/layers/evidence/lines/0/" + field + "|src:") for e in bare) != 1
                   for field in fields)):
        raise PairError("scenario batch or bare negative differs")
    files = receipt["files"]
    if type(files) is not dict or files.keys() != data_names:
        raise PairError("scenario data digest inventory differs")
    for name, digest in files.items():
        if type(digest) is not str or not re.fullmatch(r"sha256:[0-9a-f]{64}", digest) or sha(raw[name]) != digest:
            raise PairError("scenario file digest differs: " + name)
    if not exact(load(raw["selector.json"]), selector):
        raise PairError("saved selector differs")
    # The saved ledger is already bound by the receipt's digest. Its captured
    # IO proof binds the six companion files without copying producer logic.
    ledger = load(raw["ledger.json"])
    hashes = {key: sha(raw[name]) for name, key in proof_names.items()}
    proofs = ledger["checker_io_proofs"]
    if type(proofs) is not dict or proofs.keys() != {hashes["result_binding_sha256"]}:
        raise PairError("scenario proof inventory differs")
    proof = proofs[hashes["result_binding_sha256"]]
    input_binding = load(raw["check.json.binding.json"])
    result_binding = load(raw["check-result.json.binding.json"])
    dispatch = load(raw["check.json.dispatch.json"])
    if not exact(proof, {"input": input_binding, "result": result_binding, "dispatch": dispatch}):
        raise PairError("saved IO bindings differ from ledger")
    links = [(input_binding, "input_sha256"), (input_binding, "request_sha256"),
             (result_binding, "input_binding_sha256"), (result_binding, "dispatch_sha256"),
             (result_binding, "request_sha256"), (result_binding, "result_sha256"),
             (dispatch, "input_binding_sha256"), (dispatch, "request_sha256")]
    if (any(obj[key] != hashes[key] for obj, key in links)
            or not exact(input_binding["configuration"]["ci_pair"], expected_pair)
            or not exact(input_binding["configuration"]["renderer_profile"], selector)):
        raise PairError("scenario IO file digest or selection differs")
    contract = validation["profile_contract"]
    if (contract["standard_commit"] != association["normative_base"]
            or contract["converter_rules_sha256"] != association["rules_sha256"]
            or contract["definition_sha256"] != selector["definition_sha256"]
            or contract["schema_sha256"] != association["normative_files"]["schema/hypothesis-1.schema.json"]
            or not exact(ledger["profile_contract"], contract)
            or not exact(ledger["renderer_profile"], selector)):
        raise PairError("scenario profile contract differs")
    return receipt, {name: sha(raw[name]) for name in sorted(names)}


def summarize(output):
    output = Path(output)
    association = load(read_file(output, "association.json"))
    batches = {}
    for batch in BATCHES:
        result = load(read_file(output, batch + "/RESULT.json"))
        if (result["exit_code"] != 0 or result["source_pins_exact"] is not True
                or result["guard_violations"]
                or not exact(result["pair"], {**association["pair"], "rules_sha256": association["rules_sha256"]})):
            raise PairError("batch result differs or refused: " + batch)
        batches[batch] = {key: result[key] for key in (
            "exit_code", "seconds", "source_pins_exact", "guard_violations", "scenario")}
    receipt, files = scenario_evidence(output, association, batches["scenario"]["scenario"])
    return {"association": association, "batches": batches, "scenario": receipt,
            "scenario_files": files}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--summarize")
    parser.add_argument("--standard")
    parser.add_argument("--extractor")
    parser.add_argument("--expected-standard")
    parser.add_argument("--server")
    parser.add_argument("--output")
    args = parser.parse_args()
    if args.summarize:
        print(json.dumps(summarize(args.summarize), sort_keys=True))
        return
    if not all((args.standard, args.extractor, args.expected_standard, args.output)):
        parser.error("verification needs standard, extractor, expected-standard and output")
    heads, receipt = verify(args.standard, args.extractor, args.expected_standard, args.server)
    output = Path(args.output)
    output.mkdir(mode=0o700)  # Never overwrite earlier evidence.
    (output / "heads.json").write_text(json.dumps(heads, indent=2) + "\n")
    (output / "association.json").write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps(receipt, sort_keys=True))


if __name__ == "__main__":
    main()
