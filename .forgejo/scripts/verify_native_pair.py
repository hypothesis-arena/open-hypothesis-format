"""Verify an exact renderer association before importing producer code."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import subprocess

MANIFEST = "spec/renderer-profile-associations/native-relational-1.json"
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
    deps = load(read_file(extractor, "references/native-profile-dependencies.json"))
    if deps["standard_commit"] != s["normative_commit"] or any(
            s["files"].get(name) != digest for name, digest in deps["files"].items()):
        raise PairError("producer normative dependencies differ")
    if s["version"] != "1.4.0" or read_file(standard, "VERSION") != b"1.4.0\n":
        raise PairError("standard version differs")
    definition = load(read_file(standard, "spec/renderer-profiles/native-relational-1.json"))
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


def summarize(output):
    output = Path(output)
    association = load((output / "association.json").read_bytes())
    batches = {}
    for batch in BATCHES:
        result = load((output / batch / "RESULT.json").read_bytes())
        if (result["exit_code"] != 0 or not result["source_pins_exact"]
                or result["guard_violations"]
                or result["pair"] != {**association["pair"], "rules_sha256": association["rules_sha256"]}):
            raise PairError("batch result differs or refused: " + batch)
        batches[batch] = {key: result[key] for key in (
            "exit_code", "seconds", "source_pins_exact", "guard_violations", "scenario")}
    scenario = output / "scenario" / "scenario"
    receipt = load((scenario / "CI-RESULT.json").read_bytes())
    if receipt["status"] != "PASS_SYNTHETIC_NATIVE_PROFILE":
        raise PairError("scenario refused")
    return {"association": association, "batches": batches, "scenario": receipt,
            "scenario_files": {p.name: sha(p.read_bytes()) for p in sorted(scenario.iterdir()) if p.is_file()}}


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
