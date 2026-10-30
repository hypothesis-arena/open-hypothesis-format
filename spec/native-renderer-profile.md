# Native relational renderer profile

This specification defines the explicitly selected profile `ohf-native-relational@1`, integer epoch 2, for format 1.4. The [definition](renderer-profiles/native-relational-3.json) fixes its supported roster, encodings, dependencies and refusal rules. The external selector contains exactly `id`, `epoch` and `definition_sha256`. Implementations and their conformance suites are maintained in the producer repository.

## Selection

The selector, frozen configuration and ledger binding require the exact profile id, integer epoch and canonical definition digest. Missing, extra, null, unknown or mismatched selection refuses. Consumers distinguish the integer epoch from boolean and floating representations: `true` and `2.0` cannot select epoch 2. The [selector schema](../schema/native-renderer-selector-1.schema.json) checks JSON Schema numeric and structural shape; exact consumer identity is an additional rule.

The definition pins the full card schema, target API and validator dependencies. The selector hashes the definition. Producer rules, input, output, proofs and ledger bindings identify their own artifacts. The definition does not hash its selector, consumer rules or fixture; commit/tag association is recorded separately.

## Supported shape

One caller-supplied local JATS document with the card-owned source/hash and native paragraph locators is supported. Quotations are exact document substrings. Additional documents, locator families and unsupported fields refuse.

Added core fields are statement, scope, kind and atoms. Atoms have plain IDs, statement, claim_type, modality and role. Predictions support ID, population, endpoint, direction, horizon and derives_from_atom_refs. Evidence supports ID, target_ref, quote, src, direction, indirectness, sample_size and endpoint_kind. Added mechanism, provenance and appendix are empty; profile.domain is exactly `["none"]`. The full card, including its author zone, passes the selected schema.

Each supported passage wrapper contributes a src item and a separate basis_quote item when present, according to the catalogue. Derive references and evidence targets are card conditions resolving to unambiguous supported added-zone records. They create no passage item. Missing, duplicate, foreign or unresolved IDs refuse.

## Checked values

Direction contains the complete target projection and evidence conditions plus line_quote. Indirectness has its own value, the same full target, quotation and other evidence conditions, including direction where present. Sample size is WITH_QUOTE: `{sample_size, line_quote}`. Endpoint kind is WITH_TERM: `{endpoint_kind, term, line_quote}`, with note when supplied.

Passage, target, card hash, selector/definition, producer rules and item roster have distinct identities. Changed conditions, passage, term/note, selector/epoch or roster invalidate reuse. A shared target digest cannot convert a complete-value hash. The bare standard reader refuses these four native complete encodings.

## Conformance

A selected consumer validates the full pinned schema with strict formats, supported shape, producer-rules identity, complete roster, card conditions and matching input/result/configuration/proof artifacts. It executes captured verified schema/validator/helper bytes with controlled dependency resolution. Unknown shapes, altered dependencies, missing proof, stale conditions and unbound current history refuse.

The producer freezes the roster and configuration before checking. Results bind that input. Merge, carry, restore, validation and export use the same encoding. History is retained; the worst eligible current full-value/projection/passage result survives later results. Removing a binding or relabeling a root cannot supply missing context.

Producer conformance tests use a full-schema-valid invented card and explicit selector, bound input/result data, merge, selected check, export and the same full validation entrypoint. Controls cover selector types and identity, source-loader changes, conditions, passages, terms, roster, card references, proofs, stale carry and worst/unbound history. Tests identify paired frozen standard and producer versions.

The standard repository supplies fictional serialization data and a labelled bare-reader negative. Selector/card shapes and identities must pass; the negative requires exactly four complete-value mismatches. An exception, unrelated error, invalid card or unexpected bare PASS fails that test.

Validation checks structure and bindings; it does not assess scientific content.
