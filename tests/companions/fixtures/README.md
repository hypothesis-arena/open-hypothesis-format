# Invented companion fixture

`card.json` is entirely invented structural data. `declarations.json` contains
invented supply and non-assessment declarations, an operation record and an
invented old-result/raw-counter fragment. No study, source body or model result
is used.

`envelope.json` binds the exact two retained files. Its explicit operation status
is an invented supplied assertion. `report.json` records structural coverage with
three missing-value dispositions, zero admitted support records and zero admitted
whole-card acceptances. These files demonstrate serialization and retention.

From the repository root:

```sh
python tools/check_companions.py --require ohf-applicability-coverage/1 check tests/companions/fixtures/envelope.json --artifact card=tests/companions/fixtures/card.json --artifact declarations=tests/companions/fixtures/declarations.json
```

`size-inventory.json` lists metadata-only byte sizes at the selected released
source tree and the distinct retained files for each proposed layout. Public-card
content was not read for that inventory. Validation sources have their own
authenticated namespace. Unrelated envelopes are not summed.

The execution fixture reuses the same invented `card.json` bytes, with its own
`execution-declarations.json`, `execution-envelope.json` and
`execution-report.json`. `execution-cases.json` contains four additional invented
observation snapshots; the test factory makes explicit new card associations.
`execution-schema-controls.json` retains public historical budget schema
fragments and their full-schema SHA256 identities. It contains no historical
card or execution payload.

The `quantity-*` files contain an invented schema-valid 1.4 intervention-effect
card, an explicit declaration, a selected envelope and its recomputed report.
Its dose and nominal concentration stay different quantity families, so their
comparison emits no numeric relation. Raw bytes live once in retained artifacts;
quantity diagnostics contain exact byte references. Old coverage and execution
fixture reports are explicitly rebound to the expanded registry/checker source
identity, preserving their input card, declarations and policy meanings.

The `dependence-*` files retain the original invented two-conflict graph in the
common envelope, with explicit actual line bindings and registered invented
provenance. Its snapshot is deliberately partial software metadata, with its card
schema errors reported separately; it is not a scientific or whole-card example.
Raw assertions retain their supplied order. The report exposes both conflicts
and no independent-evidence count, weight, score or acceptance.

The four `research-*.json` files are invented self-contained envelope/artifact
examples: an already-published result, a justified replication, unknown search
coverage, and informative positive/negative outcomes. They contain no real paper
or source retrieval. Their selected card fields, origin and declaration bytes
are bound through the common envelope; example assertions are not scientific findings.
