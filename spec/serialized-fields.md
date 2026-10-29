# Serialized card field contracts

These are normative field and reusable-type entries for the card formats named in [README](README.md). Read them together with the conceptual meanings in [the field reference](fields.md), the logical types in [logical-types.md](logical-types.md) and the serialized paths in [mapping](mapping.md).

## Reading the entries

A required member must be supplied only when its containing value exists as an object and its representation branch and conditions apply. Listing a member of an optional object or array item does not require that object or any array item to exist. Root card members are the exception: their containing object is the card itself. An object constraint does not require members of a null or string alternative. Array `items` constraints apply to every supplied element; `contains` constrains at least one matching element.

`if` tests a condition; presence tested inside it is not itself a card requirement. A `then` requirement applies when the condition matches, and an `else` requirement when it does not. `not` forbids its matching form. `dependentRequired` makes a member required when its named trigger exists. `allOf` combines constraints; `anyOf` selects at least one form; `oneOf` selects exactly one. Conditions on nested properties do not require those properties to exist unless a presence test also says so.

Format availability in README still applies before a shared entry is used. A field introduced in a later format cannot be supplied to an earlier card just because its reusable type is listed here. The index's possible formats are a conservative context bound, not permission to bypass a version prohibition. Values and their source bindings retain the author/added distinction; these contracts do not turn every catalogue field into a mandatory field.

The entry keys use `record:` for a containing serialized object, `type:` for a reusable definition and `wrapper:` for a source-bound value form. `layers` record keys apply in either zone. `[]` means one supplied array element, `{}` one map value. The [JSON index](serialized-field-contracts.json) names each bound serialized path and its exact form and conditions. Within one variant its conditions and dependency triggers apply together; separate variants are alternatives. A then branch requires a matching predicate and an else branch its nonmatch. Choice records bind the selected representation form. A type-member binding `@type` is shared by each use of that type. A condition scope `@parent` names the containing object, `$` the card, and `@ancestor` plus a suffix identifies the ancestor by the path from that ancestor to the parent. Different array or reference instances do not borrow each other's conditions.

The root entry's `constraints` preserve the root composition and version clauses, including prohibitions that do not create positive field obligations. A form's `type_ref` links a Type entry below. `members` lists object keys, `required` lists keys required by that form, and `additional_properties: false` closes the object. `items`, the choice operators, literal/enum values and the numeric/text bounds retain their stated JSON meanings. Formats, patterns and digests describe serialization; source assertions are still governed by the source-binding rules.

Each Meaning, Representation and Applicability paragraph is part of its entry's declared contract. The index binds the retained paragraphs and the forms they describe. Coverage checks verify those bindings and conditional joins; explanatory sufficiency is assessed in review. Validation of these contracts does not assess scientific content.

<a id="contract-2a9216171b9ca9cb"></a>

## Relation `between-card-relations`

Meaning: The detached relations artifact is the single authoritative store of typed edges between card versions. Card-local atom requires/contradicts links and the predicate of an atom triple have their own local roles; they do not create a second inter-card store. A pair brief repeats a relation and must follow the detached record when they disagree.

Representation: Use `ohf:hypothesis-relations@1` with its `edges` array, under [Relations and pair briefs](README.md#relations-and-pair-briefs). Each edge binds source and target card versions and their hashes, its type, basis, rationale, author and time. The hypothesis card has no top-level `relations` or `edges` member.

Applicability: Use the detached artifact when recording a relation between cards. Atom links and triple predicates remain inside their documented card fields; they are not an alternative serialization of the detached artifact.

<a id="contract-a1cc086c8485feef"></a>

## Type `type:card`

Meaning: Closed root record of one hypothesis card, separating card identity, proposition identity, source-author assertions, added values, search labels and pinned vocabularies.

Representation: JSON object; the named object members are `added`, `author`, `content_hash`, `facets`, `id`, `identity`, `schema`, `standard_version`, `version`, `vocabularies`; the object form requires `added`, `author`, `content_hash`, `facets`, `id`, `identity`, `schema`, `standard_version`, `version`, `vocabularies`; other object members are refused. Each named root member has its field entry below.

Applicability: Every card is this root object. Its root required members are unconditional; optional nested records and their representation branches retain their own conditional requirements. The root constraints in the index retain the format-specific conditional requirements and prohibitions; read them with the per-version sections of README.

<a id="contract-32d313b727f157b2"></a>

## Type `type:$defs/ChallengeSearch`

Meaning: `added.challenge_search`: the query identifiers, the artifacts inspected, the `outcome` (`found`, `not_found` or `incomplete`) and the evidence lines found.

Representation: JSON object; all of these forms: (if the object has `outcome` and if `outcome` is present, it satisfies (the value equals `"found"`), the then-form is the `query_ids` member must satisfy minimum item count `1`; the `evidence_refs` member must satisfy minimum item count `1`; the named object members are `evidence_refs`, `query_ids`; if the object has `outcome` and if `outcome` is present, it satisfies (the value equals `"not_found"`), the then-form is the `query_ids` member must satisfy minimum item count `1`; the `evidence_refs` member must satisfy maximum item count `0`; the named object members are `evidence_refs`, `query_ids`); the `outcome` discriminator uses one of `"found"`, `"not_found"`, `"incomplete"`; the named object members are `evidence_refs`, `inspected_artifacts`, `outcome`, `query_ids`; the object form requires `evidence_refs`, `inspected_artifacts`, `outcome`, `query_ids`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-45679992d9c63715"></a>

## Type `type:$defs/Gap`

Meaning: One entry of `added.gaps`: the catalogue `path`, a `disposition`, a `reason`, the `query_ids` and `inspected_artifacts` behind it, and a `scope_ref` when the disposition is `not_applicable_scope`. A `searched_not_found` gap names at least one query. See [Gaps](README.md#gaps).

Representation: JSON object; all of these forms: (if the object has `disposition` and if `disposition` is present, it satisfies (the value equals `"searched_not_found"`), the then-form is the `query_ids` member must satisfy minimum item count `1`; the named object members are `query_ids`; if the object has `disposition` and if `disposition` is present, it satisfies (the value equals `"not_applicable_scope"`), the then-form is the object form requires `scope_ref`); the `disposition` discriminator uses one of `"not_applicable_contract"`, `"not_applicable_scope"`, `"searched_not_found"`, `"not_supplied"`, `"budget_exhausted"`, `"blocked"`, `"source_excluded"`, `"unknown_source_scope"`, `"converter_error"`; the named object members are `disposition`, `inspected_artifacts`, `path`, `query_ids`, `reason`, `scope_ref`; the object form requires `disposition`, `inspected_artifacts`, `path`, `query_ids`, `reason`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-41131028258d38eb"></a>

## Type `type:$defs/Logical:AgentReference`

Meaning: Reference identifying the person, organization or system responsible for the attributed scientific content.

Representation: the [`$defs/Logical:Reference`](#contract-2fdc5f73fbc53d22) form.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-30f44253cd772007"></a>

## Type `type:$defs/Logical:Assessment`

Meaning: Source-literal assessment text; it is not an invented normalized score. Attribution belongs to its surrounding source/assessment record.

Representation: the [`$defs/Logical:SourceText`](#contract-5f4e9caba2d3f99d) form.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-9bd085a265798485"></a>

## Type `type:$defs/Logical:Boolean`

Meaning: Explicit true or false declaration for the proposition named by the field, not a guess from an omitted value.

Representation: JSON boolean.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-5a488a9ff0ff0358"></a>

## Type `type:$defs/Logical:ByteArtifact`

Meaning: Original bytes represented by retained source text or an artifact reference that binds exact retained bytes by digest.

Representation: at least one of these forms: (the [`$defs/Logical:SourceText`](#contract-5f4e9caba2d3f99d) form; the [`$defs/artifact_ref`](#contract-fcb6148ec97a0857) form).

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-2f35fd3ebe3ba0cc"></a>

## Type `type:$defs/Logical:Contribution`

Meaning: Attribution of a particular contribution to its agent, role and scope, distinct from the converter attribution.

Representation: JSON object; the named object members are `agent`, `role`, `scope`; the object form requires `agent`, `role`, `scope`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-427abdfd1bed5c11"></a>

## Type `type:$defs/Logical:DistributionOrAssessment`

Meaning: Source-literal predictive distribution, interval or event-probability assessment with its stated target and scale.

Representation: the [`$defs/Logical:SourceText`](#contract-5f4e9caba2d3f99d) form.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-dbb3ec5718ebc2f5"></a>

## Type `type:$defs/Logical:EvidenceArtifact`

Meaning: A retained artifact named by `artifact`, its `sha256` and a `locator` inside it.

Representation: JSON object; the named object members are `artifact`, `locator`, `sha256`; the object form requires `artifact`, `locator`, `sha256`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-e12951d7204531dd"></a>

## Type `type:$defs/Logical:EvidenceAssessment`

Meaning: Source-literal assessment of validation evidence bound to the stated prediction/readout and its conditions.

Representation: the [`$defs/Logical:SourceText`](#contract-5f4e9caba2d3f99d) form.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-193ef698efa46495"></a>

## Type `type:$defs/Logical:EvidenceAttribution`

Meaning: Why an evidence line has its agent type and knowledge level: `line_id`, `agent_type_scope`, `agent_justification` and `knowledge_level_justification`.

Representation: JSON object; the named object members are `agent_justification`, `agent_type_scope`, `knowledge_level_justification`, `line_id`; the object form requires `agent_justification`, `agent_type_scope`, `knowledge_level_justification`, `line_id`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-c472a949d87e5b15"></a>

## Type `type:$defs/Logical:EvidenceItem`

Meaning: One item of an evidence line: source text, a `Logical:EvidenceArtifact` or a `Logical:EvidenceAttribution`.

Representation: at least one of these forms: (the [`$defs/Logical:SourceText`](#contract-5f4e9caba2d3f99d) form; the [`$defs/Logical:EvidenceArtifact`](#contract-dbb3ec5718ebc2f5) form; the [`$defs/Logical:EvidenceAttribution`](#contract-193ef698efa46495) form).

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-5920e6aae7b75814"></a>

## Type `type:$defs/Logical:FieldSource`

Meaning: Provenance of one serialized field: its field path, exact artifact digest and locator inside that artifact.

Representation: JSON object; the named object members are `artifact_sha256`, `locator`, `path`; the object form requires `artifact_sha256`, `locator`, `path`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-106be66d5d6d16f9"></a>

## Type `type:$defs/Logical:Identifier`

Meaning: Nonblank source-literal identity of the proposition, record or entity named by its field; the field supplies the namespace.

Representation: the [`$defs/Logical:SourceText`](#contract-5f4e9caba2d3f99d) form.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-7702a5e5964f5c48"></a>

## Type `type:$defs/Logical:IdentifierOrLocator`

Meaning: Source-literal persistent identifier or unresolved source locator, without fabricating a resolved identity.

Representation: the [`$defs/Logical:SourceText`](#contract-5f4e9caba2d3f99d) form.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-d2fc3ac7bf041eb9"></a>

## Type `type:$defs/Logical:Interval`

Meaning: Source-literal range or interval with its origin and units retained.

Representation: the [`$defs/Logical:SourceText`](#contract-5f4e9caba2d3f99d) form.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-f695b07f7893edc5"></a>

## Type `type:$defs/Logical:IntervalAndRule`

Meaning: Source-literal equivalence interval and decision rule; absence of significance is not substituted for equivalence.

Representation: the [`$defs/Logical:SourceText`](#contract-5f4e9caba2d3f99d) form.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-7eda7918ed2b5b70"></a>

## Type `type:$defs/Logical:IntervalAndSource`

Meaning: Confidence-interval record for a reported estimate, with lower/upper endpoints, confidence level, contrast and scale.

Representation: at least one of these forms: (the [`$defs/Logical:SourceText`](#contract-5f4e9caba2d3f99d) form; JSON object; the named object members are `contrast`, `level`, `lower`, `scale`, `upper`; the object form requires `contrast`, `level`, `lower`, `scale`, `upper`; other object members are refused).

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-78c5049a3bf73ed8"></a>

## Type `type:$defs/Logical:Intervention`

Meaning: Source-literal designation of one intervention in a combination or comparison.

Representation: the [`$defs/Logical:SourceText`](#contract-5f4e9caba2d3f99d) form.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-85e151bcbfad144d"></a>

## Type `type:$defs/Logical:PredictionOrOutcomeReference`

Meaning: Source-literal reference to the prediction or observed outcome named by the adverse-effect record.

Representation: the [`$defs/Logical:Reference`](#contract-2fdc5f73fbc53d22) form.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-55fe31d3c004d0f0"></a>

## Type `type:$defs/Logical:ProtocolDiscrepancy`

Meaning: A stated difference between a protocol and what was done: its `kind`, `details` and source `locators`.

Representation: JSON object; the named object members are `details`, `kind`, `locators`; the object form requires `details`, `kind`, `locators`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-b1ee3d91a1a2aa16"></a>

## Type `type:$defs/Logical:Qualifier`

Meaning: Qualification retained as source text or as the closed kind-and-text record; it does not silently change the qualified claim.

Representation: at least one of these forms: (the [`$defs/Logical:SourceText`](#contract-5f4e9caba2d3f99d) form; JSON object; the named object members are `kind`, `text`; the object form requires `kind`, `text`; other object members are refused).

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-1455031b13a5c917"></a>

## Type `type:$defs/Logical:Quantity`

Meaning: Source-literal amount with the stated unit, denominator and administration or measurement basis.

Representation: the [`$defs/Logical:SourceText`](#contract-5f4e9caba2d3f99d) form.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-c861c8a59e3f1630"></a>

## Type `type:$defs/Logical:QuantityAndSource`

Meaning: Source-literal measured amount or count, with its source binding retained by the surrounding record.

Representation: the [`$defs/Logical:SourceText`](#contract-5f4e9caba2d3f99d) form.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-3d9142ac58c48f21"></a>

## Type `type:$defs/Logical:QuantityInterval`

Meaning: Source-literal amount range and conditions to which the stated response shape applies.

Representation: the [`$defs/Logical:SourceText`](#contract-5f4e9caba2d3f99d) form.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-8c318e09adcd03dc"></a>

## Type `type:$defs/Logical:QuantityOrInterval`

Meaning: Source-literal quantity or interval, keeping its unit, origin and stated precision rather than introducing normalized numbers.

Representation: the [`$defs/Logical:SourceText`](#contract-5f4e9caba2d3f99d) form.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-55cadf2295c068b1"></a>

## Type `type:$defs/Logical:QuantityOrRule`

Meaning: Source-literal decision threshold or rule, retaining units and strictness as stated.

Representation: the [`$defs/Logical:SourceText`](#contract-5f4e9caba2d3f99d) form.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-2fdc5f73fbc53d22"></a>

## Type `type:$defs/Logical:Reference`

Meaning: Reference to another value, retained artifact, external resource or unavailable source; a source-literal reference may also be retained as text.

Representation: at least one of these forms: (the [`$defs/Logical:SourceText`](#contract-5f4e9caba2d3f99d) form; the [`$defs/reference`](#contract-fcabd8185281480c) form).

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-48880576b1a013f7"></a>

## Type `type:$defs/Logical:RelatedArtifact`

Meaning: A related artifact with its `role` and the SHA-256 of its retained bytes.

Representation: JSON object; the named object members are `artifact`, `retained_bytes_sha256`, `role`; the object form requires `artifact`, `retained_bytes_sha256`, `role`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-21978b3bb9613cde"></a>

## Type `type:$defs/Logical:RelationRecord`

Meaning: Source-literal description of a multi-arm ordering or interaction contrast, not a second store of inter-card edges.

Representation: the [`$defs/Logical:SourceText`](#contract-5f4e9caba2d3f99d) form.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-8dc6cd3cf8c3b282"></a>

## Type `type:$defs/Logical:Retraction`

Meaning: Retraction information retained either as nonblank source text or by a reference to retained artifact bytes.

Representation: at least one of these forms: (the [`$defs/Logical:SourceText`](#contract-5f4e9caba2d3f99d) form; the [`$defs/artifact_ref`](#contract-fcb6148ec97a0857) form).

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-cfd2a09e683ae269"></a>

## Type `type:$defs/Logical:RightsRecord`

Meaning: Source-stated rights text or an explicit RightsTerms record describing what the retained terms establish.

Representation: at least one of these forms: (the [`$defs/Logical:SourceText`](#contract-5f4e9caba2d3f99d) form; the [`$defs/Logical:RightsTerms`](#contract-a6c1313afda334f4) form).

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-a6c1313afda334f4"></a>

## Type `type:$defs/Logical:RightsTerms`

Meaning: Recorded rights and permission conditions, with publication_allowed, spdx, basis and conditions; the record does not itself grant permission.

Representation: JSON object; all of these forms: (if the object has `usage` and if `usage` is present, it satisfies (the value equals `"publication_permitted_under_recorded_terms"`), the then-form is the `publication_allowed` discriminator uses the literal `true`; the `basis` discriminator uses one of `"license"`, `"permission_with_attribution"`, `"public_domain_term"`; the `publication_allowed` member must satisfy the literal `true`; the `basis` member must satisfy one of `"license"`, `"permission_with_attribution"`, `"public_domain_term"`; the named object members are `basis`, `publication_allowed`; if the object has `usage` and if `usage` is present, it satisfies (the value is one of `"publication_not_permitted"`, `"internal_only"`), the then-form is the `publication_allowed` discriminator uses the literal `false`; the `publication_allowed` member must satisfy the literal `false`; the named object members are `publication_allowed`; if the object has `usage` and if `usage` is present, it satisfies (the value equals `"publication_not_confirmed"`), the then-form is the `publication_allowed` discriminator uses one of `false`, `null`; the `publication_allowed` member must satisfy one of `false`, `null`; the named object members are `publication_allowed`; if the object has `basis` and if `basis` is present, it satisfies (the value equals `"permission_with_attribution"`), the then-form is the `spdx` discriminator uses the literal `null`; the `spdx` member must satisfy the literal `null`; the named object members are `spdx`; if the object has `publication_allowed` and if `publication_allowed` is present, it satisfies (the value equals `true`), the then-form is the `basis` discriminator uses one of `"license"`, `"permission_with_attribution"`, `"public_domain_term"`; the `basis` member must satisfy one of `"license"`, `"permission_with_attribution"`, `"public_domain_term"`; the named object members are `basis`); the named object members are `attribution`, `basis`, `conditions`, `label`, `publication_allowed`, `scope`, `spdx`, `url`, `usage`; the object form requires `basis`, `conditions`, `publication_allowed`, `spdx`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-c246a8f0984cca3a"></a>

## Type `type:$defs/Logical:SourceBoundRecord`

Meaning: Source-literal record whose provenance remains attached to the containing field rather than inferred from a label.

Representation: the [`$defs/Logical:SourceText`](#contract-5f4e9caba2d3f99d) form.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-86567fd1dde7ba35"></a>

## Type `type:$defs/Logical:SourceExtension`

Meaning: One retained external section in `appendix.source_extensions`: source text, a `Logical:ProtocolDiscrepancy` or a `Logical:RelatedArtifact`.

Representation: at least one of these forms: (the [`$defs/Logical:SourceText`](#contract-5f4e9caba2d3f99d) form; the [`$defs/Logical:ProtocolDiscrepancy`](#contract-55fe31d3c004d0f0) form; the [`$defs/Logical:RelatedArtifact`](#contract-48880576b1a013f7) form).

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-5f4e9caba2d3f99d"></a>

## Type `type:$defs/Logical:SourceText`

Meaning: A nonblank string, kept as the source gives it.

Representation: JSON string; pattern `\S`; minimum length `1`.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-c16dd742a8e70155"></a>

## Type `type:$defs/Logical:Term`

Meaning: Term kept in the source wording. A controlled designation is additionally supplied only where the particular field and format require it.

Representation: the [`$defs/Logical:SourceText`](#contract-5f4e9caba2d3f99d) form.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-c78b699a312e5abe"></a>

## Type `type:$defs/Logical:Text`

Meaning: Nonblank source-literal wording for the claim or description named by the field.

Representation: the [`$defs/Logical:SourceText`](#contract-5f4e9caba2d3f99d) form.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-c9b7ddb008296d7a"></a>

## Type `type:$defs/Logical:TextAndAttribution`

Meaning: Source-literal limitation or commentary with the surrounding record retaining who stated it.

Representation: the [`$defs/Logical:SourceText`](#contract-5f4e9caba2d3f99d) form.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-d1a323ac0d7f86a3"></a>

## Type `type:$defs/Logical:TextAndEvidence`

Meaning: Source-literal limitation and its evidence binding, without transferring support to a different population.

Representation: the [`$defs/Logical:SourceText`](#contract-5f4e9caba2d3f99d) form.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-04b60e40fa130fa3"></a>

## Type `type:$defs/Logical:TextAndQuantity`

Meaning: Source-literal description of what varies along the response curve and the associated quantity or unit.

Representation: the [`$defs/Logical:SourceText`](#contract-5f4e9caba2d3f99d) form.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-133d5141fa289a09"></a>

## Type `type:$defs/Logical:TextAndSource`

Meaning: Source-literal justification with the source binding supplied by its surrounding value.

Representation: the [`$defs/Logical:SourceText`](#contract-5f4e9caba2d3f99d) form.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-1dd04ce622a66c35"></a>

## Type `type:$defs/Logical:TextOrArtifact`

Meaning: Source-literal proposed experiment or artifact description in the forms this type permits.

Representation: at least one of these forms: (the [`$defs/Logical:SourceText`](#contract-5f4e9caba2d3f99d) form; the [`$defs/artifact_ref`](#contract-fcb6148ec97a0857) form).

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-ff59728e89881512"></a>

## Type `type:$defs/Logical:TextOrRecord`

Meaning: Source-literal account of the condition or system named by its field; arbitrary replacement objects are not introduced.

Representation: the [`$defs/Logical:SourceText`](#contract-5f4e9caba2d3f99d) form.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-c0a8fd82dd2b1209"></a>

## Type `type:$defs/Logical:TextOrReference`

Meaning: Source-literal designation or reference kept as the source states it; no missing target is fabricated.

Representation: the [`$defs/Logical:Reference`](#contract-2fdc5f73fbc53d22) form.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-cb58de0e2486216c"></a>

## Type `type:$defs/Logical:TextOrTerm`

Meaning: Source wording of the named population characteristic or other term-bearing field, without inventing an ontology mapping.

Representation: the [`$defs/Logical:SourceText`](#contract-5f4e9caba2d3f99d) form.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-c04b3c3ce45f6a16"></a>

## Type `type:$defs/Logical:TranslationRecord`

Meaning: Source-literal account of the original language/text, the translation and the translator attribution.

Representation: the [`$defs/Logical:SourceText`](#contract-5f4e9caba2d3f99d) form.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-1eb245ea024490f7"></a>

## Type `type:$defs/Logical:VerifiedQuotation`

Meaning: Quoted source wording kept without silent rewriting; verification and reuse metadata remain separately recorded.

Representation: the [`$defs/Logical:SourceText`](#contract-5f4e9caba2d3f99d) form.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-7a4393c1293d6c62"></a>

## Type `type:$defs/Logical:Version`

Meaning: Positive integer revision number of the record whose version this field names.

Representation: JSON integer; minimum `1`.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-491e17b7e4de7742"></a>

## Type `type:$defs/Logical:VersionReference`

Meaning: Reference to a particular card revision, written as its h_ identifier, an @ sign and a positive integer version.

Representation: JSON string; pattern `^h_[a-z0-9-]+@[1-9][0-9]*(?![\s\S])`.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-9cf42260f2b7f46a"></a>

## Type `type:$defs/TestRecordAdded`

Meaning: One intermediate test in `predictions[].intermediate_tests[]`, in the author or added zone: `observable`, `h0`, `h1`, `test` and `status` (`planned`, `registered`, `ongoing`, `completed`, `stopped` or `unknown`), with an optional `validity_justification`.

Representation: JSON object; the named object members are `h0`, `h1`, `observable`, `status`, `test`, `validity_justification`; the object form requires `h0`, `h1`, `observable`, `status`, `test`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-1cb09a5f924746d5"></a>

## Type `type:$defs/TestRecordAuthor`

Meaning: One intermediate test in `predictions[].intermediate_tests[]`, in the author or added zone: `observable`, `h0`, `h1`, `test` and `status` (`planned`, `registered`, `ongoing`, `completed`, `stopped` or `unknown`), with an optional `validity_justification`.

Representation: JSON object; the named object members are `h0`, `h1`, `observable`, `status`, `test`, `validity_justification`; the object form requires `h0`, `h1`, `observable`, `status`, `test`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-a74f0228af839550"></a>

## Type `type:$defs/added:core.alternative_explanations[]`

Meaning: added-zone representation of this field: Source-grounded alternative explanations outside the pinned comparison pool, retaining shared observations and distinguishing predictions. In-pool comparisons use pair-level diagnostics.

Representation: JSON object; the named object members are `assessment`, `src`, `value`; the object form requires `src`, `value`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-b101f15c66c4c26f"></a>

## Type `type:$defs/added:core.explains[]`

Meaning: added-zone representation of this field: Observations the hypothesis accounts for. Each item records the observation, its current status (unexplained, contested, explained by a rival hypothesis, or explained by an accepted account), whether the hypothesis explains it directly or as a consequence, and the atoms or predictions that do the explaining. Only unexplained and contested observations count as gaps in knowledge. Serves the question: which gaps in knowledge would the hypothesis close if confirmed?

Representation: JSON object; the named object members are `assessment`, `src`, `value`; the object form requires `src`, `value`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-94eddaa1c06d9be1"></a>

## Type `type:$defs/added:core.first_proposed`

Meaning: added-zone representation of this field: When the idea was first proposed: a date at the stated precision, the record that shows it, and whether the date comes from the author's statement or from a bounded search. A bounded search names its search scope.

Representation: JSON object; the named object members are `assessment`, `src`, `value`; the object form requires `src`, `value`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-bc5b80ea6121b487"></a>

## Type `type:$defs/added:core.novelty_assessment`

Meaning: added-zone representation of this field: Bounded, source-grounded assessment of new and shared content with retained search or review evidence.

Representation: JSON object; the named object members are `assessment`, `src`, `value`; the object form requires `src`, `value`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-997116e471edfeea"></a>

## Type `type:$defs/added:core.opens[]`

Meaning: added-zone representation of this field: New questions that the hypothesis makes worth asking, why they are not asked today and, when known, the method that would answer them. Serves the question: which new directions would the hypothesis open?

Representation: JSON object; the named object members are `assessment`, `src`, `value`; the object form requires `src`, `value`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-3686b254d270680e"></a>

## Type `type:$defs/added:core.potential_benefit`

Meaning: added-zone representation of this field: Source-grounded potential benefit, target system, causal bridge, horizon and constraints without an unsupported effect estimate.

Representation: JSON object; the named object members are `assessment`, `src`, `value`; the object form requires `src`, `value`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-aa548ffb2ac96596"></a>

## Type `type:$defs/added:core.reinterprets[]`

Meaning: added-zone representation of this field: Existing findings that the hypothesis reads differently: the finding, its current interpretation, the proposed interpretation and the atoms that ground it. Serves the question: which existing data would the hypothesis make us reinterpret?

Representation: JSON object; the named object members are `assessment`, `src`, `value`; the object form requires `src`, `value`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-ce7a5d27a3f2e069"></a>

## Type `type:$defs/added:core.testability`

Meaning: added-zone representation of this field: Whether the claim can be tested in any system, in principle and in practice, with a justification and the cheapest known test. When a human study is the cheapest test, the test refers to profile.human_testability instead of restating it.

Representation: JSON object; the named object members are `assessment`, `src`, `value`; the object form requires `src`, `value`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-ebecbcdb25591864"></a>

## Type `type:$defs/added:core.uncertainties[]`

Meaning: added-zone representation of this field: Explicit unresolved scientific questions and their consequences, targets and possible resolution tests.

Representation: JSON object; the named object members are `assessment`, `src`, `value`; the object form requires `src`, `value`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-91e4cfb471effc5e"></a>

## Type `type:$defs/added:evidence.references[].access_context`

Meaning: added-zone representation of this field: Retained retrieval and inspection context distinguishing available material from material actually inspected.

Representation: JSON object; the named object members are `src`, `value`; the object form requires `src`, `value`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-f21ab947262c5a59"></a>

## Type `type:$defs/added:intervention`

Meaning: Intervention conditions in the added zone; supplied details retain their source bindings and controlled terms where required.

Representation: JSON object; the named object members are `agent`, `dose`, `duration`, `formulation`, `intake`, `measured_concentration`, `nominal_concentration`, `regimen`, `route`, `systemic_exposure`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-739feaaee8f3fd2b"></a>

## Type `type:$defs/added:system`

Meaning: Added-zone conditions of the test system or population, with source bindings for supplied details.

Representation: JSON object; the named object members are `age_at_start`, `assessment_age`, `environment`, `kind`, `sex`, `site`, `spatial_scale`, `strain_or_line`, `taxon`, `taxon_id`, `temporal_scale`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-fcb6148ec97a0857"></a>

## Type `type:$defs/artifact_ref`

Meaning: A reference to retained bytes: `kind: "artifact"`, their `sha256` and an optional JSON pointer into them.

Representation: JSON object; the `kind` discriminator uses the literal `"artifact"`; the named object members are `json_pointer`, `kind`, `sha256`; the object form requires `kind`, `sha256`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-e185a8e0c904a691"></a>

## Type `type:$defs/assessment`

Meaning: Who made a judgement and on what: the `assessor`, the `assessed_at` time and an `evidence_ref` to the retained bytes it was made from.

Representation: JSON object; the named object members are `assessed_at`, `assessor`, `evidence_ref`; the object form requires `assessed_at`, `assessor`, `evidence_ref`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-91657139e169d6fe"></a>

## Type `type:$defs/author:core.alternative_explanations[]`

Meaning: author-zone representation of this field: Source-grounded alternative explanations outside the pinned comparison pool, retaining shared observations and distinguishing predictions. In-pool comparisons use pair-level diagnostics.

Representation: JSON object; the named object members are `locator`, `value`; the object form requires `locator`, `value`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-551c44bfb9132537"></a>

## Type `type:$defs/author:core.explains[]`

Meaning: author-zone representation of this field: Observations the hypothesis accounts for. Each item records the observation, its current status (unexplained, contested, explained by a rival hypothesis, or explained by an accepted account), whether the hypothesis explains it directly or as a consequence, and the atoms or predictions that do the explaining. Only unexplained and contested observations count as gaps in knowledge. Serves the question: which gaps in knowledge would the hypothesis close if confirmed?

Representation: JSON object; the named object members are `locator`, `value`; the object form requires `locator`, `value`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-7113e962a952f91c"></a>

## Type `type:$defs/author:core.first_proposed`

Meaning: author-zone representation of this field: When the idea was first proposed: a date at the stated precision, the record that shows it, and whether the date comes from the author's statement or from a bounded search. A bounded search names its search scope.

Representation: JSON object; the named object members are `locator`, `value`; the object form requires `locator`, `value`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-ec03f6dcebd67897"></a>

## Type `type:$defs/author:core.novelty_assessment`

Meaning: author-zone representation of this field: Bounded, source-grounded assessment of new and shared content with retained search or review evidence.

Representation: JSON object; the named object members are `locator`, `value`; the object form requires `locator`, `value`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-aa76938bd4a6e957"></a>

## Type `type:$defs/author:core.opens[]`

Meaning: author-zone representation of this field: New questions that the hypothesis makes worth asking, why they are not asked today and, when known, the method that would answer them. Serves the question: which new directions would the hypothesis open?

Representation: JSON object; the named object members are `locator`, `value`; the object form requires `locator`, `value`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-4860b51781386212"></a>

## Type `type:$defs/author:core.potential_benefit`

Meaning: author-zone representation of this field: Source-grounded potential benefit, target system, causal bridge, horizon and constraints without an unsupported effect estimate.

Representation: JSON object; the named object members are `locator`, `value`; the object form requires `locator`, `value`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-6569b81b8267ec61"></a>

## Type `type:$defs/author:core.reinterprets[]`

Meaning: author-zone representation of this field: Existing findings that the hypothesis reads differently: the finding, its current interpretation, the proposed interpretation and the atoms that ground it. Serves the question: which existing data would the hypothesis make us reinterpret?

Representation: JSON object; the named object members are `locator`, `value`; the object form requires `locator`, `value`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-89c09148d33bbff2"></a>

## Type `type:$defs/author:core.testability`

Meaning: author-zone representation of this field: Whether the claim can be tested in any system, in principle and in practice, with a justification and the cheapest known test. When a human study is the cheapest test, the test refers to profile.human_testability instead of restating it.

Representation: JSON object; the named object members are `locator`, `value`; the object form requires `locator`, `value`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-a80308db671e9a70"></a>

## Type `type:$defs/author:core.uncertainties[]`

Meaning: author-zone representation of this field: Explicit unresolved scientific questions and their consequences, targets and possible resolution tests.

Representation: JSON object; the named object members are `locator`, `value`; the object form requires `locator`, `value`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-4b5a9e9e8a7cae9e"></a>

## Type `type:$defs/author:evidence.references[].access_context`

Meaning: author-zone representation of this field: Retained retrieval and inspection context distinguishing available material from material actually inspected.

Representation: JSON object; the named object members are `locator`, `value`; the object form requires `locator`, `value`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-7db223153e84d113"></a>

## Type `type:$defs/author:intervention`

Meaning: Intervention conditions in the author zone; supplied details retain the source wording and locators.

Representation: JSON object; the named object members are `agent`, `dose`, `duration`, `formulation`, `intake`, `measured_concentration`, `nominal_concentration`, `regimen`, `route`, `systemic_exposure`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-ac455a10f335a496"></a>

## Type `type:$defs/author:system`

Meaning: Author-zone conditions of the test system or population, with source locators for supplied details.

Representation: JSON object; the named object members are `age_at_start`, `assessment_age`, `environment`, `kind`, `sex`, `site`, `spatial_scale`, `strain_or_line`, `taxon`, `temporal_scale`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-5bbc7d13a83ad6e3"></a>

## Type `type:$defs/extended:Duration`

Meaning: A positive `value` with its `unit`.

Representation: JSON object; the named object members are `unit`, `value`; the object form requires `unit`, `value`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-9f657f299f7d22ef"></a>

## Type `type:$defs/extended:MoneyRange`

Meaning: A cost range: `low` and `high` (not negative), a three-letter `currency` code and the price `year`.

Representation: JSON object; the named object members are `currency`, `high`, `low`, `year`; the object form requires `currency`, `high`, `low`, `year`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-d5e5012ac1307fb8"></a>

## Type `type:$defs/extended:added:core.base_rate`

Meaning: added-zone representation of this field: Source-grounded rate in an explicit reference class, with denominator and source horizon preserving its stated precision.

Representation: JSON object; the named object members are `assessment`, `component_sources`, `src`, `value`; the object form requires `src`, `value`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-1baadd67b6fb1667"></a>

## Type `type:$defs/extended:added:evidence.lines[].replication`

Meaning: added-zone representation of this field: Source-supported independent and failed replication evidence with an explicit assessment status.

Representation: JSON object; the named object members are `assessment`, `component_sources`, `src`, `value`; the object form requires `src`, `value`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-4bc4594517e8a41b"></a>

## Type `type:$defs/extended:added:evidence.references[].funding_coi`

Meaning: added-zone representation of this field: Source-reported funding and conflict-of-interest declarations, distinguishing explicit absence from unreported information.

Representation: JSON object; the named object members are `assessment`, `component_sources`, `src`, `value`; the object form requires `src`, `value`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-743502fb04b3b103"></a>

## Type `type:$defs/extended:added:predictions[].existing_data_tests[]`

Meaning: added-zone representation of this field: Identified existing datasets and what each could test, with source-supported access and partial duration or cost estimates. Retaining a reference or access record does not imply possession of the dataset.

Representation: JSON object; the named object members are `assessment`, `component_sources`, `src`, `value`; the object form requires `src`, `value`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-d1afa63489dd757c"></a>

## Type `type:$defs/extended:added:predictions[].resolution`

Meaning: added-zone representation of this field: Source-supported resolution criterion, event or check location, official outcome and separately attributed candidate observations; unavailable components remain gaps.

Representation: JSON object; the named object members are `assessment`, `component_sources`, `src`, `value`; the object form requires `src`, `value`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-c6102fb9143f0c83"></a>

## Type `type:$defs/extended:added:profile.human_testability`

Meaning: added-zone representation of this field: Source-supported human feasibility, ethical constraints, regulatory path and prerequisites, preserving unknown components.

Representation: JSON object; the named object members are `assessment`, `component_sources`, `src`, `value`; the object form requires `src`, `value`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-aa64da26119903a1"></a>

## Type `type:$defs/extended:artifact_ref`

Meaning: A reference to retained bytes: `kind: "artifact"`, their `sha256` and an optional JSON pointer into them.

Representation: JSON object; the `kind` discriminator uses the literal `"artifact"`; the named object members are `json_pointer`, `kind`, `sha256`; the object form requires `kind`, `sha256`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-e821c2899e0b0e87"></a>

## Type `type:$defs/extended:assessment`

Meaning: Who made a judgement and on what: the `assessor`, the `assessed_at` time and an `evidence_ref` to the retained bytes it was made from.

Representation: JSON object; the named object members are `assessed_at`, `assessor`, `evidence_ref`; the object form requires `assessed_at`, `assessor`, `evidence_ref`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-bd1350b38c3096d8"></a>

## Type `type:$defs/extended:author:core.base_rate`

Meaning: author-zone representation of this field: Source-grounded rate in an explicit reference class, with denominator and source horizon preserving its stated precision.

Representation: JSON object; the named object members are `component_locators`, `locator`, `value`; the object form requires `locator`, `value`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-73a65d4ce92a7035"></a>

## Type `type:$defs/extended:author:evidence.lines[].replication`

Meaning: author-zone representation of this field: Source-supported independent and failed replication evidence with an explicit assessment status.

Representation: JSON object; the named object members are `component_locators`, `locator`, `value`; the object form requires `locator`, `value`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-cb6029d5ea274f42"></a>

## Type `type:$defs/extended:author:evidence.references[].funding_coi`

Meaning: author-zone representation of this field: Source-reported funding and conflict-of-interest declarations, distinguishing explicit absence from unreported information.

Representation: JSON object; the named object members are `component_locators`, `locator`, `value`; the object form requires `locator`, `value`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-677f43c9bad0582f"></a>

## Type `type:$defs/extended:author:predictions[].existing_data_tests[]`

Meaning: author-zone representation of this field: Identified existing datasets and what each could test, with source-supported access and partial duration or cost estimates. Retaining a reference or access record does not imply possession of the dataset.

Representation: JSON object; the named object members are `component_locators`, `locator`, `value`; the object form requires `locator`, `value`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-a4f78ffcc1bf1b1f"></a>

## Type `type:$defs/extended:author:predictions[].resolution`

Meaning: author-zone representation of this field: Source-supported resolution criterion, event or check location, official outcome and separately attributed candidate observations; unavailable components remain gaps.

Representation: JSON object; the named object members are `component_locators`, `locator`, `value`; the object form requires `locator`, `value`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-d1747be5cf676a3f"></a>

## Type `type:$defs/extended:author:profile.human_testability`

Meaning: author-zone representation of this field: Source-supported human feasibility, ethical constraints, regulatory path and prerequisites, preserving unknown components.

Representation: JSON object; the named object members are `component_locators`, `locator`, `value`; the object form requires `locator`, `value`; other object members are refused.

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-2334c7b022574eac"></a>

## Type `type:$defs/extended:reference`

Meaning: A reference to one of four targets, named by `kind`: a value in the same card (`card`, with a JSON `pointer`), retained bytes (`artifact`, as `artifact_ref`), an external resource (`external`, with a `uri` and a `limitation`), or a source that could not be obtained (`unavailable`, with a `label` and a `reason`).

Representation: exactly one of these forms: (JSON object; the `kind` discriminator uses the literal `"card"`; the named object members are `kind`, `pointer`; the object form requires `kind`, `pointer`; other object members are refused; JSON object; the `kind` discriminator uses the literal `"artifact"`; the named object members are `json_pointer`, `kind`, `sha256`; the object form requires `kind`, `sha256`; other object members are refused; JSON object; the `kind` discriminator uses the literal `"external"`; the named object members are `kind`, `limitation`, `uri`; the object form requires `kind`, `limitation`, `uri`; other object members are refused; JSON object; the `kind` discriminator uses the literal `"unavailable"`; the named object members are `kind`, `label`, `reason`; the object form requires `kind`, `label`, `reason`; other object members are refused).

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-fcabd8185281480c"></a>

## Type `type:$defs/reference`

Meaning: A reference to one of four targets, named by `kind`: a value in the same card (`card`, with a JSON `pointer`), retained bytes (`artifact`, as `artifact_ref`), an external resource (`external`, with a `uri` and a `limitation`), or a source that could not be obtained (`unavailable`, with a `label` and a `reason`).

Representation: exactly one of these forms: (JSON object; the `kind` discriminator uses the literal `"card"`; the named object members are `kind`, `pointer`; the object form requires `kind`, `pointer`; other object members are refused; JSON object; the `kind` discriminator uses the literal `"artifact"`; the named object members are `json_pointer`, `kind`, `sha256`; the object form requires `kind`, `sha256`; other object members are refused; JSON object; the `kind` discriminator uses the literal `"external"`; the named object members are `kind`, `limitation`, `uri`; the object form requires `kind`, `limitation`, `uri`; other object members are refused; JSON object; the `kind` discriminator uses the literal `"unavailable"`; the named object members are `kind`, `label`, `reason`; the object form requires `kind`, `label`, `reason`; other object members are refused).

Applicability: Use this type only when a supplied referring field selects its form in the declared card format. Object members below apply only to object alternatives; choosing a literal or null alternative does not require object members.

<a id="contract-e3eafc1ddd96d269"></a>

## Field `record:$/added`

Meaning: Values supplied after the author statements, with their sources, gaps and production metadata kept separate from the author zone.

Representation: Alternative permitted forms: JSON object; the named object members are `at`, `budget`, `by`, `challenge_search`, `completeness`, `cutoff_date`, `gaps`, `integrity`, `layers`, `produced_by`, `source_verification`, `sources`; the object form requires `at`, `budget`, `by`, `completeness`, `cutoff_date`, `gaps`, `layers`, `produced_by`, `source_verification`, `sources`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-723449d62bbdb54c"></a>

## Field `record:$/author`

Meaning: Assertions attributed to the source author, with source locators and authorship provenance.

Representation: Alternative permitted forms: JSON object; the named object members are `generation`, `generator`, `layers`, `source`, `submitted_at`; the object form requires `generation`, `generator`, `layers`, `source`, `submitted_at`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-13a947bbb0403df8"></a>

## Field `record:$/content_hash`

Meaning: SHA-256 of the RFC 8785 canonical card with its content_hash member omitted.

Representation: Alternative permitted forms: JSON string; pattern `^sha256:[0-9a-f]{64}(?![\s\S])`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-7bf4b22d4ec5d73b"></a>

## Field `record:$/facets`

Meaning: Whole-card search labels; these labels do not replace the sourced scientific fields.

Representation: Alternative permitted forms: JSON object; the named object members are `intervention_type`, `source_class`, `topic`; the object form requires `source_class`, `topic`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-fe348d119df24449"></a>

## Field `record:$/id`

Meaning: Identifier of this card, using the h_ namespace; proposition identity is recorded separately.

Representation: Alternative permitted forms: JSON string; pattern `^h_[a-z0-9-]+(?![\s\S])`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-a1367499bded2510"></a>

## Field `record:$/identity`

Meaning: Proposition identity and version history, distinct from the identity of this particular card.

Representation: Alternative permitted forms: JSON object; the named object members are `duplicate_cluster_ref`, `lifecycle`, `proposition_id`, `representative_ref`, `retractions`, `supersedes`, `version`; the object form requires `lifecycle`, `proposition_id`, `version`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-9706244dc83f496c"></a>

## Field `record:$/schema`

Meaning: Identifier of the schema governing this serialized artifact.

Representation: Alternative permitted forms: the literal `"ohf:hypothesis@1"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-e0c1796d9b22efb9"></a>

## Field `record:$/standard_version`

Meaning: Declared major/minor card format; it selects the version rules independently of the card revision.

Representation: Alternative permitted forms: one of `"1.0"`, `"1.1"`, `"1.2"`, `"1.3"`, `"1.4"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-6c7298717cbc9aab"></a>

## Field `record:$/version`

Meaning: Positive integer revision of this card, independent of standard_version.

Representation: Alternative permitted forms: JSON integer; minimum `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-1d4fc1c22d5f7b54"></a>

## Field `record:$/vocabularies`

Meaning: Map of the vocabulary identifiers and digests pinned by this card.

Representation: Alternative permitted forms: JSON object; the named object members are `hallmarks`, `heuristics`, `licence_refs`, `predicates`, `profiles`, `terms`; the object form requires `heuristics`, `profiles`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-f20a01f3619097a0"></a>

## Field `record:added.budget/http_requests`

Meaning: Declared HTTP requests spent on producing the added zone; format 1.4 requires known nonnegative totals and forbids substituting zero for unavailable totals.

Representation: Alternative permitted forms: JSON integer.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-7d5d906b71aa9a4b"></a>

## Field `record:added.budget/input_tokens`

Meaning: Declared input-token count; null means unavailable or inapplicable according to the budget convention, not zero.

Representation: Alternative permitted forms: at least one of these forms: (JSON integer; JSON null).

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-e8d7199a618fbeec"></a>

## Field `record:added.budget/model_calls`

Meaning: Declared model calls spent on producing the added zone; format 1.4 requires known nonnegative totals and forbids substituting zero for unavailable totals.

Representation: Alternative permitted forms: JSON integer.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-26ebba53dc876586"></a>

## Field `record:added.budget/output_tokens`

Meaning: Declared output-token count, with null preserved when unavailable or inapplicable under the budget convention.

Representation: Alternative permitted forms: at least one of these forms: (JSON integer; JSON null).

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-f9aff805b8c8ee19"></a>

## Field `record:added.by.standard_release/version`

Meaning: Full release version of the standard named by the card, of the same minor format and known to the checking tool.

Representation: Alternative permitted forms: JSON string; pattern `^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)(?![\s\S])`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-4ff1c0e93c01d3d3"></a>

## Field `record:added.by/converter`

Meaning: Name of the tool or processing pass that wrote the added zone.

Representation: Alternative permitted forms: JSON string.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-f5a022381e01a5a7"></a>

## Field `record:added.by/converter_hash`

Meaning: SHA-256 identity of the rules under which the converter produced this card.

Representation: Alternative permitted forms: JSON string; pattern `^sha256:[0-9a-f]{64}(?![\s\S])`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-f8aada1f1a36ab4b"></a>

## Field `record:added.by/converter_version`

Meaning: Version identifier of that converter, distinct from the card format or card revision.

Representation: Alternative permitted forms: JSON string.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-16f7218dcfbe988a"></a>

## Field `record:added.by/model`

Meaning: Model used to write the added zone; the string none is used when no language model was used, as specified in README.

Representation: Alternative permitted forms: JSON string.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-12aef1a6b7df10ec"></a>

## Field `record:added.completeness/layers_present`

Meaning: Names of the scientific layers reported as present by the completeness declaration.

Representation: Alternative permitted forms: JSON array; each array item uses one of `"core"`, `"mechanism"`, `"predictions"`, `"evidence"`, `"provenance"`, `"profile"`, `"appendix"`; array values are unique.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-6ff7cfaad6608668"></a>

## Field `record:added.completeness/level`

Meaning: Assessment level or completeness level in the vocabulary of this particular record.

Representation: Alternative permitted forms: one of `"accepted"`, `"comparable"`, `"full"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-86b59a64cd68e444"></a>

## Field `record:added.completeness/missing_for_next`

Meaning: Conditions still missing for the next declared structural completeness level.

Representation: Alternative permitted forms: JSON array; each array item uses JSON string.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-e20ea1c1f0d70baa"></a>

## Field `record:added.integrity.entailment[].checker/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories.

Representation: Alternative permitted forms: the literal `"tool"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first. Conditional variants are alternatives, not accumulated obligations. Their scoped predicates mean: at `$`, match (the object has `standard_version` and if `standard_version` is present, it satisfies (the value is one of `"1.2"`, `"1.3"`, `"1.4"`)).

<a id="contract-f143a9c0a16ffa38"></a>

## Field `record:added.integrity.entailment[].checker/name`

Meaning: Name identifying the pipeline, checker or data resource described by this record.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-eabb4d25362e7e30"></a>

## Field `record:added.integrity.entailment[].checker/prompt_sha256`

Meaning: SHA-256 of the exact prompt used by the recorded model checker.

Representation: Alternative permitted forms: JSON string; pattern `^sha256:[0-9a-f]{64}(?![\s\S])`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first. Conditional variants are alternatives, not accumulated obligations. Their scoped predicates mean: at `$`, match (the object has `standard_version` and if `standard_version` is present, it satisfies (the value is one of `"1.0"`, `"1.1"`)); at `$`, match (the object has `standard_version` and if `standard_version` is present, it satisfies (the value is one of `"1.2"`, `"1.3"`, `"1.4"`)).

<a id="contract-23fe05504c7fd416"></a>

## Field `record:added.integrity.entailment[].checker/tool_sha256`

Meaning: Digest of the exact deterministic checker tool used for the recorded check.

Representation: Alternative permitted forms: JSON string; pattern `^sha256:[0-9a-f]{64}(?![\s\S])`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first. Conditional variants are alternatives, not accumulated obligations. Their scoped predicates mean: at `$`, match (the object has `standard_version` and if `standard_version` is present, it satisfies (the value is one of `"1.2"`, `"1.3"`, `"1.4"`)).

<a id="contract-2071ac0165bdbf68"></a>

## Field `record:added.integrity.entailment[].checker/version`

Meaning: Version of the particular referenced or producing record, distinct from the card-format version.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-78f731d4a32c85ee"></a>

## Field `record:added.integrity.entailment[].resolved_against/key`

Meaning: Value looked up in the recorded external response; it is bound to the value being checked.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-bfc001c804d5996d"></a>

## Field `record:added.integrity.entailment[].resolved_against/response_sha256`

Meaning: SHA-256 of the retained external response used for this resolution check.

Representation: Alternative permitted forms: JSON string; pattern `^sha256:[0-9a-f]{64}(?![\s\S])`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-f4ab96485518f26c"></a>

## Field `record:added.integrity.entailment[].resolved_against/source`

Meaning: Source record or citation from which the containing record obtains its information.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-5f08ee46a9ff9f22"></a>

## Field `record:added.integrity.entailment[]/basis`

Meaning: Ground on which this declaration is made; choose the stated basis rather than inventing support for an unknown fact.

Representation: Alternative permitted forms: one of `"src"`, `"basis_quote"`, `"resolution"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-bceecb1d04c23011"></a>

## Field `record:added.integrity.entailment[]/checked_at`

Meaning: Time of the recorded check, distinct from source access and conversion time.

Representation: Alternative permitted forms: JSON string; format `date-time`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-f904f33a57b1b267"></a>

## Field `record:added.integrity.entailment[]/checker`

Meaning: The model or deterministic tool that checked this value, including its version and prompt or tool digest.

Representation: Alternative permitted forms: JSON object; the `kind` discriminator uses one of `"model"`, `"tool"`; the named object members are `kind`, `name`, `prompt_sha256`, `tool_sha256`, `version`; the object form requires `name`, `version`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-a8a3173e25b81226"></a>

## Field `record:added.integrity.entailment[]/pointer`

Meaning: JSON pointer to the particular value or artifact portion referenced by this record.

Representation: Alternative permitted forms: JSON string; pattern `^/added/layers(?:/(?:[^~/]|~[01])*)+(?![\s\S])`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-f572d030a85170a9"></a>

## Field `record:added.integrity.entailment[]/resolved_against`

Meaning: External response, digest and lookup key against which the resolution checker compared this value.

Representation: Alternative permitted forms: JSON object; the named object members are `key`, `response_sha256`, `source`; the object form requires `key`, `response_sha256`, `source`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first. Conditional variants are alternatives, not accumulated obligations. Their scoped predicates mean: at `$`, match (the object has `standard_version` and if `standard_version` is present, it satisfies (the value is one of `"1.2"`, `"1.3"`, `"1.4"`)).

<a id="contract-a08d79f186143abe"></a>

## Field `record:added.integrity.entailment[]/verdict`

Meaning: Recorded result of the check: support, partial support or no support under the stated checking basis.

Representation: Alternative permitted forms: one of `"entails"`, `"partial"`, `"no"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-8a9bc0a5d7094d27"></a>

## Field `record:added.integrity/entailment`

Meaning: Records of checks of whether retained source passages or external records support added values.

Representation: Alternative permitted forms: JSON array; each array item uses JSON object; the `basis` discriminator uses one of `"src"`, `"basis_quote"`, `"resolution"`; the `verdict` discriminator uses one of `"entails"`, `"partial"`, `"no"`; the named object members are `basis`, `checked_at`, `checker`, `note`, `pointer`, `resolved_against`, `verdict`; the object form requires `basis`, `checked_at`, `checker`, `pointer`, `verdict`; other object members are refused; minimum item count `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-7b980c7b5ea6a6f4"></a>

## Field `record:added.produced_by.pipeline/name`

Meaning: Name identifying the pipeline, checker or data resource described by this record.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-3204cf2bb3916d67"></a>

## Field `record:added.produced_by.pipeline/version`

Meaning: Version of the particular referenced or producing record, distinct from the card-format version.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-95574a4c9ab49709"></a>

## Field `record:added.produced_by/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories.

Representation: Alternative permitted forms: one of `"independent_pipeline"`, `"submitter"`, `"example_converter"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-88d59e7d47c626ed"></a>

## Field `record:added.produced_by/pipeline`

Meaning: Name and version of the pipeline responsible for producing the added zone.

Representation: Alternative permitted forms: JSON object; the named object members are `name`, `version`; the object form requires `name`, `version`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-da5804c3f0dc4829"></a>

## Field `record:added.source_verification.metadata_check/checked_at`

Meaning: Time of the recorded check, distinct from source access and conversion time.

Representation: Alternative permitted forms: JSON string; format `date-time`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-1ba14af190cad39e"></a>

## Field `record:added.source_verification.metadata_check/record_url`

Meaning: URL of the external bibliographic or registry record checked.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-c454db84d096c271"></a>

## Field `record:added.source_verification.metadata_check/registry`

Meaning: Registry used for the recorded bibliographic metadata lookup.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-7978d20265339045"></a>

## Field `record:added.source_verification.metadata_check/retracted`

Meaning: Retraction state reported by the bibliographic metadata check, with unknown retained as null where allowed.

Representation: Alternative permitted forms: one of `true`, `false`, `"unknown"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-23d9b4c946d9292d"></a>

## Field `record:added.source_verification/fetched_at`

Meaning: Time at which the source-verification retrieval was performed.

Representation: Alternative permitted forms: JSON string; format `date-time`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first. Conditional variants are alternatives, not accumulated obligations. Their scoped predicates mean: at `@parent`, do not match (if `status` is present, it satisfies (the value equals `"not_refetchable"`)).

<a id="contract-4454da94df97a81b"></a>

## Field `record:added.source_verification/fetched_from`

Meaning: URL from which the verification bytes were retrieved.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first. Conditional variants are alternatives, not accumulated obligations. Their scoped predicates mean: at `@parent`, do not match (if `status` is present, it satisfies (the value equals `"not_refetchable"`)).

<a id="contract-2f5741851ed208ea"></a>

## Field `record:added.source_verification/reason`

Meaning: Explanation for the selected disposition, restriction or outcome, grounded in what was actually established.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first. Conditional variants are alternatives, not accumulated obligations. Their scoped predicates mean: at `@parent`, match (if `status` is present, it satisfies (the value equals `"not_refetchable"`)).

<a id="contract-aaee7ac873977e63"></a>

## Field `record:added.source_verification/sha256`

Meaning: SHA-256 identity of exact retained bytes, written with the sha256 prefix.

Representation: Alternative permitted forms: JSON string; pattern `^sha256:[0-9a-f]{64}(?![\s\S])`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first. Conditional variants are alternatives, not accumulated obligations. Their scoped predicates mean: at `@parent`, do not match (if `status` is present, it satisfies (the value equals `"not_refetchable"`)).

<a id="contract-b9a49b44b0a49d2e"></a>

## Field `record:added.source_verification/status`

Meaning: State of the activity, assessment or test described by this containing record, using its listed closed vocabulary.

Representation: Alternative permitted forms: one of `"refetched_match"`, `"refetched_mismatch"`, `"not_refetchable"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-259c21cd3ced6d4c"></a>

## Field `record:added.sources{}/accessed_at`

Meaning: Time at which the source record used for this added value was accessed.

Representation: Alternative permitted forms: JSON string; format `date-time`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-113903f78784c7e6"></a>

## Field `record:added.sources{}/locator`

Meaning: Address of the source passage or artifact portion used for this value.

Representation: Alternative permitted forms: JSON string.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-3f3302b92775a1b9"></a>

## Field `record:added.sources{}/source`

Meaning: Source record or citation from which the containing record obtains its information.

Representation: Alternative permitted forms: JSON string.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-8b194d4b04fcbe73"></a>

## Field `record:added.sources{}/tool`

Meaning: Tool used to obtain the source record, distinct from the converter identity.

Representation: Alternative permitted forms: JSON string.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-ab77304d4a809957"></a>

## Field `record:added/at`

Meaning: Time of the event or production step described by this record.

Representation: Alternative permitted forms: JSON string; format `date-time`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-753dd543d134a039"></a>

## Field `record:added/budget`

Meaning: Declared model calls, HTTP requests and token use spent on producing the added zone.

Representation: Alternative permitted forms: JSON object; the named object members are `http_requests`, `input_tokens`, `model_calls`, `output_tokens`; the object form requires `http_requests`, `input_tokens`, `model_calls`, `output_tokens`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-46e11157222a6773"></a>

## Field `record:added/by`

Meaning: Identity and rule version of the converter that wrote the added zone.

Representation: Alternative permitted forms: JSON object; the named object members are `converter`, `converter_hash`, `converter_version`, `model`, `standard_release`; the object form requires `converter`, `converter_hash`, `converter_version`, `model`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-4461c60758303a99"></a>

## Field `record:added/completeness`

Meaning: Declared structural level, layers present and the conditions still missing for the next level.

Representation: Alternative permitted forms: JSON object; the `level` discriminator uses one of `"accepted"`, `"comparable"`, `"full"`; the named object members are `layers_present`, `level`, `missing_for_next`; the object form requires `layers_present`, `level`, `missing_for_next`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-09e8d92e5f7eeb65"></a>

## Field `record:added/cutoff_date`

Meaning: Date or timestamp up to which the converter knowledge and searches reach; null records an unknown cutoff.

Representation: Alternative permitted forms: at least one of these forms: (JSON string; format `date`; JSON string; format `date-time`; JSON null).

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-0db65648ef83cac0"></a>

## Field `record:added/gaps`

Meaning: Explicit records for catalogue values not supplied, under the field-class and applicability rules.

Representation: Alternative permitted forms: JSON array; each array item uses the [`$defs/Gap`](#contract-45679992d9c63715) form.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-45d21b9beb75e9e5"></a>

## Field `record:added/layers`

Meaning: Containers for the seven scientific layers in this zone; required containers may be empty when their content is not supplied.

Representation: Alternative permitted forms: JSON object; the named object members are `appendix`, `core`, `evidence`, `mechanism`, `predictions`, `profile`, `provenance`; the object form requires `appendix`, `core`, `evidence`, `mechanism`, `predictions`, `profile`, `provenance`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-dc3867f594909cbd"></a>

## Field `record:added/produced_by`

Meaning: Producer category and pipeline identity for the added zone, distinct from source authorship.

Representation: Alternative permitted forms: JSON object; the `kind` discriminator uses one of `"independent_pipeline"`, `"submitter"`, `"example_converter"`; the named object members are `kind`, `pipeline`, `run_id`; the object form requires `kind`, `pipeline`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-44d5b38873d58ed2"></a>

## Field `record:added/source_verification`

Meaning: Recorded result of comparing retrieved source bytes with the author-source digest.

Representation: Alternative permitted forms: JSON object; the `status` discriminator uses one of `"refetched_match"`, `"refetched_mismatch"`, `"not_refetchable"`; the named object members are `fetched_at`, `fetched_from`, `metadata_check`, `reason`, `sha256`, `status`; the object form requires `status`; other object members are refused; if if `status` is present, it satisfies (the value equals `"not_refetchable"`), the then-form is the object form requires `reason`; the form the object form requires `sha256` is refused and otherwise the object form requires `fetched_at`, `fetched_from`, `sha256`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-c71ac4c8d813df83"></a>

## Field `record:added/sources`

Meaning: Map from card-local source keys to the source records used by added-value src bindings.

Representation: Alternative permitted forms: JSON object; each arbitrary-key value uses JSON object; the named object members are `accessed_at`, `locator`, `sha256`, `source`, `tool`; the object form requires `accessed_at`, `locator`, `source`, `tool`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-849a5c565885f563"></a>

## Field `record:author.generation/generated`

Meaning: Number of hypotheses generated in the declared generation run, or null when unknown or inapplicable.

Representation: Alternative permitted forms: at least one of these forms: (JSON integer; minimum `0`; JSON null).

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-d5de6e9e22243580"></a>

## Field `record:author.generation/run_id`

Meaning: Identity of the generation run, or null when unknown or inapplicable.

Representation: Alternative permitted forms: at least one of these forms: (JSON string; minimum length `1`; JSON null).

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-99205374237ff048"></a>

## Field `record:author.generation/submits_all`

Meaning: Whether every hypothesis generated by the run was submitted; null is retained when unknown or inapplicable.

Representation: Alternative permitted forms: at least one of these forms: (JSON boolean; JSON null).

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-308d81c229a187f5"></a>

## Field `record:author.generation/submitted`

Meaning: Number of generated hypotheses submitted from the run, or null when unknown or inapplicable.

Representation: Alternative permitted forms: at least one of these forms: (JSON integer; minimum `0`; JSON null).

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-c0f926f3cc5c6ae8"></a>

## Field `record:author.generator/kind`

Meaning: Whether the hypothesis was generated by a human, an AI system, a hybrid or an unknown origin.

Representation: Alternative permitted forms: one of `"human"`, `"ai_system"`, `"hybrid"`, `"unknown"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-80be3facae926a7a"></a>

## Field `record:author.generator/model`

Meaning: Model that generated the hypothesis, or null when unknown or inapplicable; this is separate from the converter model.

Representation: Alternative permitted forms: at least one of these forms: (JSON string; JSON null).

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-c2e751bfcb0120b5"></a>

## Field `record:author.generator/system`

Meaning: Name of the hypothesis-generating system, or null when unknown or inapplicable.

Representation: Alternative permitted forms: at least one of these forms: (JSON string; JSON null).

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-df8ba786f023a9a7"></a>

## Field `record:author.generator/system_version`

Meaning: Version of the hypothesis-generating system, with null when it is not known.

Representation: Alternative permitted forms: at least one of these forms: (JSON string; JSON null).

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-aa107167492e727d"></a>

## Field `record:author.source/citation`

Meaning: Bibliographic citation identifying the source whose assertions are represented.

Representation: Alternative permitted forms: JSON string.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-4d6924bfdae5d2f6"></a>

## Field `record:author.source/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories.

Representation: Alternative permitted forms: JSON string.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-cacca99d1b4e1cff"></a>

## Field `record:author.source/language`

Meaning: Language of the retrieved source text.

Representation: Alternative permitted forms: JSON string.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-a0ec70a9d7903362"></a>

## Field `record:author.source/license`

Meaning: Licence identifier stated by the retrieved source record, interpreted together with rights_basis.

Representation: Alternative permitted forms: JSON string.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-aec2064f2efef261"></a>

## Field `record:author.source/retrieved_at`

Meaning: Time at which the author source text was retrieved.

Representation: Alternative permitted forms: JSON string; format `date-time`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-3c4aaa5ab4c7535d"></a>

## Field `record:author.source/rights_basis`

Meaning: Recorded basis of the source-licence claim, distinct from a new permission grant.

Representation: Alternative permitted forms: JSON string.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-30e17c0ef2d8a742"></a>

## Field `record:author.source/source_text_sha256`

Meaning: SHA-256 of the exact retrieved author-source bytes.

Representation: Alternative permitted forms: JSON string; pattern `^sha256:[0-9a-f]{64}(?![\s\S])`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-4830c3429c3c4144"></a>

## Field `record:author.source/url`

Meaning: URL identifying the retrieved source or the recorded terms.

Representation: Alternative permitted forms: JSON string.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-df8a4218692664cb"></a>

## Field `record:author/generation`

Meaning: Generation-run metadata showing how many hypotheses were generated and submitted and whether selection occurred.

Representation: Alternative permitted forms: JSON object; the named object members are `generated`, `run_id`, `submits_all`, `submitted`; the object form requires `generated`, `run_id`, `submits_all`, `submitted`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-1ff294f5abfb4409"></a>

## Field `record:author/generator`

Meaning: Who or what generated the hypothesis, distinct from the converter that later wrote the added zone.

Representation: Alternative permitted forms: JSON object; all of these forms: (if the object has `kind` and if `kind` is present, it satisfies (the value is one of `"human"`, `"unknown"`), the then-form is the form at least one of these forms: (the object form requires `prompt`; the object form requires `generated_at`) is refused); the `kind` discriminator uses one of `"human"`, `"ai_system"`, `"hybrid"`, `"unknown"`; the named object members are `generated_at`, `kind`, `model`, `prompt`, `system`, `system_version`; the object form requires `kind`, `model`, `system`, `system_version`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-bfafaaf0b6cbbd48"></a>

## Field `record:author/layers`

Meaning: Containers for the seven scientific layers in this zone; required containers may be empty when their content is not supplied.

Representation: Alternative permitted forms: JSON object; the named object members are `appendix`, `core`, `evidence`, `mechanism`, `predictions`, `profile`, `provenance`; the object form requires `appendix`, `core`, `evidence`, `mechanism`, `predictions`, `profile`, `provenance`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-82b6868194c48dc0"></a>

## Field `record:author/source`

Meaning: Source record or citation from which the containing record obtains its information.

Representation: Alternative permitted forms: JSON object; the named object members are `citation`, `doi`, `kind`, `language`, `license`, `retrieved_at`, `rights_basis`, `source_text_sha256`, `url`; the object form requires `citation`, `kind`, `language`, `license`, `retrieved_at`, `rights_basis`, `source_text_sha256`, `url`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-c30a5cbd9b7e97e8"></a>

## Field `record:author/submitted_at`

Meaning: Time at which the hypothesis was submitted as this card.

Representation: Alternative permitted forms: JSON string; format `date-time`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-b5c019f6db0713c0"></a>

## Field `record:facets/intervention_type`

Meaning: Search label for the intervention under the intervention-pharmacology profile.

Representation: Alternative permitted forms: JSON string.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first. Conditional variants are alternatives, not accumulated obligations. Their scoped predicates mean: at `$`, match (if `added` is present, it satisfies (if `layers` is present, it satisfies (if `profile` is present, it satisfies (the object has `domain` and if `domain` is present, it satisfies (at least one of (the value equals `"ohf:intervention-pharmacology@1"`; the value is JSON array and some array item satisfies (the value equals `"ohf:intervention-pharmacology@1"`))))))).

<a id="contract-747deab8521f3c05"></a>

## Field `record:facets/source_class`

Meaning: Search label for the type of source represented by the card.

Representation: Alternative permitted forms: JSON string.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-04ca58a26db75259"></a>

## Field `record:facets/topic`

Meaning: Whole-card topic search labels; they do not replace the sourced claim or its conditions.

Representation: Alternative permitted forms: JSON array; each array item uses JSON string.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-c98421106b027f44"></a>

## Field `record:identity/lifecycle`

Meaning: Current lifecycle state of the proposition record, rather than a verdict on its scientific truth.

Representation: Alternative permitted forms: the [`$defs/Logical:Term`](#contract-c16dd742a8e70155) form.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-1f87d399868b088c"></a>

## Field `record:identity/proposition_id`

Meaning: Stable proposition identifier shared by versions of the same scientific claim.

Representation: Alternative permitted forms: the [`$defs/Logical:Identifier`](#contract-106be66d5d6d16f9) form.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-11dfdd24aa875532"></a>

## Field `record:identity/version`

Meaning: Positive integer version of the proposition record, not the card-format version.

Representation: Alternative permitted forms: the [`$defs/Logical:Version`](#contract-7a4393c1293d6c62) form.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-4df703366186b923"></a>

## Field `record:layers.core.alternative_explanations.value[].claim_or_ref/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories.

Representation: Alternative permitted forms: the literal `"reference"`; OR the literal `"literal"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-2447f800834f0603"></a>

## Field `record:layers.core.alternative_explanations.value[].claim_or_ref/ref`

Meaning: Typed reference to the alternative, dataset or other target selected by this record form.

Representation: Alternative permitted forms: the [`$defs/reference`](#contract-fcabd8185281480c) form.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-d05da5402e65ef0b"></a>

## Field `record:layers.core.alternative_explanations.value[].claim_or_ref/text`

Meaning: Literal claim or description selected by this record form, rather than a reference to another value.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-bf9246063608c431"></a>

## Field `record:layers.core.alternative_explanations.value[]/claim_or_ref`

Meaning: The alternative explanation, given either as literal claim text or as an explicitly typed reference.

Representation: Alternative permitted forms: exactly one of these forms: (JSON object; the `kind` discriminator uses the literal `"literal"`; the named object members are `kind`, `text`; the object form requires `kind`, `text`; other object members are refused; JSON object; the `kind` discriminator uses the literal `"reference"`; the named object members are `kind`, `ref`; the object form requires `kind`, `ref`; other object members are refused).

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-66554a5c4208d1e3"></a>

## Field `record:layers.core.atoms[].triple.value.object/entity_ref`

Meaning: Card-local identity of the entity used in this triple slot. The containing concept is: The atom as subject, relation and object for machine linking. The statement stays the claim; the triple is a reading of it and may be coarser. Subject and object are ontology terms or mechanism entities of this card.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-9bd7ecb32a9b2481"></a>

## Field `record:layers.core.atoms[].triple.value.object/id`

Meaning: Identifier of the record described here; its namespace and representation distinguish it from a display label. The containing concept is: The atom as subject, relation and object for machine linking. The statement stays the claim; the triple is a reading of it and may be coarser. Subject and object are ontology terms or mechanism entities of this card.

Representation: Alternative permitted forms: JSON string; pattern `^[A-Za-z][A-Za-z0-9._-]*:[^\s:][^\s]*(?![\s\S])`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-02122d695b5b3a88"></a>

## Field `record:layers.core.atoms[].triple.value.object/label`

Meaning: Human-readable designation of the entity or unavailable record; it does not replace its identifier. The containing concept is: The atom as subject, relation and object for machine linking. The statement stays the claim; the triple is a reading of it and may be coarser. Subject and object are ontology terms or mechanism entities of this card.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-c3b23cb4345f18cf"></a>

## Field `record:layers.core.atoms[].triple.value.qualifiers[]/type`

Meaning: Type of qualifier, rather than an untyped free-form relation. The containing concept is: The atom as subject, relation and object for machine linking. The statement stays the claim; the triple is a reading of it and may be coarser. Subject and object are ontology terms or mechanism entities of this card.

Representation: Alternative permitted forms: JSON string; pattern `^biolink:[a-z][a-z0-9_]*(?![\s\S])`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-d14a4e734061444a"></a>

## Field `record:layers.core.atoms[].triple.value.qualifiers[]/value`

Meaning: Value of the named logical field in its declared representation; source-literal wording and explicit paraphrase rules are preserved. The containing concept is: The atom as subject, relation and object for machine linking. The statement stays the claim; the triple is a reading of it and may be coarser. Subject and object are ontology terms or mechanism entities of this card.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-b8a3546d0276ddf6"></a>

## Field `record:layers.core.atoms[].triple.value.relation/id`

Meaning: Identifier of the record described here; its namespace and representation distinguish it from a display label. The containing concept is: The atom as subject, relation and object for machine linking. The statement stays the claim; the triple is a reading of it and may be coarser. Subject and object are ontology terms or mechanism entities of this card.

Representation: Alternative permitted forms: JSON string; pattern `^(?:RO:[0-9]{7}|biolink:[a-z][a-z0-9_]*)(?![\s\S])`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-3ccacc5b5e4b408e"></a>

## Field `record:layers.core.atoms[].triple.value.relation/label`

Meaning: Human-readable designation of the entity or unavailable record; it does not replace its identifier. The containing concept is: The atom as subject, relation and object for machine linking. The statement stays the claim; the triple is a reading of it and may be coarser. Subject and object are ontology terms or mechanism entities of this card.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-0ae8eb3c1d009915"></a>

## Field `record:layers.core.atoms[].triple.value.subject/entity_ref`

Meaning: Card-local identity of the entity used in this triple slot. The containing concept is: The atom as subject, relation and object for machine linking. The statement stays the claim; the triple is a reading of it and may be coarser. Subject and object are ontology terms or mechanism entities of this card.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-bea0eba7706f6669"></a>

## Field `record:layers.core.atoms[].triple.value.subject/id`

Meaning: Identifier of the record described here; its namespace and representation distinguish it from a display label. The containing concept is: The atom as subject, relation and object for machine linking. The statement stays the claim; the triple is a reading of it and may be coarser. Subject and object are ontology terms or mechanism entities of this card.

Representation: Alternative permitted forms: JSON string; pattern `^[A-Za-z][A-Za-z0-9._-]*:[^\s:][^\s]*(?![\s\S])`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-e6bbafcb38aa6cab"></a>

## Field `record:layers.core.atoms[].triple.value.subject/label`

Meaning: Human-readable designation of the entity or unavailable record; it does not replace its identifier. The containing concept is: The atom as subject, relation and object for machine linking. The statement stays the claim; the triple is a reading of it and may be coarser. Subject and object are ontology terms or mechanism entities of this card.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-387b1fa81879a22e"></a>

## Field `record:layers.core.atoms[].triple.value/object`

Meaning: Object slot of the typed claim triple, as an external identifier or an entity of the card. The containing concept is: The atom as subject, relation and object for machine linking. The statement stays the claim; the triple is a reading of it and may be coarser. Subject and object are ontology terms or mechanism entities of this card.

Representation: Alternative permitted forms: exactly one of these forms: (JSON object; the named object members are `id`, `label`; the object form requires `id`, `label`; other object members are refused; JSON object; the named object members are `entity_ref`; the object form requires `entity_ref`; other object members are refused).

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-44e2c2349fcf937d"></a>

## Field `record:layers.core.atoms[].triple.value/relation`

Meaning: Predicate relating the subject and object of an atom triple; it is not a detached edge between cards. The containing concept is: The atom as subject, relation and object for machine linking. The statement stays the claim; the triple is a reading of it and may be coarser. Subject and object are ontology terms or mechanism entities of this card.

Representation: Alternative permitted forms: JSON object; the named object members are `id`, `label`; the object form requires `id`, `label`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-0c7149441aa9f266"></a>

## Field `record:layers.core.atoms[].triple.value/subject`

Meaning: Subject slot of the typed atom triple, bound to an external identifier or a card entity. The containing concept is: The atom as subject, relation and object for machine linking. The statement stays the claim; the triple is a reading of it and may be coarser. Subject and object are ontology terms or mechanism entities of this card.

Representation: Alternative permitted forms: exactly one of these forms: (JSON object; the named object members are `id`, `label`; the object form requires `id`, `label`; other object members are refused; JSON object; the named object members are `entity_ref`; the object form requires `entity_ref`; other object members are refused).

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-6cc5a0bbfd193987"></a>

## Field `record:layers.core.atoms[]/claim_type`

Meaning: Kind of claim made by this atom, using the declared closed vocabulary and its other-note rule.

Representation: Alternative permitted forms: JSON object; the `value` discriminator uses one of `"existence"`, `"distribution"`, `"association"`, `"causal_effect"`, `"mechanism"`, `"functional_attribution"`, `"evolutionary_explanation"`, `"development"`, `"constitution"`, `"quantitative_law"`, `"model_sufficiency"`, `"historical_reconstruction"`, `"other"`; the named object members are `note`, `src`, `value`; the object form requires `src`, `value`; other object members are refused; if if `value` is present, it satisfies (the value equals `"other"`), the then-form is the object form requires `note` and otherwise the form the object form requires `note` is refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-36bad89b42c0d94c"></a>

## Field `record:layers.core.atoms[]/modality`

Meaning: Modal force of this atom, such as an asserted or tentative statement, in the declared vocabulary.

Representation: Alternative permitted forms: JSON object; the `value` discriminator uses one of `"speculative"`, `"proposed"`, `"likely"`, `"claimed_shown"`; the named object members are `basis_quote`, `src`, `value`; the object form requires `basis_quote`, `src`, `value`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-0fff25f40d4032de"></a>

## Field `record:layers.core.atoms[]/role`

Meaning: Contribution or claim-atom role assigned in the vocabulary of this record.

Representation: Alternative permitted forms: JSON object; the `value` discriminator uses one of `"core"`, `"auxiliary"`, `"consequence"`, `"background_established"`; the named object members are `assessment`, `src`, `value`; the object form requires `src`, `value`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-a0d99d2ce0f21f01"></a>

## Field `record:layers.core.base_rate.value/as_of`

Meaning: Date at which the recorded knowledge, search or frequency statement applies. The containing concept is: Source-grounded rate in an explicit reference class, with denominator and source horizon preserving its stated precision.

Representation: Alternative permitted forms: exactly one of these forms: (JSON string; format `date`; pattern `^\d{4}-\d{2}-\d{2}(?![\s\S])`; JSON string; format `date-time`; pattern `^\d{4}-\d{2}-\d{2}[Tt]`).

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-97db994c15557203"></a>

## Field `record:layers.core.base_rate.value/denominator`

Meaning: Population, exposure or other denominator to which the reported rate applies. The containing concept is: Source-grounded rate in an explicit reference class, with denominator and source horizon preserving its stated precision.

Representation: Alternative permitted forms: JSON integer; minimum `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-fcdfd8f0349ef0ab"></a>

## Field `record:layers.core.base_rate.value/rate`

Meaning: Reported base rate in the stated reference class and denominator. The containing concept is: Source-grounded rate in an explicit reference class, with denominator and source horizon preserving its stated precision.

Representation: Alternative permitted forms: JSON number; minimum `0`; maximum `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-32226429b6ffa912"></a>

## Field `record:layers.core.base_rate.value/reference_class`

Meaning: Population or class of comparable cases to which the stated base rate applies. The containing concept is: Source-grounded rate in an explicit reference class, with denominator and source horizon preserving its stated precision.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-73027f60052a20c3"></a>

## Field `record:layers.core.base_rate.value/source`

Meaning: Source record or citation from which the containing record obtains its information. The containing concept is: Source-grounded rate in an explicit reference class, with denominator and source horizon preserving its stated precision.

Representation: Alternative permitted forms: the [`$defs/extended:reference`](#contract-2334c7b022574eac) form.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-50cfa1c45cc7be4a"></a>

## Field `record:layers.core.explains.value[]/atom_refs`

Meaning: Card-local identifiers of the claim atoms to which this record is attributed.

Representation: Alternative permitted forms: JSON array; each array item uses JSON string; pattern `\S`; minimum length `1`; minimum item count `1`; array values are unique.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-f9e63d13c448b304"></a>

## Field `record:layers.core.explains.value[]/id`

Meaning: Identifier of the record described here; its namespace and representation distinguish it from a display label.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-e9dac24311b3ef54"></a>

## Field `record:layers.core.explains.value[]/mode`

Meaning: Way in which the hypothesis explains the observation under the listed explanatory modes.

Representation: Alternative permitted forms: one of `"direct"`, `"consequence"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-c02d206a9c33f0f4"></a>

## Field `record:layers.core.explains.value[]/observation`

Meaning: Observation that the hypothesis is offered to explain.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-d4a5d8df21ec07f6"></a>

## Field `record:layers.core.explains.value[]/prediction_refs`

Meaning: Card-local identifiers of the predictions through which the observation is explained.

Representation: Alternative permitted forms: JSON array; each array item uses JSON string; pattern `\S`; minimum length `1`; minimum item count `1`; array values are unique.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-5caf4c5c6b1b832c"></a>

## Field `record:layers.core.explains.value[]/rival_ref`

Meaning: Reference to the rival claim under which the observation is also explained.

Representation: Alternative permitted forms: the [`$defs/reference`](#contract-fcabd8185281480c) form.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first. Conditional variants are alternatives, not accumulated obligations. Their scoped predicates mean: at `@parent`, match (if `status` is present, it satisfies (the value equals `"explained_by_rival"`)).

<a id="contract-a17df3751ac21f4b"></a>

## Field `record:layers.core.explains.value[]/status`

Meaning: State of the activity, assessment or test described by this containing record, using its listed closed vocabulary.

Representation: Alternative permitted forms: one of `"unexplained"`, `"contested"`, `"explained_by_rival"`, `"explained"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-1de65e815cf8f8d8"></a>

## Field `record:layers.core.first_proposed.value/basis`

Meaning: Basis for the first-proposal date: a source statement, a documented search result or unknown.

Representation: Alternative permitted forms: one of `"author_statement"`, `"bounded_search"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-97c97a1c48656914"></a>

## Field `record:layers.core.first_proposed.value/date`

Meaning: Calendar date recorded for the event, retaining the stated precision. The containing concept is: When the idea was first proposed: a date at the stated precision, the record that shows it, and whether the date comes from the author's statement or from a bounded search. A bounded search names its search scope.

Representation: Alternative permitted forms: JSON string; pattern `^[0-9]{4}(?:-(?:0[1-9]|1[0-2])(?:-(?:0[1-9]|[12][0-9]|3[01]))?)?(?![\s\S])`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-bba7b62366c02b43"></a>

## Field `record:layers.core.first_proposed.value/precision`

Meaning: Precision of the recorded first-proposal date, including an explicit unknown state. The containing concept is: When the idea was first proposed: a date at the stated precision, the record that shows it, and whether the date comes from the author's statement or from a bounded search. A bounded search names its search scope.

Representation: Alternative permitted forms: one of `"year"`, `"month"`, `"day"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-db62998a7992e8d6"></a>

## Field `record:layers.core.first_proposed.value/search_scope_ref`

Meaning: Reference to the retained search-scope record behind the novelty or first-proposal assessment. The containing concept is: When the idea was first proposed: a date at the stated precision, the record that shows it, and whether the date comes from the author's statement or from a bounded search. A bounded search names its search scope.

Representation: Alternative permitted forms: the [`$defs/artifact_ref`](#contract-fcb6148ec97a0857) form.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first. Conditional variants are alternatives, not accumulated obligations. Their scoped predicates mean: at `@parent`, match (if `basis` is present, it satisfies (the value equals `"bounded_search"`)).

<a id="contract-42ab80c5b940f54a"></a>

## Field `record:layers.core.first_proposed.value/source_ref`

Meaning: Typed reference to the retained source, or an explicitly unavailable source record. The containing concept is: When the idea was first proposed: a date at the stated precision, the record that shows it, and whether the date comes from the author's statement or from a bounded search. A bounded search names its search scope.

Representation: Alternative permitted forms: the [`$defs/reference`](#contract-fcabd8185281480c) form.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-8396be8bf9670e83"></a>

## Field `record:layers.core.novelty_assessment.value/as_of`

Meaning: Date at which the recorded knowledge, search or frequency statement applies. The containing concept is: Bounded, source-grounded assessment of new and shared content with retained search or review evidence.

Representation: Alternative permitted forms: JSON string; format `date-time`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first. Conditional variants are alternatives, not accumulated obligations. Their scoped predicates mean: at `@parent`, match (the object has `status` and if `status` is present, it satisfies (the value equals `"bounded_search"`)); at `@parent`, match (the object has `status` and if `status` is present, it satisfies (the value equals `"known_result"`)).

<a id="contract-2eea80c890aac56f"></a>

## Field `record:layers.core.novelty_assessment.value/new_content`

Meaning: What the proposition adds beyond the already known claims named in its novelty assessment. The containing concept is: Bounded, source-grounded assessment of new and shared content with retained search or review evidence.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first. Conditional variants are alternatives, not accumulated obligations. Their scoped predicates mean: at `@parent`, do not match (the object has `status` and if `status` is present, it satisfies (the value equals `"known_result"`)).

<a id="contract-8c48dd7ba08f2e97"></a>

## Field `record:layers.core.novelty_assessment.value/prior_claim_refs`

Meaning: References to the already published claims on which a not_new assessment rests.

Representation: Alternative permitted forms: minimum item count `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first. Conditional variants are alternatives, not accumulated obligations. Their scoped predicates mean: at `@parent`, match (the object has `status` and if `status` is present, it satisfies (the value equals `"known_result"`)).

<a id="contract-a479aeafe8e94b85"></a>

## Field `record:layers.core.novelty_assessment.value/review_ref`

Meaning: Reference to the review supporting the novelty assessment. The containing concept is: Bounded, source-grounded assessment of new and shared content with retained search or review evidence.

Representation: Alternative permitted forms: the [`$defs/artifact_ref`](#contract-fcb6148ec97a0857) form.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first. Conditional variants are alternatives, not accumulated obligations. Their scoped predicates mean: at `@parent`, match (the object has `status` and if `status` is present, it satisfies (the value equals `"expert_review"`)).

<a id="contract-93ffd5e25f8aeb91"></a>

## Field `record:layers.core.novelty_assessment.value/search_scope_ref`

Meaning: Reference to the retained search-scope record behind the novelty or first-proposal assessment. The containing concept is: Bounded, source-grounded assessment of new and shared content with retained search or review evidence.

Representation: Alternative permitted forms: the [`$defs/artifact_ref`](#contract-fcb6148ec97a0857) form.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first. Conditional variants are alternatives, not accumulated obligations. Their scoped predicates mean: at `@parent`, match (the object has `status` and if `status` is present, it satisfies (the value equals `"bounded_search"`)); at `@parent`, match (the object has `status` and if `status` is present, it satisfies (the value equals `"known_result"`)).

<a id="contract-25ac906c77cd8175"></a>

## Field `record:layers.core.novelty_assessment.value/status`

Meaning: Declared novelty state relative to the retained search and prior published claims; missing search coverage is not proof of novelty.

Representation: Alternative permitted forms: one of `"claimed"`, `"bounded_search"`, `"expert_review"`, `"known_result"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-7cc1126298940be6"></a>

## Field `record:layers.core.opens.value[]/atom_refs`

Meaning: Card-local identifiers of the claim atoms to which this record is attributed.

Representation: Alternative permitted forms: JSON array; each array item uses JSON string; pattern `\S`; minimum length `1`; minimum item count `1`; array values are unique.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-f06dbd973acd368a"></a>

## Field `record:layers.core.opens.value[]/id`

Meaning: Identifier of the record described here; its namespace and representation distinguish it from a display label.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-42b63854adada601"></a>

## Field `record:layers.core.opens.value[]/new_question`

Meaning: Question made expressible or investigable by the hypothesis.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-f5c7232d27dc9f33"></a>

## Field `record:layers.core.opens.value[]/why_not_askable_today`

Meaning: Why the new question cannot currently be asked or tested without what this hypothesis adds.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-3e26c990e9a5ed56"></a>

## Field `record:layers.core.potential_benefit.value/outcome`

Meaning: Beneficial outcome claimed for the hypothesis, in the source wording.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-0cf9bf826755d51a"></a>

## Field `record:layers.core.reinterprets.value[]/atom_refs`

Meaning: Card-local identifiers of the claim atoms to which this record is attributed.

Representation: Alternative permitted forms: JSON array; each array item uses JSON string; pattern `\S`; minimum length `1`; minimum item count `1`; array values are unique.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-dbf1255ea6a93277"></a>

## Field `record:layers.core.reinterprets.value[]/current_interpretation`

Meaning: Interpretation currently given to the finding that the hypothesis proposes to reinterpret.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-f50325f5962aed4e"></a>

## Field `record:layers.core.reinterprets.value[]/finding`

Meaning: Existing finding for which the hypothesis proposes a different interpretation.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-aa407962a90828f0"></a>

## Field `record:layers.core.reinterprets.value[]/id`

Meaning: Identifier of the record described here; its namespace and representation distinguish it from a display label.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-86f0c7e6ca0419b3"></a>

## Field `record:layers.core.reinterprets.value[]/proposed_interpretation`

Meaning: Interpretation of the finding proposed by this hypothesis, separate from its current interpretation.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-b06b29d257c8534a"></a>

## Field `record:layers.core.testability.value.cheapest_test/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories. The containing concept is: Whether the claim can be tested in any system, in principle and in practice, with a justification and the cheapest known test. When a human study is the cheapest test, the test refers to profile.human_testability instead of restating it.

Representation: Alternative permitted forms: the literal `"reference"`; OR the literal `"literal"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-cf93377cdf8957cc"></a>

## Field `record:layers.core.testability.value.cheapest_test/ref`

Meaning: Typed reference to the alternative, dataset or other target selected by this record form. The containing concept is: Whether the claim can be tested in any system, in principle and in practice, with a justification and the cheapest known test. When a human study is the cheapest test, the test refers to profile.human_testability instead of restating it.

Representation: Alternative permitted forms: the [`$defs/reference`](#contract-fcabd8185281480c) form.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-e6165e8fcca07961"></a>

## Field `record:layers.core.testability.value.cheapest_test/text`

Meaning: Literal claim or description selected by this record form, rather than a reference to another value. The containing concept is: Whether the claim can be tested in any system, in principle and in practice, with a justification and the cheapest known test. When a human study is the cheapest test, the test refers to profile.human_testability instead of restating it.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-b69613472a20006a"></a>

## Field `record:layers.core.testability.value/in_principle`

Meaning: Whether a test is possible in principle, as assessed in this record. The containing concept is: Whether the claim can be tested in any system, in principle and in practice, with a justification and the cheapest known test. When a human study is the cheapest test, the test refers to profile.human_testability instead of restating it.

Representation: Alternative permitted forms: one of `"testable"`, `"not_testable"`, `"unclear"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-11cf71a9f887cf1b"></a>

## Field `record:layers.core.testability.value/justification`

Meaning: Reason for the testability judgement, rather than a replacement for the proposed test. The containing concept is: Whether the claim can be tested in any system, in principle and in practice, with a justification and the cheapest known test. When a human study is the cheapest test, the test refers to profile.human_testability instead of restating it.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-8296628ecceba309"></a>

## Field `record:layers.core.uncertainties.value[]/id`

Meaning: Identifier of the record described here; its namespace and representation distinguish it from a display label.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-af4ab4da3d626fa0"></a>

## Field `record:layers.core.uncertainties.value[]/question`

Meaning: Unresolved question represented by this uncertainty record.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-a54292dc64152a93"></a>

## Field `record:layers.evidence.excluded[]/artifact`

Meaning: The retained artifact on which this record relies, identified in the representation stated below. The containing concept is: A record that was found for a target and not used as an evidence line, with the type of the mismatch, its quotation and where it stands; the counts stay in selection_record.

Representation: Alternative permitted forms: the [`$defs/Logical:EvidenceArtifact`](#contract-dbb3ec5718ebc2f5) form.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-34914af8104aee34"></a>

## Field `record:layers.evidence.excluded[]/id`

Meaning: Identifier of the record described here; its namespace and representation distinguish it from a display label. The containing concept is: A record that was found for a target and not used as an evidence line, with the type of the mismatch, its quotation and where it stands; the counts stay in selection_record.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-751aa6cf52eba4b2"></a>

## Field `record:layers.evidence.excluded[]/note`

Meaning: Additional explanation required by the selected other, partial or no form; it remains tied to this record. The containing concept is: A record that was found for a target and not used as an evidence line, with the type of the mismatch, its quotation and where it stands; the counts stay in selection_record.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first. Conditional variants are alternatives, not accumulated obligations. Their scoped predicates mean: at `@parent`, match (the object has `reason` and if `reason` is present, it satisfies (the value equals `"other"`)).

<a id="contract-126f9a86f4547f4f"></a>

## Field `record:layers.evidence.excluded[]/quote`

Meaning: Exact source passage carried by the evidence or exclusion record. The containing concept is: A record that was found for a target and not used as an evidence line, with the type of the mismatch, its quotation and where it stands; the counts stay in selection_record.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-6dd834279d436584"></a>

## Field `record:layers.evidence.excluded[]/reason`

Meaning: Explanation for the selected disposition, restriction or outcome, grounded in what was actually established. The containing concept is: A record that was found for a target and not used as an evidence line, with the type of the mismatch, its quotation and where it stands; the counts stay in selection_record.

Representation: Alternative permitted forms: one of `"species_mismatch"`, `"direction_mismatch"`, `"endpoint_mismatch"`, `"type_mismatch"`, `"inherited_mismatch"`, `"other"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-2d6469412e01d73c"></a>

## Field `record:layers.evidence.excluded[]/record`

Meaning: External-record identity retained when this exclusion has no quotable passage artifact. The containing concept is: A record that was found for a target and not used as an evidence line, with the type of the mismatch, its quotation and where it stands; the counts stay in selection_record.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-77eb6fba522bdf7d"></a>

## Field `record:layers.evidence.excluded[]/src`

Meaning: Card-local key of the added.sources record that supplies this added value. The containing concept is: A record that was found for a target and not used as an evidence line, with the type of the mismatch, its quotation and where it stands; the counts stay in selection_record.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-2e62e4b520b8c1ff"></a>

## Field `record:layers.evidence.excluded[]/target_ref`

Meaning: Identity of the claim, prediction, mechanism step or alternative that this evidence record bears on. The containing concept is: A record that was found for a target and not used as an evidence line, with the type of the mismatch, its quotation and where it stands; the counts stay in selection_record.

Representation: Alternative permitted forms: the [`$defs/Logical:Reference`](#contract-2fdc5f73fbc53d22) form.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-7fa83e1d941388dd"></a>

## Field `record:layers.evidence.lines[].data_availability.value/availability`

Meaning: Whether the data underlying this evidence line can be obtained, as reported by its source. The containing concept is: Whether the data on which the line rests can be obtained, as the source states it: public, on request, or not available, with the restriction and, on request, the route to them.

Representation: Alternative permitted forms: one of `"public"`, `"on_request"`, `"not_available"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-2e3196400e40a7ed"></a>

## Field `record:layers.evidence.lines[].data_availability.value/route`

Meaning: How the underlying data can be obtained when availability is on_request. The containing concept is: Whether the data on which the line rests can be obtained, as the source states it: public, on request, or not available, with the restriction and, on request, the route to them.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first. Conditional variants are alternatives, not accumulated obligations. Their scoped predicates mean: at `@parent`, match (if `availability` is present, it satisfies (the value equals `"on_request"`)).

<a id="contract-6c1f92350a596068"></a>

## Field `record:layers.evidence.lines[].indirectness.value/comparison`

Meaning: Indirectness judgement for the comparison used in this evidence line. The containing concept is: How far the evidence is from the claim it is attached to, judged separately for the test system, the endpoint, the intervention and the comparison: none, some, serious or not applicable. It is the assessment of whoever recorded it. It covers only the system, the endpoint, the intervention and the comparison; that a line cites data rather than reporting them is recorded in its independence group.

Representation: Alternative permitted forms: one of `"none"`, `"some"`, `"serious"`, `"not_applicable"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-8f942a81ff0f6d8b"></a>

## Field `record:layers.evidence.lines[].indirectness.value/endpoint`

Meaning: Outcome or quantity whose change is predicted or measured. The containing concept is: How far the evidence is from the claim it is attached to, judged separately for the test system, the endpoint, the intervention and the comparison: none, some, serious or not applicable. It is the assessment of whoever recorded it. It covers only the system, the endpoint, the intervention and the comparison; that a line cites data rather than reporting them is recorded in its independence group.

Representation: Alternative permitted forms: one of `"none"`, `"some"`, `"serious"`, `"not_applicable"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-97b5be54e8b02341"></a>

## Field `record:layers.evidence.lines[].indirectness.value/intervention`

Meaning: Indirectness judgement for the intervention used by this evidence line. The containing concept is: How far the evidence is from the claim it is attached to, judged separately for the test system, the endpoint, the intervention and the comparison: none, some, serious or not applicable. It is the assessment of whoever recorded it. It covers only the system, the endpoint, the intervention and the comparison; that a line cites data rather than reporting them is recorded in its independence group.

Representation: Alternative permitted forms: one of `"none"`, `"some"`, `"serious"`, `"not_applicable"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-20a8f5df0b7cc033"></a>

## Field `record:layers.evidence.lines[].indirectness.value/system`

Meaning: System that generated the hypothesis, or the system aspect of an indirectness judgement as selected by the containing record. The containing concept is: How far the evidence is from the claim it is attached to, judged separately for the test system, the endpoint, the intervention and the comparison: none, some, serious or not applicable. It is the assessment of whoever recorded it. It covers only the system, the endpoint, the intervention and the comparison; that a line cites data rather than reporting them is recorded in its independence group.

Representation: Alternative permitted forms: one of `"none"`, `"some"`, `"serious"`, `"not_applicable"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-ad9c8fb594a4bd1f"></a>

## Field `record:layers.evidence.lines[].multi_site_program.value/program`

Meaning: Name or identifier of the multi-site study program described by this evidence line. The containing concept is: The result comes from a programme that runs the same protocol at several sites, and how many.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-f91edfb854052b06"></a>

## Field `record:layers.evidence.lines[].multi_site_program.value/sites`

Meaning: Sites participating in the stated multi-site study program. The containing concept is: The result comes from a programme that runs the same protocol at several sites, and how many.

Representation: Alternative permitted forms: JSON integer; minimum `2`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-72a5051a5b26071d"></a>

## Field `record:layers.evidence.lines[].quote_withheld.value.record_ref/id`

Meaning: Identifier of the record described here; its namespace and representation distinguish it from a display label. The containing concept is: The quote of the line is not reproduced because the text may not be quoted: its licence is unknown, it forbids derivatives (NC-ND), or no open text exists. The line keeps the locator and the record of the source, a paraphrase in the added zone, and the sentence of the abstract that entails the paraphrase. Such a line counts in the card and is shown to judges, but it does not make the disputing side for completeness full.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-997a7e8a9c0cffe4"></a>

## Field `record:layers.evidence.lines[].quote_withheld.value.record_ref/scheme`

Meaning: Namespace under which this external-record or data/source identity is interpreted. The containing concept is: The quote of the line is not reproduced because the text may not be quoted: its licence is unknown, it forbids derivatives (NC-ND), or no open text exists. The line keeps the locator and the record of the source, a paraphrase in the added zone, and the sentence of the abstract that entails the paraphrase. Such a line counts in the card and is shown to judges, but it does not make the disputing side for completeness full.

Representation: Alternative permitted forms: one of `"doi"`, `"pmid"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-a3eb73782aa0d5cf"></a>

## Field `record:layers.evidence.lines[].quote_withheld.value/abstract_quote`

Meaning: The retained sentence from the bibliographic abstract used with a withheld body quotation; it remains a quotation with its own attribution. The containing concept is: The quote of the line is not reproduced because the text may not be quoted: its licence is unknown, it forbids derivatives (NC-ND), or no open text exists. The line keeps the locator and the record of the source, a paraphrase in the added zone, and the sentence of the abstract that entails the paraphrase. Such a line counts in the card and is shown to judges, but it does not make the disputing side for completeness full.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-947eabbe0bb27b8e"></a>

## Field `record:layers.evidence.lines[].quote_withheld.value/locator`

Meaning: Address of the source passage or artifact portion used for this value. The containing concept is: The quote of the line is not reproduced because the text may not be quoted: its licence is unknown, it forbids derivatives (NC-ND), or no open text exists. The line keeps the locator and the record of the source, a paraphrase in the added zone, and the sentence of the abstract that entails the paraphrase. Such a line counts in the card and is shown to judges, but it does not make the disputing side for completeness full.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-819b6dba21a279bb"></a>

## Field `record:layers.evidence.lines[].quote_withheld.value/paraphrase`

Meaning: Explicit true marker that the added value is a restatement rather than a literal quotation; basis_quote gives the supporting passage. The containing concept is: The quote of the line is not reproduced because the text may not be quoted: its licence is unknown, it forbids derivatives (NC-ND), or no open text exists. The line keeps the locator and the record of the source, a paraphrase in the added zone, and the sentence of the abstract that entails the paraphrase. Such a line counts in the card and is shown to judges, but it does not make the disputing side for completeness full.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-b77134371c93fde2"></a>

## Field `record:layers.evidence.lines[].quote_withheld.value/reason`

Meaning: Explanation for the selected disposition, restriction or outcome, grounded in what was actually established. The containing concept is: The quote of the line is not reproduced because the text may not be quoted: its licence is unknown, it forbids derivatives (NC-ND), or no open text exists. The line keeps the locator and the record of the source, a paraphrase in the added zone, and the sentence of the abstract that entails the paraphrase. Such a line counts in the card and is shown to judges, but it does not make the disputing side for completeness full.

Representation: Alternative permitted forms: one of `"licence_unknown"`, `"nc_nd"`, `"no_open_text"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-604ac3555b3188df"></a>

## Field `record:layers.evidence.lines[].quote_withheld.value/record_ref`

Meaning: Namespace and identifier of the work whose quotation is withheld. The containing concept is: The quote of the line is not reproduced because the text may not be quoted: its licence is unknown, it forbids derivatives (NC-ND), or no open text exists. The line keeps the locator and the record of the source, a paraphrase in the added zone, and the sentence of the abstract that entails the paraphrase. Such a line counts in the card and is shown to judges, but it does not make the disputing side for completeness full.

Representation: Alternative permitted forms: JSON object; all of these forms: (if if `scheme` is present, it satisfies (the value equals `"doi"`), the then-form is the `id` member must satisfy pattern `^10\.[0-9]{4,9}/\S+(?![\s\S])`; the named object members are `id`; if if `scheme` is present, it satisfies (the value equals `"pmid"`), the then-form is the `id` member must satisfy pattern `^[1-9][0-9]*(?![\s\S])`; the named object members are `id`); the `scheme` discriminator uses one of `"doi"`, `"pmid"`; the named object members are `id`, `scheme`; the object form requires `id`, `scheme`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-fd54898404e3fe2d"></a>

## Field `record:layers.evidence.lines[].replication.value/failed`

Meaning: Replication failures reported by the source; absence of an assessment is not a count of zero. The containing concept is: Source-supported independent and failed replication evidence with an explicit assessment status.

Representation: Alternative permitted forms: minimum item count `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first. Conditional variants are alternatives, not accumulated obligations. Their scoped predicates mean: at `@parent`, match (the object has `status` and if `status` is present, it satisfies (the value equals `"not_replicated"`)).

<a id="contract-4d36ba21ea4d5361"></a>

## Field `record:layers.evidence.lines[].replication.value/independent`

Meaning: Replication independence reported by the source; the declaration does not itself establish scientific independence. The containing concept is: Source-supported independent and failed replication evidence with an explicit assessment status.

Representation: Alternative permitted forms: minimum item count `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first. Conditional variants are alternatives, not accumulated obligations. Their scoped predicates mean: at `@parent`, match (the object has `status` and if `status` is present, it satisfies (the value is one of `"replicated"`, `"partially"`)).

<a id="contract-323a1a852a87884b"></a>

## Field `record:layers.evidence.lines[].replication.value/status`

Meaning: State of the activity, assessment or test described by this containing record, using its listed closed vocabulary. The containing concept is: Source-supported independent and failed replication evidence with an explicit assessment status.

Representation: Alternative permitted forms: one of `"replicated"`, `"partially"`, `"not_replicated"`, `"not_attempted"`, `"unknown"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-909b40b88ff742a1"></a>

## Field `record:layers.evidence.lines[].result_estimate.value/contrast`

Meaning: The groups, quantities or conditions compared by the reported result. The containing concept is: Observed estimate with units, contrast, sample/context and source, separate from its target quantity.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-1ba92583b0a7705d"></a>

## Field `record:layers.evidence.lines[].result_estimate.value/measure`

Meaning: Kind of effect measure reported, retaining the source wording rather than normalizing it silently. The containing concept is: Observed estimate with units, contrast, sample/context and source, separate from its target quantity.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-56ad367e0eb62a02"></a>

## Field `record:layers.evidence.lines[].result_estimate.value/reported`

Meaning: Whether the source reports the estimate, including an explicit not-reported state. The containing concept is: Observed estimate with units, contrast, sample/context and source, separate from its target quantity.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-2f3702b373fc7db6"></a>

## Field `record:layers.evidence.lines[].result_estimate.value/scale`

Meaning: Scale on which the reported contrast or interval is expressed. The containing concept is: Observed estimate with units, contrast, sample/context and source, separate from its target quantity.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-d052ccccce6f9343"></a>

## Field `record:layers.evidence.lines[].risk_of_bias.value/level`

Meaning: Risk-of-bias judgement recorded for this evidence line, including the existing not_assessed state and the sourced-value binding rules.

Representation: Alternative permitted forms: one of `"low"`, `"some"`, `"high"`, `"not_assessed"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-38f8648014b3bab2"></a>

## Field `record:layers.evidence.lines[].sample.value/analysis`

Meaning: Whether this result was prespecified or selected after inspection of the data. The containing concept is: Which part of the study the result comes from: the whole sample or a named subgroup; a primary or secondary outcome; a pre-specified or post hoc analysis.

Representation: Alternative permitted forms: one of `"pre_specified"`, `"post_hoc"`, `"not_stated"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-26c095b4cca3cdb8"></a>

## Field `record:layers.evidence.lines[].sample.value/outcome`

Meaning: Result or state described by this record; the listed representation distinguishes its possible forms. The containing concept is: Which part of the study the result comes from: the whole sample or a named subgroup; a primary or secondary outcome; a pre-specified or post hoc analysis.

Representation: Alternative permitted forms: one of `"primary"`, `"secondary"`, `"not_stated"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-3e5cde3b504b6fd0"></a>

## Field `record:layers.evidence.lines[].sample.value/population`

Meaning: Population or test system to which the prediction or sample applies. The containing concept is: Which part of the study the result comes from: the whole sample or a named subgroup; a primary or secondary outcome; a pre-specified or post hoc analysis.

Representation: Alternative permitted forms: one of `"whole_sample"`, `"subgroup"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-e2005e375f4003d2"></a>

## Field `record:layers.evidence.lines[].sample.value/subgroup`

Meaning: Named subset to which the evidence result applies when the sample is a subgroup. The containing concept is: Which part of the study the result comes from: the whole sample or a named subgroup; a primary or secondary outcome; a pre-specified or post hoc analysis.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first. Conditional variants are alternatives, not accumulated obligations. Their scoped predicates mean: at `@parent`, match (if `population` is present, it satisfies (the value equals `"subgroup"`)).

<a id="contract-3ca12893e05066df"></a>

## Field `record:layers.evidence.references[].access_context.value.inspected_locator_range[]/end`

Meaning: End position of the inspected locator range, measured in the stated unit. The containing concept is: Retained retrieval and inspection context distinguishing available material from material actually inspected.

Representation: Alternative permitted forms: JSON integer; minimum `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-13b27d91499a1e35"></a>

## Field `record:layers.evidence.references[].access_context.value.inspected_locator_range[]/start`

Meaning: Start position of the inspected locator range in the declared unit. The containing concept is: Retained retrieval and inspection context distinguishing available material from material actually inspected.

Representation: Alternative permitted forms: JSON integer; minimum `0`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-0c7141340b2dd343"></a>

## Field `record:layers.evidence.references[].access_context.value.inspected_locator_range[]/unit`

Meaning: Unit in which this duration, quantity or locator position is expressed. The containing concept is: Retained retrieval and inspection context distinguishing available material from material actually inspected.

Representation: Alternative permitted forms: one of `"byte"`, `"unicode_codepoint"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-6d72ada3c8d867b8"></a>

## Field `record:layers.evidence.references[].access_context.value.source_ref/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories. The containing concept is: Retained retrieval and inspection context distinguishing available material from material actually inspected.

Representation: Alternative permitted forms: the literal `"unavailable"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-617bcc0f9b4d0787"></a>

## Field `record:layers.evidence.references[].access_context.value.source_ref/label`

Meaning: Human-readable designation of the entity or unavailable record; it does not replace its identifier. The containing concept is: Retained retrieval and inspection context distinguishing available material from material actually inspected.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-3656aebfb6265045"></a>

## Field `record:layers.evidence.references[].access_context.value.source_ref/reason`

Meaning: Explanation for the selected disposition, restriction or outcome, grounded in what was actually established. The containing concept is: Retained retrieval and inspection context distinguishing available material from material actually inspected.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-b2e42e6c7de872c8"></a>

## Field `record:layers.evidence.references[].access_context.value/inspected_locator_range`

Meaning: Portions of the source that were inspected; null denotes the whole retained text. The containing concept is: Retained retrieval and inspection context distinguishing available material from material actually inspected.

Representation: Alternative permitted forms: exactly one of these forms: (JSON array; each array item uses JSON object; the `unit` discriminator uses one of `"byte"`, `"unicode_codepoint"`; the named object members are `end`, `start`, `unit`; the object form requires `end`, `start`, `unit`; other object members are refused; minimum item count `1`; JSON null).

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-8d1da9696e133bac"></a>

## Field `record:layers.evidence.references[].access_context.value/retrieval_record_ref`

Meaning: Reference to the retained record of the retrieval operation itself. The containing concept is: Retained retrieval and inspection context distinguishing available material from material actually inspected.

Representation: Alternative permitted forms: the [`$defs/artifact_ref`](#contract-fcb6148ec97a0857) form.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-5a2a8774a371a83d"></a>

## Field `record:layers.evidence.references[].access_context.value/retrieval_status`

Meaning: Whether retrieval succeeded, failed, was excluded or remains unknown. The containing concept is: Retained retrieval and inspection context distinguishing available material from material actually inspected.

Representation: Alternative permitted forms: one of `"retrieved"`, `"failed"`, `"excluded"`, `"unknown"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-0a8e72e3e0485ae7"></a>

## Field `record:layers.evidence.references[].access_context.value/source_ref`

Meaning: Typed reference to the retained source, or an explicitly unavailable source record. The containing concept is: Retained retrieval and inspection context distinguishing available material from material actually inspected.

Representation: Alternative permitted forms: exactly one of these forms: (the [`$defs/artifact_ref`](#contract-fcb6148ec97a0857) form; JSON object; the `kind` discriminator uses the literal `"unavailable"`; the named object members are `kind`, `label`, `reason`; the object form requires `kind`, `label`, `reason`; other object members are refused).

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-8514b4c71e9a379a"></a>

## Field `record:layers.evidence.references[].access_context.value/text_scope`

Meaning: Which part of the source was available: abstract, full text, supplement, metadata or unknown. The containing concept is: Retained retrieval and inspection context distinguishing available material from material actually inspected.

Representation: Alternative permitted forms: one of `"abstract"`, `"full_text"`, `"supplement"`, `"metadata"`, `"unknown"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-a210134907f7f94e"></a>

## Field `record:layers.evidence.references[].access_context.value/truncated`

Meaning: Whether the retained source view was truncated before inspection. The containing concept is: Retained retrieval and inspection context distinguishing available material from material actually inspected.

Representation: Alternative permitted forms: JSON boolean or null.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-dc0d4bc477594e86"></a>

## Field `record:layers.evidence.references[].funding_coi.value.coi_declared/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories. The containing concept is: Source-reported funding and conflict-of-interest declarations, distinguishing explicit absence from unreported information.

Representation: Alternative permitted forms: the literal `"text"`; OR one of `"none_declared"`, `"not_reported"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-1d20facd0349a1bd"></a>

## Field `record:layers.evidence.references[].funding_coi.value.coi_declared/text`

Meaning: Literal claim or description selected by this record form, rather than a reference to another value. The containing concept is: Source-reported funding and conflict-of-interest declarations, distinguishing explicit absence from unreported information.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-df3ccb844cc35107"></a>

## Field `record:layers.evidence.selection_record.value.excluded[]/count`

Meaning: Number of records in this exclusion category, rather than a judgement of their evidential weight. The containing concept is: How the evidence lines were selected: the queries run and the number of records identified, screened and included, with the reasons and counts for exclusions.

Representation: Alternative permitted forms: JSON integer; minimum `0`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-c446aa206f440c5d"></a>

## Field `record:layers.evidence.selection_record.value.excluded[]/reason`

Meaning: Explanation for the selected disposition, restriction or outcome, grounded in what was actually established. The containing concept is: How the evidence lines were selected: the queries run and the number of records identified, screened and included, with the reasons and counts for exclusions.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-48375b6a82534bda"></a>

## Field `record:layers.evidence.selection_record.value/identified`

Meaning: Number of records identified by the recorded evidence search. The containing concept is: How the evidence lines were selected: the queries run and the number of records identified, screened and included, with the reasons and counts for exclusions.

Representation: Alternative permitted forms: JSON integer; minimum `0`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-538dbab169114d82"></a>

## Field `record:layers.evidence.selection_record.value/included`

Meaning: Number of searched records included as evidence after screening. The containing concept is: How the evidence lines were selected: the queries run and the number of records identified, screened and included, with the reasons and counts for exclusions.

Representation: Alternative permitted forms: JSON integer; minimum `0`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-88be2f741cb7b06e"></a>

## Field `record:layers.evidence.selection_record.value/query_ids`

Meaning: Identifiers of the actual search queries behind this search or gap record. The containing concept is: How the evidence lines were selected: the queries run and the number of records identified, screened and included, with the reasons and counts for exclusions.

Representation: Alternative permitted forms: JSON array; each array item uses JSON string; pattern `\S`; minimum length `1`; minimum item count `1`; array values are unique.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-e03d6f11f178baae"></a>

## Field `record:layers.evidence.selection_record.value/screened`

Meaning: Number of identified records screened for inclusion as evidence. The containing concept is: How the evidence lines were selected: the queries run and the number of records identified, screened and included, with the reasons and counts for exclusions.

Representation: Alternative permitted forms: JSON integer; minimum `0`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-9f002af838c9e023"></a>

## Field `record:layers.mechanism.molecular_targets.value[]/id`

Meaning: Identifier of the record described here; its namespace and representation distinguish it from a display label.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-1bea48d24d44e5d5"></a>

## Field `record:layers.mechanism.molecular_targets.value[]/id_scheme`

Meaning: Namespace or identifier scheme under which the molecular target identifier is interpreted.

Representation: Alternative permitted forms: one of `"UniProt"`, `"HGNC"`, `"ChEMBL target"`, `"GO"`, `"Reactome"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-0d8aa66abd0db85f"></a>

## Field `record:layers.mechanism.molecular_targets.value[]/label`

Meaning: Human-readable designation of the entity or unavailable record; it does not replace its identifier.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-356309e787e21878"></a>

## Field `record:layers.mechanism.molecular_targets.value[]/role`

Meaning: Contribution or claim-atom role assigned in the vocabulary of this record.

Representation: Alternative permitted forms: one of `"primary"`, `"downstream"`, `"off_target"`, `"biomarker"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-03e7d96802bab28c"></a>

## Field `record:layers.predictions[].also_expected_under.value[]/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories.

Representation: Alternative permitted forms: the literal `"alternative"`; OR the literal `"vocabulary"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-f392840b3c8f15e1"></a>

## Field `record:layers.predictions[].also_expected_under.value[]/ref`

Meaning: Typed reference to the alternative, dataset or other target selected by this record form.

Representation: Alternative permitted forms: the [`$defs/reference`](#contract-fcabd8185281480c) form.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-9508e14e70744723"></a>

## Field `record:layers.predictions[].also_expected_under.value[]/value`

Meaning: Value of the named logical field in its declared representation; source-literal wording and explicit paraphrase rules are preserved.

Representation: Alternative permitted forms: the literal `"unspecified_other_mechanism"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-06ff14cc7fc47590"></a>

## Field `record:layers.predictions[].effect_modifiers[].value/basis_quote`

Meaning: Exact passage that supports a restatement; it accompanies the explicit paraphrase marker. The containing concept is: Prespecified factors modifying the predicted effect and their stated directions.

Representation: Alternative permitted forms: JSON string; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-1c7e8f229fedcbc6"></a>

## Field `record:layers.predictions[].effect_modifiers[].value/direction`

Meaning: Direction of the stated effect or of the evidence relative to its declared target, as appropriate to this record. The containing concept is: Prespecified factors modifying the predicted effect and their stated directions.

Representation: Alternative permitted forms: JSON string; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-398f7d06bf174679"></a>

## Field `record:layers.predictions[].effect_modifiers[].value/factor`

Meaning: Condition proposed to modify the effect, expressed in the source wording. The containing concept is: Prespecified factors modifying the predicted effect and their stated directions.

Representation: Alternative permitted forms: JSON string; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-3863fb489c11a385"></a>

## Field `record:layers.predictions[].effect_modifiers[].value/prespecified`

Meaning: Whether this effect modifier was specified before examining the result. The containing concept is: Prespecified factors modifying the predicted effect and their stated directions.

Representation: Alternative permitted forms: the literal `true`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-0ec8105bb7214331"></a>

## Field `record:layers.predictions[].existing_data_tests.value[].dataset/name`

Meaning: Name identifying the pipeline, checker or data resource described by this record.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-a4831d556fd12c52"></a>

## Field `record:layers.predictions[].existing_data_tests.value[].dataset/ref`

Meaning: Typed reference to the alternative, dataset or other target selected by this record form.

Representation: Alternative permitted forms: the [`$defs/extended:reference`](#contract-2334c7b022574eac) form.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-a4c6cd3c98586a59"></a>

## Field `record:layers.predictions[].existing_data_tests.value[]/dataset`

Meaning: Data resource proposed for an existing-data test, identified by its name or by a typed reference.

Representation: Alternative permitted forms: JSON object; the named object members are `name`, `ref`; the object form requires `name`, `ref`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-922538755174a1db"></a>

## Field `record:layers.predictions[].existing_data_tests.value[]/estimate_basis`

Meaning: What the existing-data test estimate is based on; it distinguishes a calculation from an unsupported expectation.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first. Conditional variants are alternatives, not accumulated obligations. Their scoped predicates mean: at `@parent`, match (at least one of (the object has `est_duration`; the object has `est_cost`)).

<a id="contract-177e52b73b764d9d"></a>

## Field `record:layers.predictions[].existing_data_tests.value[]/estimate_scope`

Meaning: Population, subset or other scope to which that estimate applies.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first. Conditional variants are alternatives, not accumulated obligations. Their scoped predicates mean: at `@parent`, match (at least one of (the object has `est_duration`; the object has `est_cost`)).

<a id="contract-0e0ae8393b2b0279"></a>

## Field `record:layers.predictions[].existing_data_tests.value[]/what_it_can_show`

Meaning: What an analysis of this existing dataset could establish about the prediction.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-7e82f561954e5373"></a>

## Field `record:layers.predictions[].resolution.value.outcome/evidence_ref`

Meaning: Typed reference to the retained evidence on which this assessment or outcome is based. The containing concept is: Source-supported resolution criterion, event or check location, official outcome and separately attributed candidate observations; unavailable components remain gaps.

Representation: Alternative permitted forms: the [`$defs/extended:artifact_ref`](#contract-aa64da26119903a1) form.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-d7a3e2c17827b34b"></a>

## Field `record:layers.predictions[].resolution.value.outcome/recorded_at`

Meaning: Time at which the prediction outcome was recorded. The containing concept is: Source-supported resolution criterion, event or check location, official outcome and separately attributed candidate observations; unavailable components remain gaps.

Representation: Alternative permitted forms: JSON string; format `date-time`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-04416d65652ddcf3"></a>

## Field `record:layers.predictions[].resolution.value.outcome/recorded_by`

Meaning: Person or system that recorded the prediction outcome. The containing concept is: Source-supported resolution criterion, event or check location, official outcome and separately attributed candidate observations; unavailable components remain gaps.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-1a4ab3b28b0ab853"></a>

## Field `record:layers.predictions[].resolution.value.outcome/status`

Meaning: State of the activity, assessment or test described by this containing record, using its listed closed vocabulary. The containing concept is: Source-supported resolution criterion, event or check location, official outcome and separately attributed candidate observations; unavailable components remain gaps.

Representation: Alternative permitted forms: the literal `"pending"`; OR one of `"confirmed"`, `"refuted"`, `"ambiguous"`, `"withdrawn"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-b9878aa9b33f275a"></a>

## Field `record:layers.predictions[].resolution.value.outcome_candidates[]/basis`

Meaning: Ground on which this declaration is made; choose the stated basis rather than inventing support for an unknown fact. The containing concept is: Source-supported resolution criterion, event or check location, official outcome and separately attributed candidate observations; unavailable components remain gaps.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-403ab54c744d36fc"></a>

## Field `record:layers.predictions[].resolution.value.outcome_candidates[]/evidence_ref`

Meaning: Typed reference to the retained evidence on which this assessment or outcome is based. The containing concept is: Source-supported resolution criterion, event or check location, official outcome and separately attributed candidate observations; unavailable components remain gaps.

Representation: Alternative permitted forms: the [`$defs/extended:artifact_ref`](#contract-aa64da26119903a1) form.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-10767883e22aead1"></a>

## Field `record:layers.predictions[].resolution.value.outcome_candidates[]/found_at`

Meaning: Time at which this candidate outcome was found, distinct from a final resolution decision. The containing concept is: Source-supported resolution criterion, event or check location, official outcome and separately attributed candidate observations; unavailable components remain gaps.

Representation: Alternative permitted forms: JSON string; format `date-time`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-3328514e38acea94"></a>

## Field `record:layers.predictions[].resolution.value.outcome_candidates[]/status`

Meaning: State of the activity, assessment or test described by this containing record, using its listed closed vocabulary. The containing concept is: Source-supported resolution criterion, event or check location, official outcome and separately attributed candidate observations; unavailable components remain gaps.

Representation: Alternative permitted forms: one of `"confirmed"`, `"refuted"`, `"ambiguous"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-701be195019229e6"></a>

## Field `record:layers.predictions[].resolution.value.resolves_by/description`

Meaning: Human-readable account of the referenced observation, event or resolution route. The containing concept is: Source-supported resolution criterion, event or check location, official outcome and separately attributed candidate observations; unavailable components remain gaps.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-35288988136f0c3b"></a>

## Field `record:layers.predictions[].resolution.value.resolves_by/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories. The containing concept is: Source-supported resolution criterion, event or check location, official outcome and separately attributed candidate observations; unavailable components remain gaps.

Representation: Alternative permitted forms: the literal `"event"`; OR the literal `"date"`; OR the literal `"timestamp"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-15dd47de1572ad97"></a>

## Field `record:layers.predictions[].resolution.value.resolves_by/value`

Meaning: Value of the named logical field in its declared representation; source-literal wording and explicit paraphrase rules are preserved. The containing concept is: Source-supported resolution criterion, event or check location, official outcome and separately attributed candidate observations; unavailable components remain gaps.

Representation: Alternative permitted forms: JSON string; format `date`; OR JSON string; format `date-time`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-69dae2d0aabd0968"></a>

## Field `record:layers.predictions[].resolution.value/check_where`

Meaning: Where the prediction outcome can be checked, without treating the proposed check as already performed. The containing concept is: Source-supported resolution criterion, event or check location, official outcome and separately attributed candidate observations; unavailable components remain gaps.

Representation: Alternative permitted forms: the [`$defs/extended:reference`](#contract-2334c7b022574eac) form.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-0c7441ea381a201d"></a>

## Field `record:layers.predictions[].resolution.value/criterion`

Meaning: Rule under which an observation resolves the prediction, stated before recording the outcome. The containing concept is: Source-supported resolution criterion, event or check location, official outcome and separately attributed candidate observations; unavailable components remain gaps.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-e2136c5e5a51e89d"></a>

## Field `record:layers.predictions[].resolution.value/outcome`

Meaning: Retained final outcome of this prediction, with its status, evidence and recording provenance; candidates remain separate.

Representation: Alternative permitted forms: exactly one of these forms: (JSON object; the `status` discriminator uses the literal `"pending"`; the named object members are `status`; the object form requires `status`; other object members are refused; JSON object; the `status` discriminator uses one of `"confirmed"`, `"refuted"`, `"ambiguous"`, `"withdrawn"`; the named object members are `evidence_ref`, `recorded_at`, `recorded_by`, `status`; the object form requires `evidence_ref`, `recorded_at`, `recorded_by`, `status`; other object members are refused); OR the `status` discriminator uses the literal `"pending"`; the named object members are `status`; the object form requires `status`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-cf5ceaac7bb9e1db"></a>

## Field `record:layers.predictions[].resolution.value/outcome_candidates`

Meaning: Unresolved candidate outcomes, retained as candidates rather than promoted to a final resolution. The containing concept is: Source-supported resolution criterion, event or check location, official outcome and separately attributed candidate observations; unavailable components remain gaps.

Representation: Alternative permitted forms: JSON array; minimum item count `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-16b0ba33e17c39a4"></a>

## Field `record:layers.predictions[].resolution.value/resolves_by`

Meaning: Time or observable event by which the prediction can be resolved. The containing concept is: Source-supported resolution criterion, event or check location, official outcome and separately attributed candidate observations; unavailable components remain gaps.

Representation: Alternative permitted forms: exactly one of these forms: (JSON object; the `kind` discriminator uses the literal `"date"`; the named object members are `kind`, `value`; the object form requires `kind`, `value`; other object members are refused; JSON object; the `kind` discriminator uses the literal `"timestamp"`; the named object members are `kind`, `value`; the object form requires `kind`, `value`; other object members are refused; JSON object; the `kind` discriminator uses the literal `"event"`; the named object members are `description`, `event_ref`, `kind`; the object form requires `description`, `kind`; other object members are refused).

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-9e7f29c440d5ac0f"></a>

## Field `record:layers.predictions[].test_cost.value.duration/unit`

Meaning: Unit in which this duration, quantity or locator position is expressed. The containing concept is: Source-grounded basis and confidence for estimated test resources, duration and monetary cost; unavailable components remain gaps.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-bfc0ab8b741be8eb"></a>

## Field `record:layers.predictions[].test_cost.value.duration/value`

Meaning: Value of the named logical field in its declared representation; source-literal wording and explicit paraphrase rules are preserved. The containing concept is: Source-grounded basis and confidence for estimated test resources, duration and monetary cost; unavailable components remain gaps.

Representation: Alternative permitted forms: JSON number; exclusive minimum `0`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-3bd4a86f40fea389"></a>

## Field `record:layers.predictions[].test_cost.value.money_range/currency`

Meaning: Currency of the monetary estimate, together with its stated price year. The containing concept is: Source-grounded basis and confidence for estimated test resources, duration and monetary cost; unavailable components remain gaps.

Representation: Alternative permitted forms: JSON string; pattern `^[A-Z]{3}(?![\s\S])`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-b7d16e908d1e042a"></a>

## Field `record:layers.predictions[].test_cost.value.money_range/high`

Meaning: Upper bound of the monetary estimate, without inventing precision that the estimate does not supply. The containing concept is: Source-grounded basis and confidence for estimated test resources, duration and monetary cost; unavailable components remain gaps.

Representation: Alternative permitted forms: JSON number; minimum `0`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-b6dea7b4a9ae9d42"></a>

## Field `record:layers.predictions[].test_cost.value.money_range/low`

Meaning: Lower bound of the monetary estimate in the stated currency and price year. The containing concept is: Source-grounded basis and confidence for estimated test resources, duration and monetary cost; unavailable components remain gaps.

Representation: Alternative permitted forms: JSON number; minimum `0`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-86400d09741b4b66"></a>

## Field `record:layers.predictions[].test_cost.value.money_range/year`

Meaning: Price year of the monetary estimate, so amounts are not compared as if they had the same purchasing context. The containing concept is: Source-grounded basis and confidence for estimated test resources, duration and monetary cost; unavailable components remain gaps.

Representation: Alternative permitted forms: JSON integer; minimum `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-1a1c2dd44e5fa93e"></a>

## Field `record:layers.predictions[].test_cost.value/basis`

Meaning: Ground on which this declaration is made; choose the stated basis rather than inventing support for an unknown fact. The containing concept is: Source-grounded basis and confidence for estimated test resources, duration and monetary cost; unavailable components remain gaps.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-00b1f40c835ce621"></a>

## Field `record:layers.predictions[].test_cost.value/confidence`

Meaning: Confidence in the stated estimate or judgement on its declared scale. The containing concept is: Source-grounded basis and confidence for estimated test resources, duration and monetary cost; unavailable components remain gaps.

Representation: Alternative permitted forms: one of `"low"`, `"medium"`, `"high"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-ee9f2378599c75a0"></a>

## Field `record:layers.predictions[]/id`

Meaning: Identifier of the record described here; its namespace and representation distinguish it from a display label.

Representation: Alternative permitted forms: at least one of these forms: (JSON object; the named object members are `src`, `value`; the object form requires `src`, `value`; other object members are refused; all of these forms: (the [`$defs/Logical:Identifier`](#contract-106be66d5d6d16f9) form; JSON string or number or boolean or null)); OR at least one of these forms: (JSON object; the named object members are `locator`, `value`; the object form requires `locator`, `value`; other object members are refused; all of these forms: (the [`$defs/Logical:Identifier`](#contract-106be66d5d6d16f9) form; JSON string or number or boolean or null)).

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-fb3cd935a98ad4c5"></a>

## Field `record:layers.predictions[]/known_result_ref`

Meaning: Typed reference to an already known result when a prediction retrodicts or accommodates it.

Representation: Alternative permitted forms: JSON object; the `paraphrase` discriminator uses the literal `true`; the named object members are `basis_quote`, `paraphrase`, `src`, `value`; the object form requires `src`, `value`; other object members are refused; presence of `paraphrase` requires `basis_quote`; presence of `basis_quote` requires `paraphrase`; OR JSON object; the named object members are `locator`, `value`; the object form requires `locator`, `value`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first. Conditional variants are alternatives, not accumulated obligations. Their scoped predicates mean: at `@parent`, match (the object has `epistemic_status` and if `epistemic_status` is present, it satisfies (the object has `value` and if `value` is present, it satisfies (the value is one of `"retrodicted"`, `"accommodated"`))).

<a id="contract-1e084e5dc9ec896d"></a>

## Field `record:layers.profile.aging_hallmarks.value[]/atom_refs`

Meaning: Card-local identifiers of the claim atoms to which this record is attributed.

Representation: Alternative permitted forms: JSON array; each array item uses JSON string; pattern `\S`; minimum length `1`; minimum item count `1`; array values are unique.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-8da8fe961686e893"></a>

## Field `record:layers.profile.aging_hallmarks.value[]/hallmark`

Meaning: Aging hallmark identifier under the pinned hallmark vocabulary.

Representation: Alternative permitted forms: one of `"genomic_instability"`, `"telomere_attrition"`, `"epigenetic_alterations"`, `"loss_of_proteostasis"`, `"disabled_macroautophagy"`, `"deregulated_nutrient_sensing"`, `"mitochondrial_dysfunction"`, `"cellular_senescence"`, `"stem_cell_exhaustion"`, `"altered_intercellular_communication"`, `"chronic_inflammation"`, `"dysbiosis"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-ca24fbc9cbef01a6"></a>

## Field `record:layers.profile.human_testability.value/prerequisites`

Meaning: Conditions or resources that must be available before the proposed human test can be performed. The containing concept is: Source-supported human feasibility, ethical constraints, regulatory path and prerequisites, preserving unknown components.

Representation: Alternative permitted forms: minimum item count `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first. Conditional variants are alternatives, not accumulated obligations. Their scoped predicates mean: at `@parent`, match (the object has `feasible` and if `feasible` is present, it satisfies (the value equals `"with_conditions"`)).

<a id="contract-881f46080ac7b2d2"></a>

## Field `record:layers.profile/domain`

Meaning: Declared domain profile, kept distinct from the intervention details and checked by the profile rules.

Representation: Alternative permitted forms: at least one of these forms: (one of `"ohf:intervention-pharmacology@1"`, `"ohf:aging@1"`, `"none"`; JSON array; each array item uses one of `"ohf:intervention-pharmacology@1"`, `"ohf:aging@1"`, `"none"`; minimum item count `1`; array values are unique; if some array item satisfies (the value equals `"none"`), the then-form is maximum item count `1`).

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-f19b0a272dc7246e"></a>

## Field `record:layers.provenance.claim_author_coi.value.coi_declared/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories. The containing concept is: Funding and conflict-of-interest declarations of the author whose claim the card records, as the source states them, distinguishing explicit absence from unreported information. A cited work's declarations are in evidence.references[].funding_coi.

Representation: Alternative permitted forms: the literal `"text"`; OR one of `"none_declared"`, `"not_reported"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-756da0bc4edbbb33"></a>

## Field `record:layers.provenance.claim_author_coi.value.coi_declared/text`

Meaning: Literal claim or description selected by this record form, rather than a reference to another value. The containing concept is: Funding and conflict-of-interest declarations of the author whose claim the card records, as the source states them, distinguishing explicit absence from unreported information. A cited work's declarations are in evidence.references[].funding_coi.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-4f46d752990f09d8"></a>

## Field `record:layers.provenance.heuristic_principle.value[]/author_text`

Meaning: The author wording from which the recorded heuristic designation was taken.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-41131e9e00bb09c3"></a>

## Field `record:layers.provenance.heuristic_principle.value[]/basis_quote`

Meaning: Exact passage that supports a restatement; it accompanies the explicit paraphrase marker.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-058f46b012947039"></a>

## Field `record:layers.provenance.heuristic_principle.value[]/note`

Meaning: Additional explanation required by the selected other, partial or no form; it remains tied to this record.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first. Conditional variants are alternatives, not accumulated obligations. Their scoped predicates mean: at `@parent`, match (the object has `term` and if `term` is present, it satisfies (the value equals `"other"`)).

<a id="contract-50fb6980241066e2"></a>

## Field `record:layers.provenance.heuristic_principle.value[]/term`

Meaning: Closed-vocabulary designation for the source value, using the pinned vocabulary and its slot.

Representation: Alternative permitted forms: one of `"accelerate-then-reverse"`, `"shared-cause"`, `"trigger-vs-maintenance"`, `"time-divisions-load"`, `"cell-state-vs-composition"`, `"cross-disease-transfer"`, `"cell-vs-organism-conflict"`, `"precursor-causality"`, `"amplifier"`, `"competing-explanations"`, `"break-positive-feedback"`, `"long-lived-species-transfer"`, `"split-target-functions"`, `"reuse-developmental-programs"`, `"antagonistic-pleiotropy"`, `"reaction-byproducts"`, `"other"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-1392028d00e37439"></a>

## Field `record:layers/appendix`

Meaning: Container for retained source extensions and supplementary material, including an empty container when none is supplied.

Representation: Alternative permitted forms: JSON object; the named object members are `experiment_plan`, `limitations`, `rationale`, `source_extensions`, `src`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-446af229754ac80f"></a>

## Field `record:layers/core`

Meaning: Container for the claim, its scope, atoms and related explanatory content.

Representation: Alternative permitted forms: JSON object; the named object members are `alternative_explanations`, `assumptions`, `atoms`, `base_rate`, `context`, `explains`, `explanandum`, `falsification_condition`, `first_proposed`, `kind`, `names`, `novelty_assessment`, `opens`, `potential_benefit`, `reinterprets`, `scope`, `src`, `statement`, `testability`, `uncertainties`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-a0fe4ad63a4aefc9"></a>

## Field `record:layers/evidence`

Meaning: Container for evidence lines, cited records, selection information and retained exclusions.

Representation: Alternative permitted forms: JSON object; the named object members are `excluded`, `lines`, `references`, `selection_record`, `src`; other object members are refused; OR JSON object; the named object members are `lines`, `references`, `src`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-6ec1f802d39c4722"></a>

## Field `record:layers/mechanism`

Meaning: Container for mechanism statements, entities and steps; absence of a mechanism does not invent one.

Representation: Alternative permitted forms: JSON object; the named object members are `black_box`, `entities`, `molecular_targets`, `src`, `steps`, `summary`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-ddf39d9ce80e5ab5"></a>

## Field `record:layers/predictions`

Meaning: Array of predictions, each with its own identity and supplied conditions.

Representation: Alternative permitted forms: JSON array; each array item uses JSON object; all of these forms: (if the object has `epistemic_status` and if `epistemic_status` is present, it satisfies (the object has `value` and if `value` is present, it satisfies (the value is one of `"retrodicted"`, `"accommodated"`)), the then-form is the object form requires `known_result_ref`); the named object members are `age_window`, `also_expected_under`, `comparator`, `control_quality`, `control_reference`, `control_type`, `derives_from_atom_refs`, `direction`, `discrimination`, `effect_modifiers`, `endpoint`, `endpoint_kind`, `endpoint_orientation`, `epistemic_status`, `equivalence_bounds`, `existing_data_tests`, `experimental_unit`, `extends`, `form`, `horizon`, `id`, `intercurrent_events`, `intermediate_tests`, `intervention`, `known_result_ref`, `missing_data_plan`, `population`, `predictive_uncertainty`, `relational_prediction`, `resolution`, `role`, `src`, `summary_measure`, `system`, `test_cost`, `test_plan_ref`, `threshold`; the object form requires `id`; other object members are refused; OR JSON array; each array item uses JSON object; all of these forms: (if the object has `epistemic_status` and if `epistemic_status` is present, it satisfies (the object has `value` and if `value` is present, it satisfies (the value is one of `"retrodicted"`, `"accommodated"`)), the then-form is the object form requires `known_result_ref`); the named object members are `age_window`, `also_expected_under`, `comparator`, `control_quality`, `control_reference`, `derives_from_atom_refs`, `direction`, `effect_modifiers`, `endpoint`, `endpoint_kind`, `endpoint_orientation`, `epistemic_status`, `equivalence_bounds`, `existing_data_tests`, `experimental_unit`, `extends`, `form`, `horizon`, `id`, `intercurrent_events`, `intermediate_tests`, `intervention`, `known_result_ref`, `missing_data_plan`, `population`, `predictive_uncertainty`, `relational_prediction`, `resolution`, `role`, `src`, `summary_measure`, `system`, `test_cost`, `test_plan_ref`, `threshold`; the object form requires `id`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-4f8e891d1bf1aafb"></a>

## Field `record:layers/profile`

Meaning: Container for domain-specific content under the selected domain profile.

Representation: Alternative permitted forms: JSON object; the named object members are `aging_hallmarks`, `biomarker`, `combination`, `domain`, `dose_response`, `function_process`, `harm`, `human_testability`, `src`, `transfer_scope`; the object form requires `domain`; other object members are refused; OR JSON object; the named object members are `biomarker`, `combination`, `domain`, `dose_response`, `function_process`, `harm`, `human_testability`, `src`, `transfer_scope`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-587499b0a14de27d"></a>

## Field `record:layers/provenance`

Meaning: Container for source-attributed authorship, heuristic, conflict-of-interest and rights statements.

Representation: Alternative permitted forms: JSON object; the named object members are `author_type`, `claim_author`, `claim_author_coi`, `contributions`, `field_sources`, `foreknowledge`, `generation_heuristic`, `heuristic_principle`, `inspiration_refs`, `licence`, `model`, `origin_method`, `original_artifact`, `parent_refs`, `registration`, `src`, `transformation`, `translation`; other object members are refused; OR JSON object; the named object members are `author_type`, `claim_author`, `contributions`, `field_sources`, `foreknowledge`, `generation_heuristic`, `heuristic_principle`, `inspiration_refs`, `licence`, `model`, `origin_method`, `original_artifact`, `parent_refs`, `registration`, `src`, `transformation`, `translation`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-5c3265b4104c3214"></a>

## Field `record:vocabularies.hallmarks/id`

Meaning: Identifier of the record described here; its namespace and representation distinguish it from a display label.

Representation: Alternative permitted forms: the literal `"ohf:hallmarks@1"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-c40b5fc5e32516d7"></a>

## Field `record:vocabularies.hallmarks/sha256`

Meaning: SHA-256 identity of exact retained bytes, written with the sha256 prefix.

Representation: Alternative permitted forms: the literal `"sha256:798eddf6505f312ba3cdb900c7a935f9a2aca92d6f0226d961998e1ede1e79f9"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-797b43d1e2387b8e"></a>

## Field `record:vocabularies.heuristics/id`

Meaning: Identifier of the record described here; its namespace and representation distinguish it from a display label.

Representation: Alternative permitted forms: the literal `"ohf:heuristics@1"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-e42bf732e906c59f"></a>

## Field `record:vocabularies.heuristics/sha256`

Meaning: SHA-256 identity of exact retained bytes, written with the sha256 prefix.

Representation: Alternative permitted forms: the literal `"sha256:ef18bd7539c4cf06878be8720cbab9e541d5d41f0c0e369a0274bd1b07e7f5ef"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-3890893577ff23e5"></a>

## Field `record:vocabularies.licence_refs/id`

Meaning: Identifier of the record described here; its namespace and representation distinguish it from a display label.

Representation: Alternative permitted forms: the literal `"ohf:licence-refs@1"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-d3b276c5889584c2"></a>

## Field `record:vocabularies.licence_refs/sha256`

Meaning: SHA-256 identity of exact retained bytes, written with the sha256 prefix.

Representation: Alternative permitted forms: the literal `"sha256:6f2fa6a9082e505fca4235709c16d76ec98d5efe4aa00b6ae4334c22960e0e99"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-acf649376d8faeec"></a>

## Field `record:vocabularies.predicates/id`

Meaning: Identifier of the record described here; its namespace and representation distinguish it from a display label.

Representation: Alternative permitted forms: the literal `"ohf:predicates@1"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-28c4e1d0026f21ee"></a>

## Field `record:vocabularies.predicates/sha256`

Meaning: SHA-256 identity of exact retained bytes, written with the sha256 prefix.

Representation: Alternative permitted forms: the literal `"sha256:1f4ea70f6f0ed53e79ee08b0e1ad6f8a1f13016ad7df0a7b75d43acd10b7c22a"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-568254fcf7dddc24"></a>

## Field `record:vocabularies.profiles/id`

Meaning: Identifier of the record described here; its namespace and representation distinguish it from a display label.

Representation: Alternative permitted forms: the literal `"ohf:profiles@1"`; OR the literal `"ohf:profiles@2"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-505e094e654e7409"></a>

## Field `record:vocabularies.profiles/sha256`

Meaning: SHA-256 identity of exact retained bytes, written with the sha256 prefix.

Representation: Alternative permitted forms: the literal `"sha256:5c7f2b59712a38c9c03ecfed9ceebe782b0c43b6ac60485ab44396b6e1e681cc"`; OR the literal `"sha256:e40ba488b995447a111acb8ac1c010f07cb16f8130f169d65f69b8d7d34ffd0c"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-7b10572d3fd3eb62"></a>

## Field `record:vocabularies.terms/id`

Meaning: Identifier of the record described here; its namespace and representation distinguish it from a display label.

Representation: Alternative permitted forms: the literal `"ohf:terms@1"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-1e19dfa4d089f523"></a>

## Field `record:vocabularies.terms/sha256`

Meaning: SHA-256 identity of exact retained bytes, written with the sha256 prefix.

Representation: Alternative permitted forms: the literal `"sha256:ae1fa7117cfe453baabbb4d6e646d47f4b7b9e533b5f0186a4e02c2b0a487dab"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-ccee8666b6735cb2"></a>

## Field `record:vocabularies/hallmarks`

Meaning: Pinned hallmark vocabulary identity and SHA-256, used only under its declared domain applicability.

Representation: Alternative permitted forms: JSON object; the `id` discriminator uses the literal `"ohf:hallmarks@1"`; the `sha256` discriminator uses the literal `"sha256:798eddf6505f312ba3cdb900c7a935f9a2aca92d6f0226d961998e1ede1e79f9"`; the named object members are `id`, `sha256`; the object form requires `id`, `sha256`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first. Conditional variants are alternatives, not accumulated obligations. Their scoped predicates mean: at `$`, match (if `added` is present, it satisfies (if `layers` is present, it satisfies (if `profile` is present, it satisfies (the object has `domain` and if `domain` is present, it satisfies (at least one of (the value equals `"ohf:aging@1"`; the value is JSON array and some array item satisfies (the value equals `"ohf:aging@1"`))))))).

<a id="contract-118af120c9d2c8ff"></a>

## Field `record:vocabularies/heuristics`

Meaning: Pinned vocabulary of heuristic designations used by the card.

Representation: Alternative permitted forms: JSON object; the `id` discriminator uses the literal `"ohf:heuristics@1"`; the `sha256` discriminator uses the literal `"sha256:ef18bd7539c4cf06878be8720cbab9e541d5d41f0c0e369a0274bd1b07e7f5ef"`; the named object members are `id`, `sha256`; the object form requires `id`, `sha256`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-287cfa5195ceb25c"></a>

## Field `record:vocabularies/licence_refs`

Meaning: Pinned vocabulary of OHF-defined LicenseRef identifiers used by this format.

Representation: Alternative permitted forms: JSON object; the `id` discriminator uses the literal `"ohf:licence-refs@1"`; the `sha256` discriminator uses the literal `"sha256:6f2fa6a9082e505fca4235709c16d76ec98d5efe4aa00b6ae4334c22960e0e99"`; the named object members are `id`, `sha256`; the object form requires `id`, `sha256`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first. Conditional variants are alternatives, not accumulated obligations. Their scoped predicates mean: at `$`, match (the object has `standard_version`, `author` and if `standard_version` is present, it satisfies (the value is one of `"1.3"`, `"1.4"`) and if `author` is present, it satisfies (the object has `source` and if `source` is present, it satisfies (the object has `license` and if `license` is present, it satisfies (pattern is `^[Ll][Ii][Cc][Ee][Nn][Ss][Ee][Rr][Ee][Ff]-`)))).

<a id="contract-e830d819f467037e"></a>

## Field `record:vocabularies/predicates`

Meaning: Pinned predicate vocabulary used for typed atom triples.

Representation: Alternative permitted forms: JSON object; the `id` discriminator uses the literal `"ohf:predicates@1"`; the `sha256` discriminator uses the literal `"sha256:1f4ea70f6f0ed53e79ee08b0e1ad6f8a1f13016ad7df0a7b75d43acd10b7c22a"`; the named object members are `id`, `sha256`; the object form requires `id`, `sha256`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first. Conditional variants are alternatives, not accumulated obligations. Their scoped predicates mean: at `$`, match (the object has `standard_version` and if `standard_version` is present, it satisfies (the value is one of `"1.2"`, `"1.3"`, `"1.4"`)); at `$`, match (the object has `added` and if `added` is present, it satisfies (the object has `layers` and if `layers` is present, it satisfies (the object has `core` and if `core` is present, it satisfies (the object has `atoms` and if `atoms` is present, it satisfies (some array item satisfies (the object has `triple`)))))).

<a id="contract-a6a07385100bf8f3"></a>

## Field `record:vocabularies/profiles`

Meaning: Pinned domain-profile vocabulary identity and digest.

Representation: Alternative permitted forms: at least one of these forms: (JSON object; the `id` discriminator uses the literal `"ohf:profiles@1"`; the `sha256` discriminator uses the literal `"sha256:5c7f2b59712a38c9c03ecfed9ceebe782b0c43b6ac60485ab44396b6e1e681cc"`; the named object members are `id`, `sha256`; the object form requires `id`, `sha256`; other object members are refused; JSON object; the `id` discriminator uses the literal `"ohf:profiles@2"`; the `sha256` discriminator uses the literal `"sha256:e40ba488b995447a111acb8ac1c010f07cb16f8130f169d65f69b8d7d34ffd0c"`; the named object members are `id`, `sha256`; the object form requires `id`, `sha256`; other object members are refused).

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-02b99ef4b992a38e"></a>

## Field `record:vocabularies/terms`

Meaning: Pinned vocabulary used for controlled routes and endpoint kinds.

Representation: Alternative permitted forms: JSON object; the `id` discriminator uses the literal `"ohf:terms@1"`; the `sha256` discriminator uses the literal `"sha256:ae1fa7117cfe453baabbb4d6e646d47f4b7b9e533b5f0186a4e02c2b0a487dab"`; the named object members are `id`, `sha256`; the object form requires `id`, `sha256`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first. Conditional variants are alternatives, not accumulated obligations. Their scoped predicates mean: at `$`, match (the object has `standard_version` and if `standard_version` is present, it satisfies (the value is one of `"1.1"`, `"1.2"`, `"1.3"`, `"1.4"`)).

<a id="contract-917982bba6e0c454"></a>

## Field `type:ChallengeSearch/evidence_refs`

Meaning: Typed references to the disputing evidence lines found by the challenge search.

Representation: Alternative permitted forms: JSON array; each array item uses JSON object; the `kind` discriminator uses the literal `"card"`; the named object members are `kind`, `pointer`; the object form requires `kind`, `pointer`; other object members are refused; minimum item count `0`; array values are unique.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-2ef59807fbde6b4e"></a>

## Field `type:ChallengeSearch/inspected_artifacts`

Meaning: Retained artifacts actually inspected during the recorded search, each identified by kind and digest.

Representation: Alternative permitted forms: JSON array; each array item uses JSON object; the `kind` discriminator uses the literal `"artifact"`; the named object members are `json_pointer`, `kind`, `sha256`; the object form requires `kind`, `sha256`; other object members are refused; minimum item count `0`; array values are unique.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-81fe137a12236eaa"></a>

## Field `type:ChallengeSearch/outcome`

Meaning: Result or state described by this record; the listed representation distinguishes its possible forms.

Representation: Alternative permitted forms: one of `"found"`, `"not_found"`, `"incomplete"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-4f4cd3d29ab3fb09"></a>

## Field `type:ChallengeSearch/query_ids`

Meaning: Identifiers of the actual search queries behind this search or gap record.

Representation: Alternative permitted forms: JSON array; each array item uses JSON string; pattern `\S`; minimum length `1`; minimum item count `0`; array values are unique.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-5e6e889a75b89dd2"></a>

## Field `type:ChallengeSearch:evidence_refs[]/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories.

Representation: Alternative permitted forms: the literal `"card"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-86697a261f239072"></a>

## Field `type:ChallengeSearch:evidence_refs[]/pointer`

Meaning: JSON pointer to the particular value or artifact portion referenced by this record.

Representation: Alternative permitted forms: JSON string; pattern `^(?:/(?:[^~/]|~[01])*)*(?![\s\S])`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-8a94506fa31a67d8"></a>

## Field `type:ChallengeSearch:inspected_artifacts[]/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories.

Representation: Alternative permitted forms: the literal `"artifact"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-1cdd967bce987a0f"></a>

## Field `type:ChallengeSearch:inspected_artifacts[]/sha256`

Meaning: SHA-256 identity of exact retained bytes, written with the sha256 prefix.

Representation: Alternative permitted forms: JSON string; pattern `^sha256:[0-9a-f]{64}(?![\s\S])`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-762b3c26bc246554"></a>

## Field `type:Gap/disposition`

Meaning: Reason a catalogue value is missing, chosen under the gap rules rather than inferred from an empty field.

Representation: Alternative permitted forms: one of `"not_applicable_contract"`, `"not_applicable_scope"`, `"searched_not_found"`, `"not_supplied"`, `"budget_exhausted"`, `"blocked"`, `"source_excluded"`, `"unknown_source_scope"`, `"converter_error"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-da4a26eca00d5713"></a>

## Field `type:Gap/inspected_artifacts`

Meaning: Retained artifacts actually inspected during the recorded search, each identified by kind and digest.

Representation: Alternative permitted forms: JSON array; each array item uses JSON object; the `kind` discriminator uses the literal `"artifact"`; the named object members are `json_pointer`, `kind`, `sha256`; the object form requires `kind`, `sha256`; other object members are refused; minimum item count `0`; array values are unique.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-1b39d5dc109762c4"></a>

## Field `type:Gap/path`

Meaning: Logical catalogue path to which this missing-value or field-source record applies.

Representation: Alternative permitted forms: JSON string; at least one of these forms: (JSON string; at least one of these forms: (JSON string; pattern `(?:^(?:appendix\.experiment_plan|appendix\.limitations|appendix\.rationale|appendix\.source_extensions|core\.alternative_explanations\[(?:0|[1-9][0-9]*)?\]|core\.alternative_explanations\[(?:0|[1-9][0-9]*)?\]\.claim_or_ref|core\.alternative_explanations\[(?:0|[1-9][0-9]*)?\]\.distinguishing_prediction_refs|core\.alternative_explanations\[(?:0|[1-9][0-9]*)?\]\.shared_observation_refs|core\.alternative_explanations\[(?:0|[1-9][0-9]*)?\]\.unresolved_reason|core\.assumptions\[(?:0|[1-9][0-9]*)?\]\.assessment|core\.assumptions\[(?:0|[1-9][0-9]*)?\]\.fundamental|core\.assumptions\[(?:0|[1-9][0-9]*)?\]\.id|core\.assumptions\[(?:0|[1-9][0-9]*)?\]\.text|core\.atoms\[(?:0|[1-9][0-9]*)?\]\.context_override|core\.atoms\[(?:0|[1-9][0-9]*)?\]\.id|core\.atoms\[(?:0|[1-9][0-9]*)?\]\.operator|core\.atoms\[(?:0|[1-9][0-9]*)?\]\.parent_ref|core\.atoms\[(?:0|[1-9][0-9]*)?\]\.scope|core\.atoms\[(?:0|[1-9][0-9]*)?\]\.statement|core\.context\[(?:0|[1-9][0-9]*)?\]|core\.explanandum|core\.falsification_condition|core\.kind|core\.novelty_assessment|core\.novelty_assessment\.as_of|core\.novelty_assessment\.new_content|core\.novelty_assessment\.prior_claim_refs|core\.novelty_assessment\.review_ref|core\.novelty_assessment\.search_scope_ref|core\.novelty_assessment\.shared_content|core\.novelty_assessment\.status|core\.potential_benefit|core\.potential_benefit\.beneficiaries_or_system|core\.potential_benefit\.causal_bridge|core\.potential_benefit\.constraints|core\.potential_benefit\.horizon|core\.potential_benefit\.magnitude|core\.potential_benefit\.outcome|core\.potential_benefit\.target_refs|core\.scope|core\.names\[(?:0|[1-9][0-9]*)?\]|core\.statement|core\.uncertainties\[(?:0|[1-9][0-9]*)?\]|core\.uncertainties\[(?:0|[1-9][0-9]*)?\]\.assessment_status|core\.uncertainties\[(?:0|[1-9][0-9]*)?\]\.consequence|core\.uncertainties\[(?:0|[1-9][0-9]*)?\]\.id|core\.uncertainties\[(?:0|[1-9][0-9]*)?\]\.kind|core\.uncertainties\[(?:0|[1-9][0-9]*)?\]\.question|core\.uncertainties\[(?:0|[1-9][0-9]*)?\]\.resolution_test_ref|core\.uncertainties\[(?:0|[1-9][0-9]*)?\]\.target_ref|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.agent_type|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.confidence_interval|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.data_availability|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.direction|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.evidence_type|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.hypothesis_flag|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.id|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.items\[(?:0|[1-9][0-9]*)?\]|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.knowledge_level|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.negated_flag|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.quote|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.result_estimate|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.retraction_status|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.statistical_procedure|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.strength|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.study_system|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.study_type|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.target_ref|evidence\.references\[(?:0|[1-9][0-9]*)?\]\.access_context|evidence\.references\[(?:0|[1-9][0-9]*)?\]\.access_context\.alternate_source_refs|evidence\.references\[(?:0|[1-9][0-9]*)?\]\.access_context\.inspected_locator_range|evidence\.references\[(?:0|[1-9][0-9]*)?\]\.access_context\.limitation|evidence\.references\[(?:0|[1-9][0-9]*)?\]\.access_context\.retrieval_record_ref|evidence\.references\[(?:0|[1-9][0-9]*)?\]\.access_context\.retrieval_status|evidence\.references\[(?:0|[1-9][0-9]*)?\]\.access_context\.source_ref|evidence\.references\[(?:0|[1-9][0-9]*)?\]\.access_context\.text_scope|evidence\.references\[(?:0|[1-9][0-9]*)?\]\.access_context\.truncated|evidence\.references\[(?:0|[1-9][0-9]*)?\]\.citation_relation|evidence\.references\[(?:0|[1-9][0-9]*)?\]\.identifier|identity\.assertions\[(?:0|[1-9][0-9]*)?\]\.agent_ref|identity\.assertions\[(?:0|[1-9][0-9]*)?\]\.asserted_at|identity\.assertions\[(?:0|[1-9][0-9]*)?\]\.confidence|identity\.assertions\[(?:0|[1-9][0-9]*)?\]\.id|identity\.assertions\[(?:0|[1-9][0-9]*)?\]\.stance|identity\.assertions\[(?:0|[1-9][0-9]*)?\]\.text|identity\.duplicate_cluster_ref|identity\.lifecycle|identity\.proposition_id|identity\.question_refs\[(?:0|[1-9][0-9]*)?\]|identity\.representative_ref|identity\.retractions\[(?:0|[1-9][0-9]*)?\]|identity\.supersedes\[(?:0|[1-9][0-9]*)?\]|identity\.version|mechanism\.black_box|mechanism\.entities\[(?:0|[1-9][0-9]*)?\]\.id|mechanism\.entities\[(?:0|[1-9][0-9]*)?\]\.label|mechanism\.molecular_targets\[(?:0|[1-9][0-9]*)?\]|mechanism\.steps\[(?:0|[1-9][0-9]*)?\]\.context|mechanism\.steps\[(?:0|[1-9][0-9]*)?\]\.evidence_refs\[(?:0|[1-9][0-9]*)?\]|mechanism\.steps\[(?:0|[1-9][0-9]*)?\]\.evidence_type|mechanism\.steps\[(?:0|[1-9][0-9]*)?\]\.id|mechanism\.steps\[(?:0|[1-9][0-9]*)?\]\.object_ref|mechanism\.steps\[(?:0|[1-9][0-9]*)?\]\.relation|mechanism\.steps\[(?:0|[1-9][0-9]*)?\]\.sign|mechanism\.steps\[(?:0|[1-9][0-9]*)?\]\.subject_ref|mechanism\.summary|pair\.assumptions|pair\.context_ref|pair\.decisive_test|pair\.diagnosticity_matrix|pair\.discriminability|pair\.hypothesis_refs|pair\.relation|predictions\[(?:0|[1-9][0-9]*)?\]\.age_window|predictions\[(?:0|[1-9][0-9]*)?\]\.comparator|predictions\[(?:0|[1-9][0-9]*)?\]\.control_quality|predictions\[(?:0|[1-9][0-9]*)?\]\.control_reference|predictions\[(?:0|[1-9][0-9]*)?\]\.direction|predictions\[(?:0|[1-9][0-9]*)?\]\.effect_modifiers\[(?:0|[1-9][0-9]*)?\]|predictions\[(?:0|[1-9][0-9]*)?\]\.endpoint|predictions\[(?:0|[1-9][0-9]*)?\]\.endpoint_kind|predictions\[(?:0|[1-9][0-9]*)?\]\.endpoint_orientation|predictions\[(?:0|[1-9][0-9]*)?\]\.equivalence_bounds|predictions\[(?:0|[1-9][0-9]*)?\]\.experimental_unit|predictions\[(?:0|[1-9][0-9]*)?\]\.horizon|predictions\[(?:0|[1-9][0-9]*)?\]\.id|predictions\[(?:0|[1-9][0-9]*)?\]\.intercurrent_events\[(?:0|[1-9][0-9]*)?\]|predictions\[(?:0|[1-9][0-9]*)?\]\.intercurrent_events\[(?:0|[1-9][0-9]*)?\]\.event|predictions\[(?:0|[1-9][0-9]*)?\]\.intercurrent_events\[(?:0|[1-9][0-9]*)?\]\.justification|predictions\[(?:0|[1-9][0-9]*)?\]\.intercurrent_events\[(?:0|[1-9][0-9]*)?\]\.strategy|predictions\[(?:0|[1-9][0-9]*)?\]\.intermediate_tests\[(?:0|[1-9][0-9]*)?\]\.h0|predictions\[(?:0|[1-9][0-9]*)?\]\.intermediate_tests\[(?:0|[1-9][0-9]*)?\]\.h1|predictions\[(?:0|[1-9][0-9]*)?\]\.intermediate_tests\[(?:0|[1-9][0-9]*)?\]\.observable|predictions\[(?:0|[1-9][0-9]*)?\]\.intermediate_tests\[(?:0|[1-9][0-9]*)?\]\.status|predictions\[(?:0|[1-9][0-9]*)?\]\.intermediate_tests\[(?:0|[1-9][0-9]*)?\]\.test|predictions\[(?:0|[1-9][0-9]*)?\]\.intermediate_tests\[(?:0|[1-9][0-9]*)?\]\.validity_justification|predictions\[(?:0|[1-9][0-9]*)?\]\.intervention\.agent|predictions\[(?:0|[1-9][0-9]*)?\]\.intervention\.dose|predictions\[(?:0|[1-9][0-9]*)?\]\.intervention\.duration|predictions\[(?:0|[1-9][0-9]*)?\]\.intervention\.formulation|predictions\[(?:0|[1-9][0-9]*)?\]\.intervention\.intake|predictions\[(?:0|[1-9][0-9]*)?\]\.intervention\.measured_concentration|predictions\[(?:0|[1-9][0-9]*)?\]\.intervention\.nominal_concentration|predictions\[(?:0|[1-9][0-9]*)?\]\.intervention\.regimen|predictions\[(?:0|[1-9][0-9]*)?\]\.intervention\.route|predictions\[(?:0|[1-9][0-9]*)?\]\.intervention\.systemic_exposure|predictions\[(?:0|[1-9][0-9]*)?\]\.missing_data_plan|predictions\[(?:0|[1-9][0-9]*)?\]\.population|predictions\[(?:0|[1-9][0-9]*)?\]\.predictive_uncertainty|predictions\[(?:0|[1-9][0-9]*)?\]\.relational_prediction|predictions\[(?:0|[1-9][0-9]*)?\]\.role|predictions\[(?:0|[1-9][0-9]*)?\]\.summary_measure|predictions\[(?:0|[1-9][0-9]*)?\]\.summary_measure\.contrast|predictions\[(?:0|[1-9][0-9]*)?\]\.summary_measure\.scale|predictions\[(?:0|[1-9][0-9]*)?\]\.system\.age_at_start|predictions\[(?:0|[1-9][0-9]*)?\]\.system\.assessment_age|predictions\[(?:0|[1-9][0-9]*)?\]\.system\.sex|predictions\[(?:0|[1-9][0-9]*)?\]\.system\.site|predictions\[(?:0|[1-9][0-9]*)?\]\.system\.strain_or_line|predictions\[(?:0|[1-9][0-9]*)?\]\.system\.taxon|predictions\[(?:0|[1-9][0-9]*)?\]\.test_cost|predictions\[(?:0|[1-9][0-9]*)?\]\.test_cost\.basis|predictions\[(?:0|[1-9][0-9]*)?\]\.test_cost\.confidence|predictions\[(?:0|[1-9][0-9]*)?\]\.test_cost\.duration|predictions\[(?:0|[1-9][0-9]*)?\]\.test_cost\.duration\.unit|predictions\[(?:0|[1-9][0-9]*)?\]\.test_cost\.duration\.value|predictions\[(?:0|[1-9][0-9]*)?\]\.test_cost\.money_range|predictions\[(?:0|[1-9][0-9]*)?\]\.test_cost\.money_range\.currency|predictions\[(?:0|[1-9][0-9]*)?\]\.test_cost\.money_range\.high|predictions\[(?:0|[1-9][0-9]*)?\]\.test_cost\.money_range\.low|predictions\[(?:0|[1-9][0-9]*)?\]\.test_cost\.money_range\.year|predictions\[(?:0|[1-9][0-9]*)?\]\.test_cost\.resources|predictions\[(?:0|[1-9][0-9]*)?\]\.test_plan_ref|predictions\[(?:0|[1-9][0-9]*)?\]\.threshold|profile\.biomarker\.role|profile\.biomarker\.validation|profile\.combination\.components\[(?:0|[1-9][0-9]*)?\]|profile\.combination\.effect|profile\.combination\.reference_model|profile\.dose_response\.endpoint_ref|profile\.dose_response\.range|profile\.dose_response\.shape|profile\.dose_response\.x_axis|profile\.function_process|profile\.harm|profile\.transfer_scope|provenance\.author_type|provenance\.claim_author_coi|provenance\.claim_author|provenance\.contributions\[(?:0|[1-9][0-9]*)?\]|provenance\.field_sources\[(?:0|[1-9][0-9]*)?\]|provenance\.foreknowledge|provenance\.generation_heuristic|provenance\.heuristic_principle\[(?:0|[1-9][0-9]*)?\]|provenance\.inspiration_refs\[(?:0|[1-9][0-9]*)?\]|provenance\.licence|provenance\.model|provenance\.origin_method|provenance\.original_artifact|provenance\.parent_refs\[(?:0|[1-9][0-9]*)?\]|provenance\.registration|provenance\.transformation|provenance\.translation)|^(?:core\.base_rate|core\.base_rate\.as_of|core\.base_rate\.denominator|core\.base_rate\.rate|core\.base_rate\.reference_class|core\.base_rate\.source|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.replication|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.replication\.failed|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.replication\.failed\[(?:0|[1-9][0-9]*)?\]|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.replication\.independent|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.replication\.independent\[(?:0|[1-9][0-9]*)?\]|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.replication\.status|evidence\.references\[(?:0|[1-9][0-9]*)?\]\.funding_coi|evidence\.references\[(?:0|[1-9][0-9]*)?\]\.funding_coi\.coi_declared|evidence\.references\[(?:0|[1-9][0-9]*)?\]\.funding_coi\.coi_declared\.kind|evidence\.references\[(?:0|[1-9][0-9]*)?\]\.funding_coi\.coi_declared\.text|evidence\.references\[(?:0|[1-9][0-9]*)?\]\.funding_coi\.funders|evidence\.references\[(?:0|[1-9][0-9]*)?\]\.funding_coi\.funders\[(?:0|[1-9][0-9]*)?\]|predictions\[(?:0|[1-9][0-9]*)?\]\.existing_data_tests|predictions\[(?:0|[1-9][0-9]*)?\]\.existing_data_tests\[(?:0|[1-9][0-9]*)?\]|predictions\[(?:0|[1-9][0-9]*)?\]\.existing_data_tests\[(?:0|[1-9][0-9]*)?\]\.access|predictions\[(?:0|[1-9][0-9]*)?\]\.existing_data_tests\[(?:0|[1-9][0-9]*)?\]\.dataset|predictions\[(?:0|[1-9][0-9]*)?\]\.existing_data_tests\[(?:0|[1-9][0-9]*)?\]\.dataset\.name|predictions\[(?:0|[1-9][0-9]*)?\]\.existing_data_tests\[(?:0|[1-9][0-9]*)?\]\.dataset\.ref|predictions\[(?:0|[1-9][0-9]*)?\]\.existing_data_tests\[(?:0|[1-9][0-9]*)?\]\.est_cost|predictions\[(?:0|[1-9][0-9]*)?\]\.existing_data_tests\[(?:0|[1-9][0-9]*)?\]\.est_duration|predictions\[(?:0|[1-9][0-9]*)?\]\.existing_data_tests\[(?:0|[1-9][0-9]*)?\]\.estimate_basis|predictions\[(?:0|[1-9][0-9]*)?\]\.existing_data_tests\[(?:0|[1-9][0-9]*)?\]\.estimate_scope|predictions\[(?:0|[1-9][0-9]*)?\]\.existing_data_tests\[(?:0|[1-9][0-9]*)?\]\.what_it_can_show|predictions\[(?:0|[1-9][0-9]*)?\]\.resolution|predictions\[(?:0|[1-9][0-9]*)?\]\.resolution\.check_where|predictions\[(?:0|[1-9][0-9]*)?\]\.resolution\.criterion|predictions\[(?:0|[1-9][0-9]*)?\]\.resolution\.outcome|predictions\[(?:0|[1-9][0-9]*)?\]\.resolution\.outcome\.evidence_ref|predictions\[(?:0|[1-9][0-9]*)?\]\.resolution\.outcome\.recorded_at|predictions\[(?:0|[1-9][0-9]*)?\]\.resolution\.outcome\.recorded_by|predictions\[(?:0|[1-9][0-9]*)?\]\.resolution\.outcome\.status|predictions\[(?:0|[1-9][0-9]*)?\]\.resolution\.outcome_candidates|predictions\[(?:0|[1-9][0-9]*)?\]\.resolution\.outcome_candidates\[(?:0|[1-9][0-9]*)?\]|predictions\[(?:0|[1-9][0-9]*)?\]\.resolution\.outcome_candidates\[(?:0|[1-9][0-9]*)?\]\.basis|predictions\[(?:0|[1-9][0-9]*)?\]\.resolution\.outcome_candidates\[(?:0|[1-9][0-9]*)?\]\.evidence_ref|predictions\[(?:0|[1-9][0-9]*)?\]\.resolution\.outcome_candidates\[(?:0|[1-9][0-9]*)?\]\.found_at|predictions\[(?:0|[1-9][0-9]*)?\]\.resolution\.outcome_candidates\[(?:0|[1-9][0-9]*)?\]\.status|predictions\[(?:0|[1-9][0-9]*)?\]\.resolution\.resolves_by|predictions\[(?:0|[1-9][0-9]*)?\]\.resolution\.resolves_by\.description|predictions\[(?:0|[1-9][0-9]*)?\]\.resolution\.resolves_by\.event_ref|predictions\[(?:0|[1-9][0-9]*)?\]\.resolution\.resolves_by\.kind|predictions\[(?:0|[1-9][0-9]*)?\]\.resolution\.resolves_by\.value|profile\.human_testability|profile\.human_testability\.ethical_constraints|profile\.human_testability\.ethical_constraints\[(?:0|[1-9][0-9]*)?\]|profile\.human_testability\.feasible|profile\.human_testability\.prerequisites|profile\.human_testability\.prerequisites\[(?:0|[1-9][0-9]*)?\]|profile\.human_testability\.regulatory_path|predictions\[(?:0|[1-9][0-9]*)?\]\.control_type|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.system\.taxon|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.system\.strain_or_line|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.system\.sex|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.system\.age_at_start|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.system\.assessment_age|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.system\.site|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.system\.kind|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.system\.environment|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.system\.spatial_scale|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.system\.temporal_scale|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.intervention\.agent|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.intervention\.dose|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.intervention\.regimen|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.intervention\.duration|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.intervention\.route|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.intervention\.formulation|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.intervention\.nominal_concentration|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.intervention\.measured_concentration|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.intervention\.intake|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.intervention\.systemic_exposure|predictions\[(?:0|[1-9][0-9]*)?\]\.system\.taxon_id|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.system\.taxon_id|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.sample_size|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.multi_site_program|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.sample|core\.alternative_explanations|core\.assumptions|core\.atoms|core\.context|core\.names|core\.explains|core\.opens|core\.reinterprets|core\.uncertainties|evidence\.lines|evidence\.references|mechanism\.entities|mechanism\.molecular_targets|mechanism\.steps|predictions|profile\.combination\.components|provenance\.contributions|provenance\.field_sources|provenance\.heuristic_principle|provenance\.inspiration_refs|provenance\.parent_refs|core\.alternative_explanations\[(?:0|[1-9][0-9]*)?\]\.id|evidence\.excluded\[(?:0|[1-9][0-9]*)?\]|evidence\.excluded\[(?:0|[1-9][0-9]*)?\]\.id|evidence\.excluded\[(?:0|[1-9][0-9]*)?\]\.target_ref|evidence\.excluded\[(?:0|[1-9][0-9]*)?\]\.reason|evidence\.excluded\[(?:0|[1-9][0-9]*)?\]\.note|evidence\.excluded\[(?:0|[1-9][0-9]*)?\]\.quote|evidence\.excluded\[(?:0|[1-9][0-9]*)?\]\.artifact|evidence\.excluded\[(?:0|[1-9][0-9]*)?\]\.record|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.endpoint_kind|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.human_proximity|core\.atoms\[(?:0|[1-9][0-9]*)?\]\.requires|core\.atoms\[(?:0|[1-9][0-9]*)?\]\.contradicts|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.independence_group\.key|profile\.aging_hallmarks\[(?:0|[1-9][0-9]*)?\]|core\.atoms\[(?:0|[1-9][0-9]*)?\]\.triple|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.quote_withheld))(?![\s\S])`; pattern `(?:^(?:core\.explains\[(?:0|[1-9][0-9]*)?\]|core\.explains\[(?:0|[1-9][0-9]*)?\]\.atom_refs|core\.explains\[(?:0|[1-9][0-9]*)?\]\.id|core\.explains\[(?:0|[1-9][0-9]*)?\]\.mode|core\.explains\[(?:0|[1-9][0-9]*)?\]\.observation|core\.explains\[(?:0|[1-9][0-9]*)?\]\.observation_ref|core\.explains\[(?:0|[1-9][0-9]*)?\]\.prediction_refs|core\.explains\[(?:0|[1-9][0-9]*)?\]\.rival_ref|core\.explains\[(?:0|[1-9][0-9]*)?\]\.status|core\.opens\[(?:0|[1-9][0-9]*)?\]|core\.opens\[(?:0|[1-9][0-9]*)?\]\.atom_refs|core\.opens\[(?:0|[1-9][0-9]*)?\]\.enabling_method|core\.opens\[(?:0|[1-9][0-9]*)?\]\.id|core\.opens\[(?:0|[1-9][0-9]*)?\]\.new_question|core\.opens\[(?:0|[1-9][0-9]*)?\]\.why_not_askable_today|core\.reinterprets\[(?:0|[1-9][0-9]*)?\]|core\.reinterprets\[(?:0|[1-9][0-9]*)?\]\.atom_refs|core\.reinterprets\[(?:0|[1-9][0-9]*)?\]\.current_interpretation|core\.reinterprets\[(?:0|[1-9][0-9]*)?\]\.finding|core\.reinterprets\[(?:0|[1-9][0-9]*)?\]\.finding_ref|core\.reinterprets\[(?:0|[1-9][0-9]*)?\]\.id|core\.reinterprets\[(?:0|[1-9][0-9]*)?\]\.proposed_interpretation|core\.testability|core\.testability\.cheapest_test|core\.testability\.in_practice|core\.testability\.in_principle|core\.testability\.justification|predictions\[(?:0|[1-9][0-9]*)?\]\.also_expected_under\[(?:0|[1-9][0-9]*)?\]|predictions\[(?:0|[1-9][0-9]*)?\]\.derives_from_atom_refs\[(?:0|[1-9][0-9]*)?\]|predictions\[(?:0|[1-9][0-9]*)?\]\.discrimination|predictions\[(?:0|[1-9][0-9]*)?\]\.epistemic_status|predictions\[(?:0|[1-9][0-9]*)?\]\.form|predictions\[(?:0|[1-9][0-9]*)?\]\.known_result_ref|predictions\[(?:0|[1-9][0-9]*)?\]\.system\.environment|predictions\[(?:0|[1-9][0-9]*)?\]\.system\.kind|predictions\[(?:0|[1-9][0-9]*)?\]\.system\.spatial_scale|predictions\[(?:0|[1-9][0-9]*)?\]\.system\.temporal_scale))(?![\s\S])`); pattern `(?:^(?:core\.first_proposed|core\.first_proposed\.basis|core\.first_proposed\.date|core\.first_proposed\.note|core\.first_proposed\.precision|core\.first_proposed\.search_scope_ref|core\.first_proposed\.source_ref|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.argument_kind|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.independence_group|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.indirectness|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.indirectness\.comparison|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.indirectness\.endpoint|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.indirectness\.intervention|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.indirectness\.system|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.risk_of_bias|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.risk_of_bias\.level|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.risk_of_bias\.note|evidence\.lines\[(?:0|[1-9][0-9]*)?\]\.risk_of_bias\.tool_ref|evidence\.selection_record|evidence\.selection_record\.excluded|evidence\.selection_record\.identified|evidence\.selection_record\.included|evidence\.selection_record\.query_ids|evidence\.selection_record\.screened))(?![\s\S])`).

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-60ec5dd2a40e7455"></a>

## Field `type:Gap/query_ids`

Meaning: Identifiers of the actual search queries behind this search or gap record.

Representation: Alternative permitted forms: JSON array; each array item uses JSON string; pattern `\S`; minimum length `1`; minimum item count `0`; array values are unique.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-035ae4afdd25389d"></a>

## Field `type:Gap/reason`

Meaning: Explanation for the selected disposition, restriction or outcome, grounded in what was actually established.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-3117ba0b620c6551"></a>

## Field `type:Gap/scope_ref`

Meaning: Reference to filled card content establishing the stated applicability scope.

Representation: Alternative permitted forms: JSON object; the `kind` discriminator uses the literal `"card"`; the named object members are `kind`, `pointer`; the object form requires `kind`, `pointer`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first. Conditional variants are alternatives, not accumulated obligations. Their scoped predicates mean: at `@parent`, match (the object has `disposition` and if `disposition` is present, it satisfies (the value equals `"not_applicable_scope"`)).

<a id="contract-39c9b4df730ecb98"></a>

## Field `type:Gap:inspected_artifacts[]/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories.

Representation: Alternative permitted forms: the literal `"artifact"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-ad126c8bd637f624"></a>

## Field `type:Gap:inspected_artifacts[]/sha256`

Meaning: SHA-256 identity of exact retained bytes, written with the sha256 prefix.

Representation: Alternative permitted forms: JSON string; pattern `^sha256:[0-9a-f]{64}(?![\s\S])`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-a22f9f32a382928b"></a>

## Field `type:Gap:scope_ref/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories.

Representation: Alternative permitted forms: the literal `"card"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-2fdcf991f4d4d786"></a>

## Field `type:Gap:scope_ref/pointer`

Meaning: JSON pointer to the particular value or artifact portion referenced by this record.

Representation: Alternative permitted forms: JSON string; pattern `^(?:/(?:[^~/]|~[01])*)*(?![\s\S])`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-62c6f74490377e6a"></a>

## Field `type:Logical:Contribution/agent`

Meaning: Person, organization or system responsible for the contribution described by this record.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-8d0ad2432f497c44"></a>

## Field `type:Logical:Contribution/role`

Meaning: Contribution or claim-atom role assigned in the vocabulary of this record.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-fc6667fa8dd28c3a"></a>

## Field `type:Logical:Contribution/scope`

Meaning: Part of the claim, artifact or contribution to which this declaration applies.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-784f3dd54b991955"></a>

## Field `type:Logical:EvidenceArtifact/artifact`

Meaning: The retained artifact on which this record relies, identified in the representation stated below.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-eec3cce5069bfaac"></a>

## Field `type:Logical:EvidenceArtifact/locator`

Meaning: Address of the source passage or artifact portion used for this value.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-5fdbae13b020d5db"></a>

## Field `type:Logical:EvidenceArtifact/sha256`

Meaning: SHA-256 identity of exact retained bytes, written with the sha256 prefix.

Representation: Alternative permitted forms: JSON string; pattern `^sha256:[0-9a-f]{64}(?![\s\S])`; minimum length `71`; maximum length `71`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-bd51edf4ad8b68b7"></a>

## Field `type:Logical:EvidenceAttribution/agent_justification`

Meaning: Explanation for attributing the evidence line to the stated agent or class of agents.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-9deb7c7ba80267a0"></a>

## Field `type:Logical:EvidenceAttribution/agent_type_scope`

Meaning: Which agent type and portion of the evidence line the attribution describes.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-0c903f40c4f8f7cb"></a>

## Field `type:Logical:EvidenceAttribution/knowledge_level_justification`

Meaning: Reason for assigning this knowledge level to the evidence line.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-4cbe4565c1a86a0a"></a>

## Field `type:Logical:EvidenceAttribution/line_id`

Meaning: Card-local identifier of the evidence line whose attribution is described.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-903d5dc57356fa30"></a>

## Field `type:Logical:FieldSource/artifact_sha256`

Meaning: Digest of the artifact from which this field was taken; it binds the field source to exact retained bytes.

Representation: Alternative permitted forms: JSON string; pattern `^sha256:[0-9a-f]{64}(?![\s\S])`; minimum length `71`; maximum length `71`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-9b1279021ad0e426"></a>

## Field `type:Logical:FieldSource/locator`

Meaning: Address of the source passage or artifact portion used for this value.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-b97c7f155694ea1f"></a>

## Field `type:Logical:FieldSource/path`

Meaning: Logical catalogue path to which this missing-value or field-source record applies.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-9a50040d615bead7"></a>

## Field `type:Logical:IntervalAndSource/contrast`

Meaning: The groups, quantities or conditions compared by the reported result.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-b906cc117094a8e0"></a>

## Field `type:Logical:IntervalAndSource/level`

Meaning: Assessment level or completeness level in the vocabulary of this particular record.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-8f9a3a68854f1951"></a>

## Field `type:Logical:IntervalAndSource/lower`

Meaning: Lower endpoint of the reported confidence interval.

Representation: Alternative permitted forms: JSON number.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-f111babd3d6a2107"></a>

## Field `type:Logical:IntervalAndSource/scale`

Meaning: Scale on which the reported contrast or interval is expressed.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-199cc616cd8217a1"></a>

## Field `type:Logical:IntervalAndSource/upper`

Meaning: Upper endpoint of the reported confidence interval.

Representation: Alternative permitted forms: JSON number.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-da27c1993c13e42b"></a>

## Field `type:Logical:ProtocolDiscrepancy/details`

Meaning: Source-stated details of the discrepancy between a protocol and what was done.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-f50cd8bbe9ea9d9d"></a>

## Field `type:Logical:ProtocolDiscrepancy/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-c21f5fcb12d198f5"></a>

## Field `type:Logical:ProtocolDiscrepancy/locators`

Meaning: Source locations supporting the recorded protocol discrepancy.

Representation: Alternative permitted forms: JSON array; each array item uses JSON string; pattern `\S`; minimum length `1`; minimum item count `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-75588e960e53cbf5"></a>

## Field `type:Logical:Qualifier/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-5e5a86e9833748d0"></a>

## Field `type:Logical:Qualifier/text`

Meaning: Literal claim or description selected by this record form, rather than a reference to another value.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-306b8d578f6f11fe"></a>

## Field `type:Logical:RelatedArtifact/artifact`

Meaning: The retained artifact on which this record relies, identified in the representation stated below.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-45169a613b61925f"></a>

## Field `type:Logical:RelatedArtifact/retained_bytes_sha256`

Meaning: Digest of the exact retained bytes of the related artifact.

Representation: Alternative permitted forms: JSON string; pattern `^sha256:[0-9a-f]{64}(?![\s\S])`; minimum length `71`; maximum length `71`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-0e53c3ebf857c1ab"></a>

## Field `type:Logical:RelatedArtifact/role`

Meaning: Contribution or claim-atom role assigned in the vocabulary of this record.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-6cdbfb8f58a76b8b"></a>

## Field `type:Logical:RightsTerms/basis`

Meaning: Ground on which this declaration is made; choose the stated basis rather than inventing support for an unknown fact.

Representation: Alternative permitted forms: at least one of these forms: (one of `"license"`, `"permission_with_attribution"`, `"public_domain_term"`, `"unknown"`; JSON null).

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-3a6df10115abd916"></a>

## Field `type:Logical:RightsTerms/conditions`

Meaning: Conditions under which the recorded rights or permission statement applies.

Representation: Alternative permitted forms: JSON array; each array item uses JSON string.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-cce4e073f905e692"></a>

## Field `type:Logical:RightsTerms/publication_allowed`

Meaning: Whether the recorded terms allow publication; null preserves that permission is not established.

Representation: Alternative permitted forms: JSON boolean or null.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-ad865f146f79234e"></a>

## Field `type:Logical:RightsTerms/spdx`

Meaning: SPDX licence identifier where the recorded basis is a licence; null is retained where that basis is not established.

Representation: Alternative permitted forms: JSON string or null.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-59e6846c1f7147a1"></a>

## Field `type:TestRecordAdded/h0`

Meaning: Null claim in this test record, retained with the source binding of the containing value.

Representation: Alternative permitted forms: JSON object; all of these forms: (if the object has `paraphrase`, the then-form is the object form requires `basis_quote`); the `paraphrase` discriminator uses the literal `true`; the named object members are `basis_quote`, `paraphrase`, `src`, `value`; the object form requires `src`, `value`; other object members are refused; presence of `basis_quote` requires `paraphrase`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-32d9b5b3417fc3ce"></a>

## Field `type:TestRecordAdded/h1`

Meaning: Alternative claim in this test record, retained separately from the null claim.

Representation: Alternative permitted forms: JSON object; all of these forms: (if the object has `paraphrase`, the then-form is the object form requires `basis_quote`); the `paraphrase` discriminator uses the literal `true`; the named object members are `basis_quote`, `paraphrase`, `src`, `value`; the object form requires `src`, `value`; other object members are refused; presence of `basis_quote` requires `paraphrase`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-e23ca32ca7e350fb"></a>

## Field `type:TestRecordAdded/observable`

Meaning: Observation that distinguishes the null and alternative in this test record.

Representation: Alternative permitted forms: JSON object; all of these forms: (if the object has `paraphrase`, the then-form is the object form requires `basis_quote`); the `paraphrase` discriminator uses the literal `true`; the named object members are `basis_quote`, `paraphrase`, `src`, `value`; the object form requires `src`, `value`; other object members are refused; presence of `basis_quote` requires `paraphrase`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-34e1c74083b669cf"></a>

## Field `type:TestRecordAdded/status`

Meaning: State of the activity, assessment or test described by this containing record, using its listed closed vocabulary.

Representation: Alternative permitted forms: JSON object; the `value` discriminator uses one of `"planned"`, `"registered"`, `"ongoing"`, `"completed"`, `"stopped"`, `"unknown"`; the named object members are `src`, `value`; the object form requires `src`, `value`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-05438e7c5bd70ff8"></a>

## Field `type:TestRecordAdded/test`

Meaning: Procedure used or proposed to distinguish h0 from h1 in this test record.

Representation: Alternative permitted forms: JSON object; all of these forms: (if the object has `paraphrase`, the then-form is the object form requires `basis_quote`); the `paraphrase` discriminator uses the literal `true`; the named object members are `basis_quote`, `paraphrase`, `src`, `value`; the object form requires `src`, `value`; other object members are refused; presence of `basis_quote` requires `paraphrase`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-f227fd9610f33490"></a>

## Field `type:TestRecordAuthor/h0`

Meaning: Null claim in this test record, retained with the source binding of the containing value.

Representation: Alternative permitted forms: JSON object; the named object members are `locator`, `value`; the object form requires `locator`, `value`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-2549298df93745d0"></a>

## Field `type:TestRecordAuthor/h1`

Meaning: Alternative claim in this test record, retained separately from the null claim.

Representation: Alternative permitted forms: JSON object; the named object members are `locator`, `value`; the object form requires `locator`, `value`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-873221c39660fcff"></a>

## Field `type:TestRecordAuthor/observable`

Meaning: Observation that distinguishes the null and alternative in this test record.

Representation: Alternative permitted forms: JSON object; the named object members are `locator`, `value`; the object form requires `locator`, `value`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-2a7dd5aab0139aca"></a>

## Field `type:TestRecordAuthor/status`

Meaning: State of the activity, assessment or test described by this containing record, using its listed closed vocabulary.

Representation: Alternative permitted forms: JSON object; the `value` discriminator uses one of `"planned"`, `"registered"`, `"ongoing"`, `"completed"`, `"stopped"`, `"unknown"`; the named object members are `locator`, `value`; the object form requires `locator`, `value`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-e289a99cbd51aaf8"></a>

## Field `type:TestRecordAuthor/test`

Meaning: Procedure used or proposed to distinguish h0 from h1 in this test record.

Representation: Alternative permitted forms: JSON object; the named object members are `locator`, `value`; the object form requires `locator`, `value`; other object members are refused.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-9fb52bd75a43d859"></a>

## Field `type:artifact_ref/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories.

Representation: Alternative permitted forms: the literal `"artifact"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-4eb6ac81386cb7bb"></a>

## Field `type:artifact_ref/sha256`

Meaning: SHA-256 identity of exact retained bytes, written with the sha256 prefix.

Representation: Alternative permitted forms: JSON string; pattern `^sha256:[0-9a-f]{64}(?![\s\S])`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-b68913e2999e27b0"></a>

## Field `type:assessment/assessed_at`

Meaning: Time at which the assessor made this particular judgement.

Representation: Alternative permitted forms: JSON string; format `date-time`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-52a84c6acb841f10"></a>

## Field `type:assessment/assessor`

Meaning: Identity of the person or system responsible for this assessment.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-1ab8e2a75c22fe35"></a>

## Field `type:assessment/evidence_ref`

Meaning: Typed reference to the retained evidence on which this assessment or outcome is based.

Representation: Alternative permitted forms: the [`$defs/artifact_ref`](#contract-fcb6148ec97a0857) form.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-1d26a717d76e3dc4"></a>

## Field `type:extended:Duration/unit`

Meaning: Unit in which this duration, quantity or locator position is expressed.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-29251fda04f9f84c"></a>

## Field `type:extended:Duration/value`

Meaning: Value of the named logical field in its declared representation; source-literal wording and explicit paraphrase rules are preserved.

Representation: Alternative permitted forms: JSON number; exclusive minimum `0`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-87be4fea3d6e7bd5"></a>

## Field `type:extended:MoneyRange/currency`

Meaning: Currency of the monetary estimate, together with its stated price year.

Representation: Alternative permitted forms: JSON string; pattern `^[A-Z]{3}(?![\s\S])`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-4bb3df9189f68d95"></a>

## Field `type:extended:MoneyRange/high`

Meaning: Upper bound of the monetary estimate, without inventing precision that the estimate does not supply.

Representation: Alternative permitted forms: JSON number; minimum `0`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-9856c1afd61dc68a"></a>

## Field `type:extended:MoneyRange/low`

Meaning: Lower bound of the monetary estimate in the stated currency and price year.

Representation: Alternative permitted forms: JSON number; minimum `0`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-7959bb08d325ce10"></a>

## Field `type:extended:MoneyRange/year`

Meaning: Price year of the monetary estimate, so amounts are not compared as if they had the same purchasing context.

Representation: Alternative permitted forms: JSON integer; minimum `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-dcf5f7b3cecd7baf"></a>

## Field `type:extended:artifact_ref/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories.

Representation: Alternative permitted forms: the literal `"artifact"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-e7c73843572f240e"></a>

## Field `type:extended:artifact_ref/sha256`

Meaning: SHA-256 identity of exact retained bytes, written with the sha256 prefix.

Representation: Alternative permitted forms: JSON string; pattern `^sha256:[0-9a-f]{64}(?![\s\S])`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-038ce69686312ee4"></a>

## Field `type:extended:assessment/assessed_at`

Meaning: Time at which the assessor made this particular judgement.

Representation: Alternative permitted forms: JSON string; format `date-time`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-3f0fa4b7f38f8f16"></a>

## Field `type:extended:assessment/assessor`

Meaning: Identity of the person or system responsible for this assessment.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-0f24210bf2a23e9f"></a>

## Field `type:extended:assessment/evidence_ref`

Meaning: Typed reference to the retained evidence on which this assessment or outcome is based.

Representation: Alternative permitted forms: the [`$defs/extended:artifact_ref`](#contract-aa64da26119903a1) form.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-270e2abef5292778"></a>

## Field `type:extended:reference/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories.

Representation: Alternative permitted forms: the literal `"artifact"`; OR the literal `"unavailable"`; OR the literal `"external"`; OR the literal `"card"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-f9092d0bae58d99b"></a>

## Field `type:extended:reference/label`

Meaning: Human-readable designation of the entity or unavailable record; it does not replace its identifier.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-5c69564c341ab77e"></a>

## Field `type:extended:reference/limitation`

Meaning: Restriction on interpreting or retrieving the referenced resource; it remains explicit even when a URI is known.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-9c88166c4907373e"></a>

## Field `type:extended:reference/pointer`

Meaning: JSON pointer to the particular value or artifact portion referenced by this record.

Representation: Alternative permitted forms: JSON string; pattern `^(?:/(?:[^~/]|~[01])*)*(?![\s\S])`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-b7ba74c2ff1aef06"></a>

## Field `type:extended:reference/reason`

Meaning: Explanation for the selected disposition, restriction or outcome, grounded in what was actually established.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-d36f1f6bef1a1da0"></a>

## Field `type:extended:reference/sha256`

Meaning: SHA-256 identity of exact retained bytes, written with the sha256 prefix.

Representation: Alternative permitted forms: JSON string; pattern `^sha256:[0-9a-f]{64}(?![\s\S])`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-a2cee26dfe559c56"></a>

## Field `type:extended:reference/uri`

Meaning: Address identifying the referenced external resource.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-605b48c20e2a0740"></a>

## Field `type:reference/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories.

Representation: Alternative permitted forms: the literal `"artifact"`; OR the literal `"unavailable"`; OR the literal `"external"`; OR the literal `"card"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-fb323399d6c22e61"></a>

## Field `type:reference/label`

Meaning: Human-readable designation of the entity or unavailable record; it does not replace its identifier.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-fc140c98cdd76a26"></a>

## Field `type:reference/limitation`

Meaning: Restriction on interpreting or retrieving the referenced resource; it remains explicit even when a URI is known.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-1c20fd9b8a148e26"></a>

## Field `type:reference/pointer`

Meaning: JSON pointer to the particular value or artifact portion referenced by this record.

Representation: Alternative permitted forms: JSON string; pattern `^(?:/(?:[^~/]|~[01])*)*(?![\s\S])`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-9ba873e933635bb7"></a>

## Field `type:reference/reason`

Meaning: Explanation for the selected disposition, restriction or outcome, grounded in what was actually established.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-ba790b597c599c25"></a>

## Field `type:reference/sha256`

Meaning: SHA-256 identity of exact retained bytes, written with the sha256 prefix.

Representation: Alternative permitted forms: JSON string; pattern `^sha256:[0-9a-f]{64}(?![\s\S])`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-045137d4de97cf69"></a>

## Field `type:reference/uri`

Meaning: Address identifying the referenced external resource.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-b9d618c0665734b2"></a>

## Field `wrapper:added/assessment`

Meaning: Who made the judgement, when it was made and which retained evidence was used.

Representation: Alternative permitted forms: the [`$defs/assessment`](#contract-e185a8e0c904a691) form.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-7549fcfe0a0ffb09"></a>

## Field `wrapper:added/basis_quote`

Meaning: Exact passage that supports a restatement; it accompanies the explicit paraphrase marker.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first. In dependent forms, presence of `paraphrase` triggers this member. Conditional variants are alternatives, not accumulated obligations. Their scoped predicates mean: at `@parent`, match (the object has `paraphrase`).

<a id="contract-38958b21dd21eda0"></a>

## Field `wrapper:added/note`

Meaning: Additional explanation required by the selected other, partial or no form; it remains tied to this record.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first. Conditional variants are alternatives, not accumulated obligations. Their scoped predicates mean: at `@parent`, match (if `value` is present, it satisfies (the value equals `"other"`)); at `@parent`, match (the object has `term` and if `term` is present, it satisfies (the value equals `"other"`)); at `@parent`, match (if `value` is present, it satisfies (some array item satisfies (the value equals `"other"`))).

<a id="contract-3ad4d8e49bbf8b9e"></a>

## Field `wrapper:added/paraphrase`

Meaning: Explicit true marker that the added value is a restatement rather than a literal quotation; basis_quote gives the supporting passage.

Representation: Alternative permitted forms: the literal `true`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first. In dependent forms, presence of `basis_quote` triggers this member.

<a id="contract-26841924b46f6fb1"></a>

## Field `wrapper:added/src`

Meaning: Card-local key of the added.sources record that supplies this added value.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`; OR at least one of these forms: (JSON string; pattern `\S`; minimum length `1`; JSON null).

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-2ef5cabef67cb31a"></a>

## Field `wrapper:added/term`

Meaning: Closed-vocabulary designation for the source value, using the pinned vocabulary and its slot.

Representation: Alternative permitted forms: one of `"lifespan"`, `"mortality"`, `"function"`, `"disease"`, `"biomarker"`, `"physiological"`, `"molecular"`, `"behaviour"`, `"adverse_event"`, `"other"`; OR one of `"diet"`, `"drinking_water"`, `"oral"`, `"intraperitoneal"`, `"subcutaneous"`, `"intravenous"`, `"intramuscular"`, `"topical"`, `"inhalation"`, `"in_culture_medium"`, `"environmental_release"`, `"genetic"`, `"not_stated"`, `"other"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first. Conditional variants are alternatives, not accumulated obligations. Their scoped predicates mean: at `$`, match (the object has `standard_version` and if `standard_version` is present, it satisfies (the value is one of `"1.1"`, `"1.2"`, `"1.3"`, `"1.4"`)).

<a id="contract-87874679f35bc3c4"></a>

## Field `wrapper:added/value`

Meaning: Value of the named logical field in its declared representation; source-literal wording and explicit paraphrase rules are preserved.

Representation: Use the bound logical field's type and source-literal representation in [fields](fields.md) and [logical types](logical-types.md). The index gives its per-path forms. Forms belonging to another logical field are not interchangeable.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-c4c1ffca603a6096"></a>

## Field `wrapper:added:key/id`

Meaning: Identifier of that data/source identity; matching a key records shared identity rather than proving scientific independence.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-842317e64aa87317"></a>

## Field `wrapper:added:key/scheme`

Meaning: Namespace of the data/source identity used as the evidence independence-group key.

Representation: Alternative permitted forms: one of `"doi"`, `"pmid"`, `"pmcid"`, `"registry"`, `"accession"`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-d099a07d850b6ad2"></a>

## Field `wrapper:author/locator`

Meaning: Address of the source passage or artifact portion used for this value.

Representation: Alternative permitted forms: JSON string; pattern `\S`; minimum length `1`.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.

<a id="contract-af5df8e2daf4c87a"></a>

## Field `wrapper:author/value`

Meaning: Value of the named logical field in its declared representation; source-literal wording and explicit paraphrase rules are preserved.

Representation: Use the bound logical field's type and source-literal representation in [fields](fields.md) and [logical types](logical-types.md). The index gives its per-path forms. Forms belonging to another logical field are not interchangeable.

Applicability: Required only for a supplied object in a matching indexed form. An optional parent is not made mandatory by its children; a non-object alternative has no object-member requirement. Apply the declared format restrictions first.
