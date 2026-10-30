# Public Standard input profile

`manifest.json` selects `ohf-public-standard@1`. It maps physical public inputs to
logical consumer paths and pins every file by size and SHA-256. Selection is
explicit. A missing, changed or undeclared input refuses; the resolver never
loads an alternative catalogue.

The catalogue retains all 220 normative rows, including types, field classes,
profiles, mappings, applicability and version rules. Only illustrative values
and card examples differ. `normative-inventory.json` records the normative rows
and the source identity. Consumers can vendor the exact `field-catalogue.json`
bytes pinned by this manifest.

Use Python 3.12 and the repository's pinned `requirements.txt`. From the repository
root, check the mapping, generated reference and public input controls:

```sh
python tools/check_mapping.py --profile public/standard-1/manifest.json
python tools/build_field_reference.py --check --profile public/standard-1/manifest.json
python tools/check_spec_coverage.py --profile public/standard-1/manifest.json
python -m pytest -q tests/test_public_inputs.py tests/test_paired_native_profile.py tests/test_native_pair_public_api.py
```

The ordinary commands keep their default inputs. The manifest is check-only:
regenerate derived data and pins before sealing a new profile version, rather
than editing a selected view afterwards.

For a validator that expects a repository layout, construct a fresh local view:

```python
from pathlib import Path
from tools.public_inputs import InputProfile

inputs = InputProfile(Path.cwd(), "public/standard-1/manifest.json")
view = inputs.materialize(Path("new-public-view"))  # destination must not exist
```

The view contains the manifest's complete declared input set. Validator modules
are pinned copies. The companion implementation is separately derived: only
`REGISTRY_SHA256` in its `context.py` differs, and its implementation digest
includes those actual bytes. It accepts the public registry and refuses the
default registry. The original context and registry remain unchanged.

The renderer definition retains the same normative rules with new public input
dependency pins. Its selector names the resulting definition digest. This is a
public input identity, not the existing paired producer acceptance: existing
ledger, proof and association identities are not converted or reused.

`cards/toy-switch.json` and `cards/toy-counter.json` are invented software cards
for OHF 1.1 and 1.4. Their producer is
`examples/converters/public-fixture-builder-1.0.0/produce.py`; the converter pin
covers that complete rules directory. Their statements, source hashes and JSON
locators bind the retained authored sources. No source is fetched or checked.
The cards include invented atoms, a prediction and an evidence line to exercise
target, quotation, reference and ledger refusals. No entailment records are
produced: missing checks remain missing. The cards declare `not_refetchable`;
completeness remains uncomputed pending source-byte review. Their zero model/HTTP counters describe this local producer.

The separate `paired-public-contract.json` test fixture uses invented checkout
and recipe identities to test receipt validation. It is not producer evidence
for these cards. The pure `tools.native_pair_validation.Validator` consumes
explicit local Git snapshot queries and saved receipts. It has no CI dispatch,
authentication, fetch or report-writing orchestration.

Profile checks establish structure and identity. They do not evaluate source
truth or scientific support. The manifest does not choose a test-discovery or
publication policy; a filtered distribution still needs its own complete check.
