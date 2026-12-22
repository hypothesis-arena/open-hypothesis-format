"""Read, check and publish Open Hypothesis Format cards."""
import argparse
import base64
from datetime import date, datetime
import hashlib
from html import escape
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

import jsonschema
import yaml

SCHEMA = Path(__file__).resolve().parents[1] / "schema/2.0"
PRIMARY = {"claim": "statement", "prediction": "statement",
           "question": "question", "falsification": "condition"}


def unique(pairs):
    result = {}
    for key, value in pairs:
        if not isinstance(key, str) or key in result:
            raise ValueError(f"invalid or duplicate key: {key}")
        result[key] = value
    return result


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)


def dump(value):
    return json.dumps(value, ensure_ascii=False, allow_nan=False, indent=2) + "\n"


class Loader(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        return unique(self.construct_pairs(node, deep=True))


Loader.yaml_implicit_resolvers = {
    key: [(tag, pattern) for tag, pattern in rules if not tag.endswith(":timestamp")]
    for key, rules in yaml.SafeLoader.yaml_implicit_resolvers.items()
}


def metadata(text):
    fields = yaml.load(text, Loader)
    if not isinstance(fields, dict):
        raise ValueError("expected YAML mapping")
    return json.loads(dump(fields))


def as_yaml(value):
    # YAML normalizes non-ASCII line separators in plain and quoted strings.
    text = dump(value)
    unicode_ok = not any(c in text for c in ("\x85", "\u2028", "\u2029"))
    return yaml.safe_dump(value, sort_keys=False, allow_unicode=unicode_ok, width=92)


def draft(name, statement):
    return {"ohf": "2.0", "id": "draft", "version": 1, "status": "draft",
            "contributors": [{"id": "author", "type": "person", "name": name}],
            "blocks": [{"id": "claim", "kind": "claim",
                        "statement": statement, "markdown": statement}]}


def md2json(text):
    text = text.removesuffix("\n")
    lines = text.split("\n")
    if len(lines) == 2 and lines[0].startswith("By: "):
        return draft(lines[0][4:], lines[1])
    if not text.startswith("---\n"):
        raise ValueError("expected YAML front matter or two-line draft")
    front, sep, body = text[4:].partition("\n---\n")
    if not sep:
        raise ValueError("unclosed front matter")
    card = metadata(front)
    if "blocks" in card:
        raise ValueError("write blocks as sections")
    card["blocks"] = []
    sections = re.split(r"^## ", body, flags=re.M)
    if sections[0].strip():
        raise ValueError("text outside section")
    for section in sections[1:]:
        header, _, prose = section.partition("\n")
        kind, identifier = header.split()
        prose = prose.removeprefix("\n")
        fields = {}
        if prose.startswith("~~~yaml\n"):
            raw, sep, prose = prose[8:].partition("\n~~~\n")
            if not sep:
                raise ValueError(f"unclosed YAML in {identifier}")
            fields = metadata(raw)
            prose = prose.removeprefix("\n")
        if fields.keys() & {"id", "kind", "markdown"}:
            raise ValueError("duplicate section metadata")
        prose = re.sub(r"^\\(?=\\|## |~~~yaml)", "", prose.rstrip("\n"), flags=re.M)
        primary = PRIMARY.get(kind)
        if primary:
            fields.setdefault(primary, prose)
        card["blocks"].append(dict(id=identifier, kind=kind, markdown=prose, **fields))
    return card


def json2md(card):
    first = card["contributors"][0]
    name = first.get("name", "")
    claim = card["blocks"][0]["markdown"]
    if "\r" not in name and "\n" not in name + claim and card == draft(name, claim):
        return f"By: {name}\n{claim}\n"
    front = {k: v for k, v in card.items() if k != "blocks"}
    parts = ["---\n" + as_yaml(front) + "---"]
    for block in card["blocks"]:
        fields = block.copy()
        kind = fields.pop("kind")
        header = f"## {kind} {fields.pop('id')}"
        prose = fields.pop("markdown")
        primary = PRIMARY.get(kind)
        if primary and fields[primary] == prose:
            fields.pop(primary)
        if fields:
            header += "\n~~~yaml\n" + as_yaml(fields) + "~~~"
        parts.append(header + "\n\n" + re.sub(r"^(?=\\|## |~~~yaml)", r"\\", prose, flags=re.M))
    return "\n\n".join(parts) + "\n"


def load_card(path):
    if path.suffix == ".md":
        return md2json(path.read_text(encoding="utf-8"))
    return read_json(path)


def load_schema(version="2.1"):
    directory = SCHEMA.parent / version
    schema = read_json(directory / f"ohf-{version}.schema.json")
    profile = (directory / "profiles/biostasis.schema.json").read_text(encoding="utf-8")
    # Resolve the two local schema documents without network access.
    schema["$defs"]["studies"] = json.loads(profile.replace(f"../ohf-{version}.schema.json#", "#"))
    for variant in schema["$defs"]["block"]["oneOf"]:
        if "studies" in variant["properties"]:
            variant["properties"]["studies"] = {"$ref": "#/$defs/studies"}
    return schema


CARD = load_schema()
LEGACY_CARD = load_schema("2.0")
AUDIT = read_json(SCHEMA / "audit.schema.json")


def check_schema(value, schema):
    validator = jsonschema.Draft202012Validator(schema, format_checker=jsonschema.FormatChecker())
    error = next(validator.iter_errors(value), None)
    if error:
        if error.validator == "oneOf" and error.schema is schema.get("$defs", {}).get("block") and isinstance(error.instance, dict):
            for index, variant in enumerate(error.validator_value):
                if variant["properties"]["kind"]["const"] == error.instance.get("kind"):
                    error = next(e for e in error.context if e.schema_path[0] == index)
                    break
        raise ValueError(f"{error.json_path}: {error.message[:250]}")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def index(items, key="id"):
    return unique((item[key], item) for item in items)


def check_studies(studies):
    for study in index(studies).values():
        arms = index(study["arms"])
        for arm in arms.values():
            stages = index(arm["stages"])
            observations = list(index(arm.get("outcomes", [])).values())
            for series in arm.get("series", []):
                observations.extend(series["points"])
            for observation in observations:
                if "stage_ref" in observation:
                    require(observation["stage_ref"] in stages, "unknown stage in arm")
        for pair in index(study.get("comparisons", [])).values():
            refs = {pair["arm_ref"], pair["reference_arm_ref"]}
            require(len(refs) == 2 and refs <= arms.keys(), "invalid comparison arms")


def check_links(card):
    authors = index(card["contributors"])
    files = index(card.get("files", []), "path")
    blocks = index(card["blocks"])
    refs = {}
    for key, block in blocks.items():
        refs["#" + key] = block["kind"]
        for atom in index(block.get("atoms", [])).values():
            refs[f"#{key}/{atom['id']}"] = "atom"
        if block["kind"] == "references":
            for entry in index(block["items"], "key"):
                refs[f"#{key}/{entry}"] = "citation"
        if block["kind"] == "data":
            for item in block["items"]:
                if "url" in item:
                    parsed = urlsplit(item["url"])
                    require(parsed.hostname and parsed.port != 0, "invalid dataset URL")
            ids = {(item["scheme"], item["id"], item.get("version")) for item in block["items"]}
            require(len(ids) == len(block["items"]), "duplicate dataset")

    def resolve(ref, allowed=None):
        require(ref in refs and (not allowed or refs[ref] in allowed), f"invalid reference {ref}")

    def visit(value):
        if isinstance(value, dict):
            if "source" in value:
                resolve(value["source"]["ref"], {"citation", "data"})
            if "uncertainty" in value:
                error = value["uncertainty"]
                if "lower" in error:
                    require(error["lower"] <= error["upper"], "reversed uncertainty bounds")
            if "interval" in value:
                low, high = value["interval"]
                require(low <= high, "reversed interval")
            for child in value.values():
                visit(child)
        elif isinstance(value, list):
            for child in value:
                visit(child)

    visit(card)
    for gap in card.get("gaps", []):
        resolve(gap["target"])
    for item in card.get("related", []):
        if item["relation"] == "derived_from_question":
            require(re.fullmatch(r"[^#]+#[\w.-]+", item["ref"]), "expected card#question")
        require(not item["ref"].startswith("#"), "expected external card ID")
    for block in [card, *blocks.values()]:
        if "by" in block:
            require(block["by"] in authors, "unknown contributor " + block["by"])
    for block in blocks.values():
        kind = block["kind"]
        prose = block["markdown"]
        require("\r" not in prose and not prose.endswith("\n"), "use LF and omit final line break")
        for target in block.get("targets", []):
            allowed = {
                "validation": {"claim", "atom", "prediction"},
                "evidence": {"claim", "atom", "prediction", "alternative", "mechanism"},
                "falsification": {"claim", "atom", "prediction", "mechanism"},
            }.get(kind)
            resolve(target, allowed)
        for ref in block.get("sources", []):
            resolve(ref, {"citation", "data"})
        for ref in block.get("figures", []):
            resolve(ref, {"figure"})
        for ref in block.get("discriminated_by", []):
            resolve(ref, {"prediction", "validation", "evidence"})
        for ref in block.get("generated_from", []):
            resolve(ref)
        if kind == "question":
            require(all(not ref.startswith("#") for ref in block.get("spawned", [])),
                    "expected spawned card IDs")
        if kind == "figure":
            require(block["file"] in files, "unlisted figure file")
            source = block.get("source", card.get("source"))
            data = any(refs[r] == "data" for r in block.get("generated_from", []))
            require(block["figure_kind"] != "data_plot" or source or data,
                    "data_plot requires data or source")
        if "analysis_ref" in block:
            ref = block["analysis_ref"]
            resolve(ref, {"evidence"})
            require("analysis" not in block and "analysis" in blocks[ref[1:]],
                    "analysis_ref must point directly to an inline analysis")
        if "analysis" in block:
            analysis = block["analysis"]
            for ref in analysis["data"]:
                resolve(ref, {"data"})
            if "code_ref" in analysis:
                resolve(analysis["code_ref"], {"data", "citation"})
        if "studies" in block:
            check_studies(block["studies"])


def digest(card):
    body = {k: v for k, v in card.items() if k != "content_sha256"}
    encoded = json.dumps(body, sort_keys=True, ensure_ascii=False, allow_nan=False,
                         separators=(",", ":")).encode()
    return hashlib.sha256(encoded).hexdigest()


def validate(card, root, update=False):
    check_schema(card, LEGACY_CARD if isinstance(card, dict) and card.get("ohf") == "2.0" else CARD)
    check_links(card)
    if "released_at" in card:
        require(re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})",
                             card["released_at"]), "invalid release timestamp")
        stamp = datetime.fromisoformat(card["released_at"].replace("Z", "+00:00"))
        require(stamp.tzinfo is not None, "release requires time zone")
    for block in card["blocks"]:
        if "date" in block:
            require(date.fromisoformat(block["date"]).isoformat() == block["date"], "invalid date")
    for item in card.get("files", []):
        name = item["path"]
        path = (root / name).resolve()
        require(path.is_relative_to(root.resolve()) and str(Path(name)) == name
                and ".." not in Path(name).parts and path.is_file(), f"invalid file {name}")
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        if update:
            item["sha256"] = actual
        require(item.get("sha256", actual) == actual, "file hash mismatch: " + name)
    actual = digest(card)
    if update:
        card["content_sha256"] = actual
    require(card.get("content_sha256", actual) == actual, "card hash mismatch")


def readiness(card, audit=None):
    if audit is not None:
        check_schema(audit, AUDIT)
        require(date.fromisoformat(audit["date"]).isoformat() == audit["date"], "invalid audit date")
        require(audit["card_sha256"] == digest(card), "audit hash mismatch")
    blocks = card["blocks"]
    kinds = {b["kind"] for b in blocks}
    evidence = [b for b in blocks if b["kind"] == "evidence"]
    missing = [k for k in ("title", "short", "abstract") if k not in card]
    missing.extend(k for k in ("significance", "references") if k not in kinds)
    if not any(b.get("sources") or b.get("source") or card.get("source") or b.get("analysis") or b.get("analysis_ref") for b in evidence):
        missing.append("sourced evidence")
    figures = {b["file"] for b in blocks if b["kind"] == "figure"}
    missing.extend("rights for " + f["path"] for f in card.get("files", [])
                   if f["path"] in figures and not f.get("rights"))
    if missing:
        return "draft", missing
    claims = [b for b in blocks if b["kind"] == "claim"]
    if len(claims) > 1 and not all(b.get("atoms") for b in claims):
        missing.append("atoms or single claim")
    if not any(b["kind"] == "prediction" and "endpoint" in b and "direction" in b for b in blocks):
        missing.append("prediction with endpoint and direction")
    if "falsification" not in kinds:
        missing.append("falsification")
    if not all(b.get("targets") for b in evidence):
        missing.append("evidence targets")
    if missing:
        return "publishable", missing
    if audit is None:
        return "comparable", ["audit for this digest"]
    if audit["result"] != "pass":
        return "comparable", ["passing audit"]
    return "audited", []


def unwrap(value):
    """Project the common source wrappers and measured quantities."""
    if isinstance(value, list):
        return [unwrap(item) for item in value]
    if not isinstance(value, dict):
        return value
    if "value" in value and ("src" in value or "locator" in value):
        return unwrap(value["value"])
    if set(value) == {"id"}:
        return value["id"]
    if "number" in value and "unit" in value:
        return {"value": value["number"], "unit": value["unit"]}
    result = {k: unwrap(v) for k, v in value.items()}
    if "estimate" in result or "bounds" in result:
        if "estimate" in result:
            quantity = result["estimate"]
        else:
            bounds = result["bounds"]
            low, high = bounds["lower"], bounds["upper"]
            require(low["unit"] == high["unit"], "mixed units in bounds")
            quantity = {"unit": low["unit"], "interval": [low["value"], high["value"]]}
        if "as_printed" in result:
            quantity["as_printed"] = result["as_printed"]
        if "uncertainty" in result:
            uncertainty = result["uncertainty"]
            for key in ("lower", "upper", "level", "amount"):
                if key in uncertainty:
                    part = uncertainty[key]
                    if key != "level":
                        require(part["unit"] == quantity["unit"], "mixed uncertainty units")
                    uncertainty[key] = part["value"]
            quantity["uncertainty"] = uncertainty
        return quantity
    if "perfusion" in result and isinstance(result["perfusion"], dict):
        perfusion = result["perfusion"]
        if "circuit" in perfusion:
            circuit = perfusion.pop("circuit")
            for key, entry in circuit.items():
                perfusion["filter" if key == "leukocyte_filter" else key] = str(entry)
        if isinstance(perfusion.get("device"), dict):
            perfusion["device"] = json.dumps(perfusion["device"], ensure_ascii=False)
        if isinstance(perfusion.get("access"), dict):
            perfusion["access"] = [json.dumps(perfusion["access"], ensure_ascii=False)]
    if "thermal" in result:
        result.update(result.pop("thermal"))
    if "quantity" in value and "summary_statistic" in value["quantity"]:
        result["summary_statistic"] = unwrap(value["quantity"]["summary_statistic"])
    return result


def plain(value):
    """Strip attribution wrappers without treating a biological ID as a scalar."""
    if isinstance(value, list):
        return [plain(item) for item in value]
    if isinstance(value, dict):
        if "value" in value and ("src" in value or "locator" in value):
            return plain(value["value"])
        return {key: plain(item) for key, item in value.items() if key != "src"}
    return value


def describe(value):
    if isinstance(value, list):
        return " · ".join(map(describe, value))
    if isinstance(value, dict):
        return "\n".join(f"{key.replace('_', ' ').capitalize()} — {describe(item)}"
                         for key, item in value.items() if item is not None)
    return str(value)


def details(record, keys):
    return describe({key: record[key] for key in keys if record.get(key) is not None})


def old_quantity(raw):
    """Keep ambiguous reports verbatim in prose. Only structure unambiguous amounts."""
    if isinstance(raw, dict):
        if "unit" in raw and ("number" in raw or "value" in raw or "interval" in raw):
            return unwrap(raw)
        raw = raw.get("reported", "")
    if not isinstance(raw, str):
        return None
    simple = re.fullmatch(r"(-?\d+(?:\.\d+)?)\s*(%|h|d|wk|mo|a|mg|g|1)", raw)
    if simple:
        return dict(value=float(simple[1]), unit=simple[2], as_printed=raw)
    percent = re.match(r"(?:a |an )?(\d+(?:\.\d+)?)(?:[–-](\d+(?:\.\d+)?))?% ", raw)
    if percent and raw.count("%") == 1:
        if percent[2]:
            if float(percent[1]) > float(percent[2]):
                return None
            return dict(interval=[float(percent[1]), float(percent[2])], unit="%", as_printed=raw)
        return dict(value=float(percent[1]), unit="%", as_printed=raw)
    return None


class Bibliography:
    def __init__(self, old):
        self.sources = old["added"].get("sources", {})
        self.lookup = read_json(Path(__file__).resolve().parent / "migration-2.0/pmc.json")
        self.items = {}
        self.urls = {}
        origin = old["author"]["source"]
        entry = {k: str(origin[k]) for k in ("citation", "doi", "pmid", "url") if origin.get(k)}
        if any(k in entry for k in ("doi", "pmid", "url")):
            self.items["work"] = dict(key="work", **entry)
            fetched = old["added"].get("source_verification", {}).get("fetched_from")
            for url in (fetched, entry.get("url")):
                if url:
                    self.urls[url] = "work"
        else:
            print("Skipped source without DOI, PMID or URL", file=sys.stderr)

    def link(self, url):
        if url in self.urls:
            return "#refs/" + self.urls[url]
        if not isinstance(url, str) or not re.match(r"https?://\S+$", url):
            return None
        entry = {"url": url}
        pmc = re.search(r"\bPMC\d+\b", url)
        pmid = re.search(r"(?:pubmed\.ncbi\.nlm\.nih\.gov/|db=pubmed&(?:[^&]+&)*id=)(\d+)", url)
        if pmc:
            entry.update(self.lookup.get(pmc[0], {}))
        elif pmid:
            entry["pmid"] = pmid[1]
        elif "doi.org/" in url:
            entry["doi"] = url.split("doi.org/", 1)[1]
        for key, previous in self.items.items():
            if any(field in entry and entry[field] == previous.get(field) for field in ("doi", "pmid")):
                self.urls[url] = key
                return "#refs/" + key
        key = f"source{len(self.items) + 1}"
        citation = f"PMID {entry['pmid']}" if "pmid" in entry else url
        self.items[key] = dict(key=key, citation=citation, **entry)
        self.urls[url] = key
        return "#refs/" + key

    def attribute(self, block, *records):
        for raw in records:
            if not isinstance(raw, dict):
                continue
            item = self.sources.get(raw.get("src"), {})
            ref = self.link(item.get("source"))
            locator = item.get("locator") or raw.get("locator")
            if not ref and raw.get("locator") and "work" in self.items:
                ref = "#refs/work"
            if ref and locator:
                block["source"] = dict(ref=ref, locator=locator)
                return


def migrate_science(old, card, refs):
    blocks = card["blocks"]
    claim = blocks[0]
    targets = {"claim": "#claim", old["id"]: "#claim"}
    zones = [("author", old["author"]["layers"]), ("converter", old["added"]["layers"])]

    def add(kind, key, prose, owner, **extra):
        block = dict(kind=kind, id=key, markdown=prose.strip(), by=owner, **extra)
        blocks.append(block)
        return block

    def point(block, names):
        links = []
        for name in names:
            if name in targets:
                links.append(targets[name])
            else:
                print(f"{block['id']}: unresolved target {name}", file=sys.stderr)
        if links:
            block["targets"] = links

    atoms = {}
    predictions = {}
    for owner, layers in zones:
        core = plain(layers.get("core", {}))
        if core.get("scope"):
            claim["scope"] = describe(core["scope"])
        for field in ("context", "assumptions"):
            for item in core.get(field, []):
                text = item.get("text", item) if isinstance(item, dict) else item
                claim.setdefault(field, []).append(describe(text))
        for atom in core.get("atoms", []):
            key = atom["id"]
            atoms.setdefault(key, {}).update(atom)
            targets[key] = "#claim/" + key
        for pred in layers.get("predictions", []):
            key = pred["id"]
            targets[key] = "#" + key
            if key not in predictions:
                predictions[key] = ({}, owner)
            predictions[key][0].update(pred)

    if atoms:
        claim["atoms"] = [dict(id=key, text=item["statement"], role=item.get("role", "unspecified"))
                          for key, item in atoms.items()]
        annotations = []
        for key, atom in atoms.items():
            facts = details(atom, ["claim_type", "modality", "requires", "contradicts", "triple"])
            if facts:
                annotations.append(key + "\n" + facts)
        if annotations:
            claim["markdown"] += "\n\n" + "\n\n".join(annotations)
    if any(field in old["added"]["layers"].get("core", {})
           for field in ("scope", "assumptions", "atoms", "context")):
        original = add("summary", "original", claim["statement"], "author",
                       heading="Source statement")
        if "source" in claim:
            original["source"] = claim["source"]
        claim["by"] = "converter"

    for owner, layers in zones:
        raw = layers.get("core", {})
        core = plain(raw)
        if "explanandum" in core:
            block = add("summary", owner + "-background", core["explanandum"], owner)
            refs.attribute(block, raw["explanandum"])
        significance = {}
        if core.get("explains"):
            significance["explains"] = [item["observation"] for item in core["explains"]]
        if core.get("reinterprets"):
            significance["reinterprets"] = [
                details(item, ["finding", "current_interpretation", "proposed_interpretation"])
                for item in core["reinterprets"]]
        if core.get("potential_benefit"):
            significance["benefit"] = describe(core["potential_benefit"])
        if significance:
            block = add("significance", owner + "-impact", describe(significance), owner, **significance)
            refs.attribute(block, raw.get("explains"), raw.get("reinterprets"), raw.get("potential_benefit"))
        mechanism = layers.get("mechanism", {})
        if mechanism:
            info = plain(mechanism)
            text = info.get("summary") or describe(info)
            block = add("mechanism", owner + "-mechanism", text, owner)
            for field, names in [("entities", ("entities", "molecular_targets")), ("steps", ("steps",))]:
                values = [describe(v) for name in names for v in info.get(name, [])]
                if values:
                    block[field] = values
            refs.attribute(block, mechanism.get("summary"))
        if core.get("falsification_condition"):
            condition = describe(core["falsification_condition"])
            block = add("falsification", owner + "-against", condition, owner,
                        condition=condition, targets=["#claim"])
            refs.attribute(block, raw["falsification_condition"])
        for field in ("alternative_explanations", "opens", "uncertainties"):
            group = raw.get(field, [])
            items = group.get("value", []) if isinstance(group, dict) else group
            for i, record in enumerate(items, 1):
                item = plain(record)
                key = item.get("id", f"{owner}-{field}-{i}")
                if field == "alternative_explanations":
                    rival = item["claim_or_ref"]
                    text = rival.get("text") or describe(rival)
                    reason = details(item, ["unresolved_reason", "shared_observations",
                                            "distinguishing_predictions"])
                    block = add("alternative", key, text + "\n\n" + reason, owner)
                    targets[key] = "#" + key
                else:
                    question = item.get("new_question") or item["question"]
                    block = add("question", key, question, owner, question=question)
                    for src, dest in [("why_not_askable_today", "rationale"), ("enabling_method", "approach")]:
                        if item.get(src):
                            block[dest] = describe(item[src])
                    point(block, item.get("atom_refs", []))
                refs.attribute(block, record, group)
        for field in ("testability", "first_proposed", "novelty_assessment", "base_rate"):
            if core.get(field):
                add("summary", owner + "-" + field, describe(core[field]), owner,
                    heading=field.replace("_", " ").capitalize())
        profile = {k: plain(v) for k, v in layers.get("profile", {}).items()
                   if k not in ("domain", "biostasis")}
        if profile:
            add("summary", owner + "-context", describe(profile), owner, heading="Domain context")

    for key, (raw, owner) in predictions.items():
        pred = plain(raw)
        fields = {k: describe(pred[k]) for k in ("endpoint", "direction", "epistemic_status") if pred.get(k)}
        statement = pred.get("statement") or details(pred, ["endpoint", "direction"]) or describe(pred)
        context = details(pred, ["system", "population", "intervention", "comparator",
                                 "form", "threshold", "horizon", "known_result_ref", "resolution"])
        block = add("prediction", key, statement + "\n\n" + context, owner, statement=statement, **fields)
        for field in ("threshold", "horizon"):
            quantity = old_quantity(pred.get(field))
            if quantity:
                block[field] = quantity
        point(block, pred.get("derives_from_atom_refs", []))
        refs.attribute(block, raw.get("endpoint"), raw.get("direction"))

    for owner, layers in zones:
        for raw in layers.get("evidence", {}).get("lines", []):
            line = plain(raw)
            direction = {"disputes": "contradicts", "neutral": "context"}.get(line["direction"], line["direction"])
            withheld = line.get("quote_withheld", {})
            finding = line.get("quote") or withheld.get("paraphrase")
            if not finding:
                finding = details(line, ["result_estimate", "study_type", "study_system"]) or line["id"]
            report = details(line, ["result_estimate", "study_type", "study_system", "sample_size",
                                    "system", "intervention", "sample", "independence_group", "argument_kind",
                                    "human_proximity", "endpoint_kind", "multi_site_program",
                                    "statistical_procedure", "confidence_interval"])
            heading = finding.split(". ")[0].replace("\n", " ")
            block = add("evidence", line["id"], finding + "\n\n" + report, owner,
                        heading=heading, direction=direction)
            if line.get("target_ref"):
                point(block, [line["target_ref"]])
            estimate = old_quantity(line.get("result_estimate"))
            if estimate:
                block["estimate"] = estimate
            limits = details(line, ["indirectness", "risk_of_bias", "replication"])
            if limits:
                block["limitations"] = limits
            records = [raw, *raw.get("items", []), raw.get("direction")]
            refs.attribute(block, *records)
            links = []
            for item in records:
                if isinstance(item, dict):
                    url = refs.sources.get(item.get("src"), {}).get("source")
                    link = refs.link(url)
                    if link and link not in links:
                        links.append(link)
            if "source" in block and block["source"]["ref"] not in links:
                links.append(block["source"]["ref"])
            if not links and owner == "author" and "work" in refs.items:
                links.append("#refs/work")
            if links:
                block["sources"] = links
            else:
                print(f"{line['id']}: no source identifier", file=sys.stderr)


def from15(old):
    require(old["standard_version"].startswith("1."), "expected a 1.x card")
    author = old["author"]
    origin = author["source"]
    statement = author["layers"]["core"]["statement"]
    layers = old["added"]["layers"]
    name = plain(layers.get("provenance", {}).get("claim_author")) or origin["citation"]
    card = draft(name, statement["value"])
    card["id"] = old["id"]
    card["title"] = origin.get("title") or origin["citation"]
    card["short"] = " ".join(statement["value"].split()[:8])
    card["abstract"] = statement["value"]
    generator = author.get("generator", {})
    converter = old["added"].get("by", {})
    if generator.get("model"):
        card["contributors"][0] = dict(id="author", type="model", model=generator["model"],
                                       version=generator.get("system_version") or "unspecified")
    if converter.get("model") and converter["model"] != "none":
        contributor = dict(id="converter", type="model", model=converter["model"], version="unspecified")
    else:
        contributor = dict(id="converter", type="organization", name=converter.get("converter", "Conversion team"))
    card["contributors"].append(contributor)
    blocks = card["blocks"]
    claim = blocks[0]
    refs = Bibliography(old)
    refs.attribute(claim, statement)
    migrate_science(old, card, refs)
    studies = layers.get("profile", {}).get("biostasis", {}).get("studies")
    if studies:
        try:
            profile = unwrap(studies)
            check_schema(profile, {**CARD["$defs"]["studies"], "$defs": CARD["$defs"]})
            check_studies(profile)
        except (ValueError, KeyError, TypeError) as error:
            print("Skipped incompatible studies:", error, file=sys.stderr)
        else:
            imported = dict(kind="profile:biostasis", id="preservation",
                            markdown="Reported study arms and measurements.", studies=profile)
            if "source" in claim:
                imported["source"] = dict(ref="#refs/work", locator="Study methods and results")
            imported["by"] = "converter"
            blocks.append(imported)
    if refs.items:
        blocks.append(dict(kind="references", id="refs", markdown=origin["citation"],
                           by="converter", items=list(refs.items.values())))
    print("Omitted history, audit, gaps, generation, budget, facets and source wrappers. "
          "Review generated titles, attribution, measurement units and narrative estimates.", file=sys.stderr)
    for zone in ("author", "added"):
        for layer, content in old[zone]["layers"].items():
            if content and layer not in {"core", "mechanism", "predictions", "evidence", "profile", "provenance"}:
                print(f"Review {zone}.{layer}: unmapped layer", file=sys.stderr)
            if layer == "evidence" and content.get("excluded"):
                print(f"Review {zone}.evidence.excluded: selection history omitted", file=sys.stderr)
    level, missing = readiness(card)
    if missing:
        print(level + " missing for next level: " + ", ".join(missing), file=sys.stderr)
    return card


ORDER = {"claim": "Hypothesis", "significance": "Why it matters", "figure": "Figures",
         "summary": "Summary", "mechanism": "Mechanism", "evidence": "Evidence",
         "alternative": "Alternatives", "prediction": "Predictions",
         "falsification": "What would count against it?", "question": "Open questions",
         "validation": "Checks", "related": "Related hypotheses",
         "references": "References", "data": "Data", "profile:biostasis": "Study details",
         "disclosure": "Disclosures"}


def prose_html(text):
    """Render a small inline subset. Keep other Markdown and raw HTML literal."""
    text = escape(text)
    text = re.sub(r"\*\*([^*\n]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", text)
    return "<p>" + text.replace("\n\n", "</p><p>") + "</p>"


def overview(card, audit):
    """Build a navigable map from explicit targets, without inferring support."""
    out = []
    labels = {}
    groups = {}
    for block in card["blocks"]:
        key = "#" + block["id"]
        labels[key] = block.get("heading") or block.get("statement") or block["id"]
        for atom in block.get("atoms", []):
            labels[key + "/" + atom["id"]] = atom["text"]
        for target in block.get("targets", []):
            groups.setdefault(target, []).append(block)

    def link(ref):
        return f'<a href="{escape(ref)}">{escape(labels.get(ref, ref))}</a>'

    if groups:
        out.append("<h2>Explore by target</h2>")
        for target, blocks in groups.items():
            out.append(f'<details><summary>{escape(labels.get(target, target))} ({len(blocks)})</summary>')
            out.append(link(target) + "<ul>")
            for block in blocks:
                direction = escape(block.get("direction", block.get("result", "")))
                out.append(f'<li>{escape(block["kind"])} · {link("#" + block["id"])} {direction}</li>')
            out.append("</ul></details>")
    if card.get("gaps"):
        out.append("<h2>Known gaps</h2>")
        for gap in card["gaps"]:
            out.append(f'<p>{link(gap["target"])} · {escape(gap["reason"])} · {escape(gap.get("note", ""))}</p>')
    if card.get("change") or audit:
        out.append("<h2>Revision and review</h2>")
        if card.get("change"):
            out.append("<p>" + escape(card["change"]["note"]) + "</p>")
        if audit:
            readiness(card, audit)
            for field in ("result", "date", "by", "checked", "details"):
                if field in audit:
                    out.append(f"<p>{field.title()} · {escape(audit[field])}</p>")
    return out


def render(card, root, audit=None):
    title = escape(card.get("title", card["id"]))
    people = {p["id"]: escape(p.get("name") or f"{p['model']} {p['version']}")
              for p in card["contributors"]}
    default = card.get("by", next(iter(people)))
    out = [f'<!doctype html><html lang="en"><meta charset="utf-8"><title>{title}</title>',
           '<meta name="viewport" content="width=device-width, initial-scale=1">',
           """<style>
body{max-width:48rem;margin:4rem auto;padding:0 5%;font:18px/1.6 Georgia,serif;color:#192f34}
h1{font-size:clamp(2rem,6vw,3rem);line-height:1.1}h2{border-top:1px solid #ccc;padding-top:1em}
small,summary,figcaption{font:15px/1.5 system-ui;color:#426560}summary{cursor:pointer}
body{overflow-wrap:anywhere}summary{cursor:pointer;padding:.5rem 0}article:target,p:target{outline:2px solid #59978b}
table{width:100%;table-layout:fixed;border-collapse:collapse;font:15px/1.5 system-ui}
td,th{padding:.35rem;text-align:left;border-bottom:1px solid #bbb}img{max-width:100%}article{margin-bottom:2em}p,pre{white-space:pre-wrap;overflow-wrap:anywhere}
a{color:#145c63}figure{margin:1em 0}pre{font-size:14px}
</style><main>""", f"<small>OHF {card['ohf']} · {card['status']} · v{card['version']}</small>",
           f"<h1>{title}</h1>", f"<p>{escape(card.get('abstract',''))}</p>"]
    out.extend(overview(card, audit))
    files = index(card.get("files", []), "path")
    for kind, label in ORDER.items():
        group = [b for b in card["blocks"] if b["kind"] == kind]
        if kind == "related" and card.get("related"):
            out.append(f"<h2>{label}</h2>")
            for link in card["related"]:
                ref = escape(link["ref"])
                if ref.startswith(("https://", "http://")):
                    ref = f'<a href="{ref}">{ref}</a>'
                out.append(f"<p>{escape(link['relation'])} · {ref}</p>")
        if not group:
            continue
        out.append(f"<h2>{label}</h2>")
        if kind == "evidence":
            directions = ["supports", "contradicts", "mixed", "context"]
            group.sort(key=lambda b: directions.index(b["direction"]))
        for b in group:
            out.append(f'<article id="{escape(b["id"])}">')
            if "heading" in b:
                out.append(f"<h3>{escape(b['heading'])}</h3>")
            for field in ("direction", "result", "date", "status"):
                if field in b:
                    out.append(f"<strong>{escape(b[field])}</strong> ")
            if kind == "figure":
                item = files[b["file"]]
                data = base64.b64encode((root / b["file"]).read_bytes()).decode()
                src = f"data:{escape(item['media_type'])};base64,{data}"
                out.append(f'<figure><img alt="{escape(b["alt"])}" src="{src}">'
                           f'<figcaption>{escape(b["caption"])} · '
                           f'{escape(item.get("rights", "Rights unspecified"))}</figcaption></figure>')
            primary = b.get(PRIMARY.get(kind))
            if primary and primary != b["markdown"]:
                out.append(f"<strong>{escape(primary)}</strong>")
            out.append(prose_html(b["markdown"]))
            for atom in b.get("atoms", []):
                out.append(f'<p id="{b["id"]}/{atom["id"]}">{atom["id"]} · {escape(atom["text"])}</p>')
            for field in ("scope", "endpoint", "rationale", "stakes", "approach", "limitations", "method", "preset_criteria"):
                if field in b:
                    out.append(f"<p>{field.title()} · {escape(b[field])}</p>")
            for field in ("threshold", "estimate", "horizon"):
                if field in b:
                    value = b[field]
                    number = value.get("value", value.get("interval"))
                    out.append(f'<p>{field.title()} · {escape(str(number))} {escape(value["unit"])}</p>')
            if kind == "references":
                for entry in b["items"]:
                    url = entry.get("url") or ("https://doi.org/" + entry["doi"] if "doi" in entry
                                              else "https://pubmed.ncbi.nlm.nih.gov/" + entry["pmid"])
                    out.append(f'<p id="{b["id"]}/{entry["key"]}"><a href="{escape(url)}">'
                               f'{escape(entry["citation"])}</a></p>')
            if kind == "data":
                out.append("<table><thead><tr><th>Scheme</th><th>Identifier</th><th>Description</th></tr></thead><tbody>")
                for entry in b["items"]:
                    label = escape(entry["id"])
                    if "url" in entry:
                        label = f'<a href="{escape(entry["url"])}">{label}</a>'
                    description = escape(entry.get("description", ""))
                    version = " · " + escape(entry["version"]) if "version" in entry else ""
                    out.append(f'<tr><td>{escape(entry["scheme"])}</td><td>{label}{version}</td><td>{description}</td></tr>')
                out.append("</tbody></table>")
            out.append(f"<small>{people[b.get('by', default)]}</small> ")
            refs = list(b.get("targets", []))
            for field in ("sources", "figures", "generated_from", "discriminated_by"):
                refs.extend(b.get(field, []))
            source = b.get("source", card.get("source"))
            if source:
                refs.append(source["ref"])
                out.append(f'<small>{escape(source["locator"])}</small> ')
            for ref in refs:
                out.append(f'<a href="{escape(ref)}">{escape(ref)}</a> ')
            if kind == "question" and b.get("spawned"):
                out.append("<p>Further hypotheses · " + escape(", ".join(b["spawned"])) + "</p>")
            detail = {k: v for k, v in b.items() if k != "markdown"}
            out.append(f"<details><summary>Record</summary><pre>{escape(dump(detail))}</pre></details></article>")
    out.extend(["<h2>Provenance</h2>", "<p>" + " · ".join(people.values()) + "</p>",
                "<pre>" + escape(dump({k: v for k, v in card.items() if k != "blocks"})) + "</pre>",
                "</main></html>"])
    return "\n".join(out) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["validate", "md2json", "json2md", "hash", "render", "from15"])
    parser.add_argument("input", type=Path)
    parser.add_argument("-o", "--output", type=Path)
    parser.add_argument("--audit", type=Path)
    args = parser.parse_args()
    path = args.input
    card = load_card(path)
    require(args.audit is None or args.command in ("validate", "render"), "--audit requires validate or render")
    if args.command == "from15":
        card = from15(card)
    validate(card, path.parent, update=args.command == "hash")
    if args.command == "validate":
        audit = read_json(args.audit) if args.audit else None
        level, missing = readiness(card, audit)
        output = level + ("\nMissing for next level: " + ", ".join(missing) if missing else "") + "\n"
        if audit is not None:
            output += "Audit result: " + audit["result"] + "\n"
    elif args.command == "render":
        output = render(card, path.parent, read_json(args.audit) if args.audit else None)
    elif args.command == "json2md":
        output = json2md(card)
    else:
        output = dump(card)
    if args.output:
        require(args.output.resolve() != path.resolve() or
                (args.command == "hash" and path.suffix in {".json", ".md"}),
                "only hash may update a card in place")
        if args.command == "hash" and args.output.suffix == ".md":
            output = json2md(card)
        args.output.write_text(output, encoding="utf-8")
    else:
        sys.stdout.write(output)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError, RecursionError, yaml.YAMLError) as exc:
        sys.exit(f"ohf2: {exc}")
