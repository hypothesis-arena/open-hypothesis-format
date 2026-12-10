# OHF 1.5 changelog

## 1.5.0

- Add the optional [biostasis profile](spec/biostasis.md) for ex vivo preservation and perfusion. Include versioned terms, source-bound quantities, derivations, stage-linked time series, and comparison results.
- Validate cards with [`tools/validate_card.py`](tools/validate_card.py). It selects the schema from the card format. For explicit validation with the retained `tools/validate.py`, select format 1.5 with `--schema schema/hypothesis-1.5.schema.json`.
- Existing cards retain their format, pins and hashes. See [migration from 1.4.2](spec/migration-1.5.md) when adding the profile to a new card version.
- Known limits: specialised whole-organism tolerance measures, structural assessment criteria, gas mixture composition, timing of additives and arm lineage remain outside this release. Grouped gaps are planned for 1.5.x. OBD `level` and OHF `human_proximity` have different meanings.
