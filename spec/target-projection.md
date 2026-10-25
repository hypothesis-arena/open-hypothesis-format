# Direction-check target binding

For cards declaring format 1.4, direction checks bind the complete target and evidence conditions through `ohf-target-projection/1`. Formats 1.2 and 1.3 use the target statement: an atom's statement; a prediction's population, endpoint and direction; a step's subject, relation and object; an alternative's claim; or the proposition's statement.

The pure API is `target_statement(card, line)`, selected by the card's format. Canonical JSON is UTF-8 with sorted keys, no insignificant separators and unescaped Unicode. For format 1.4, `checked_value` includes the projection and evidence conditions, and `value_sha256` identifies the complete value.

## Target conditions

The projection retains card and proposition identifiers, target kind and zone, complete target values, core statement, kind, scope, context, assumptions, explanandum, falsification conditions and domain-profile conditions. Available author/added counterparts are retained. Unrecorded conditions are named explicitly.

Atoms retain ordered root-to-target lineage, scope/context overrides, operators, and transitive local requires/contradicts dependencies with their ancestors. Predictions retain population, system, intervention, comparator/control, endpoint/measure, form, direction, thresholds, horizon, age window, uncertainty and intercurrent events. Their derives-from atom lineage is included. Used entity definitions are bound in the target's own zone.

An alternative holds its literal claim or its typed local referent's full projection and context. Ambiguous, duplicate, missing, external or unsupported references and cyclic parent/reference chains refuse. A resolved referent is a namespace boundary: the surrounding alternative uses its already resolved entities. The resolver permits at most 16 reference transitions and 64 target projections, including counterpart branches.

Metadata exclusion applies at known source-wrapper/record boundaries. Logical members are retained even when their names resemble bookkeeping. In particular, `quote_withheld.value.paraphrase` belongs to the relation input; the wrapper's annotation and access/assessment metadata are separate. Changes to relevant conditions, referents, entities or evidence values change the direction input.

## Ledger bindings

Format 1.4 uses `ohf-entailment-ledger/2` with a projection version on the ledger and `target_projection`/`target_sha256` on each direction history entry. `value_sha256` covers the complete checked value. Current input, target, passage and entry bindings must match. A missing or stale direction projection binding refuses.

The checker filters eligible history before selecting the worst current verdict. A later result cannot hide a worse eligible result. Target, passage, card hash, proposition version and release envelope have separate identities. A metadata revision can retain the target digest while requiring a new explicit envelope and lineage.

Producers freeze input, configuration and result linkage before merge. Build, stale detection, merge, carry, restore, validation and export use the same selected encoding and eligibility rules. Unbound results cannot acquire a check through refreshed hashes. Formats 1.2 and 1.3 retain their statement-based values, ledger entries and envelope rules.

## Native renderer

The [native relational renderer specification](native-renderer-profile.md) shares the projection while retaining quotation, indirectness and term conditioning. Equal target digests do not imply equal complete-value hashes. Its selector and conformance are explicit; the bare reader refuses the native complete encodings.

Validation checks structure and bindings; it does not assess scientific content.
