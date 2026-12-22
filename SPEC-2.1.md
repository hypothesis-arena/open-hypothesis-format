# Open Hypothesis Format 2.1

A card records a scientific claim, the reasoning behind it and what could change
the conclusion. Write a draft in a text editor. Add sources, figures and checks
as the work develops. People, organizations and models can contribute to the
same record.

## Versions

Use `ohf: '2.1'` for cards with dataset URLs. The reader also accepts
[2.0](SPEC-2.0.md) under its original schema. The two-line shorthand and
the 1.5 converter continue to produce 2.0 cards for compatibility. To
upgrade, set the version string to 2.1, recompute the digest and request
a fresh audit. Keep the prior card and its audit together.

## Start with two lines

```markdown
By: Mira Lane
Urban trees under night lighting shed leaves later at equal air temperatures.
```

This is the entire file [draft.md](examples/2.0/draft.md). Its JSON form is
[draft.json](examples/2.0/draft.json).

```json
{
  "ohf": "2.0",
  "id": "draft",
  "version": 1,
  "status": "draft",
  "contributors": [{"id": "author", "type": "person", "name": "Mira Lane"}],
  "blocks": [
    {
      "id": "claim",
      "kind": "claim",
      "statement": "Urban trees under night lighting shed leaves later at equal air temperatures.",
      "markdown": "Urban trees under night lighting shed leaves later at equal air temperatures."
    }
  ]
}
```

Give each draft a distinct ID before sharing it. A model can start with the
long form below. A person uses the same syntax with `type: person` and `name`.

```markdown
---
ohf: '2.1'
id: autumn
version: 1
status: draft
contributors:
  - {id: writer, type: model, model: Example, version: '1'}
---

## claim timing

Urban trees under night lighting shed leaves later at equal air temperatures.

## question spring
~~~yaml
targets: ['#timing']
stakes: A spring shift would suggest an effect across seasons.
~~~

Does the timing of bud break shift too?
```

## Commands

Use Python 3.11 or newer with PyYAML 6 and jsonschema 4.18 or newer.
The command line works offline. Run these commands from the repository root.

```sh
python3 -m pip install -r requirements-2.0.txt
python3 tools/ohf2.py validate examples/2.0/aging.md
python3 tools/ohf2.py md2json examples/2.0/draft.md -o draft.json
python3 tools/ohf2.py json2md draft.json -o draft.md
python3 tools/ohf2.py hash draft.json -o draft.json
python3 tools/ohf2.py render examples/2.0/computational.json -o fibroblasts.html
python3 -m unittest tests/test_ohf2.py
```

Output goes to stdout unless you give `-o`. Errors go to stderr with nonzero
exit status. An incomplete but valid draft passes. Files resolve relative to the
card, so keep associated files alongside converted cards. Only `hash` may
update its input in place. It emits JSON by default, Markdown for a .md output.
Run it after editing a card that already has digests. A fresh draft can omit them.

## Two forms of the same record

JSON is canonical. Use UTF-8, unique object keys, finite JSON numbers and
nonblank strings. Omit unused lists. Block order and all list orders matter.
The [core schema](schema/2.1/ohf-2.1.schema.json) uses JSON Schema 2020-12.
The CLI checks local references, files, dates, authorship, ranges and readiness
in addition to schema shape.

Markdown carries record fields in YAML front matter between lines of three
hyphens. The two-line draft is shorthand for the exact structure above.
Long-form sections use a fixed heading `## kind id`. Choose a stable local
identifier such as `timing`. Repeat kinds as needed. Place structured fields
in an optional `~~~yaml` fence immediately after the heading. End the fence
with `~~~` on its own line. Leave one blank line before the prose.
Use PyYAML safe scalar conventions. Quote numeric-looking IDs, versions
that are strings, words like "yes" and references starting with "#".
Dates without a time are ordinary ISO strings. Use string keys throughout.

Each section becomes one block. The heading supplies `kind` and `id`.
The prose supplies `markdown`. For claims and predictions it also supplies
`statement`, for questions `question`, for falsification `condition`.
Override these defaults in the fence to distinguish a short formal assertion
from its explanation. Other structured fields always come from YAML.

Use LF inside prose, with no trailing line break in the stored value. Blank
lines between sections are separators. Escape lines beginning with `## `,
`~~~yaml` or a backslash by prepending a backslash in the prose.
The serializer does this automatically. Converting preserves record values,
including structured fields and paragraph boundaries. YAML comments, key
layout, quotation style and separator spacing are presentation choices.

## Record

Required fields are `ohf` (string "2.1"), `id`, positive integer `version`,
`status`, `contributors` and ordered `blocks` containing at least one claim.
IDs start with an ASCII letter, digit or underscore and may also contain dots
and hyphens. Keep the ID when revising a card and increment the version.

- `status` is the publisher's summary. Choose `draft`, `conjecture`,
  `supported`, `refuted`, `mixed`, `superseded` or `withdrawn`.
  Use validation blocks to identify exactly what was tested.
- `change` holds a short `kind` and explanatory `note`.
  `released_at` is a timestamp with time zone, e.g. `2026-12-20T12:00:00Z`.
- `title` names the hypothesis. Aim for eight words or fewer in `short`
  and one to three sentences in `abstract`. These are writing guidelines.
  `topics` is a list of search terms.
- `contributors` lists unique IDs. A `person` or `organization` has a
  `name`. A `model` has a `model` name and a string `version`. Each has
  an `id` and a `type`. Record-level `by` defaults to the first contributor.
- `files`, `content_sha256`, `source`, `related` and `gaps` are optional.

### Attribution and links

Every block requires `id`, `kind` and readable `markdown`. Any block can add
`heading`, `by` and `source`. A block inherits the record's `by` and
`source` independently unless it supplies its own. Use a contributor ID
for `by`. Give a reviewer's new interpretation a separate block with that
reviewer's ID. Set a record-wide source only if it applies to all inherited
blocks. Each `source` has `ref`, `locator` and optionally a brief `quote`.

- `#timing` points to a block. `#timing/leaf` points to atom `leaf`
  in claim `timing`. `#refs/paper` points to a bibliography item by key.
  A source points to a bibliography item or data block.
- IDs are unique among blocks, atom IDs within each claim and reference
  keys within each bibliography. Use the same syntax for structured links
  everywhere. Profile-local IDs, filenames and contributor IDs are bare names.
- `related` contains objects with an external `ref` and `relation`.
  Choose `competes`, `extends`, `specializes`, `derived_from_question`,
  `supersedes`, `duplicates` or `related`. A derived card cites its
  parent question as `autumn#spring`. External links are not fetched.
- Omission means unassessed. A checked omission goes into `gaps` with local
  `target`, `reason` and optional `note` naming the missing detail.
  Reasons are `not_reported`, `searched_not_found` and `not_applicable`.

## Blocks

Fields below are optional unless described as required. Strings carry text.
Use lists of strings for terms, steps, remarks and local or external links.

| Kind | Required beyond the common fields | Additional fields |
| --- | --- | --- |
| claim | statement | scope, context[], assumptions[], atoms[] |
| significance | | explains[], reinterprets[], benefit |
| summary | | |
| mechanism | | entities[], steps[] |
| figure | file, figure_kind, caption, alt | targets[], panel, generated_from[] |
| evidence | heading, direction | targets[], sources[], analysis or analysis_ref, estimate, limitations |
| alternative | | discriminated_by[] |
| prediction | statement | endpoint, direction, threshold, horizon, epistemic_status, targets[] |
| falsification | condition | targets[] |
| question | question | rationale, stakes, approach, targets[], spawned[], status |
| validation | result, targets[], date, by | method, preset_criteria, figures[], limitations |
| references | items[] | |
| data | items[] | description |
| disclosure | | coi[], patents[], acknowledgments |
| profile:biostasis | studies[] | |

### Claim, significance and mechanism

Keep the central claim in one sentence when possible. State where it applies.
Each atom has an `id`, `text` and `role`, such as primary or mechanistic.
Create atoms when one part might receive support while another stays open.
Significance describes what would change if the claim holds. Specify the
observations it explains, earlier interpretations it revises and potential
benefit when known. A mechanism describes a proposed chain of events.

### Evidence and analysis

Make the heading a one-sentence finding. Choose `supports`, `contradicts`,
`mixed` or `context` for direction. Targets can be claims, atoms, mechanisms,
alternatives or predictions. Sources name bibliography items or data blocks.
An estimate is a Quantity. State limits on interpreting it in `limitations`.

An inline `analysis` requires one or more data block links in `data`, a
description of `inputs`, a `method` or `code_ref` (data or bibliography
item), `outputs` and a `plan` of `prespecified`, `exploratory` or
`post_hoc`. If multiple descriptions apply, explain the timing in the
method. To reuse an analysis, set `analysis_ref` to the evidence block
containing it. Shared inputs matter when judging independence.
See the [fibroblast RNA analysis](examples/2.0/computational.md).

### Predictions, alternatives and questions

State the expected observation in a prediction. Use an endpoint and a
direction such as "lower than control". Threshold and horizon are Quantities.
Use `novel` if stated before seeing the outcome, `retrodicted` if derived
for an already known result, or `accommodated` if adjusted to fit it.
Describe what would count against the claim in a falsification block.
Its targets can identify a claim, atom, mechanism or prediction.
An alternative may link to distinguishing predictions, evidence or checks
with `discriminated_by`.

A question can remain open without a predicted answer. Explain why it arises
in `rationale`, what an answer would change in `stakes` and how it could
be addressed in `approach`. Set status to `open` or `answered` when known.
Use `spawned` for external IDs of hypotheses it inspired.

### Validation

Supply a date in YYYY-MM-DD form, an explicit contributor ID, and a result
of `supported`, `refuted` or `inconclusive`. Link each check to claims, atoms
or predictions. Identify the person or model responsible for the recorded
check and cite any underlying study. Figures point to figure blocks.
Describe preset criteria only when known. The [partial check](examples/2.0/validation.md)
uses an independent published cohort to address one atom. The second remains
open. A second calculation on the discovery data belongs in evidence as a
sensitivity analysis. Checking independence requires scientific review.

### References and data

Bibliography items require a local `key`, readable `citation` and at least one
of `doi`, `pmid` or HTTP(S) `url`. Use strings for identifiers. An item can
include a short `summary`. Dataset items require `scheme` and `id` and may
include string `version`, `description` and `url`. Give separately referenced
datasets distinct data blocks.

Use `url` for a public catalogue or landing page. Use an absolute HTTP(S)
address with a lowercase scheme and a host. Omit credentials. Keep the
dataset name or context in `description`. The identifying tuple remains
`scheme`, `id`, `version`. Validation never fetches the address.

```yaml
items:
  - scheme: SRA
    id: ERR14151077
    url: https://www.ebi.ac.uk/ena/browser/view/ERR14151077
    description: Titanethes albus, whole-genome sequencing
```

Readers built against 2.0.0 reject this new key. For those readers, keep
links in a companion file, omit the key and set `ohf` to `"2.0"` before hashing.
A changed digest needs its own audit.

### Files and figures

List each file once with relative `path`, `media_type`, optional `sha256`
and `rights`. Use ASCII letters, numbers, underscores, dots, hyphens and
directory separators. Start with a letter, digit or underscore. Files must
exist under the card directory. Use a rights statement identifying permitted
use and attribution before publication.

A figure names that path in `file`. Describe the visual in `alt` and explain
it in `caption`. Choose `concept`, `mechanism`, `observation`, `data_plot`,
`prediction`, `comparison` or `adapted_from_source`. A data plot requires
a data block in `generated_from` or a source with locator. Link to the
illustrated blocks through `targets`. A figure alone supplies no evidence.

The HTML view embeds images, groups sections for reading, displays targets
and exposes structured details. It supports paragraphs and simple emphasis.
Other Markdown and raw HTML appear as text. JSON and Markdown preserve the
original ordering of blocks.

## Quantities and profiles

A Quantity requires a UCUM `unit` and either a number `value` or an ordered
two-number `interval`. For example, `{"interval":[1,100],"unit":"d"}`.
Use `1` for counts and dimensionless ratios. Optional fields are positive
integer `n`, original wording `as_printed`, `source` and `uncertainty`.
The latter has a `kind` and either `amount` or `lower` and `upper` in the
same unit. A confidence `level` uses percent. The tool checks the unit token
and bound ordering. Scientific validity and full UCUM interpretation require
domain review.

A profile uses a registered `profile:<name>` kind and a small schema for its
payload. The [biostasis schema](schema/2.1/profiles/biostasis.schema.json) describes
a list of studies. It imports the common Quantity. Other readers should
resolve both schema files relative to their containing files. The CLI
loads them locally and rejects unknown block kinds.

- Each study has an ID, arms and optional comparisons. Each arm has an ID,
  ordered stages, optional specimen, group size, model, series and outcomes.
- A stage has an ID and phase. Optional fields describe method, purpose,
  timing, temperature, rates, water state, solution and ischaemia intervals.
  Perfusion covers access, device, circuit, waveform, control, schedule,
  active duration, temperature, gas fractions and pressures, perfusate,
  volume, hematocrit, management and named additional measurements.
  Flow and pressure can identify site and role. Keep distinct units explicit.
- An outcome records an ID, measure and optional stage, assessment time,
  quantity, measured and event counts and event direction. Each series point
  carries a stage, time origin, elapsed time and quantity. A stage reference
  resolves within its arm. Each comparison identifies two distinct arms
  within the same study. See the [kidney study](examples/2.0/biostasis.md).

## Digests, audit and readiness

Hash file bytes with SHA-256, store lowercase hexadecimal digests in the file
entries, then compute `content_sha256` over the card without that single
top-level field. Use the UTF-8 encoding of Python's
`json.dumps(body, sort_keys=True, ensure_ascii=False, allow_nan=False, separators=(",", ":"))`
with no trailing newline. Supplied digests must match. Updating a digest
does not change the version number.

An independent [audit](schema/2.1/audit.schema.json) is a separate file such
as `aging.audit.json`. Provide `card_sha256`, `by` (auditor identity),
`date` (YYYY-MM-DD), `checked` (scope), `result` (`pass`, `fail` or
`inconclusive`) and optional `details`. Run
`python3 tools/ohf2.py validate examples/2.0/aging.json --audit aging.audit.json`.
A stale audit fails validation. The CLI reports the result. A failed or
inconclusive audit leaves a comparable card at that level.

Readiness is cumulative and computed on demand.

1. **draft** — a valid record with attribution and a claim.
2. **publishable** — title, short name, abstract, significance, bibliography,
   at least one sourced evidence block and rights for each figure. A linked
   analysis supplies data provenance.
3. **comparable** — one claim or atoms for each claim, a prediction with
   endpoint and direction, a falsification condition and targets for every
   evidence block.
4. **audited** — an audit with result `pass` matching the current comparable card digest.

## Related formats

JSON Schema describes machine-readable constraints. YAML and Markdown provide
a text editing surface. UCUM supplies unit notation. DOI and PMID identify
sources. [Genome Gazing](https://conjectures.claude.com/genome-gazing) illustrates
publication of hypotheses with significance, figures and follow-up questions.
OHF adds typed links between assertions, predictions and observed checks.

## Migration

`python3 tools/ohf2.py from15 input.json -o converted.json` reads an OHF 1.x card
with the OHF 1.5 source and layer conventions. It transfers claims, scope,
assumptions, atoms, significance, mechanisms, alternatives, questions,
predictions, falsification conditions, evidence and compatible studies.
When the converter annotated the claim, an attributed summary preserves
the original assertion separately. The citation supplies a provisional
title if the source lacks one. Check generated metadata before publication.

The offline [identifier table](tools/migration-2.0/pmc.json) maps PMC accessions in
the example corpus to DOI and PMID using Europe PMC records. Unknown URLs
are retained as links. Review any unresolved targets or missing sources
reported on stderr. A reported estimate or time that cannot be represented
as a single unambiguous Quantity stays in the block prose. The migration
keeps original wording where available. Review quotation rights before
redistributing the result.

The command reports missing readiness fields and omits the prior audit,
gaps, selection logs, generation metadata and identity history. The
[aging example](examples/2.0/aging.md) is a manually edited, focused extract.
