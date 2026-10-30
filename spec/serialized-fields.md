# Serialized card field contracts

These normative entries give required member meanings, accepted forms and applicability. Read them with the [logical field reference](fields.md), [logical types](logical-types.md), [serialized mapping](mapping.md) and the [per-format rules](README.md). Concrete scientific members are in [scientific field contracts](serialized-scientific-fields.md); optional source-bound fields have [using-field entries](serialized-uses.md). [Reusable contracts](serialized-types.md) state a shared type or wrapper member once and link to its actual using fields. The [JSON contract index](serialized-field-contracts.json) retains every per-path fact and representation variant.

## Reading the contracts

A required member is supplied when its containing value exists as an object and its branch and conditions apply. A required child does not require an optional parent or an array element to exist. Array and map entries apply to supplied values; array cardinality is stated separately. Null or string alternatives do not acquire object-member requirements.

`if` tests a predicate; `then` applies on a match and `else` on a nonmatch. A presence test in `if` is not a positive requirement. `not` forbids its matching form; `dependentRequired` requires the named member when its trigger exists. `allOf` combines constraints, `anyOf` accepts at least one form and `oneOf` exactly one. Missing properties satisfy a property constraint unless a presence test also requires them.

For each concrete field, Formats names its availability, Containment follows required and optional parents to the card root, Requiredness names the selected forms and triggers, and Prohibitions names relevant refusals. Format clauses and representation rules also apply. A reusable entry delegates concrete applicability to its linked using fields; it does not make their optional records mandatory. Its local member requirements still follow the selected reusable form.

Locally named representation forms flatten nested choices. A form may refer to another named form or linked reusable type. Shared value wrappers use the logical type in the using-field entry; forms of different logical fields are not interchangeable. Conditions at `this record` concern the selected containing object; `$` is the card root. Index scopes `@parent` and `@ancestor` retain their relative meanings. Field keys using `layers` may apply in both zones; `[]` and `{}` denote supplied array and map values.

Coverage checks compare retained explanations, per-path properties and exact using-field links. Explanation sufficiency remains subject to review. Validation checks structure and bindings; it does not assess scientific content.

<a id="contract-2a9216171b9ca9cb"></a>

## Relation `between-card-relations`

Meaning: The detached relations artifact is the single authoritative store of typed edges between card versions. Card-local atom requires/contradicts links and the predicate of an atom triple have their own local roles; they do not create a second inter-card store. A pair brief repeats a relation and must follow the detached record when they disagree.

Representation: Use `ohf:hypothesis-relations@1` with its `edges` array, under [Relations and pair briefs](README.md#relations-and-pair-briefs). Each edge binds source and target card versions and their hashes, its type, basis, rationale, author and time. The hypothesis card has no top-level `relations` or `edges` member.

Applicability: Use the detached artifact when recording a relation between cards. Atom links and triple predicates remain inside their documented card fields; they are not an alternative serialization of the detached artifact.

<a id="contract-a1cc086c8485feef"></a>

## Type `type:card`

Meaning: Closed root record of one hypothesis card, separating card identity, proposition identity, source-author assertions, added values, search labels and pinned vocabularies.

Representation: A closed JSON object with required members `added`, `author`, `content_hash`, `facets`, `id`, `identity`, `schema`, `standard_version`, `version`, `vocabularies`. Its standard_version is one of `1.0`, `1.1`, `1.2`, `1.3`, `1.4`. Apply the per-format rules in [README](README.md); the index retains the exact root clauses.

Applicability: For `$`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object.
- Requiredness: This type supplies the representation at this path; `$` is the required card object.
- Prohibitions: None additional at this path.

<a id="contract-e3eafc1ddd96d269"></a>

## Field `record:$/added`

Meaning: Values supplied after the author statements, with their sources, gaps and production metadata kept separate from the author zone.

Representation: Use Form 1.
- Form 1: type "object"; members `at`, `budget`, `by`, `challenge_search`, `completeness`, `cutoff_date`, `gaps`, `integrity`, `layers`, `produced_by`, `source_verification`, `sources`; required `at`, `budget`, `by`, `completeness`, `cutoff_date`, `gaps`, `layers`, `produced_by`, `source_verification`, `sources`; additional properties forbidden.

Applicability: For `added`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object.
- Requiredness: `added` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-723449d62bbdb54c"></a>

## Field `record:$/author`

Meaning: Assertions attributed to the source author, with source locators and authorship provenance.

Representation: Use Form 1.
- Form 1: type "object"; members `generation`, `generator`, `layers`, `source`, `submitted_at`; required `generation`, `generator`, `layers`, `source`, `submitted_at`; additional properties forbidden.

Applicability: For `author`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object.
- Requiredness: `author` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-13a947bbb0403df8"></a>

## Field `record:$/content_hash`

Meaning: SHA-256 of the RFC 8785 canonical card with its content_hash member omitted.

Representation: Use Form 1.
- Form 1: type "string"; pattern `"^sha256:[0-9a-f]{64}(?![\\s\\S])"`.

Applicability: For `content_hash`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object.
- Requiredness: `content_hash` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-7bf4b22d4ec5d73b"></a>

## Field `record:$/facets`

Meaning: Whole-card search labels; these labels do not replace the sourced scientific fields.

Representation: Use Form 1.
- Form 1: type "object"; members `intervention_type`, `source_class`, `topic`; required `source_class`, `topic`; additional properties forbidden.

Applicability: For `facets`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object.
- Requiredness: `facets` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-fe348d119df24449"></a>

## Field `record:$/id`

Meaning: Identifier of this card, using the h_ namespace; proposition identity is recorded separately.

Representation: Use Form 1.
- Form 1: type "string"; pattern `"^h_[a-z0-9-]+(?![\\s\\S])"`.

Applicability: For `id`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object.
- Requiredness: `id` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-a1367499bded2510"></a>

## Field `record:$/identity`

Meaning: Proposition identity and version history, distinct from the identity of this particular card.

Representation: Use Form 1.
- Form 1: type "object"; members `duplicate_cluster_ref`, `lifecycle`, `proposition_id`, `representative_ref`, `retractions`, `supersedes`, `version`; required `lifecycle`, `proposition_id`, `version`; additional properties forbidden.

Applicability: For `identity`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object.
- Requiredness: `identity` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-9706244dc83f496c"></a>

## Field `record:$/schema`

Meaning: Identifier of the schema governing this serialized artifact.

Representation: Use Form 1.
- Form 1: const "ohf:hypothesis@1".

Applicability: For `schema`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object.
- Requiredness: `schema` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-e0c1796d9b22efb9"></a>

## Field `record:$/standard_version`

Meaning: Declared major/minor card format; it selects the version rules independently of the card revision.

Representation: Use Form 1.
- Form 1: enum ["1.0","1.1","1.2","1.3","1.4"].

Applicability: For `standard_version`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object.
- Requiredness: `standard_version` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-6c7298717cbc9aab"></a>

## Field `record:$/version`

Meaning: Positive integer revision of this card, independent of standard_version.

Representation: Use Form 1.
- Form 1: type "integer"; minimum `1`.

Applicability: For `version`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object.
- Requiredness: `version` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-1d4fc1c22d5f7b54"></a>

## Field `record:$/vocabularies`

Meaning: Map of the vocabulary identifiers and digests pinned by this card.

Representation: Use Form 1.
- Form 1: type "object"; members `hallmarks`, `heuristics`, `licence_refs`, `predicates`, `profiles`, `terms`; required `heuristics`, `profiles`; additional properties forbidden.

Applicability: For `vocabularies`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object.
- Requiredness: `vocabularies` is required in its containing object.
- Prohibitions: In formats `1.0–1.4`, at `vocabularies`, refuse [has `vocabularies.hallmarks`] when it is false that [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"ohf:aging@1"`; has JSON type `"array"` and has at least one item matching [equals `"ohf:aging@1"`]]]; In formats `1.0`, at `vocabularies`, refuse [has `vocabularies.terms`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`]; In formats `1.0–1.2`, at `vocabularies`, refuse [has `vocabularies.licence_refs`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`, `"1.2"`]; In formats `1.0`, `1.1`, at `vocabularies`, refuse [has `vocabularies.predicates`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`].

<a id="contract-f20a01f3619097a0"></a>

## Field `record:added.budget/http_requests`

Meaning: Declared HTTP-request total. Under the explicitly selected 1.4.1 accounting rule it covers the complete production of the card, including contributing steps and retries; an unavailable or partial total is null with its own reason, independently of model use.

Representation: Use Form 1.
- Form 1: type ["integer","null"].

Applicability: For `added.budget.http_requests`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.budget` is required in its containing object.
- Requiredness: `added.budget.http_requests` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-7d5d906b71aa9a4b"></a>

## Field `record:added.budget/input_tokens`

Meaning: Declared input-token total. The selected budget rule determines scope and null conventions; with explicit 1.4.1 accounting, null carries the applicable closed reason and does not mean zero.

Representation: Use Form 1.
- Form 1: anyOf [Form 2, Form 3].
- Form 2: type "integer".
- Form 3: type "null".

Applicability: For `added.budget.input_tokens`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.budget` is required in its containing object.
- Requiredness: `added.budget.input_tokens` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-e8d7199a618fbeec"></a>

## Field `record:added.budget/model_calls`

Meaning: Declared model-call total. Under the explicitly selected 1.4.1 accounting rule it covers the complete production of the card, including contributing steps and retries; an unavailable or partial total is null with its own reason, never a zero default.

Representation: Use Form 1.
- Form 1: type ["integer","null"].

Applicability: For `added.budget.model_calls`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.budget` is required in its containing object.
- Requiredness: `added.budget.model_calls` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-26ebba53dc876586"></a>

## Field `record:added.budget/output_tokens`

Meaning: Declared output-token total. The selected budget rule determines scope and null conventions; with explicit 1.4.1 accounting, null carries the applicable closed reason and does not mean zero.

Representation: Use Form 1.
- Form 1: anyOf [Form 2, Form 3].
- Form 2: type "integer".
- Form 3: type "null".

Applicability: For `added.budget.output_tokens`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.budget` is required in its containing object.
- Requiredness: `added.budget.output_tokens` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-f9aff805b8c8ee19"></a>

## Field `record:added.by.standard_release/version`

Meaning: Full release version of the standard named by the card, of the same minor format and known to the checking tool.

Representation: Use Form 1.
- Form 1: type "string"; pattern `"^(0|[1-9][0-9]*)\\.(0|[1-9][0-9]*)\\.(0|[1-9][0-9]*)(?![\\s\\S])"`.

Applicability: For `added.by.standard_release.version`:
- Formats: `1.3`, `1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.by` is required in its containing object; then `added.by.standard_release` is optional in its containing object.
- Requiredness: `added.by.standard_release.version` is required in its containing object.
- Prohibitions: In formats `1.0–1.2`, at `added.by`, refuse [has `added.by.standard_release`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`, `"1.2"`].

<a id="contract-4ff1c0e93c01d3d3"></a>

## Field `record:added.by/converter`

Meaning: Name of the tool or processing pass that wrote the added zone.

Representation: Use Form 1.
- Form 1: type "string".

Applicability: For `added.by.converter`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.by` is required in its containing object.
- Requiredness: `added.by.converter` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-f5a022381e01a5a7"></a>

## Field `record:added.by/converter_hash`

Meaning: SHA-256 identity of the rules under which the converter produced this card.

Representation: Use Form 1.
- Form 1: type "string"; pattern `"^sha256:[0-9a-f]{64}(?![\\s\\S])"`.

Applicability: For `added.by.converter_hash`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.by` is required in its containing object.
- Requiredness: `added.by.converter_hash` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-f8aada1f1a36ab4b"></a>

## Field `record:added.by/converter_version`

Meaning: Version identifier of that converter, distinct from the card format or card revision.

Representation: Use Form 1.
- Form 1: type "string".

Applicability: For `added.by.converter_version`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.by` is required in its containing object.
- Requiredness: `added.by.converter_version` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-16f7218dcfbe988a"></a>

## Field `record:added.by/model`

Meaning: Model used to write the added zone; the string none is used when no language model was used, as specified in README.

Representation: Use Form 1.
- Form 1: type "string".

Applicability: For `added.by.model`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.by` is required in its containing object.
- Requiredness: `added.by.model` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-12aef1a6b7df10ec"></a>

## Field `record:added.completeness/layers_present`

Meaning: Names of the scientific layers reported as present by the completeness declaration.

Representation: Use Form 1.
- Form 1: type "array"; items Form 2; uniqueItems `true`.
- Form 2: enum ["core","mechanism","predictions","evidence","provenance","profile","appendix"].

Applicability: For `added.completeness.layers_present`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.completeness` is required in its containing object.
- Requiredness: `added.completeness.layers_present` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-6ff7cfaad6608668"></a>

## Field `record:added.completeness/level`

Meaning: Assessment level or completeness level in the vocabulary of this particular record.

Representation: Use Form 1.
- Form 1: enum ["accepted","comparable","full"].

Applicability: For `added.completeness.level`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.completeness` is required in its containing object.
- Requiredness: `added.completeness.level` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-86b59a64cd68e444"></a>

## Field `record:added.completeness/missing_for_next`

Meaning: Conditions still missing for the next declared structural completeness level.

Representation: Use Form 1.
- Form 1: type "array"; items Form 2.
- Form 2: type "string".

Applicability: For `added.completeness.missing_for_next`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.completeness` is required in its containing object.
- Requiredness: `added.completeness.missing_for_next` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-e20ea1c1f0d70baa"></a>

## Field `record:added.integrity.entailment[].checker/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories.

Representation: Use Form 1.
- Form 1: const "tool".

Applicability: For `added.integrity.entailment[].checker.kind`:
- Formats: `1.2–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.integrity` is optional in its containing object; then `added.integrity.entailment` is required in its containing object; then `added.integrity.entailment[]` is each supplied array item; cardinality follows its array representation; then `added.integrity.entailment[].checker` is required in its containing object.
- Requiredness: `added.integrity.entailment[].checker.kind` is required in its containing object in formats `1.2–1.4` when [has `standard_version` and if `standard_version` is present, it is one of `"1.2"`, `"1.3"`, `"1.4"`]; in oneOf option 2 at `added.integrity.entailment[]`, which has `added.integrity.entailment[].resolved_against` and selects `added.integrity.entailment[].basis` that equals `"resolution"` and selects `added.integrity.entailment[].verdict` that is one of `"entails"`, `"no"`.
- Prohibitions: In formats `1.0`, `1.1`, at `added.integrity.entailment[].checker`, refuse [matches at least one of [has `added.integrity.entailment[].checker.kind`; has `added.integrity.entailment[].checker.tool_sha256`]] when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`].

<a id="contract-f143a9c0a16ffa38"></a>

## Field `record:added.integrity.entailment[].checker/name`

Meaning: Name identifying the pipeline, checker or data resource described by this record.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.integrity.entailment[].checker.name`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.integrity` is optional in its containing object; then `added.integrity.entailment` is required in its containing object; then `added.integrity.entailment[]` is each supplied array item; cardinality follows its array representation; then `added.integrity.entailment[].checker` is required in its containing object.
- Requiredness: `added.integrity.entailment[].checker.name` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-eabb4d25362e7e30"></a>

## Field `record:added.integrity.entailment[].checker/prompt_sha256`

Meaning: SHA-256 of the exact prompt used by the recorded model checker.

Representation: Use Form 1.
- Form 1: type "string"; pattern `"^sha256:[0-9a-f]{64}(?![\\s\\S])"`.

Applicability: For `added.integrity.entailment[].checker.prompt_sha256`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.integrity` is optional in its containing object; then `added.integrity.entailment` is required in its containing object; then `added.integrity.entailment[]` is each supplied array item; cardinality follows its array representation; then `added.integrity.entailment[].checker` is required in its containing object.
- Requiredness: `added.integrity.entailment[].checker.prompt_sha256` is required in its containing object in formats `1.0`, `1.1` when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`] OR formats `1.2–1.4` when [has `standard_version` and if `standard_version` is present, it is one of `"1.2"`, `"1.3"`, `"1.4"`]; in oneOf option 1 at `added.integrity.entailment[]`, which selects `added.integrity.entailment[].basis` that is one of `"src"`, `"basis_quote"`.
- Prohibitions: In formats `1.2–1.4`, at `added.integrity.entailment[].checker`, refuse [has `added.integrity.entailment[].checker.prompt_sha256`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.2"`, `"1.3"`, `"1.4"`]; in oneOf option 2 at `added.integrity.entailment[]`, which has `added.integrity.entailment[].resolved_against` and selects `added.integrity.entailment[].basis` that equals `"resolution"` and selects `added.integrity.entailment[].verdict` that is one of `"entails"`, `"no"`.

<a id="contract-23fe05504c7fd416"></a>

## Field `record:added.integrity.entailment[].checker/tool_sha256`

Meaning: Digest of the exact deterministic checker tool used for the recorded check.

Representation: Use Form 1.
- Form 1: type "string"; pattern `"^sha256:[0-9a-f]{64}(?![\\s\\S])"`.

Applicability: For `added.integrity.entailment[].checker.tool_sha256`:
- Formats: `1.2–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.integrity` is optional in its containing object; then `added.integrity.entailment` is required in its containing object; then `added.integrity.entailment[]` is each supplied array item; cardinality follows its array representation; then `added.integrity.entailment[].checker` is required in its containing object.
- Requiredness: `added.integrity.entailment[].checker.tool_sha256` is required in its containing object in formats `1.2–1.4` when [has `standard_version` and if `standard_version` is present, it is one of `"1.2"`, `"1.3"`, `"1.4"`]; in oneOf option 2 at `added.integrity.entailment[]`, which has `added.integrity.entailment[].resolved_against` and selects `added.integrity.entailment[].basis` that equals `"resolution"` and selects `added.integrity.entailment[].verdict` that is one of `"entails"`, `"no"`.
- Prohibitions: In formats `1.0`, `1.1`, at `added.integrity.entailment[].checker`, refuse [matches at least one of [has `added.integrity.entailment[].checker.kind`; has `added.integrity.entailment[].checker.tool_sha256`]] when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`]; In formats `1.2–1.4`, at `added.integrity.entailment[].checker`, refuse [has `added.integrity.entailment[].checker.tool_sha256`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.2"`, `"1.3"`, `"1.4"`]; in oneOf option 1 at `added.integrity.entailment[]`, which selects `added.integrity.entailment[].basis` that is one of `"src"`, `"basis_quote"`.

<a id="contract-2071ac0165bdbf68"></a>

## Field `record:added.integrity.entailment[].checker/version`

Meaning: Version of the particular referenced or producing record, distinct from the card-format version.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.integrity.entailment[].checker.version`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.integrity` is optional in its containing object; then `added.integrity.entailment` is required in its containing object; then `added.integrity.entailment[]` is each supplied array item; cardinality follows its array representation; then `added.integrity.entailment[].checker` is required in its containing object.
- Requiredness: `added.integrity.entailment[].checker.version` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-78f731d4a32c85ee"></a>

## Field `record:added.integrity.entailment[].resolved_against/key`

Meaning: Value looked up in the recorded external response; it is bound to the value being checked.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.integrity.entailment[].resolved_against.key`:
- Formats: `1.2–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.integrity` is optional in its containing object; then `added.integrity.entailment` is required in its containing object; then `added.integrity.entailment[]` is each supplied array item; cardinality follows its array representation; then `added.integrity.entailment[].resolved_against` is required in its containing object in formats `1.2–1.4` when [has `standard_version` and if `standard_version` is present, it is one of `"1.2"`, `"1.3"`, `"1.4"`]; in oneOf option 2 at `added.integrity.entailment[]`, which has `added.integrity.entailment[].resolved_against` and selects `added.integrity.entailment[].basis` that equals `"resolution"` and selects `added.integrity.entailment[].verdict` that is one of `"entails"`, `"no"`.
- Requiredness: `added.integrity.entailment[].resolved_against.key` is required in its containing object.
- Prohibitions: In formats `1.0`, `1.1`, at `added.integrity.entailment[]`, refuse [has `added.integrity.entailment[].resolved_against`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`]; In formats `1.2–1.4`, at `added.integrity.entailment[]`, refuse [has `added.integrity.entailment[].resolved_against`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.2"`, `"1.3"`, `"1.4"`]; in oneOf option 1 at `added.integrity.entailment[]`, which selects `added.integrity.entailment[].basis` that is one of `"src"`, `"basis_quote"`.

<a id="contract-bfc001c804d5996d"></a>

## Field `record:added.integrity.entailment[].resolved_against/response_sha256`

Meaning: SHA-256 of the retained external response used for this resolution check.

Representation: Use Form 1.
- Form 1: type "string"; pattern `"^sha256:[0-9a-f]{64}(?![\\s\\S])"`.

Applicability: For `added.integrity.entailment[].resolved_against.response_sha256`:
- Formats: `1.2–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.integrity` is optional in its containing object; then `added.integrity.entailment` is required in its containing object; then `added.integrity.entailment[]` is each supplied array item; cardinality follows its array representation; then `added.integrity.entailment[].resolved_against` is required in its containing object in formats `1.2–1.4` when [has `standard_version` and if `standard_version` is present, it is one of `"1.2"`, `"1.3"`, `"1.4"`]; in oneOf option 2 at `added.integrity.entailment[]`, which has `added.integrity.entailment[].resolved_against` and selects `added.integrity.entailment[].basis` that equals `"resolution"` and selects `added.integrity.entailment[].verdict` that is one of `"entails"`, `"no"`.
- Requiredness: `added.integrity.entailment[].resolved_against.response_sha256` is required in its containing object.
- Prohibitions: In formats `1.0`, `1.1`, at `added.integrity.entailment[]`, refuse [has `added.integrity.entailment[].resolved_against`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`]; In formats `1.2–1.4`, at `added.integrity.entailment[]`, refuse [has `added.integrity.entailment[].resolved_against`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.2"`, `"1.3"`, `"1.4"`]; in oneOf option 1 at `added.integrity.entailment[]`, which selects `added.integrity.entailment[].basis` that is one of `"src"`, `"basis_quote"`.

<a id="contract-f4ab96485518f26c"></a>

## Field `record:added.integrity.entailment[].resolved_against/source`

Meaning: Source record or citation from which the containing record obtains its information.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.integrity.entailment[].resolved_against.source`:
- Formats: `1.2–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.integrity` is optional in its containing object; then `added.integrity.entailment` is required in its containing object; then `added.integrity.entailment[]` is each supplied array item; cardinality follows its array representation; then `added.integrity.entailment[].resolved_against` is required in its containing object in formats `1.2–1.4` when [has `standard_version` and if `standard_version` is present, it is one of `"1.2"`, `"1.3"`, `"1.4"`]; in oneOf option 2 at `added.integrity.entailment[]`, which has `added.integrity.entailment[].resolved_against` and selects `added.integrity.entailment[].basis` that equals `"resolution"` and selects `added.integrity.entailment[].verdict` that is one of `"entails"`, `"no"`.
- Requiredness: `added.integrity.entailment[].resolved_against.source` is required in its containing object.
- Prohibitions: In formats `1.0`, `1.1`, at `added.integrity.entailment[]`, refuse [has `added.integrity.entailment[].resolved_against`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`]; In formats `1.2–1.4`, at `added.integrity.entailment[]`, refuse [has `added.integrity.entailment[].resolved_against`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.2"`, `"1.3"`, `"1.4"`]; in oneOf option 1 at `added.integrity.entailment[]`, which selects `added.integrity.entailment[].basis` that is one of `"src"`, `"basis_quote"`.

<a id="contract-5f08ee46a9ff9f22"></a>

## Field `record:added.integrity.entailment[]/basis`

Meaning: Ground on which this declaration is made; choose the stated basis rather than inventing support for an unknown fact.

Representation: Use Form 1.
- Form 1: enum ["src","basis_quote","resolution"].

Applicability: For `added.integrity.entailment[].basis`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.integrity` is optional in its containing object; then `added.integrity.entailment` is required in its containing object; then `added.integrity.entailment[]` is each supplied array item; cardinality follows its array representation.
- Requiredness: `added.integrity.entailment[].basis` is required in its containing object.
- Prohibitions: In formats `1.0`, `1.1`, at `added.integrity.entailment[].basis`, refuse [equals `"resolution"`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`].

<a id="contract-bceecb1d04c23011"></a>

## Field `record:added.integrity.entailment[]/checked_at`

Meaning: Time of the recorded check, distinct from source access and conversion time.

Representation: Use Form 1.
- Form 1: type "string"; format `"date-time"`.

Applicability: For `added.integrity.entailment[].checked_at`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.integrity` is optional in its containing object; then `added.integrity.entailment` is required in its containing object; then `added.integrity.entailment[]` is each supplied array item; cardinality follows its array representation.
- Requiredness: `added.integrity.entailment[].checked_at` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-f904f33a57b1b267"></a>

## Field `record:added.integrity.entailment[]/checker`

Meaning: The model or deterministic tool that checked this value, including its version and prompt or tool digest.

Representation: Use Form 1.
- Form 1: type "object"; members `kind`, `name`, `prompt_sha256`, `tool_sha256`, `version`; required `name`, `version`; `kind` is one of `"model"`, `"tool"`; additional properties forbidden.

Applicability: For `added.integrity.entailment[].checker`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.integrity` is optional in its containing object; then `added.integrity.entailment` is required in its containing object; then `added.integrity.entailment[]` is each supplied array item; cardinality follows its array representation.
- Requiredness: `added.integrity.entailment[].checker` is required in its containing object.
- Prohibitions: In formats `1.0`, `1.1`, at `added.integrity.entailment[].checker`, refuse [matches at least one of [has `added.integrity.entailment[].checker.kind`; has `added.integrity.entailment[].checker.tool_sha256`]] when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`]; In formats `1.2–1.4`, at `added.integrity.entailment[].checker`, refuse [has `added.integrity.entailment[].checker.prompt_sha256`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.2"`, `"1.3"`, `"1.4"`]; in oneOf option 2 at `added.integrity.entailment[]`, which has `added.integrity.entailment[].resolved_against` and selects `added.integrity.entailment[].basis` that equals `"resolution"` and selects `added.integrity.entailment[].verdict` that is one of `"entails"`, `"no"`; In formats `1.2–1.4`, at `added.integrity.entailment[].checker`, refuse [has `added.integrity.entailment[].checker.tool_sha256`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.2"`, `"1.3"`, `"1.4"`]; in oneOf option 1 at `added.integrity.entailment[]`, which selects `added.integrity.entailment[].basis` that is one of `"src"`, `"basis_quote"`.

<a id="contract-a8a3173e25b81226"></a>

## Field `record:added.integrity.entailment[]/pointer`

Meaning: JSON pointer to the particular value or artifact portion referenced by this record.

Representation: Use Form 1.
- Form 1: type "string"; pattern `"^/added/layers(?:/(?:[^~/]|~[01])*)+(?![\\s\\S])"`.

Applicability: For `added.integrity.entailment[].pointer`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.integrity` is optional in its containing object; then `added.integrity.entailment` is required in its containing object; then `added.integrity.entailment[]` is each supplied array item; cardinality follows its array representation.
- Requiredness: `added.integrity.entailment[].pointer` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-f572d030a85170a9"></a>

## Field `record:added.integrity.entailment[]/resolved_against`

Meaning: External response, digest and lookup key against which the resolution checker compared this value.

Representation: Use Form 1.
- Form 1: type "object"; members `key`, `response_sha256`, `source`; required `key`, `response_sha256`, `source`; additional properties forbidden.

Applicability: For `added.integrity.entailment[].resolved_against`:
- Formats: `1.2–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.integrity` is optional in its containing object; then `added.integrity.entailment` is required in its containing object; then `added.integrity.entailment[]` is each supplied array item; cardinality follows its array representation.
- Requiredness: `added.integrity.entailment[].resolved_against` is required in its containing object in formats `1.2–1.4` when [has `standard_version` and if `standard_version` is present, it is one of `"1.2"`, `"1.3"`, `"1.4"`]; in oneOf option 2 at `added.integrity.entailment[]`, which has `added.integrity.entailment[].resolved_against` and selects `added.integrity.entailment[].basis` that equals `"resolution"` and selects `added.integrity.entailment[].verdict` that is one of `"entails"`, `"no"`.
- Prohibitions: In formats `1.0`, `1.1`, at `added.integrity.entailment[]`, refuse [has `added.integrity.entailment[].resolved_against`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`]; In formats `1.2–1.4`, at `added.integrity.entailment[]`, refuse [has `added.integrity.entailment[].resolved_against`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.2"`, `"1.3"`, `"1.4"`]; in oneOf option 1 at `added.integrity.entailment[]`, which selects `added.integrity.entailment[].basis` that is one of `"src"`, `"basis_quote"`.

<a id="contract-a08d79f186143abe"></a>

## Field `record:added.integrity.entailment[]/verdict`

Meaning: Recorded result of the check: support, partial support or no support under the stated checking basis.

Representation: Use Form 1.
- Form 1: enum ["entails","partial","no"].

Applicability: For `added.integrity.entailment[].verdict`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.integrity` is optional in its containing object; then `added.integrity.entailment` is required in its containing object; then `added.integrity.entailment[]` is each supplied array item; cardinality follows its array representation.
- Requiredness: `added.integrity.entailment[].verdict` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-8a9bc0a5d7094d27"></a>

## Field `record:added.integrity/entailment`

Meaning: Records of checks of whether retained source passages or external records support added values.

Representation: Use Form 1.
- Form 1: type "array"; items Form 2; minItems `1`.
- Form 2: type "object"; members `basis`, `checked_at`, `checker`, `note`, `pointer`, `resolved_against`, `verdict`; required `basis`, `checked_at`, `checker`, `pointer`, `verdict`; `basis` is one of `"src"`, `"basis_quote"`, `"resolution"`; `verdict` is one of `"entails"`, `"partial"`, `"no"`; additional properties forbidden.

Applicability: For `added.integrity.entailment`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.integrity` is optional in its containing object.
- Requiredness: `added.integrity.entailment` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-7b980c7b5ea6a6f4"></a>

## Field `record:added.produced_by.pipeline/name`

Meaning: Name identifying the pipeline, checker or data resource described by this record.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.produced_by.pipeline.name`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.produced_by` is required in its containing object; then `added.produced_by.pipeline` is required in its containing object.
- Requiredness: `added.produced_by.pipeline.name` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-3204cf2bb3916d67"></a>

## Field `record:added.produced_by.pipeline/version`

Meaning: Version of the particular referenced or producing record, distinct from the card-format version.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.produced_by.pipeline.version`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.produced_by` is required in its containing object; then `added.produced_by.pipeline` is required in its containing object.
- Requiredness: `added.produced_by.pipeline.version` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-95574a4c9ab49709"></a>

## Field `record:added.produced_by/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories.

Representation: Use Form 1.
- Form 1: enum ["independent_pipeline","submitter","example_converter"].

Applicability: For `added.produced_by.kind`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.produced_by` is required in its containing object.
- Requiredness: `added.produced_by.kind` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-88d59e7d47c626ed"></a>

## Field `record:added.produced_by/pipeline`

Meaning: Name and version of the pipeline responsible for producing the added zone.

Representation: Use Form 1.
- Form 1: type "object"; members `name`, `version`; required `name`, `version`; additional properties forbidden.

Applicability: For `added.produced_by.pipeline`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.produced_by` is required in its containing object.
- Requiredness: `added.produced_by.pipeline` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-da5804c3f0dc4829"></a>

## Field `record:added.source_verification.metadata_check/checked_at`

Meaning: Time of the recorded check, distinct from source access and conversion time.

Representation: Use Form 1.
- Form 1: type "string"; format `"date-time"`.

Applicability: For `added.source_verification.metadata_check.checked_at`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.source_verification` is required in its containing object; then `added.source_verification.metadata_check` is optional in its containing object.
- Requiredness: `added.source_verification.metadata_check.checked_at` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-1ba14af190cad39e"></a>

## Field `record:added.source_verification.metadata_check/record_url`

Meaning: URL of the external bibliographic or registry record checked.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.source_verification.metadata_check.record_url`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.source_verification` is required in its containing object; then `added.source_verification.metadata_check` is optional in its containing object.
- Requiredness: `added.source_verification.metadata_check.record_url` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-c454db84d096c271"></a>

## Field `record:added.source_verification.metadata_check/registry`

Meaning: Registry used for the recorded bibliographic metadata lookup.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.source_verification.metadata_check.registry`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.source_verification` is required in its containing object; then `added.source_verification.metadata_check` is optional in its containing object.
- Requiredness: `added.source_verification.metadata_check.registry` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-7978d20265339045"></a>

## Field `record:added.source_verification.metadata_check/retracted`

Meaning: Retraction state reported by the bibliographic metadata check, with unknown retained as null where allowed.

Representation: Use Form 1.
- Form 1: enum [true,false,"unknown"].

Applicability: For `added.source_verification.metadata_check.retracted`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.source_verification` is required in its containing object; then `added.source_verification.metadata_check` is optional in its containing object.
- Requiredness: `added.source_verification.metadata_check.retracted` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-23d9b4c946d9292d"></a>

## Field `record:added.source_verification/fetched_at`

Meaning: Time at which the source-verification retrieval was performed.

Representation: Use Form 1.
- Form 1: type "string"; format `"date-time"`.

Applicability: For `added.source_verification.fetched_at`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.source_verification` is required in its containing object.
- Requiredness: `added.source_verification.fetched_at` is required in its containing object in formats `1.0–1.4` when it is false that [if `added.source_verification.status` is present, it equals `"not_refetchable"`].
- Prohibitions: None additional at this path.

<a id="contract-4454da94df97a81b"></a>

## Field `record:added.source_verification/fetched_from`

Meaning: URL from which the verification bytes were retrieved.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.source_verification.fetched_from`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.source_verification` is required in its containing object.
- Requiredness: `added.source_verification.fetched_from` is required in its containing object in formats `1.0–1.4` when it is false that [if `added.source_verification.status` is present, it equals `"not_refetchable"`].
- Prohibitions: None additional at this path.

<a id="contract-2f5741851ed208ea"></a>

## Field `record:added.source_verification/reason`

Meaning: Explanation for the selected disposition, restriction or outcome, grounded in what was actually established.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.source_verification.reason`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.source_verification` is required in its containing object.
- Requiredness: `added.source_verification.reason` is required in its containing object in formats `1.0–1.4` when [if `added.source_verification.status` is present, it equals `"not_refetchable"`].
- Prohibitions: None additional at this path.

<a id="contract-aaee7ac873977e63"></a>

## Field `record:added.source_verification/sha256`

Meaning: SHA-256 identity of exact retained bytes, written with the sha256 prefix.

Representation: Use Form 1.
- Form 1: type "string"; pattern `"^sha256:[0-9a-f]{64}(?![\\s\\S])"`.

Applicability: For `added.source_verification.sha256`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.source_verification` is required in its containing object.
- Requiredness: `added.source_verification.sha256` is required in its containing object in formats `1.0–1.4` when it is false that [if `added.source_verification.status` is present, it equals `"not_refetchable"`].
- Prohibitions: In formats `1.0–1.4`, at `added.source_verification`, refuse [has `added.source_verification.sha256`] when [if `added.source_verification.status` is present, it equals `"not_refetchable"`].

<a id="contract-b9a49b44b0a49d2e"></a>

## Field `record:added.source_verification/status`

Meaning: State of the activity, assessment or test described by this containing record, using its listed closed vocabulary.

Representation: Use Form 1.
- Form 1: enum ["refetched_match","refetched_mismatch","not_refetchable"].

Applicability: For `added.source_verification.status`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.source_verification` is required in its containing object.
- Requiredness: `added.source_verification.status` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-259c21cd3ced6d4c"></a>

## Field `record:added.sources{}/accessed_at`

Meaning: Time at which the source record used for this added value was accessed.

Representation: Use Form 1.
- Form 1: type "string"; format `"date-time"`.

Applicability: For `added.sources{}.accessed_at`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.sources` is required in its containing object; then `added.sources{}` is each supplied map value.
- Requiredness: `added.sources{}.accessed_at` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-113903f78784c7e6"></a>

## Field `record:added.sources{}/locator`

Meaning: Address of the source passage or artifact portion used for this value.

Representation: Use Form 1.
- Form 1: type "string".

Applicability: For `added.sources{}.locator`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.sources` is required in its containing object; then `added.sources{}` is each supplied map value.
- Requiredness: `added.sources{}.locator` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-3f3302b92775a1b9"></a>

## Field `record:added.sources{}/source`

Meaning: Source record or citation from which the containing record obtains its information.

Representation: Use Form 1.
- Form 1: type "string".

Applicability: For `added.sources{}.source`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.sources` is required in its containing object; then `added.sources{}` is each supplied map value.
- Requiredness: `added.sources{}.source` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-8b194d4b04fcbe73"></a>

## Field `record:added.sources{}/tool`

Meaning: Tool used to obtain the source record, distinct from the converter identity.

Representation: Use Form 1.
- Form 1: type "string".

Applicability: For `added.sources{}.tool`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.sources` is required in its containing object; then `added.sources{}` is each supplied map value.
- Requiredness: `added.sources{}.tool` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-ab77304d4a809957"></a>

## Field `record:added/at`

Meaning: Time of the event or production step described by this record.

Representation: Use Form 1.
- Form 1: type "string"; format `"date-time"`.

Applicability: For `added.at`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object.
- Requiredness: `added.at` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-753dd543d134a039"></a>

## Field `record:added/budget`

Meaning: Declared production counters. The selected budget rule determines their scope and null conventions; an explicit release of 1.4.1 or a later 1.4 patch requires complete-card totals and per-null reasons, as defined in [Budget accounting](README.md#budget-accounting).

Representation: Use Form 1.
- Form 1: type "object"; members `http_requests`, `input_tokens`, `model_calls`, `output_tokens`, `unknown_reasons`; required `http_requests`, `input_tokens`, `model_calls`, `output_tokens`; additional properties forbidden.

Applicability: For `added.budget`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object.
- Requiredness: `added.budget` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-46e11157222a6773"></a>

## Field `record:added/by`

Meaning: Identity and rule version of the converter that wrote the added zone.

Representation: Use Form 1.
- Form 1: type "object"; members `converter`, `converter_hash`, `converter_version`, `model`, `standard_release`; required `converter`, `converter_hash`, `converter_version`, `model`; additional properties forbidden.

Applicability: For `added.by`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object.
- Requiredness: `added.by` is required in its containing object.
- Prohibitions: In formats `1.0–1.2`, at `added.by`, refuse [has `added.by.standard_release`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`, `"1.2"`].

<a id="contract-4461c60758303a99"></a>

## Field `record:added/completeness`

Meaning: Declared structural level, layers present and the conditions still missing for the next level.

Representation: Use Form 1.
- Form 1: type "object"; members `layers_present`, `level`, `missing_for_next`; required `layers_present`, `level`, `missing_for_next`; `level` is one of `"accepted"`, `"comparable"`, `"full"`; additional properties forbidden.

Applicability: For `added.completeness`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object.
- Requiredness: `added.completeness` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-09e8d92e5f7eeb65"></a>

## Field `record:added/cutoff_date`

Meaning: Date or timestamp up to which the converter knowledge and searches reach; null records an unknown cutoff.

Representation: Use Form 1.
- Form 1: anyOf [Form 2, Form 3, Form 4].
- Form 2: type "string"; format `"date"`.
- Form 3: type "string"; format `"date-time"`.
- Form 4: type "null".

Applicability: For `added.cutoff_date`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object.
- Requiredness: `added.cutoff_date` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-0db65648ef83cac0"></a>

## Field `record:added/gaps`

Meaning: Explicit records for catalogue values not supplied, under the field-class and applicability rules.

Representation: Use Form 1.
- Form 1: type "array"; items Form 2.
- Form 2: the [$defs/Gap](serialized-types.md#contract-45679992d9c63715) representation.

Applicability: For `added.gaps`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object.
- Requiredness: `added.gaps` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-45d21b9beb75e9e5"></a>

## Field `record:added/layers`

Meaning: Containers for the seven scientific layers in this zone; required containers may be empty when their content is not supplied.

Representation: Use Form 1.
- Form 1: type "object"; members `appendix`, `core`, `evidence`, `mechanism`, `predictions`, `profile`, `provenance`; required `appendix`, `core`, `evidence`, `mechanism`, `predictions`, `profile`, `provenance`; additional properties forbidden.

Applicability: For `added.layers`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object.
- Requiredness: `added.layers` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-dc3867f594909cbd"></a>

## Field `record:added/produced_by`

Meaning: Producer category and pipeline identity for the added zone, distinct from source authorship.

Representation: Use Form 1.
- Form 1: type "object"; members `kind`, `pipeline`, `run_id`; required `kind`, `pipeline`; `kind` is one of `"independent_pipeline"`, `"submitter"`, `"example_converter"`; additional properties forbidden.

Applicability: For `added.produced_by`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object.
- Requiredness: `added.produced_by` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-44d5b38873d58ed2"></a>

## Field `record:added/source_verification`

Meaning: Recorded result of comparing retrieved source bytes with the author-source digest.

Representation: Use Form 1.
- Form 1: type "object"; members `fetched_at`, `fetched_from`, `metadata_check`, `reason`, `sha256`, `status`; required `status`; `status` is one of `"refetched_match"`, `"refetched_mismatch"`, `"not_refetchable"`; then Form 2 when [if `this record.status` is present, it equals `"not_refetchable"`]; else Form 3 unless [if `this record.status` is present, it equals `"not_refetchable"`]; additional properties forbidden.
- Form 2: required `reason`; not Form 4.
- Form 3: required `fetched_at`, `fetched_from`, `sha256`.
- Form 4: required `sha256`.

Applicability: For `added.source_verification`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object.
- Requiredness: `added.source_verification` is required in its containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.source_verification`, refuse [has `added.source_verification.sha256`] when [if `added.source_verification.status` is present, it equals `"not_refetchable"`].

<a id="contract-c71ac4c8d813df83"></a>

## Field `record:added/sources`

Meaning: Map from card-local source keys to the source records used by added-value src bindings.

Representation: Use Form 1.
- Form 1: type "object"; additional properties Form 2.
- Form 2: type "object"; members `accessed_at`, `locator`, `sha256`, `source`, `tool`; required `accessed_at`, `locator`, `source`, `tool`; additional properties forbidden.

Applicability: For `added.sources`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object.
- Requiredness: `added.sources` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-849a5c565885f563"></a>

## Field `record:author.generation/generated`

Meaning: Number of hypotheses generated in the declared generation run, or null when unknown or inapplicable.

Representation: Use Form 1.
- Form 1: anyOf [Form 2, Form 3].
- Form 2: type "integer"; minimum `0`.
- Form 3: type "null".

Applicability: For `author.generation.generated`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `author` is required in its containing object; then `author.generation` is required in its containing object.
- Requiredness: `author.generation.generated` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-d5de6e9e22243580"></a>

## Field `record:author.generation/run_id`

Meaning: Identity of the generation run, or null when unknown or inapplicable.

Representation: Use Form 1.
- Form 1: anyOf [Form 2, Form 3].
- Form 2: type "string"; minLength `1`.
- Form 3: type "null".

Applicability: For `author.generation.run_id`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `author` is required in its containing object; then `author.generation` is required in its containing object.
- Requiredness: `author.generation.run_id` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-99205374237ff048"></a>

## Field `record:author.generation/submits_all`

Meaning: Whether every hypothesis generated by the run was submitted; null is retained when unknown or inapplicable.

Representation: Use Form 1.
- Form 1: anyOf [Form 2, Form 3].
- Form 2: type "boolean".
- Form 3: type "null".

Applicability: For `author.generation.submits_all`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `author` is required in its containing object; then `author.generation` is required in its containing object.
- Requiredness: `author.generation.submits_all` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-308d81c229a187f5"></a>

## Field `record:author.generation/submitted`

Meaning: Number of generated hypotheses submitted from the run, or null when unknown or inapplicable.

Representation: Use Form 1.
- Form 1: anyOf [Form 2, Form 3].
- Form 2: type "integer"; minimum `0`.
- Form 3: type "null".

Applicability: For `author.generation.submitted`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `author` is required in its containing object; then `author.generation` is required in its containing object.
- Requiredness: `author.generation.submitted` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-c0f926f3cc5c6ae8"></a>

## Field `record:author.generator/kind`

Meaning: Whether the hypothesis was generated by a human, an AI system, a hybrid or an unknown origin.

Representation: Use Form 1.
- Form 1: enum ["human","ai_system","hybrid","unknown"].

Applicability: For `author.generator.kind`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `author` is required in its containing object; then `author.generator` is required in its containing object.
- Requiredness: `author.generator.kind` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-80be3facae926a7a"></a>

## Field `record:author.generator/model`

Meaning: Model that generated the hypothesis, or null when unknown or inapplicable; this is separate from the converter model.

Representation: Use Form 1.
- Form 1: anyOf [Form 2, Form 3].
- Form 2: type "string".
- Form 3: type "null".

Applicability: For `author.generator.model`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `author` is required in its containing object; then `author.generator` is required in its containing object.
- Requiredness: `author.generator.model` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-c2e751bfcb0120b5"></a>

## Field `record:author.generator/system`

Meaning: Name of the hypothesis-generating system, or null when unknown or inapplicable.

Representation: Use Form 1.
- Form 1: anyOf [Form 2, Form 3].
- Form 2: type "string".
- Form 3: type "null".

Applicability: For `author.generator.system`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `author` is required in its containing object; then `author.generator` is required in its containing object.
- Requiredness: `author.generator.system` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-df8ba786f023a9a7"></a>

## Field `record:author.generator/system_version`

Meaning: Version of the hypothesis-generating system, with null when it is not known.

Representation: Use Form 1.
- Form 1: anyOf [Form 2, Form 3].
- Form 2: type "string".
- Form 3: type "null".

Applicability: For `author.generator.system_version`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `author` is required in its containing object; then `author.generator` is required in its containing object.
- Requiredness: `author.generator.system_version` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-aa107167492e727d"></a>

## Field `record:author.source/citation`

Meaning: Bibliographic citation identifying the source whose assertions are represented.

Representation: Use Form 1.
- Form 1: type "string".

Applicability: For `author.source.citation`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `author` is required in its containing object; then `author.source` is required in its containing object.
- Requiredness: `author.source.citation` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-4d6924bfdae5d2f6"></a>

## Field `record:author.source/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories.

Representation: Use Form 1.
- Form 1: type "string".

Applicability: For `author.source.kind`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `author` is required in its containing object; then `author.source` is required in its containing object.
- Requiredness: `author.source.kind` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-cacca99d1b4e1cff"></a>

## Field `record:author.source/language`

Meaning: Language of the retrieved source text.

Representation: Use Form 1.
- Form 1: type "string".

Applicability: For `author.source.language`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `author` is required in its containing object; then `author.source` is required in its containing object.
- Requiredness: `author.source.language` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-a0ec70a9d7903362"></a>

## Field `record:author.source/license`

Meaning: Licence identifier stated by the retrieved source record, interpreted together with rights_basis.

Representation: Use Form 1.
- Form 1: type "string".

Applicability: For `author.source.license`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `author` is required in its containing object; then `author.source` is required in its containing object.
- Requiredness: `author.source.license` is required in its containing object.
- Prohibitions: In formats `1.0`, `1.1`, at `author.source.license`, refuse [equals `"LicenseRef-public-domain-term"`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`].

<a id="contract-aec2064f2efef261"></a>

## Field `record:author.source/retrieved_at`

Meaning: Time at which the author source text was retrieved.

Representation: Use Form 1.
- Form 1: type "string"; format `"date-time"`.

Applicability: For `author.source.retrieved_at`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `author` is required in its containing object; then `author.source` is required in its containing object.
- Requiredness: `author.source.retrieved_at` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-3c4aaa5ab4c7535d"></a>

## Field `record:author.source/rights_basis`

Meaning: Recorded basis of the source-licence claim, distinct from a new permission grant.

Representation: Use Form 1.
- Form 1: type "string".

Applicability: For `author.source.rights_basis`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `author` is required in its containing object; then `author.source` is required in its containing object.
- Requiredness: `author.source.rights_basis` is required in its containing object.
- Prohibitions: In formats `1.0`, `1.1`, at `author.source.rights_basis`, refuse [equals `"public_domain_term"`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`].

<a id="contract-30e17c0ef2d8a742"></a>

## Field `record:author.source/source_text_sha256`

Meaning: SHA-256 of the exact retrieved author-source bytes.

Representation: Use Form 1.
- Form 1: type "string"; pattern `"^sha256:[0-9a-f]{64}(?![\\s\\S])"`.

Applicability: For `author.source.source_text_sha256`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `author` is required in its containing object; then `author.source` is required in its containing object.
- Requiredness: `author.source.source_text_sha256` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-4830c3429c3c4144"></a>

## Field `record:author.source/url`

Meaning: URL identifying the retrieved source or the recorded terms.

Representation: Use Form 1.
- Form 1: type "string".

Applicability: For `author.source.url`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `author` is required in its containing object; then `author.source` is required in its containing object.
- Requiredness: `author.source.url` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-df8a4218692664cb"></a>

## Field `record:author/generation`

Meaning: Generation-run metadata showing how many hypotheses were generated and submitted and whether selection occurred.

Representation: Use Form 1.
- Form 1: type "object"; members `generated`, `run_id`, `submits_all`, `submitted`; required `generated`, `run_id`, `submits_all`, `submitted`; additional properties forbidden.

Applicability: For `author.generation`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `author` is required in its containing object.
- Requiredness: `author.generation` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-1ff294f5abfb4409"></a>

## Field `record:author/generator`

Meaning: Who or what generated the hypothesis, distinct from the converter that later wrote the added zone.

Representation: Use Form 1.
- Form 1: type "object"; members `generated_at`, `kind`, `model`, `prompt`, `system`, `system_version`; required `kind`, `model`, `system`, `system_version`; `kind` is one of `"human"`, `"ai_system"`, `"hybrid"`, `"unknown"`; allOf [Form 2]; additional properties forbidden.
- Form 2: then Form 3 when [has `this record.kind` and if `this record.kind` is present, it is one of `"human"`, `"unknown"`].
- Form 3: not Form 4.
- Form 4: anyOf [Form 5, Form 6].
- Form 5: required `prompt`.
- Form 6: required `generated_at`.

Applicability: For `author.generator`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `author` is required in its containing object.
- Requiredness: `author.generator` is required in its containing object.
- Prohibitions: In formats `1.0`, at `author.generator`, refuse [matches at least one of [has `author.generator.prompt`; has `author.generator.generated_at`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`]; In formats `1.0–1.4`, at `author.generator`, refuse [matches at least one of [has `author.generator.prompt`; has `author.generator.generated_at`]] when [has `author.generator.kind` and if `author.generator.kind` is present, it is one of `"human"`, `"unknown"`].

<a id="contract-bfafaaf0b6cbbd48"></a>

## Field `record:author/layers`

Meaning: Containers for the seven scientific layers in this zone; required containers may be empty when their content is not supplied.

Representation: Use Form 1.
- Form 1: type "object"; members `appendix`, `core`, `evidence`, `mechanism`, `predictions`, `profile`, `provenance`; required `appendix`, `core`, `evidence`, `mechanism`, `predictions`, `profile`, `provenance`; additional properties forbidden.

Applicability: For `author.layers`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `author` is required in its containing object.
- Requiredness: `author.layers` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-82b6868194c48dc0"></a>

## Field `record:author/source`

Meaning: Source record or citation from which the containing record obtains its information.

Representation: Use Form 1.
- Form 1: type "object"; members `citation`, `doi`, `kind`, `language`, `license`, `retrieved_at`, `rights_basis`, `source_text_sha256`, `url`; required `citation`, `kind`, `language`, `license`, `retrieved_at`, `rights_basis`, `source_text_sha256`, `url`; additional properties forbidden.

Applicability: For `author.source`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `author` is required in its containing object.
- Requiredness: `author.source` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-c30a5cbd9b7e97e8"></a>

## Field `record:author/submitted_at`

Meaning: Time at which the hypothesis was submitted as this card.

Representation: Use Form 1.
- Form 1: type "string"; format `"date-time"`.

Applicability: For `author.submitted_at`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `author` is required in its containing object.
- Requiredness: `author.submitted_at` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-b5c019f6db0713c0"></a>

## Field `record:facets/intervention_type`

Meaning: Search label for the intervention under the intervention-pharmacology profile.

Representation: Use Form 1.
- Form 1: type "string".

Applicability: For `facets.intervention_type`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `facets` is required in its containing object.
- Requiredness: `facets.intervention_type` is required in its containing object in formats `1.0–1.4` when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"ohf:intervention-pharmacology@1"`; has JSON type `"array"` and has at least one item matching [equals `"ohf:intervention-pharmacology@1"`]]].
- Prohibitions: None additional at this path.

<a id="contract-747deab8521f3c05"></a>

## Field `record:facets/source_class`

Meaning: Search label for the type of source represented by the card.

Representation: Use Form 1.
- Form 1: type "string".

Applicability: For `facets.source_class`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `facets` is required in its containing object.
- Requiredness: `facets.source_class` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-04ca58a26db75259"></a>

## Field `record:facets/topic`

Meaning: Whole-card topic search labels; they do not replace the sourced claim or its conditions.

Representation: Use Form 1.
- Form 1: type "array"; items Form 2.
- Form 2: type "string".

Applicability: For `facets.topic`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `facets` is required in its containing object.
- Requiredness: `facets.topic` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-c98421106b027f44"></a>

## Field `record:identity/lifecycle`

Meaning: Current lifecycle state of the proposition record, rather than a verdict on its scientific truth.

Representation: Use Form 1.
- Form 1: the [$defs/Logical:Term](serialized-types.md#contract-c16dd742a8e70155) representation.

Applicability: For `identity.lifecycle`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `identity` is required in its containing object.
- Requiredness: `identity.lifecycle` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-1f87d399868b088c"></a>

## Field `record:identity/proposition_id`

Meaning: Stable proposition identifier shared by versions of the same scientific claim.

Representation: Use Form 1.
- Form 1: the [$defs/Logical:Identifier](serialized-types.md#contract-106be66d5d6d16f9) representation.

Applicability: For `identity.proposition_id`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `identity` is required in its containing object.
- Requiredness: `identity.proposition_id` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-11dfdd24aa875532"></a>

## Field `record:identity/version`

Meaning: Positive integer version of the proposition record, not the card-format version.

Representation: Use Form 1.
- Form 1: the [$defs/Logical:Version](serialized-types.md#contract-7a4393c1293d6c62) representation.

Applicability: For `identity.version`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `identity` is required in its containing object.
- Requiredness: `identity.version` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-5c3265b4104c3214"></a>

## Field `record:vocabularies.hallmarks/id`

Meaning: Identifier of the record described here; its namespace and representation distinguish it from a display label.

Representation: Use Form 1.
- Form 1: const "ohf:hallmarks@1".

Applicability: For `vocabularies.hallmarks.id`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `vocabularies` is required in its containing object; then `vocabularies.hallmarks` is required in its containing object in formats `1.0–1.4` when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"ohf:aging@1"`; has JSON type `"array"` and has at least one item matching [equals `"ohf:aging@1"`]]].
- Requiredness: `vocabularies.hallmarks.id` is required in its containing object.
- Prohibitions: In formats `1.0–1.4`, at `vocabularies`, refuse [has `vocabularies.hallmarks`] when it is false that [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"ohf:aging@1"`; has JSON type `"array"` and has at least one item matching [equals `"ohf:aging@1"`]]].

<a id="contract-c40b5fc5e32516d7"></a>

## Field `record:vocabularies.hallmarks/sha256`

Meaning: SHA-256 identity of exact retained bytes, written with the sha256 prefix.

Representation: Use Form 1.
- Form 1: const "sha256:798eddf6505f312ba3cdb900c7a935f9a2aca92d6f0226d961998e1ede1e79f9".

Applicability: For `vocabularies.hallmarks.sha256`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `vocabularies` is required in its containing object; then `vocabularies.hallmarks` is required in its containing object in formats `1.0–1.4` when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"ohf:aging@1"`; has JSON type `"array"` and has at least one item matching [equals `"ohf:aging@1"`]]].
- Requiredness: `vocabularies.hallmarks.sha256` is required in its containing object.
- Prohibitions: In formats `1.0–1.4`, at `vocabularies`, refuse [has `vocabularies.hallmarks`] when it is false that [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"ohf:aging@1"`; has JSON type `"array"` and has at least one item matching [equals `"ohf:aging@1"`]]].

<a id="contract-797b43d1e2387b8e"></a>

## Field `record:vocabularies.heuristics/id`

Meaning: Identifier of the record described here; its namespace and representation distinguish it from a display label.

Representation: Use Form 1.
- Form 1: const "ohf:heuristics@1".

Applicability: For `vocabularies.heuristics.id`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `vocabularies` is required in its containing object; then `vocabularies.heuristics` is required in its containing object.
- Requiredness: `vocabularies.heuristics.id` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-e42bf732e906c59f"></a>

## Field `record:vocabularies.heuristics/sha256`

Meaning: SHA-256 identity of exact retained bytes, written with the sha256 prefix.

Representation: Use Form 1.
- Form 1: const "sha256:ef18bd7539c4cf06878be8720cbab9e541d5d41f0c0e369a0274bd1b07e7f5ef".

Applicability: For `vocabularies.heuristics.sha256`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `vocabularies` is required in its containing object; then `vocabularies.heuristics` is required in its containing object.
- Requiredness: `vocabularies.heuristics.sha256` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-3890893577ff23e5"></a>

## Field `record:vocabularies.licence_refs/id`

Meaning: Identifier of the record described here; its namespace and representation distinguish it from a display label.

Representation: Use Form 1.
- Form 1: const "ohf:licence-refs@1".

Applicability: For `vocabularies.licence_refs.id`:
- Formats: `1.3`, `1.4`.
- Containment: `$` is the required card object; then `vocabularies` is required in its containing object; then `vocabularies.licence_refs` is required in its containing object in formats `1.3`, `1.4` when [has `standard_version`, `author` and if `author` is present, it has `author.source` and if `author.source` is present, it has `author.source.license` and if `author.source.license` is present, it satisfies pattern `"^[Ll][Ii][Cc][Ee][Nn][Ss][Ee][Rr][Ee][Ff]-"` and if `standard_version` is present, it is one of `"1.3"`, `"1.4"`].
- Requiredness: `vocabularies.licence_refs.id` is required in its containing object.
- Prohibitions: In formats `1.0–1.2`, at `vocabularies`, refuse [has `vocabularies.licence_refs`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`, `"1.2"`].

<a id="contract-d3b276c5889584c2"></a>

## Field `record:vocabularies.licence_refs/sha256`

Meaning: SHA-256 identity of exact retained bytes, written with the sha256 prefix.

Representation: Use Form 1.
- Form 1: const "sha256:6f2fa6a9082e505fca4235709c16d76ec98d5efe4aa00b6ae4334c22960e0e99".

Applicability: For `vocabularies.licence_refs.sha256`:
- Formats: `1.3`, `1.4`.
- Containment: `$` is the required card object; then `vocabularies` is required in its containing object; then `vocabularies.licence_refs` is required in its containing object in formats `1.3`, `1.4` when [has `standard_version`, `author` and if `author` is present, it has `author.source` and if `author.source` is present, it has `author.source.license` and if `author.source.license` is present, it satisfies pattern `"^[Ll][Ii][Cc][Ee][Nn][Ss][Ee][Rr][Ee][Ff]-"` and if `standard_version` is present, it is one of `"1.3"`, `"1.4"`].
- Requiredness: `vocabularies.licence_refs.sha256` is required in its containing object.
- Prohibitions: In formats `1.0–1.2`, at `vocabularies`, refuse [has `vocabularies.licence_refs`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`, `"1.2"`].

<a id="contract-acf649376d8faeec"></a>

## Field `record:vocabularies.predicates/id`

Meaning: Identifier of the record described here; its namespace and representation distinguish it from a display label.

Representation: Use Form 1.
- Form 1: const "ohf:predicates@1".

Applicability: For `vocabularies.predicates.id`:
- Formats: `1.2–1.4`.
- Containment: `$` is the required card object; then `vocabularies` is required in its containing object; then `vocabularies.predicates` is required in its containing object in formats `1.2–1.4` when [has `standard_version` and if `standard_version` is present, it is one of `"1.2"`, `"1.3"`, `"1.4"`]; when [has `added` and if `added` is present, it has `added.layers` and if `added.layers` is present, it has `added.layers.core` and if `added.layers.core` is present, it has `added.layers.core.atoms` and if `added.layers.core.atoms` is present, it has at least one item matching [has `added.layers.core.atoms[].triple`]].
- Requiredness: `vocabularies.predicates.id` is required in its containing object.
- Prohibitions: In formats `1.0`, `1.1`, at `vocabularies`, refuse [has `vocabularies.predicates`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`].

<a id="contract-28c4e1d0026f21ee"></a>

## Field `record:vocabularies.predicates/sha256`

Meaning: SHA-256 identity of exact retained bytes, written with the sha256 prefix.

Representation: Use Form 1.
- Form 1: const "sha256:1f4ea70f6f0ed53e79ee08b0e1ad6f8a1f13016ad7df0a7b75d43acd10b7c22a".

Applicability: For `vocabularies.predicates.sha256`:
- Formats: `1.2–1.4`.
- Containment: `$` is the required card object; then `vocabularies` is required in its containing object; then `vocabularies.predicates` is required in its containing object in formats `1.2–1.4` when [has `standard_version` and if `standard_version` is present, it is one of `"1.2"`, `"1.3"`, `"1.4"`]; when [has `added` and if `added` is present, it has `added.layers` and if `added.layers` is present, it has `added.layers.core` and if `added.layers.core` is present, it has `added.layers.core.atoms` and if `added.layers.core.atoms` is present, it has at least one item matching [has `added.layers.core.atoms[].triple`]].
- Requiredness: `vocabularies.predicates.sha256` is required in its containing object.
- Prohibitions: In formats `1.0`, `1.1`, at `vocabularies`, refuse [has `vocabularies.predicates`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`].

<a id="contract-568254fcf7dddc24"></a>

## Field `record:vocabularies.profiles/id`

Meaning: Identifier of the record described here; its namespace and representation distinguish it from a display label.

Representation: Use Form 1 or Form 2.
- Form 1: const "ohf:profiles@1".
- Form 2: const "ohf:profiles@2".

Applicability: For `vocabularies.profiles.id`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `vocabularies` is required in its containing object; then `vocabularies.profiles` is required in its containing object.
- Requiredness: `vocabularies.profiles.id` is required in its containing object in formats `1.0–1.4` in anyOf option 1 at `vocabularies.profiles`, which has `vocabularies.profiles.id`, `vocabularies.profiles.sha256` and has JSON type `"object"` and selects `vocabularies.profiles.id` that equals `"ohf:profiles@1"` and selects `vocabularies.profiles.sha256` that equals `"sha256:5c7f2b59712a38c9c03ecfed9ceebe782b0c43b6ac60485ab44396b6e1e681cc"` OR formats `1.0–1.4` in anyOf option 2 at `vocabularies.profiles`, which has `vocabularies.profiles.id`, `vocabularies.profiles.sha256` and has JSON type `"object"` and selects `vocabularies.profiles.id` that equals `"ohf:profiles@2"` and selects `vocabularies.profiles.sha256` that equals `"sha256:e40ba488b995447a111acb8ac1c010f07cb16f8130f169d65f69b8d7d34ffd0c"`.
- Prohibitions: None additional at this path.

<a id="contract-505e094e654e7409"></a>

## Field `record:vocabularies.profiles/sha256`

Meaning: SHA-256 identity of exact retained bytes, written with the sha256 prefix.

Representation: Use Form 1 or Form 2.
- Form 1: const "sha256:5c7f2b59712a38c9c03ecfed9ceebe782b0c43b6ac60485ab44396b6e1e681cc".
- Form 2: const "sha256:e40ba488b995447a111acb8ac1c010f07cb16f8130f169d65f69b8d7d34ffd0c".

Applicability: For `vocabularies.profiles.sha256`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `vocabularies` is required in its containing object; then `vocabularies.profiles` is required in its containing object.
- Requiredness: `vocabularies.profiles.sha256` is required in its containing object in formats `1.0–1.4` in anyOf option 1 at `vocabularies.profiles`, which has `vocabularies.profiles.id`, `vocabularies.profiles.sha256` and has JSON type `"object"` and selects `vocabularies.profiles.id` that equals `"ohf:profiles@1"` and selects `vocabularies.profiles.sha256` that equals `"sha256:5c7f2b59712a38c9c03ecfed9ceebe782b0c43b6ac60485ab44396b6e1e681cc"` OR formats `1.0–1.4` in anyOf option 2 at `vocabularies.profiles`, which has `vocabularies.profiles.id`, `vocabularies.profiles.sha256` and has JSON type `"object"` and selects `vocabularies.profiles.id` that equals `"ohf:profiles@2"` and selects `vocabularies.profiles.sha256` that equals `"sha256:e40ba488b995447a111acb8ac1c010f07cb16f8130f169d65f69b8d7d34ffd0c"`.
- Prohibitions: None additional at this path.

<a id="contract-7b10572d3fd3eb62"></a>

## Field `record:vocabularies.terms/id`

Meaning: Identifier of the record described here; its namespace and representation distinguish it from a display label.

Representation: Use Form 1.
- Form 1: const "ohf:terms@1".

Applicability: For `vocabularies.terms.id`:
- Formats: `1.1–1.4`.
- Containment: `$` is the required card object; then `vocabularies` is required in its containing object; then `vocabularies.terms` is required in its containing object in formats `1.1–1.4` when [has `standard_version` and if `standard_version` is present, it is one of `"1.1"`, `"1.2"`, `"1.3"`, `"1.4"`].
- Requiredness: `vocabularies.terms.id` is required in its containing object.
- Prohibitions: In formats `1.0`, at `vocabularies`, refuse [has `vocabularies.terms`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-1e19dfa4d089f523"></a>

## Field `record:vocabularies.terms/sha256`

Meaning: SHA-256 identity of exact retained bytes, written with the sha256 prefix.

Representation: Use Form 1.
- Form 1: const "sha256:ae1fa7117cfe453baabbb4d6e646d47f4b7b9e533b5f0186a4e02c2b0a487dab".

Applicability: For `vocabularies.terms.sha256`:
- Formats: `1.1–1.4`.
- Containment: `$` is the required card object; then `vocabularies` is required in its containing object; then `vocabularies.terms` is required in its containing object in formats `1.1–1.4` when [has `standard_version` and if `standard_version` is present, it is one of `"1.1"`, `"1.2"`, `"1.3"`, `"1.4"`].
- Requiredness: `vocabularies.terms.sha256` is required in its containing object.
- Prohibitions: In formats `1.0`, at `vocabularies`, refuse [has `vocabularies.terms`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-ccee8666b6735cb2"></a>

## Field `record:vocabularies/hallmarks`

Meaning: Pinned hallmark vocabulary identity and SHA-256, used only under its declared domain applicability.

Representation: Use Form 1.
- Form 1: type "object"; members `id`, `sha256`; required `id`, `sha256`; `id` equals `"ohf:hallmarks@1"`; `sha256` equals `"sha256:798eddf6505f312ba3cdb900c7a935f9a2aca92d6f0226d961998e1ede1e79f9"`; additional properties forbidden.

Applicability: For `vocabularies.hallmarks`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `vocabularies` is required in its containing object.
- Requiredness: `vocabularies.hallmarks` is required in its containing object in formats `1.0–1.4` when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"ohf:aging@1"`; has JSON type `"array"` and has at least one item matching [equals `"ohf:aging@1"`]]].
- Prohibitions: In formats `1.0–1.4`, at `vocabularies`, refuse [has `vocabularies.hallmarks`] when it is false that [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"ohf:aging@1"`; has JSON type `"array"` and has at least one item matching [equals `"ohf:aging@1"`]]].

<a id="contract-118af120c9d2c8ff"></a>

## Field `record:vocabularies/heuristics`

Meaning: Pinned vocabulary of heuristic designations used by the card.

Representation: Use Form 1.
- Form 1: type "object"; members `id`, `sha256`; required `id`, `sha256`; `id` equals `"ohf:heuristics@1"`; `sha256` equals `"sha256:ef18bd7539c4cf06878be8720cbab9e541d5d41f0c0e369a0274bd1b07e7f5ef"`; additional properties forbidden.

Applicability: For `vocabularies.heuristics`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `vocabularies` is required in its containing object.
- Requiredness: `vocabularies.heuristics` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-287cfa5195ceb25c"></a>

## Field `record:vocabularies/licence_refs`

Meaning: Pinned vocabulary of OHF-defined LicenseRef identifiers used by this format.

Representation: Use Form 1.
- Form 1: type "object"; members `id`, `sha256`; required `id`, `sha256`; `id` equals `"ohf:licence-refs@1"`; `sha256` equals `"sha256:6f2fa6a9082e505fca4235709c16d76ec98d5efe4aa00b6ae4334c22960e0e99"`; additional properties forbidden.

Applicability: For `vocabularies.licence_refs`:
- Formats: `1.3`, `1.4`.
- Containment: `$` is the required card object; then `vocabularies` is required in its containing object.
- Requiredness: `vocabularies.licence_refs` is required in its containing object in formats `1.3`, `1.4` when [has `standard_version`, `author` and if `author` is present, it has `author.source` and if `author.source` is present, it has `author.source.license` and if `author.source.license` is present, it satisfies pattern `"^[Ll][Ii][Cc][Ee][Nn][Ss][Ee][Rr][Ee][Ff]-"` and if `standard_version` is present, it is one of `"1.3"`, `"1.4"`].
- Prohibitions: In formats `1.0–1.2`, at `vocabularies`, refuse [has `vocabularies.licence_refs`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`, `"1.2"`].

<a id="contract-e830d819f467037e"></a>

## Field `record:vocabularies/predicates`

Meaning: Pinned predicate vocabulary used for typed atom triples.

Representation: Use Form 1.
- Form 1: type "object"; members `id`, `sha256`; required `id`, `sha256`; `id` equals `"ohf:predicates@1"`; `sha256` equals `"sha256:1f4ea70f6f0ed53e79ee08b0e1ad6f8a1f13016ad7df0a7b75d43acd10b7c22a"`; additional properties forbidden.

Applicability: For `vocabularies.predicates`:
- Formats: `1.2–1.4`.
- Containment: `$` is the required card object; then `vocabularies` is required in its containing object.
- Requiredness: `vocabularies.predicates` is required in its containing object in formats `1.2–1.4` when [has `standard_version` and if `standard_version` is present, it is one of `"1.2"`, `"1.3"`, `"1.4"`]; when [has `added` and if `added` is present, it has `added.layers` and if `added.layers` is present, it has `added.layers.core` and if `added.layers.core` is present, it has `added.layers.core.atoms` and if `added.layers.core.atoms` is present, it has at least one item matching [has `added.layers.core.atoms[].triple`]].
- Prohibitions: In formats `1.0`, `1.1`, at `vocabularies`, refuse [has `vocabularies.predicates`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`].

<a id="contract-a6a07385100bf8f3"></a>

## Field `record:vocabularies/profiles`

Meaning: Pinned domain-profile vocabulary identity and digest.

Representation: Use Form 1.
- Form 1: anyOf [Form 2, Form 3].
- Form 2: type "object"; members `id`, `sha256`; required `id`, `sha256`; `id` equals `"ohf:profiles@1"`; `sha256` equals `"sha256:5c7f2b59712a38c9c03ecfed9ceebe782b0c43b6ac60485ab44396b6e1e681cc"`; additional properties forbidden.
- Form 3: type "object"; members `id`, `sha256`; required `id`, `sha256`; `id` equals `"ohf:profiles@2"`; `sha256` equals `"sha256:e40ba488b995447a111acb8ac1c010f07cb16f8130f169d65f69b8d7d34ffd0c"`; additional properties forbidden.

Applicability: For `vocabularies.profiles`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `vocabularies` is required in its containing object.
- Requiredness: `vocabularies.profiles` is required in its containing object.
- Prohibitions: None additional at this path.

<a id="contract-02b99ef4b992a38e"></a>

## Field `record:vocabularies/terms`

Meaning: Pinned vocabulary used for controlled routes and endpoint kinds.

Representation: Use Form 1.
- Form 1: type "object"; members `id`, `sha256`; required `id`, `sha256`; `id` equals `"ohf:terms@1"`; `sha256` equals `"sha256:ae1fa7117cfe453baabbb4d6e646d47f4b7b9e533b5f0186a4e02c2b0a487dab"`; additional properties forbidden.

Applicability: For `vocabularies.terms`:
- Formats: `1.1–1.4`.
- Containment: `$` is the required card object; then `vocabularies` is required in its containing object.
- Requiredness: `vocabularies.terms` is required in its containing object in formats `1.1–1.4` when [has `standard_version` and if `standard_version` is present, it is one of `"1.1"`, `"1.2"`, `"1.3"`, `"1.4"`].
- Prohibitions: In formats `1.0`, at `vocabularies`, refuse [has `vocabularies.terms`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-e9189282bd9c309f"></a>

## Field `record:added.budget/unknown_reasons`

Meaning: Closed per-field reasons for null production totals, selected only by the explicit 1.4.1 accounting rule. The keys are exactly the null-valued budget fields; known totals have no entry. See [Budget accounting](README.md#budget-accounting) for complete scope and writer obligations.

Representation: Use Form 1 or Form 2 or Form 3 or Form 4.
- Form 1: required `http_requests`.
- Form 2: required `input_tokens`.
- Form 3: required `model_calls`.
- Form 4: required `output_tokens`.

Applicability: For `added.budget.unknown_reasons`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.budget` is required in its containing object.
- Requiredness: `added.budget.unknown_reasons` is required in its containing object in formats `1.4` when [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it satisfies pattern `"^1\\.4\\.[1-9][0-9]*(?![\\s\\S])"` and if `standard_version` is present, it equals `"1.4"`]; when [has `added.budget.http_requests` and if `added.budget.http_requests` is present, it has JSON type `"null"`] OR formats `1.4` when [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it satisfies pattern `"^1\\.4\\.[1-9][0-9]*(?![\\s\\S])"` and if `standard_version` is present, it equals `"1.4"`]; when [has `added.budget.input_tokens` and if `added.budget.input_tokens` is present, it has JSON type `"null"`] OR formats `1.4` when [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it satisfies pattern `"^1\\.4\\.[1-9][0-9]*(?![\\s\\S])"` and if `standard_version` is present, it equals `"1.4"`]; when [has `added.budget.model_calls` and if `added.budget.model_calls` is present, it has JSON type `"null"`] OR formats `1.4` when [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it satisfies pattern `"^1\\.4\\.[1-9][0-9]*(?![\\s\\S])"` and if `standard_version` is present, it equals `"1.4"`]; when [has `added.budget.output_tokens` and if `added.budget.output_tokens` is present, it has JSON type `"null"`].
- Prohibitions: None additional at this path.

<a id="contract-c389e8b5e14e2c5d"></a>

## Field `record:added.budget.unknown_reasons/model_calls`

Meaning: The closed reason why the model-call total is null. It is required exactly when that total is null and forbidden when the total is known; the no-language-model token reason is not permitted for this field.

Representation: Use Form 1.
- Form 1: the [$defs/BudgetNullReason](serialized-types.md#contract-605266e7d5fb3dec) representation.

Applicability: For `added.budget.unknown_reasons.model_calls`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.budget` is required in its containing object; then `added.budget.unknown_reasons` is required in its containing object in formats `1.4` when [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it satisfies pattern `"^1\\.4\\.[1-9][0-9]*(?![\\s\\S])"` and if `standard_version` is present, it equals `"1.4"`]; when [has `added.budget.http_requests` and if `added.budget.http_requests` is present, it has JSON type `"null"`] OR formats `1.4` when [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it satisfies pattern `"^1\\.4\\.[1-9][0-9]*(?![\\s\\S])"` and if `standard_version` is present, it equals `"1.4"`]; when [has `added.budget.input_tokens` and if `added.budget.input_tokens` is present, it has JSON type `"null"`] OR formats `1.4` when [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it satisfies pattern `"^1\\.4\\.[1-9][0-9]*(?![\\s\\S])"` and if `standard_version` is present, it equals `"1.4"`]; when [has `added.budget.model_calls` and if `added.budget.model_calls` is present, it has JSON type `"null"`] OR formats `1.4` when [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it satisfies pattern `"^1\\.4\\.[1-9][0-9]*(?![\\s\\S])"` and if `standard_version` is present, it equals `"1.4"`]; when [has `added.budget.output_tokens` and if `added.budget.output_tokens` is present, it has JSON type `"null"`].
- Requiredness: `added.budget.unknown_reasons.model_calls` is required in its containing object in formats `1.4` when [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it satisfies pattern `"^1\\.4\\.[1-9][0-9]*(?![\\s\\S])"` and if `standard_version` is present, it equals `"1.4"`]; when [has `added.budget.model_calls` and if `added.budget.model_calls` is present, it has JSON type `"null"`].
- Prohibitions: In formats `1.4`, at `added.budget.unknown_reasons.model_calls`, refuse [equals `"not_applicable_no_language_model"`] when [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it satisfies pattern `"^1\\.4\\.[1-9][0-9]*(?![\\s\\S])"` and if `standard_version` is present, it equals `"1.4"`].

<a id="contract-6493689fab32e86d"></a>

## Field `record:added.budget.unknown_reasons/http_requests`

Meaning: The closed reason why the HTTP-request total is null. It is required exactly when that total is null and forbidden when the total is known; the no-language-model token reason is not permitted for this field.

Representation: Use Form 1.
- Form 1: the [$defs/BudgetNullReason](serialized-types.md#contract-605266e7d5fb3dec) representation.

Applicability: For `added.budget.unknown_reasons.http_requests`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.budget` is required in its containing object; then `added.budget.unknown_reasons` is required in its containing object in formats `1.4` when [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it satisfies pattern `"^1\\.4\\.[1-9][0-9]*(?![\\s\\S])"` and if `standard_version` is present, it equals `"1.4"`]; when [has `added.budget.http_requests` and if `added.budget.http_requests` is present, it has JSON type `"null"`] OR formats `1.4` when [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it satisfies pattern `"^1\\.4\\.[1-9][0-9]*(?![\\s\\S])"` and if `standard_version` is present, it equals `"1.4"`]; when [has `added.budget.input_tokens` and if `added.budget.input_tokens` is present, it has JSON type `"null"`] OR formats `1.4` when [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it satisfies pattern `"^1\\.4\\.[1-9][0-9]*(?![\\s\\S])"` and if `standard_version` is present, it equals `"1.4"`]; when [has `added.budget.model_calls` and if `added.budget.model_calls` is present, it has JSON type `"null"`] OR formats `1.4` when [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it satisfies pattern `"^1\\.4\\.[1-9][0-9]*(?![\\s\\S])"` and if `standard_version` is present, it equals `"1.4"`]; when [has `added.budget.output_tokens` and if `added.budget.output_tokens` is present, it has JSON type `"null"`].
- Requiredness: `added.budget.unknown_reasons.http_requests` is required in its containing object in formats `1.4` when [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it satisfies pattern `"^1\\.4\\.[1-9][0-9]*(?![\\s\\S])"` and if `standard_version` is present, it equals `"1.4"`]; when [has `added.budget.http_requests` and if `added.budget.http_requests` is present, it has JSON type `"null"`].
- Prohibitions: In formats `1.4`, at `added.budget.unknown_reasons.http_requests`, refuse [equals `"not_applicable_no_language_model"`] when [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it satisfies pattern `"^1\\.4\\.[1-9][0-9]*(?![\\s\\S])"` and if `standard_version` is present, it equals `"1.4"`].

<a id="contract-b31fe3661ae1961b"></a>

## Field `record:added.budget.unknown_reasons/input_tokens`

Meaning: The closed reason why the input-token total is null. It is required exactly when that total is null and forbidden when the total is known; the no-language-model reason requires no model in the complete card-producing scope, model metadata none and a known zero model-call total.

Representation: Use Form 1.
- Form 1: the [$defs/BudgetNullReason](serialized-types.md#contract-605266e7d5fb3dec) representation.

Applicability: For `added.budget.unknown_reasons.input_tokens`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.budget` is required in its containing object; then `added.budget.unknown_reasons` is required in its containing object in formats `1.4` when [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it satisfies pattern `"^1\\.4\\.[1-9][0-9]*(?![\\s\\S])"` and if `standard_version` is present, it equals `"1.4"`]; when [has `added.budget.http_requests` and if `added.budget.http_requests` is present, it has JSON type `"null"`] OR formats `1.4` when [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it satisfies pattern `"^1\\.4\\.[1-9][0-9]*(?![\\s\\S])"` and if `standard_version` is present, it equals `"1.4"`]; when [has `added.budget.input_tokens` and if `added.budget.input_tokens` is present, it has JSON type `"null"`] OR formats `1.4` when [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it satisfies pattern `"^1\\.4\\.[1-9][0-9]*(?![\\s\\S])"` and if `standard_version` is present, it equals `"1.4"`]; when [has `added.budget.model_calls` and if `added.budget.model_calls` is present, it has JSON type `"null"`] OR formats `1.4` when [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it satisfies pattern `"^1\\.4\\.[1-9][0-9]*(?![\\s\\S])"` and if `standard_version` is present, it equals `"1.4"`]; when [has `added.budget.output_tokens` and if `added.budget.output_tokens` is present, it has JSON type `"null"`].
- Requiredness: `added.budget.unknown_reasons.input_tokens` is required in its containing object in formats `1.4` when [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it satisfies pattern `"^1\\.4\\.[1-9][0-9]*(?![\\s\\S])"` and if `standard_version` is present, it equals `"1.4"`]; when [has `added.budget.input_tokens` and if `added.budget.input_tokens` is present, it has JSON type `"null"`].
- Prohibitions: None additional at this path.

<a id="contract-9d9caf247754c52e"></a>

## Field `record:added.budget.unknown_reasons/output_tokens`

Meaning: The closed reason why the output-token total is null. It is required exactly when that total is null and forbidden when the total is known; the no-language-model reason requires no model in the complete card-producing scope, model metadata none and a known zero model-call total.

Representation: Use Form 1.
- Form 1: the [$defs/BudgetNullReason](serialized-types.md#contract-605266e7d5fb3dec) representation.

Applicability: For `added.budget.unknown_reasons.output_tokens`:
- Formats: `1.0–1.4`.
- Containment: `$` is the required card object; then `added` is required in its containing object; then `added.budget` is required in its containing object; then `added.budget.unknown_reasons` is required in its containing object in formats `1.4` when [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it satisfies pattern `"^1\\.4\\.[1-9][0-9]*(?![\\s\\S])"` and if `standard_version` is present, it equals `"1.4"`]; when [has `added.budget.http_requests` and if `added.budget.http_requests` is present, it has JSON type `"null"`] OR formats `1.4` when [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it satisfies pattern `"^1\\.4\\.[1-9][0-9]*(?![\\s\\S])"` and if `standard_version` is present, it equals `"1.4"`]; when [has `added.budget.input_tokens` and if `added.budget.input_tokens` is present, it has JSON type `"null"`] OR formats `1.4` when [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it satisfies pattern `"^1\\.4\\.[1-9][0-9]*(?![\\s\\S])"` and if `standard_version` is present, it equals `"1.4"`]; when [has `added.budget.model_calls` and if `added.budget.model_calls` is present, it has JSON type `"null"`] OR formats `1.4` when [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it satisfies pattern `"^1\\.4\\.[1-9][0-9]*(?![\\s\\S])"` and if `standard_version` is present, it equals `"1.4"`]; when [has `added.budget.output_tokens` and if `added.budget.output_tokens` is present, it has JSON type `"null"`].
- Requiredness: `added.budget.unknown_reasons.output_tokens` is required in its containing object in formats `1.4` when [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it satisfies pattern `"^1\\.4\\.[1-9][0-9]*(?![\\s\\S])"` and if `standard_version` is present, it equals `"1.4"`]; when [has `added.budget.output_tokens` and if `added.budget.output_tokens` is present, it has JSON type `"null"`].
- Prohibitions: None additional at this path.
