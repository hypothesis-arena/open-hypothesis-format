# Direction-check target binding

A direction check binds the complete scientific target and the evidence line's conditions to its input. Its projection format is `ohf-target-projection/1`. Canonical JSON is UTF-8 with sorted keys, no insignificant separators and unescaped Unicode. The pure API is `target_statement(card, line)`; `value_sha256(projection)` identifies its result. `checked_value` places that result in the direction input.

## Scientific input

The projection retains card and proposition identifiers, target kind and selected zone, complete target values, and scientific core statement, kind, scope, context, assumptions, explanandum and falsification conditions. Domain-profile conditions and available author/added counterparts are retained. Unrecorded conditions are named explicitly; absence does not establish unrestricted applicability.

An atom retains ordered root-to-target lineage, every scope/context override/operator, and transitive local requires/contradicts dependencies with their ancestors. A prediction retains its complete population, system, intervention, comparator/control, endpoint/measure, form, direction, threshold/equivalence bounds, horizon, age window, uncertainty, intercurrent events and other scientific members. Its derives-from atom lineage is included. Used entity definitions are bound in the target's own zone.

An alternative holds its literal claim or its typed local referent's complete projection and context. Reference chains use the same bounded resolver. Ambiguous, duplicate, missing, external or unsupported referents and cyclic parent/reference chains refuse rather than yielding a partial scientific target. A resolved referent is a namespace boundary: the surrounding alternative cannot resolve its entities again in another zone. Unrelated same-ID entities in another zone do not affect that referent.

The resolver permits at most 16 reference transitions and a shared budget of 64 target projections, including counterpart branches. These bounds do not prove scientific consistency, scope inheritance, implication or unit equivalence.

Metadata exclusion applies at known source-wrapper/record boundaries. Scientific logical members are retained even when their names resemble bookkeeping. In particular, `quote_withheld.value.paraphrase` is scientific relation input, whereas the source wrapper's annotation and access/assessment metadata are separate. A change to scientific conditions, local referents, relevant entities or the line's scientific values changes the direction input. Unrelated target records and transport metadata do not become scientific conditions.

## Ledger identity and active history

Ledger format `ohf-entailment-ledger/2` identifies the projection version. Each direction history entry records `target_projection` and `target_sha256`; its `value_sha256` covers the complete checked value, including the projection. All bindings must match current input. A low-level value/passage hash match alone does not admit a direction entry lacking its own projection binding.

The checker filters eligible history before taking the worst current verdict. A matching later result cannot hide a worse eligible result. Changed target conditions invalidate support even when an outer card/ledger envelope is refreshed. Source-passage, whole-card, proposition-version and release-envelope identities remain separate from the scientific target digest. A metadata revision can preserve that digest while needing a new explicit envelope and lineage.

Input serialization identifies supplied bytes; it does not attest that a remote checker received them. A producer must freeze checker-visible input, effective configuration and result linkage before merge. Build, stale detection, merge, carry, restore, validation and export must use the same selected encoding and eligibility contract. Digests cannot be stamped onto unbound results to create a check. Reproduction uses the exact declared tool and artifact pins; no frozen record is automatically regraded.

## Native renderer selection

The [native relational renderer specification](native-renderer-profile.md) shares the target projection while retaining its complete quotation, indirectness and term conditioning. Equal target digests do not imply equal full checked-value hashes. Its external selector and schema/binding conformance are explicit. The bare standard reader refuses the different native complete encodings; removing conditioning or converting hashes cannot discharge that refusal.

## Structural and accounting boundaries

For format 1.4, known model/HTTP/token counters have minimum 0. JSON Schema treats integral1.0 as an integer; negative, nonintegral and boolean known counters refuse. Token nulls stay null; required model/HTTP totals remain integers. Unknown history cannot be converted to zero. This shape constraint is not an accounting-completeness or resource-admission result.

Projection/ledger/schema checks establish structural input identity. They do not establish source authenticity, semantic support, scientific applicability, extraction completeness, whole-card acceptance or actual checker execution. Specification class/policy summary counts are generated by `tools/build_summary_counts.py`; its `--check` mode detects drift against catalogue/policy data.
