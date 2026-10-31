# Companion documents

An OHF companion is an explicitly selected document associated with exact card
bytes. It has its own versioned contract and policy. Card shape, the Gap enum,
completeness levels and the evidence-independence key keep their card meanings.
Validation checks structure and bindings; it does not assess scientific content.

## Selection and source context

The envelope id is `ohf-companion-envelope/1`, the JSON encoding id is
`ohf-companion-json/1`, and the limits id is `ohf-companion-limits/1`. The available
components are `ohf-applicability-coverage/1`, `ohf-execution-provenance/1`,
`ohf-quantity-annotation/1`, `ohf-data-dependence/1` and `ohf-research-contribution/1`, with policies `ohf-applicability-policy/1`,
`ohf-execution-provenance-policy/1`, `ohf-quantity-policy/1` and
`ohf-data-dependence-policy/1` and `ohf-research-contribution-policy/1` respectively.
A caller explicitly requests a profile. A missing requested component gives `REQUESTED_COMPANION_MISSING`; an unknown profile or
policy gives an unsupported-policy error. Input bytes remain available to their
caller when evaluation refuses.

[The context registry](companion-policies/context-4.json) selects OHF 1.4.2 from
the exact source snapshot named in its `commit` member. It lists the raw byte hashes and sizes
of the schema, catalogue, mapping, profiles, gap policy, logical types and validator
sources. These bytes are verified before use. A caller's hash label is insufficient.
The selected context is distinct from the card's declared minor version, an
explicit patch-release association, and the card's data version. A card retains
its own version rules. The context excludes CHANGELOG.

Validation-source documents occupy a separate authenticated namespace; the card
schema is not embedded in a companion or passed through its metadata node limit.
The checker accepts an explicitly supplied context directory whose bytes match the
registry. It performs no discovery of a newer context or policy.

## Envelope and typed bindings

The closed envelope members are `format`, `canonicalization`, `limits`,
`validation_context`, `artifacts`, `bindings` and `components`.

An artifact has `id`, `role`, `sha256`, `bytes`, `retention`, `reason`,
`declared_version` and `release`. Its role is card, declaration, history or source.
Retained artifacts require actual matching bytes. The card declaration is read
from those bytes; the patch release is the card's explicit
`added.by.standard_release.version`, or null when absent. Non-card artifacts
have null version and release. A reference-only declaration/history/source has
an explicit hash, size and reason, with an incomplete-retention result. Artifact
sizes are nonnegative integer tokens. The 1 MiB retained-byte cap applies to
retained objects; a reference-only file's declared length is outside that sum.
Unknown sizes require a separate supplied declaration rather than a fabricated
zero-byte artifact.

Each binding contains `id`, `artifact`, `kind`, `pointer`, `token_sha256`,
`logical_path`, `instance` and `slot`:

* `record` and `value` bind an actual RFC6901 pointer and its exact original JSON
  token bytes. The slot member is null. Wrapper records and their `/value` members
  have different addresses and token digests.
* `slot` binds an actual resolving parent, with `member`, `instance` and an
  explicit boolean `empty_parent` marker. It represents a missing logical member
  or a requirement retained when no list members exist. Its parent token is also
  bound. A wildcard path or missing leaf is never a fictitious resolving pointer.

The binding id hashes the complete typed descriptor excluding its id. Array
indices use canonical ASCII decimal notation. A numeric object key is an object
key, not an array index. Invalid selected containers remain explicit shape and
coverage errors; they do not eliminate obligations. Author and added records are
separate. Only a requirement whose policy mode is aggregate can collect actual
zone bindings into one obligation.

An address index can associate multiple components with a field, while each
component retains its own denominator. For example, a normalization annotation
at a prediction dose or horizon cannot supply a coverage disposition. Nominal
concentration is distinct from dose. A dependence descriptor's scope endpoint is
its own member, not a prediction endpoint. Domain/intervention selection is not
available through the present registry.

Every component explicitly supplies `id`, `profile`, `policy_id`, `policy_sha256`,
`binding_ids`, `provenance` and a profile-owned `payload`. Provenance references
use an artifact id and a nonblank selector. References record supplied assertions;
they do not authenticate source truth. Unclaimed, missing or duplicate bindings
and artifact bytes refuse.

## JSON, numeric identity and limits

JSON input uses strict UTF-8, unique object keys and finite values. Duplicate keys,
invalid UTF-8, lone surrogates and host-language floats refuse. The API accepts
wire bytes or lossless JSON values, including exact decimal values. Canonical
objects sort keys by Unicode scalar value, with no whitespace separators or
Unicode normalization. Ordinary Unicode, including U+2028/U+2029, supplementary
characters and `/`, stays literal UTF-8.

Canonical string output uses these byte sequences inside the quotes:

| Character | Hex bytes |
| --- | --- |
| quote | `5c 22` |
| backslash | `5c 5c` |
| backspace, tab, newline, form feed, carriage return | `5c 62`, `5c 74`, `5c 6e`, `5c 66`, `5c 72` |
| other U+0000..U+001F | lowercase `5c 75 30 30 xx xx`, the two hex digit bytes |

Thus a scalar newline is `22 5c 6e 22`, a scalar backslash is `22 5c 5c 22`, and
a scalar quote is `22 5c 22 22`.

Integer tokens retain integer kind, with at most 128 written digits. Decimal or
exponent tokens have at most 128 coefficient digits, written exponent magnitude
at most 100, and normalized scientific exponent in −100..100. Bounds are checked
before expansion. Canonical decimals have one leading digit, a decimal point,
the remaining coefficient without redundant trailing zeroes but with at least
one fractional zero, `e`, and an exponent without a plus sign or leading zeroes.
Decimal `1.0` and `1e0` emit `1.0e0`; integer `1` emits `1`. Decimal zero emits
`0.0e0` or `-0.0e0`, preserving its sign and kind. Accepted canonical output fits
the same input domain. Original spellings remain in retained artifacts.

Boolean, integer, decimal and string values have distinct canonical identities.
The selected card schema separately applies mathematical integer rules: an exact
integral card number such as 1.0 can satisfy an integer type. This does not change
its raw token binding or make a boolean a numeric value.

All companions share the following limits:

| Limit | Value |
| --- | --- |
| Input envelope bytes; canonical envelope bytes; report bytes | 1,048,576 each |
| Sum of distinct retained artifact bytes per envelope | 1,048,576 |
| Depth, root at zero | 32 |
| Visited nodes | 20,000 |
| Members per object or array | 1,000 |
| UTF-8 bytes per string or key | 65,536 |
| Artifact entries; components; bindings | 32; 16; 512 |

Every scalar, container and key occurrence counts as a node; keys and values are
at their parent depth plus one. Repeated references count at every occurrence;
cycles refuse. Input preflight precedes unbounded tree construction. Exact output
byte preflight includes escapes, keys and punctuation before serialization.
Retained files are deduplicated by verified actual identity, within one envelope.
Unrelated envelopes are not summed. Limit errors never drop rows or assertions.
Card artifacts must also fit the bounded JSON parser for pointer resolution; a
companion limit refusal does not alter a card's own validity result.

The selected context registry names its envelope schema by path, SHA-256 and byte length in `envelope_schema`. Use that exact schema with that context; the public input view selects its own context-bound derivative. The wire format remains `ohf-companion-envelope/1`.

## Applicability and coverage

[The selected policy](companion-policies/applicability-1.json) contains 16 catalogue
paths. Its supported selections are association+none, mechanism+none,
intervention_effect+none, and
intervention_effect+`ohf:intervention-pharmacology@1`, for card versions 1.1, 1.3
and 1.4. An unsupported selection remains unscorable, not empty coverage.

Seven common paths are core statement, kind, scope, context, explanandum, model
provenance and translation provenance. A mechanism adds its summary and each
step's subject, relation and object. An intervention effect adds each prediction's
endpoint and horizon. The pharmacology profile adds prediction agent and dose,
and aggregate harm. Descriptive claims acquire no mechanism requirement. The
remaining catalogue paths stay outside this bounded policy, not implicitly N/A.

Aggregate requirements collect supplied zone records once. Per-item requirements
bind each actual zone/index independently. When no members exist, one empty-parent
obligation remains for each selected logical requirement, across the zones.

Each obligation has exactly one supplied record: `requirement_id`, `path`,
`binding_sha256`, `state`, `reason`, `evidence`, `query_ids`, `inspection`,
`scope_ref`, `na_rule`, `assertion` and `upstream_ref`. The binding hash covers the
whole raw card, context, policy, path, instance and complete typed bindings. A new
header cannot carry old rows to changed inputs. Missing, extra, duplicated,
contradictory or stale records prevent complete documentation accounting.

The ten dispositions are present, unknown, unavailable, unprocessed,
processing_incomplete, searched_not_found, source_absence, converter_loss,
not_supplied and not_applicable. Present means structurally supplied, including
zero, false and nonblank literal unknown. A supplied value can still have an
invalid card type. Unavailable requires an access-limitation assertion; unprocessed
and partial processing require their corresponding processing assertions.
Searched_not_found requires bounded-search evidence and query ids; source_absence
requires a bounded inspected-source assertion. Converter_loss requires an
upstream reference plus a conversion-audit assertion.

Not_applicable requires an explicit selected rule and a populated non-root scope, with its
exclusions and independent review requirements shown separately. The two admitted
rules are a source assertion of human authorship with an author locator, and an
explicit no-translation assertion with the original language. Missing values or
exhausted budgets establish neither rule. Rationale assertions remain unverified.

The existing Gap dispositions are preserved with this explicit equivalence boundary:

| Companion disposition | Card Gap equivalent |
| --- | --- |
| present | None; a supplied field is not a Gap. |
| searched_not_found | Same-name equivalent only at the same bounded scope and instance. |
| not_supplied | Same-name equivalent at the same input or aggregate/instance. |
| not_applicable | Conditional not_applicable_scope for the two admitted scope rules. |
| unknown | None; unknown_source_scope is narrower. |
| unavailable | None; blocked/source_excluded need not mean inaccessible information. |
| unprocessed | None. |
| processing_incomplete | None; budget_exhausted alone does not give processing extent. |
| source_absence | None; distinct from a searched_not_found conclusion. |
| converter_loss | None; converter_error does not establish loss of an upstream value. |

Not_applicable_contract has no admitted rule in this subset. That disposition,
budget_exhausted, blocked, source_excluded, unknown_source_scope and converter_error
have no automatic mapping here. A wildcard gap cannot assert each new instance's
disposition. The checker provides no automatic importer or new Gap enum members.

The result separates structural shape, documentation coverage, source-verification
records, source-support acts, whole-card acceptance and operation. Legacy
accepted/comparable/full labels retain their structural/history meaning. Supplied
verification or acceptance records remain unverified; this checker admits zero
new support records or whole-card acceptances. Empty or counted entailment records
cannot change that result. Removing card gaps leaves companion obligations intact.

`operation` is mandatory and explicitly supplies `reported_status` and `reason`.
The statuses are complete, partial, unscorable, failed and not_started. There is
no constructor default. It is a supplied operation assertion, independent of
invalid shape, unscorable selection, coverage or retained source acts.

## Companion assessor's non-assessment

An optional `risk_of_bias_review` assertion with state `not_assessed` records only
that the named companion assessor did not perform a risk-of-bias assessment of the
bound added-zone evidence-line use, in its stated scope and time interval. The
record supplies `assessor`, role `companion_assessor`, `line_binding`, `scope`,
`interval`, `declaration_ref` and `operation_ref`. The line binding resolves one
actual evidence-line object. It has kind `record`, logical path
`evidence.lines[].risk_of_bias`, and an instance equal to its actual added-zone
line pointer. The line must exist; the procedural annotation does not require a
supplied card risk_of_bias value. Both references resolve retained JSON metadata.

The declaration explicitly states the named assessor's non-assessment. Its
assessor, scope and interval must match the assertion. The operation record has
the same members, activity `risk_of_bias_assessment` and boolean `performed:false`.
The interval is ordered strict RFC3339 start/end timestamps. These records are
supplied-unverified. They make no assertion about study authors' assessment and
do not supply, change or exempt the card's risk_of_bias field from passage support.
Exhausted search and justified N/A refuse as non-assessment assertion states.

## Research contribution

`ohf-research-contribution/1` is an optional, explicitly selected documentary
component, with policy `ohf-research-contribution-policy/1`. It associates an
original proposal or an addition with prior published results, an unresolved
question, a next test, a replication rationale and the knowledge each outcome
would add. It adds no card fields or ranking criterion. The first profile supports
cards declaring `1.4`, at most 32 contribution records and 32 known-result pairs
per record, under the common byte, node, depth, binding and retention limits.

The payload is `{records:[...]}`. Each closed record has `id`, `origin`,
`proposal_binding`, `known_results`, `question_binding`, `next_test_binding`,
`novelty_binding`, `positive_prediction_binding`, `negative_prediction_binding`
and `assertion_ref`. All binding members name existing common `record` bindings,
with a resolving pointer, exact token digest, logical member and `instance` equal
to that pointer. Indexed members must belong to real arrays, not numeric-keyed
objects. Bindings within a record select the same immutable card. An unused or
extra component binding refuses.

| Contribution item | Existing OHF member reused |
| --- | --- |
| Proposal | `core.statement` |
| Published result and reference | `evidence.lines[].result_estimate` and `evidence.references[].identifier` |
| Unresolved question | `core.uncertainties[]`, selecting its `question` |
| Next test | `core.testability`, selecting its literal `cheapest_test` |
| Shared/new content and search association | `core.novelty_assessment` |
| Positive and negative outcome targets | `predictions[]` |

A proposal, question, test, novelty assessment and outcome prediction for
`origin:author_proposal` resolve in `/author/layers`. For `ai_addition` and
`other_addition`, they resolve in `/added/layers`. Known-result context may select
either zone but is labelled by its actual binding. The referenced retained
assertion also supplies the same origin and a named actor. A relabelled AI binding
cannot become author content. These checks preserve declared attribution; they
do not authenticate who wrote a supplied source.

`assertion_ref` resolves retained JSON declaration/source metadata, with exactly
`origin`, `actor`, `contribution_type`, `novelty_claim`,
`replication_justification` and `outcome_additions`. It stores only the new
contribution annotations; proposal, prior result, question and test text remain
in their existing card members. `contribution_type` is `published_result`,
`new_test` or `replication`. `known_results` is a list of distinct
`{result_binding,reference_binding}` pairs; the association is a supplied
citation declaration, not a check that the reference establishes the result.

A published result requires at least one such pair, `novelty_claim:not_new` and a
bound `known_result` assessment. Its `prior_claim_refs` must name the selected
result or reference members and it must not contain `new_content`. It is never
reported as a new discovery. A new test or replication also requires a question
and next-test binding. This profile supports literal cheapest tests; a referenced
cheapest test is explicitly unsupported, rather than silently dereferenced.

A replication requires `replication_justification` with nonblank `reason`,
`changed_conditions` and `prior_result_binding`, selecting one of the known
results. It records, for example, why a blinded repeat at another site would add
information. The other contribution types have null justification. A positive
or negative outcome has an explicit prediction binding and nonblank corresponding
`outcome_additions.positive` or `.negative` text. An unrecorded outcome has both
members null and is reported `not_supplied`; it is not zero information. Neither
outcome is an observed experimental result.

`novelty_claim` is a supplied interpretation (`unknown`, `not_new`, `novel`) of
the selected existing assessment, not a second copy of its shared/new content.
A `novel` assertion requires `new_test`, a bound `bounded_search` assessment with
`new_content`, and its existing `search_scope_ref` must resolve exactly one
retained JSON artifact. That record has `scope`, `as_of`, `queries`, `coverage`
and `limitation`; its date must match the assessment, and its coverage must be
`complete_within_scope` with at least one query. Coverage may instead be `partial`
or `unknown`, but neither can support the `novel` assertion. A bounded supplied
search is not exhaustive knowledge of all literature. The result is therefore
`asserted_novel_within_scope`, never verified novelty. A missing search or
assessment remains `unknown` when no novelty claim is made; requesting `novel`
without the required retained record refuses. A prediction's temporal
`epistemic_status:novel` supplies no novelty credit here.

Results retain separate contribution records, actual zones and bindings,
explicit unknowns, source-truth status `SUPPLIED_UNVERIFIED` and the unchanged
card-shape result. They admit no support or whole-card acceptance. The canonical
default checker, native renderer, card Gap meanings and completeness ladder are
unchanged. The common report binds this profile's source and policy identity;
previous saved reports must be explicitly re-associated, not carried by changing
only a header. The four `research-*.json` fixtures under
`tests/companions/fixtures` contain entirely invented card/declaration bytes for
a published result, a justified replication, missing coverage and two informative
outcomes.

## Reports, retention and export

`ohf-companion-report/1` binds the complete canonical envelope, selected context
and profile. `implementation_source` records the exact checker source-file hashes
separately from policy and artifact identities. Its report id hashes all other
report members. Verification compares
the recomputed complete report with type-sensitive canonical equality; a status
flag or refreshed header is insufficient. Changed card serialization, source
metadata, selection, scope, policy, operation or provenance invalidates reuse.

An export retains the exact envelope serialization, selected report, original
card bytes and every declaration/history/source artifact it claims to retain.
Reference-only provenance stays explicitly incomplete and unverified. A consumer
requiring full retention refuses an incomplete bundle. Existing raw results and
counter spellings remain unchanged. An opt-in new association requires retained
original bytes and newly supplied assertions; a renamed prototype header is not
a valid association.

`ohf-companion-export/1` enumerates exact files with SHA256 and lengths. Object
files have content-addressed relative names. Absolute paths, traversal, symlinks,
directories in place of files, duplicates and missing/extra files refuse. Every
required digest is checked. No file fetching or source checker invocation occurs.
Expected malformed, unsupported, limit and file-kind failures have a structured
code, address and detail; unexpected programming failures propagate.

For explicit inputs, use:

```sh
python tools/check_companions.py --require ohf-applicability-coverage/1 check envelope.json --artifact card=card.json --artifact declarations=declarations.json
python tools/check_companions.py --require ohf-applicability-coverage/1 pack envelope.json bundle --artifact card=card.json --artifact declarations=declarations.json
python tools/check_companions.py --require ohf-applicability-coverage/1 check-bundle bundle
```

The Python API is `Context.from_repo`, `codec.parse/loads/canonical/digest`,
`coverage.expected_requirements/empty_component/record_for`,
`api.evaluate/verify_report/source_bytes` and
`retention.export_bundle/import_bundle`. The JSON Schema checks envelope shape;
the opt-in checker additionally verifies limits, authenticated inputs, exact
policies, raw bindings, dispositions and complete retained-file inventories.
CLI exit 0 means that a diagnostic was produced; the result members give its
shape and coverage states. Exit 2 carries a structured refusal.

## Versioning

A wire or meaning change increments its contract id. A changed requirement,
unit or relationship policy gets a separately reviewed identity and digest.
Implementation patches record their own source identity. Capability selection
is the exact envelope/encoding/profile/policy tuple; there is no latest fallback.
Saved inputs, reports and their validation acts remain associated with their
original contracts. Introducing another companion does not reinterpret an old
card, old validation outcome or an existing renderer profile.


## Execution provenance

**Execution provenance companion.** `ohf-execution-provenance/1` binds supplied observations and immutable provenance to an exact card artifact and named execution. Units are logical_task, native_process, provider_generation, application_http, wire_attempt, input_token and output_token. A unit, whole-run or named-phase scope, availability, value, basis, reason and provenance are explicit. Known is an exact nonnegative integer count; partial is an observed lower bound; unknown has null with unavailable basis, reason and provenance. Omission is distinct from unknown. Count 1.0 is accepted only when exactly integral within 0..2**53−1; raw source literals remain retained.

Measured, declared, derived and unavailable are distinct bases. This profile permits only the declared partial whole-run lower bound copied from one earlier same-unit phase observation. It does not sum overlapping phases or convert units. A phase with six GET requests does not establish a historical whole-run total. Known totals cannot contradict inventoried attempts or distinct logical task ids in their scope. Retries/fallbacks retain same-task/same-unit lineage; failed and timed-out attempts remain activity. A complete four-unit attempt inventory does not establish a complete logical-task inventory.

Card budgets follow their explicitly selected [accounting rule](README.md#budget-accounting). A 1.4 card without the 1.4.1 accounting selector retains its model="none", model_calls=0 and null-token convention for production without a language model. With the 1.4.1 selector, null totals have the required per-field reasons, and the no-language-model token reason concerns the complete card-producing scope. Importing those scalars alone creates no measured-zero execution observation. They remain raw legacy references; an independent companion unknown observation is null, with its own unit/scope/reason/provenance. Unavailable required card call/request totals cannot be replaced with zero, and a companion cannot repair a card that fails its selected schema.

Portable observation validity, audited accounting completeness, run outcome and resource permission are separate results. The audited assertion profile requires measured known whole-run totals for every listed unit, a finalized run and complete asserted attempt inventory. A failed run may have complete accounting. Declared/partial/unknown or phase-only evidence does not become audited completeness. Assertions and measurement-source truth remain distinct. Continuations preserve previous artifacts, observations, provenance, raw fragments, attempts and old validation outcomes; same-scope refinement is unsupported until a separately versioned supersession rule is selected.

A complete asserted attempt inventory exactly matches known native_process, provider_generation, application_http and wire_attempt totals. Logical-task totals use only the distinct inventoried-id lower bound, deduplicating retries, units and overlapping phases. Retry/fallback links point to earlier same-task/same-unit attempts; dangling, cross-unit or cyclic links refuse. Raw counter fragments and exact old validation outcomes are retained unchanged.

### Execution wire and interface

The selected policy is `ohf-execution-provenance-policy/1` in
[execution-1.json](companion-policies/execution-1.json). An execution component
supplies exactly one `record` binding to the complete card object: pointer `""`,
logical path and instance `$card`. Its payload has `card_binding`, `run`,
`provenance`, `observations` and `raw_sources`. Provenance entries have a unique
`id`, registered `artifact` and explicit `selector`; observations and attempts
refer to those ids. Registry entries bind the actual retained bytes or explicitly
record reference-only provenance through the common retention rules.

A run supplies `id`, `phase_ids`, `outcome`, `attempt_coverage`,
`attestation_refs` and `attempts`. Observation scopes contain `run_id` and `phase`;
`"*"` denotes the whole run. Each unit/scope has at most one observation. The
closed payload shape is in the [envelope schema](../schema/companion-envelope-3.schema.json).
Semantic checks additionally enforce lineage, logical-task floors, compatible
phase totals and provenance references. Counts accept integer tokens and exact
integral decimal tokens. Normalization to an integer occurs only in the derived
observation count result; the shared envelope codec retains decimal kind, and
original card bytes and `counter_fragment` text remain unchanged.

Select `--require ohf-execution-provenance/1` with the existing companion CLI,
or pass that exact `required_profile` to `tools.companions.api.evaluate`.
`verify_report`, `source_bytes`, `pack` and `check-bundle` use the common binding
and retention contract. The execution result separates `structural_shape`,
`portable_observations`, `audited_accounting`, `run_outcome` and
`resource_admission`. A supplied provenance reference is not verified source
truth. Coverage and execution components may coexist without combining their
results or denominators.

`tools.companions.api.assert_execution_continuation` takes the previous and new
envelope bytes, their actual artifact-byte maps and one explicit validation
context. It validates both snapshots before checking append-only associations,
observations and history. A changed card serialization requires a new association;
existing scope observations cannot be refined or rewritten in place. Old proposal
headers are unsupported; migration constructs a new envelope from retained bytes.

Adding a profile changes the exact policy-registry and checker-source identity.
Reports made with an earlier registry remain historical reports and cannot be
carried by changing only their headers. The coverage policy and its 16-path
meaning are unchanged; the supplied fictional coverage fixture is explicitly
rebound and evaluated under the new registry.


## Quantity annotation

**Quantity annotation companion.** `ohf-quantity-annotation/1` annotates selected added-zone dose, nominal_concentration, horizon and confidence_interval source-text values through exact artifact/value bindings. Its six selected paths are the prediction/evidence intervention dose and nominal concentration, prediction horizon and evidence confidence interval. It retains original bytes/spelling, source wrapper, declared context, transformation provenance and any unverified target label. Source text and an existing numeric confidence-interval record are not interchangeable: the first admitted interval branch is a finite source-text range.

The closed case-sensitive table is g, kg, mg, ug, µg, μg, mcg, L, mL, s, min, h and d; factors are exact, with kg=1000g and d=86400s. A signed finite decimal point or finite `NUMBER to NUMBER` range has an explicit unit; supported dose dimensions are mass, mass/mass, mass/time and mass/mass/time, nominal concentration is mass/volume, and horizon is fixed time. An explicit positive denominator magnitude is retained. Unsupported, approximate, censored, compound, nonlinear, activity, molar or calendar expressions refuse rather than acquire an inferred conversion. Mass/mass remains typed; denominator kind and referent cannot be cancelled away.

Literal-value comparisons require declared equal substance, formulation, route, denominator kind/referent, time basis and quantity kind. Interval-bounds comparisons additionally require interval kind and actual boolean endpoint closures; uncertainty-summary comparisons additionally require uncertainty kind, level and method. Horizon also requires time_origin. Unknown context is unscorable. There is no default body mass, density, molecular weight, dosing schedule, uncertainty level or SD/SE transformation. The table grammar and these context populations are the selected bounded policy.

Binding, conversion, dimension, context and uncertainty remain five separate result channels, without aggregate PASS. Numeric relations are emitted only for the requested eligible purpose. Raw recovery returns exact retained bytes; arithmetic inversion returns the exact reduced rational and does not reconstruct source wording. Every changed artifact, pointer, policy, table, context or provenance requires a fresh association. Coefficients have at most128 digits/exponent magnitude100, reduced components at most512 digits; bounds are checked before expansion.

The closed unit table is:

| Spellings | Dimension/base | Exact factor |
| --- | --- | --- |
| g | mass/g | 1/1 |
| kg | mass/g | 1000/1 |
| mg | mass/g | 1/1000 |
| ug, µg, μg, mcg | mass/g | 1/1000000 each; raw spellings stay distinct |
| L | volume/L | 1/1 |
| mL | volume/L | 1/1000 |
| s | time/s | 1/1 |
| min | time/s | 60/1 |
| h | time/s | 3600/1 |
| d | time/s | 86400/1 |

A context member is either a declared value or explicit unknown/null; no hidden default is supplied. Endpoint closures are actual booleans. A unit without a non-time denominator requires declared denominator_kind=none and denominator_referent=none; a non-time denominator requires a non-none kind and referent. The unit family fixes quantity_kind: amount, dose_per_mass, dose_rate, dose_rate_per_mass, concentration or duration. A rate unit s/min/h/d requires per_second/per_minute/per_hour/per_day respectively, and horizon requires elapsed_duration plus time_origin. A confidence-interval comparison requires declared confidence_interval meaning; an uncertainty summary additionally matches its interval and uncertainty kinds. The uncertainty level is a supplied label, not an inferred probability. Exact unit arithmetic does not make differing time-basis or denominator declarations equal.

Grammar is signed finite decimal with optional exponent, ASCII space/tab, then a table unit with up to two slash denominators; each denominator is an optional positive decimal magnitude immediately followed by a table unit. A finite range has literal `to` with ASCII separators. No parentheses, internal unit whitespace, one-sided/censored bounds, approximation or implicit schedule is admitted. Kg, KG, l, ML, wk, mo, a, IU, %, mol and units outside the table refuse.

### Quantity wire and interface

The selected policy is `ohf-quantity-policy/1` in
[quantity-1.json](companion-policies/quantity-1.json). Its component payload has
`annotations` and `comparisons`. Each annotation has `id`, `value_binding`,
`context`, `provenance` and a nullable `declared_target_digest`. The binding kind
is `value`; its pointer resolves to the selected wrapper's `/value`, its logical
path is one of the six listed members, and its instance equals that pointer.
The full artifact digest also binds the wrapper and every other card byte.
Transformation provenance has a registered `artifact`, explicit `selector` and
`declared_by`. A source reference or target digest is retained as a supplied,
unverified label.

A comparison names `id`, `left`, `right` and one of `literal_value`,
`interval_bounds` or `uncertainty_summary`. Both ids resolve to annotations in
that component. The five channels remain inside each annotation/comparison.
Separate `structural_shape` results use the selected card schema; quantity
conversion does not repair an invalid card or create an admitted support record.

Select `--require ohf-quantity-annotation/1` with the companion CLI or the same
explicit profile in `tools.companions.api.evaluate`. Reports reference actual
retained artifacts through their byte hashes instead of embedding a second copy
of each whole card. Common `source_bytes`, `pack` and `check-bundle` verify and
recover the exact raw bytes. The arithmetic helpers in
`tools.companions.quantities` operate on explicit inputs; comparison and raw
recovery require the supplied artifact-byte map, keyed by raw digest. They do
not discover or fetch artifacts.

The shared codec preserves decimal token kind: `1.0`, `-0.0` and `1e-20`
canonicalize as `1.0e0`, `-0.0e0` and `1.0e-20`. These are deliberately different
from the earlier standalone prototype's host-float encoding. Earlier report
digests keep their historical identities. Migration constructs an actual value
binding under the selected policy/context and recomputes the report; changing a
header does not carry a report. The shared 32-depth, 20,000-node, 1,000-member,
65,536-byte-per-string and 1-MiB aggregate bounds apply, including to metadata;
no independent quantity serializer or wider string/depth domain is selected.
Registering this profile changes the exact context-registry and checker-source
identities. Existing coverage/execution policies and card/source bytes retain
their meanings; supplied fictional reports are explicitly rebound and evaluated
under the new registry.


## Data-use dependence

**Data-use dependence companion.** `ohf-data-dependence/1` binds each supplied data use to one actual added-zone evidence-line object in retained card bytes. Publication and data_unit are distinct entity roles; dataset, cohort and experiment are the data-unit kinds. Identity is (kind, namespace, identifier, version). Local labels, publication ids and data-use identities are not interchangeable. Unknown versions supply potential identity, never arbitrary matching or disjointness. Origin inventories are known, partial or unknown; a review or meta-analysis publication does not create another primary sample.

Supplied relations are same_unit, repeated_use, derived_from, overlap and disjoint. Symmetric application requires equal explicit version/population/unit/subset/window/endpoint scope and compatible known unit versions. Same-unit aliases remain within the same role/kind; publication aliases do not alias data units. Lineage is directed, with cycles refusing the descriptor; overlap and disjointness are not transitive. A shared ancestor is potential dependence, not an exact overlap measurement.

The ten statuses are shared_declared_unit, alias_shared, potential_same_unit_version_unknown, shared_ancestor_potential, declared_overlap_full, declared_overlap_partial, declared_overlap_unknown, declared_disjoint_scoped, conflicting and no_basis_unknown. Conflicts retain every assertion. Mixed or partial origins keep aggregate overlap unknown. Scoped disjointness requires complete cross-pair coverage; common origin with incomparable scope remains potential. Equal recognized legacy keys retain a dependence warning; different keys give no independence credit. No independent-evidence count, weight or effective sample size is produced.

All set/dictionary-derived output has a content-based total order; raw assertion arrays retain their supplied order. Saved diagnostics verify and recover the same bytes across fresh processes. Changes of artifact serialization, line index, identity, version, scope, provenance, relations or policy invalidate reuse. Provenance states who declared an assertion, when and from which immutable source reference; declaration and source verification remain separate.

Same-unit equivalence cycles are permitted; both the raw directed lineage and its known-scope alias-collapsed graph must be acyclic. Full versus partial overlap conflicts at the same scope; unknown extent is retained without contradicting a known extent. Mixed or unknown versions cannot clear dependency into disjointness. Derived output arrays use a total order on the canonical encodings of their complete semantic keys, with explicit tie keys; raw assertion arrays are not sorted.

### DOI identity and data-use wire

Namespace case variants of `doi`, including `DOI`, refuse. The exact namespace
`doi` case-folds identifier text for identity while retaining the supplied raw
spelling. Other namespaces retain exact identifiers. Namespace folding is not
selected. This rule belongs to the companion's entity identities; the card's
single-key independence check retains its existing rule.

The selected policy is `ohf-data-dependence-policy/1` in
[data-dependence-1.json](companion-policies/data-dependence-1.json). The component
payload has `descriptor`, `use_bindings` and `pairs`. The descriptor supplies
`contract`, local `version`, `policy_sha256`, `artifacts`, `entities`, `uses` and
`assertions`. Its artifact ids/digests must match actual retained card artifacts
in the common registry. Every use has exactly one common `record` binding to its
actual `/added/layers/evidence/lines/{i}` object, logical path `evidence.lines[]`
and instance equal to that pointer. Missing, extra, mismatched or duplicate use
bindings refuse. A pair supplies a unique `id` and two resolved use ids, `left`
and `right`.

Every entity, use and assertion retains the declared provenance fields. Its
`source_sha256` must reference a registered immutable artifact. Reference-only
provenance remains explicitly incomplete retention, never verified source truth.
The descriptor's local version, a publication version, a data-unit version and
the card's declared format are separate identities. `scope.endpoint` is an opaque
supplied scope label, not a resolving card path or an automatic endpoint match.
The closed wire shape is in the [envelope schema](../schema/companion-envelope-3.schema.json).

Select `--require ohf-data-dependence/1` in the common companion CLI or
`tools.companions.api.evaluate`. Diagnostics and actual card-schema shape are
separate component fields; no independent count, weight, score or acceptance is
produced. Common `verify_report`, `source_bytes`, `pack` and `check-bundle` bind
and recover exact retained bytes. The pure helpers in
`tools.companions.dependence` receive explicit descriptors and byte maps; raw
recovery requires the supplied map and re-verifies the diagnostic. Reports carry
artifact references rather than a second embedded copy of source cards.

The narrower semantic collection bounds remain 32 card artifacts, 128 uses,
256 entities, 512 assertions and lineage depth 32. All common metadata, string,
member, node and byte bounds apply as well: a collection at its individual upper
bound can still exceed the common 20,000-node cap and must refuse without
truncation. Retained-byte accounting uses distinct raw artifact digests. Registering
this capability changes the context-registry/checker-source identities. Existing
coverage, execution and quantity policies retain their meanings; supplied
fictional reports are explicitly rebound under the new registry. Earlier
prototype reports and digests remain historical and cannot be carried by changing
only their headers.
