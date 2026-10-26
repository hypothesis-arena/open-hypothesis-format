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
