# Update from OHF 1.4.2 to 1.5.0

Continue to validate existing cards as their declared formats. Their card versions, vocabulary pins, hashes and ledgers remain valid.

To add biostasis data to a card, create a new card version with `standard_version` set to `1.5`. If you state `added.by.standard_release`, select `1.5.0`. This explicit release also selects the accounting and child-source forms inherited from 1.4.2. Select `ohf:biostasis@1` in the domain list, pin `ohf:profiles@3` and `ohf:biostasis@1`, and keep the author and added domain selections aligned when both are supplied. Apply the [biostasis profile](biostasis.md) to record the study data.

Recompute `content_hash` from the updated canonical card. Preserve the previous ledger and its envelope. In the new envelope, retain checks whose values, sources and scientific target projections still match. Check new or changed observations against their sources. Validate the updated card with `python tools/validate_card.py card.json`, then run reference, gap, hash and applicable ledger checks. If an existing integration calls the pinned `tools/validate.py`, pass `--schema schema/hypothesis-1.5.schema.json` for the updated card.
