# Native relational renderer profile

This specification defines the explicitly selected technical profile `ohf-native-relational@1`, integer epoch 2, for format 1.4. [The definition](renderer-profiles/native-relational-1.json) fixes its supported roster, encoding, schema/API dependencies and refusal contract. The external selector contains exactly `id`, `epoch` and `definition_sha256`; it adds no scientific-card field. Implementations and their full conformance suites belong to the producer repository, independently of the standard tools.

## Selection and identities

Selection requires the exact id, integer epoch and canonical definition digest in the selector, frozen checker configuration and ledger profile binding. Missing, extra, null, unknown or mismatched selection refuses. Consumers distinguish boolean and floating representations from the integer epoch; `true` and `2.0` cannot select epoch 2. The [selector schema](../schema/native-renderer-selector-1.schema.json) checks JSON Schema numeric/structural shape: its mathematical integer semantics alone do not attest this stricter consumer identity.

The definition pins the full card schema, pure target API and verified validator dependencies. The selector hashes the definition. Producer rules, input, output, protocol proofs and ledger bindings identify their own artifacts. Dependencies form an acyclic graph: the definition does not hash its selector, consumer rules or fixture; commit/tag association is external to source files. Schema/profile/producer identity is not inferred from a shared format label.

## Supported scientific shape

One caller-supplied local JATS document with exact card-owned source/hash and canonical native paragraph locators is supported. The consumer does not fetch documents for this contract. Quotations are exact document substrings. Additional documents, locator families and scientific shapes are unsupported.

Added core fields are statement, scope, kind and atoms. Atoms have plain IDs, statement, claim_type, modality and role. Predictions support ID, population, endpoint, direction, horizon and derives_from_atom_refs. Evidence supports ID, target_ref, quote, src, direction, indirectness, sample_size and endpoint_kind. Added mechanism, provenance and appendix are empty; profile.domain is exactly `["none"]`. The complete author zone still passes the full card schema. Unsupported members refuse, never disappear from the item roster.

Every supported sourced passage wrapper contributes a src item, plus a separate basis_quote item when present, according to the pinned catalogue. Derive references and evidence target references are card conditions: they must resolve unambiguously to supported added-zone records. They create no passage or entailment item. Missing, duplicate, foreign or unresolved IDs refuse.

## Complete checked values

Direction contains the complete normative target projection and evidence conditions plus the evidence line's `line_quote`. Indirectness has its own question: its `indirectness` value is bound to the same full target, quotation and other evidence conditions, including direction where present. Sample size is WITH_QUOTE: `{sample_size, line_quote}`. Endpoint kind is WITH_TERM: `{endpoint_kind, term, line_quote}`, with `note` when supplied. The exact data fixture shows these four complete encodings.

Source/passages, scientific target, whole-card envelope, selector/definition, producer rules and actual item roster have distinct identities. Changing conditions, a passage, term/note, selector/epoch or roster invalidates reuse. A matching target digest is insufficient to convert a complete-value hash. The standard's bare ledger reader is intentionally unsupported for these four native complete values.

## Required producer conformance

A selected consumer validates the entire pinned card schema with strict formats, exact supported shape, supplied producer-rules identity, complete item roster, current card conditions and matching immutable input/result/configuration/proof artifacts. It executes verified captured validator/schema/helper bytes through controlled dependency resolution, not an ambient package or executable cache. Trusted runtime dependencies are separately pinned. Unknown shapes, altered or missing proof, stale context, unsupported epochs and unbound current history refuse.

The producer freezes the actual item roster and configuration before an explicit synthetic or real checker route. Results bind that immutable input; merge, carry, restore, validation and export use the same encoding. A local proof of supplied bytes does not authenticate a remote checker. Conditional successful POSIX synchronization, filesystem/device behavior and caller-provided ancestors are stated by the implementation; no power-loss claim follows from schema conformance.

History is retained. The worst eligible current full-value/projection/passage result survives a later favourable result. Dropping an original binding cannot hide a worse matching result. Root relabeling, header refresh, rehashing or silently discarding unsupported history cannot supply missing context or execution evidence.

Conformance requires a fresh, full-schema-valid invented card with explicit selector; fake input/result binding; merge; selected check; export and the implementation's full validation entrypoint. It includes wrong/missing/typed selector, source-loader poisoning, condition/passage/term changes, roster/card-condition/proof, stale carry, worst-history and unbound-history controls on paired frozen standard/producer heads. The standard repository does not supply or run that implementation.

## Standard-tool conformance data

The fictional 1.4 fixture, selector and `native-ledger-negative.json` are serialization test data, not scientific evidence or an executed checker result. Standard tools validate selector/card shapes and identities. A labelled negative requires exactly four native complete-value mismatches from the bare reader; an exception, invalid card, unrelated error or unexpected bare PASS fails that test. This does not establish a selected producer's conformance.

A schema or binding result does not establish source truth, extraction adequacy, applicability/completeness, scientific support, whole-card acceptance, actual operation completion or accounting/resource admission. Counter nulls/unknowns and scientific domain-profile policies retain their own contracts.
