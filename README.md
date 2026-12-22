# Open Hypothesis Format

**OHF 2.1.0** is the current release. An OHF card records a biological
hypothesis, why it matters, the evidence for and against it, and the questions
it opens. People and models can contribute to the same card. Write Markdown
or work directly with JSON. Each block can identify its contributor and source.

## Why OHF

Hypotheses scattered across papers, preprints and model outputs can be hard
to compare. In OHF, a **hypothesis** is a claim about a living system that
goes beyond established knowledge at the time it is proposed and implies
observations that could count for or against it. A card states where the claim
applies and links each prediction and piece of evidence to the part it concerns.
Readers can then compare competing explanations and track which parts have
been tested as new results appear.

## Worked example · What do two codons mean in woodlice?

Explore a [Russian OHF card](examples/2.1/woodlice/woodlice.md) adapted from
[Genome Gazing 89](https://conjectures.claude.com/genome-gazing/89).
Compare three claims, follow 24 dataset links and read the
[editorial audit](examples/2.1/woodlice/REVIEW.md). The biology remains a conjecture.

OHF 2.1 adds an optional HTTP(S) `url` to each dataset item. Existing
[2.0 cards](SPEC-2.0.md) keep their original schema and digests.
Use Python with [these dependencies](requirements-2.0.txt) to run

```sh
python3 tools/ohf2.py validate examples/2.1/woodlice/woodlice.json --audit examples/2.1/woodlice/woodlice.audit.json
python3 tools/ohf2.py render examples/2.1/woodlice/woodlice.json --audit examples/2.1/woodlice/woodlice.audit.json -o woodlice.html
```

## Quick start

Save these two lines as `draft.md`.

```markdown
By: Mira Lane
Urban trees under night lighting shed leaves later at equal air temperatures.
```

With Python 3.11 or newer, run the following from the repository root.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-2.0.txt
.venv/bin/python tools/ohf2.py validate draft.md
.venv/bin/python tools/ohf2.py md2json draft.md -o draft.json
.venv/bin/python tools/ohf2.py json2md draft.json -o copy.md
.venv/bin/python tools/ohf2.py render examples/2.0/computational.json -o fibroblasts.html
```

The first check reports the draft's readiness and what publication requires.
Open `fibroblasts.html` to see an example with figures and an analysis of
public gene expression data.

- [Specification and migration guide](SPEC-2.1.md) · [Release notes](CHANGELOG-2.1.md)
- [Examples in Markdown and JSON](examples/2.0) · [Command-line tool](tools/ohf2.py)
- [Card schema](schema/2.1/ohf-2.1.schema.json) · [Biostasis profile](schema/2.1/profiles/biostasis.schema.json) · [Audit schema](schema/2.1/audit.schema.json)

## Previous versions

Use the tools for the format declared on each card. See the [OHF 1.x specification](spec/README.md),
[field reference](spec/fields.md), [1.5 release notes](CHANGELOG-1.5.md),
[earlier releases](CHANGELOG.md) and [1.x examples](examples/README.md).
The [1.5 schema](schema/hypothesis-1.5.schema.json) and
[earlier schema](schema/hypothesis-1.schema.json) describe the two-zone
representation. The [1.5 biostasis profile](spec/biostasis.md) describes
preservation studies. The [native renderer specification](spec/native-renderer-profile.md)
covers the 1.4 profile.

```sh
.venv/bin/python -m pip install -r requirements-1.5.txt
.venv/bin/python tools/validate_card.py examples/cards/biostasis-extended-liver-perfusion.json
```

| Card format | Schema validation | References | Gaps | Entailment ledger |
| --- | --- | --- | --- | --- |
| 1.0–1.4 | `tools/validate.py` | `tools/check_refs.py` | `tools/check_gaps.py` | `tools/check_ledger.py` |
| 1.5 | `tools/validate_card.py` | `tools/check_card_refs.py` | `tools/check_card_gaps.py` | `tools/check_card_ledger.py` |

The commands for 1.5 also accept earlier cards under their declared format. `tools/validate_card.py` picks the schema from the card format. Use `tools/validate.py --schema schema/hypothesis-1.5.schema.json card.json` to validate against that schema explicitly. Run the ledger command only when a card has an entailment ledger.

## Licensing

Each file is under one of two licences, assigned by path.

| Licence | Applies to |
| --- | --- |
| MIT, [`LICENSE`](LICENSE) | Code: [`tools/`](tools), [`tests/`](tests), [`schema/`](schema), [`.forgejo/`](.forgejo), [`.github/`](.github), `requirements.txt`, `pytest.ini`, `.gitignore` |
| CC BY 4.0, [`LICENSE-SPEC`](LICENSE-SPEC) | Specification: everything else, including this README, [`CHANGELOG.md`](CHANGELOG.md), [`spec/`](spec), [`vocabularies/`](vocabularies) and [`examples/`](examples) |

The JSON Schemas in `schema/` are validators and are under MIT with the code, although the specification describes them. The test fixtures in `tests/fixtures/` are under MIT with the tests. The field catalogue, mapping and policies in `spec/` are under CC BY 4.0 with the specification.

Attribution for the specification: "Open Hypothesis Format (OHF), Open Longevity".

Material from third parties is not relicensed. Passages that the example cards quote from published articles keep the licences of their sources, listed in [`examples/README.md`](examples/README.md). Quotations from sources with no established licence are not included: the card gives the source, its SHA-256 and a locator instead.
