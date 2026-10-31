# Reusable serialized contracts

Use the [reading rules](serialized-fields.md#reading-the-contracts) and [JSON index](serialized-field-contracts.json).

<a id="contract-32d313b727f157b2"></a>

## Type `type:$defs/ChallengeSearch`

Meaning: `added.challenge_search`: the query identifiers, the artifacts inspected, the `outcome` (`found`, `not_found` or `incomplete`) and the evidence lines found.

Representation: Use Form 1.
- Form 1: type "object"; members `evidence_refs`, `inspected_artifacts`, `outcome`, `query_ids`; required `evidence_refs`, `inspected_artifacts`, `outcome`, `query_ids`; `outcome` is one of `"found"`, `"not_found"`, `"incomplete"`; allOf [Form 2, Form 3]; additional properties forbidden.
- Form 2: then Form 4 when [has `this record.outcome` and if `this record.outcome` is present, it equals `"found"`].
- Form 3: then Form 5 when [has `this record.outcome` and if `this record.outcome` is present, it equals `"not_found"`].
- Form 4: members `evidence_refs`, `query_ids`; `evidence_refs` follows Form 6; `query_ids` follows Form 6.
- Form 5: members `evidence_refs`, `query_ids`; `evidence_refs` follows Form 7; `query_ids` follows Form 6.
- Form 6: minItems `1`.
- Form 7: maxItems `0`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`$.added`][re3eafc1d].

<a id="contract-45679992d9c63715"></a>

## Type `type:$defs/Gap`

Meaning: One entry of `added.gaps`: the catalogue `path`, a `disposition`, a `reason`, the `query_ids` and `inspected_artifacts` behind it, and a `scope_ref` when the disposition is `not_applicable_scope`. A `searched_not_found` gap names at least one query. See [Gaps](README.md#gaps).

Representation: Use Form 1.
- Form 1: type "object"; members `disposition`, `inspected_artifacts`, `path`, `query_ids`, `reason`, `scope_ref`; required `disposition`, `inspected_artifacts`, `path`, `query_ids`, `reason`; `disposition` is one of `"not_applicable_contract"`, `"not_applicable_scope"`, `"searched_not_found"`, `"not_supplied"`, `"budget_exhausted"`, `"blocked"`, `"source_excluded"`, `"unknown_source_scope"`, `"converter_error"`; allOf [Form 2, Form 3]; additional properties forbidden.
- Form 2: then Form 4 when [has `this record.disposition` and if `this record.disposition` is present, it equals `"searched_not_found"`].
- Form 3: then Form 5 when [has `this record.disposition` and if `this record.disposition` is present, it equals `"not_applicable_scope"`].
- Form 4: members `query_ids`; `query_ids` follows Form 6.
- Form 5: required `scope_ref`.
- Form 6: minItems `1`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added.gaps`][r0db65648].

<a id="contract-41131028258d38eb"></a>

## Type `type:$defs/Logical:AgentReference`

Meaning: Reference identifying the person, organization or system responsible for the attributed scientific content.

Representation: Use Form 1.
- Form 1: the [$defs/Logical:Reference](serialized-types.md#contract-2fdc5f73fbc53d22) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.provenance.claim_author`][r9302ccef], [`author: author.provenance.claim_author`][r486b2c60].

<a id="contract-30f44253cd772007"></a>

## Type `type:$defs/Logical:Assessment`

Meaning: Source-literal assessment text; it is not an invented normalized score. Attribution belongs to its surrounding source/assessment record.

Representation: Use Form 1.
- Form 1: the [$defs/Logical:SourceText](serialized-types.md#contract-5f4e9caba2d3f99d) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: core.assumptions.assessment`][r8887ee5b], [`added: evidence.lines.strength`][r9a4a86b0], [`added: added.predictions.control_quality`][r6df217f2], [`added: profile.combination.effect`][r95fa86ec], [`author: core.assumptions.assessment`][r7e103fd0], [`author: evidence.lines.strength`][rae5a8ebd], [`author: author.predictions.control_quality`][rb78c7a21], [`author: profile.combination.effect`][rf32302c6].

<a id="contract-9bd085a265798485"></a>

## Type `type:$defs/Logical:Boolean`

Meaning: Explicit true or false declaration for the proposition named by the field, not a guess from an omitted value.

Representation: Use Form 1.
- Form 1: type "boolean".

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: core.assumptions.fundamental`][r60814368], [`added: evidence.lines.hypothesis_flag`][rc51d7008], [`added: evidence.lines.negated_flag`][rbc528cdc], [`added: added.mechanism.black_box`][r503758b6], [`author: core.assumptions.fundamental`][r929751d5], [`author: evidence.lines.hypothesis_flag`][r7d17c823], [`author: evidence.lines.negated_flag`][rbf403e3b], [`author: author.mechanism.black_box`][re36266c2].

<a id="contract-5a488a9ff0ff0358"></a>

## Type `type:$defs/Logical:ByteArtifact`

Meaning: Original bytes represented by retained source text or an artifact reference that binds exact retained bytes by digest.

Representation: Use Form 1.
- Form 1: anyOf [Form 2, Form 3].
- Form 2: the [$defs/Logical:SourceText](serialized-types.md#contract-5f4e9caba2d3f99d) representation.
- Form 3: the [$defs/artifact_ref](serialized-types.md#contract-fcb6148ec97a0857) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.provenance.original_artifact`][r2019a6e0], [`author: author.provenance.original_artifact`][rca8ca69c].

<a id="contract-2f35fd3ebe3ba0cc"></a>

## Type `type:$defs/Logical:Contribution`

Meaning: Attribution of a particular contribution to its agent, role and scope, distinct from the converter attribution.

Representation: Use Form 1.
- Form 1: type "object"; members `agent`, `role`, `scope`; required `agent`, `role`, `scope`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.provenance.contributions`][r34206ea9], [`author: author.provenance.contributions`][r4bf1c75a].

<a id="contract-427abdfd1bed5c11"></a>

## Type `type:$defs/Logical:DistributionOrAssessment`

Meaning: Declared predictive interval or event probability with target and scale; its source binding identifies who stated it.

Representation: Use Form 1.
- Form 1: the [$defs/Logical:SourceText](serialized-types.md#contract-5f4e9caba2d3f99d) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.predictions.predictive_uncertainty`][r640a84a3], [`author: author.predictions.predictive_uncertainty`][rb4eaefb9].

<a id="contract-dbb3ec5718ebc2f5"></a>

## Type `type:$defs/Logical:EvidenceArtifact`

Meaning: A retained artifact named by `artifact`, its `sha256` and a `locator` inside it.

Representation: Use Form 1.
- Form 1: type "object"; members `artifact`, `locator`, `sha256`; required `artifact`, `locator`, `sha256`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`evidence.excluded.artifact`][ra54292dc], [`added: evidence.lines.items`][re8d4e327], [`author: evidence.lines.items`][r723c5e5f].

<a id="contract-e12951d7204531dd"></a>

## Type `type:$defs/Logical:EvidenceAssessment`

Meaning: Source-literal assessment of validation evidence bound to the stated prediction/readout and its conditions.

Representation: Use Form 1.
- Form 1: the [$defs/Logical:SourceText](serialized-types.md#contract-5f4e9caba2d3f99d) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: profile.biomarker.validation`][refac0341], [`author: profile.biomarker.validation`][r92d66c68].

<a id="contract-193ef698efa46495"></a>

## Type `type:$defs/Logical:EvidenceAttribution`

Meaning: Why an evidence line has its agent type and knowledge level: `line_id`, `agent_type_scope`, `agent_justification` and `knowledge_level_justification`.

Representation: Use Form 1.
- Form 1: type "object"; members `agent_justification`, `agent_type_scope`, `knowledge_level_justification`, `line_id`; required `agent_justification`, `agent_type_scope`, `knowledge_level_justification`, `line_id`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: evidence.lines.items`][re8d4e327], [`author: evidence.lines.items`][r723c5e5f].

<a id="contract-c472a949d87e5b15"></a>

## Type `type:$defs/Logical:EvidenceItem`

Meaning: One item of an evidence line: source text, a `Logical:EvidenceArtifact` or a `Logical:EvidenceAttribution`.

Representation: Use Form 1.
- Form 1: anyOf [Form 2, Form 3, Form 4].
- Form 2: the [$defs/Logical:SourceText](serialized-types.md#contract-5f4e9caba2d3f99d) representation.
- Form 3: the [$defs/Logical:EvidenceArtifact](serialized-types.md#contract-dbb3ec5718ebc2f5) representation.
- Form 4: the [$defs/Logical:EvidenceAttribution](serialized-types.md#contract-193ef698efa46495) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: evidence.lines.items`][re8d4e327], [`author: evidence.lines.items`][r723c5e5f].

<a id="contract-5920e6aae7b75814"></a>

## Type `type:$defs/Logical:FieldSource`

Meaning: Provenance of one serialized field: its field path, exact artifact digest and locator inside that artifact.

Representation: Use Form 1.
- Form 1: type "object"; members `artifact_sha256`, `locator`, `path`; required `artifact_sha256`, `locator`, `path`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.provenance.field_sources`][r1d4aaea1], [`author: author.provenance.field_sources`][r754748b6].

<a id="contract-106be66d5d6d16f9"></a>

## Type `type:$defs/Logical:Identifier`

Meaning: Nonblank source-literal identity of the proposition, record or entity named by its field; the field supplies the namespace.

Representation: Use Form 1.
- Form 1: the [$defs/Logical:SourceText](serialized-types.md#contract-5f4e9caba2d3f99d) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`identity.proposition_id`][r1f87d399], [`predictions.id`][ree9f2378], [`added: core.assumptions.id`][rb3e3cec0], [`added: core.atoms.id`][ra663a581], [`added: evidence.lines.id`][rc41f5158], [`added: mechanism.entities.id`][rd664e4ce], [`added: mechanism.steps.id`][raea12432], [`author: core.assumptions.id`][r46e3a951], [`author: core.atoms.id`][r77cbd77c], [`author: evidence.lines.id`][r1d06a002], [`author: mechanism.entities.id`][r18c0c91f], [`author: mechanism.steps.id`][rf2068261].

<a id="contract-7702a5e5964f5c48"></a>

## Type `type:$defs/Logical:IdentifierOrLocator`

Meaning: Source-literal persistent identifier or unresolved source locator, without fabricating a resolved identity.

Representation: Use Form 1.
- Form 1: the [$defs/Logical:SourceText](serialized-types.md#contract-5f4e9caba2d3f99d) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: evidence.references.identifier`][r2e603ce1], [`author: evidence.references.identifier`][r705e0ac1].

<a id="contract-d2fc3ac7bf041eb9"></a>

## Type `type:$defs/Logical:Interval`

Meaning: Source-literal range or interval with its origin and units retained.

Representation: Use Form 1.
- Form 1: the [$defs/Logical:SourceText](serialized-types.md#contract-5f4e9caba2d3f99d) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.predictions.age_window`][r80e22b0a], [`author: author.predictions.age_window`][rfff80fc2].

<a id="contract-f695b07f7893edc5"></a>

## Type `type:$defs/Logical:IntervalAndRule`

Meaning: Prespecified equivalence margins and scale; absence of significance is not equivalence.

Representation: Use Form 1.
- Form 1: the [$defs/Logical:SourceText](serialized-types.md#contract-5f4e9caba2d3f99d) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.predictions.equivalence_bounds`][r74d5828f], [`author: author.predictions.equivalence_bounds`][r044f89e7].

<a id="contract-7eda7918ed2b5b70"></a>

## Type `type:$defs/Logical:IntervalAndSource`

Meaning: Confidence interval for a reported estimate, retained as source-literal text or a structured record; only the structured form requires lower/upper endpoints, confidence level, contrast and scale.

Representation: Use Form 1.
- Form 1: anyOf [Form 2, Form 3].
- Form 2: the [$defs/Logical:SourceText](serialized-types.md#contract-5f4e9caba2d3f99d) representation.
- Form 3: type "object"; members `contrast`, `level`, `lower`, `scale`, `upper`; required `contrast`, `level`, `lower`, `scale`, `upper`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: evidence.lines.confidence_interval`][rd6effd0c], [`author: evidence.lines.confidence_interval`][r4f43adde].

<a id="contract-78c5049a3bf73ed8"></a>

## Type `type:$defs/Logical:Intervention`

Meaning: Source-literal designation of one intervention in a combination or comparison.

Representation: Use Form 1.
- Form 1: the [$defs/Logical:SourceText](serialized-types.md#contract-5f4e9caba2d3f99d) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: profile.combination.components`][r95742a05], [`author: profile.combination.components`][r4f72dfdc].

<a id="contract-85e151bcbfad144d"></a>

## Type `type:$defs/Logical:PredictionOrOutcomeReference`

Meaning: Source-literal reference to the prediction or observed outcome named by the adverse-effect record.

Representation: Use Form 1.
- Form 1: the [$defs/Logical:Reference](serialized-types.md#contract-2fdc5f73fbc53d22) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.profile.harm`][r67bc5046], [`author: author.profile.harm`][r8ea42e6a].

<a id="contract-55fe31d3c004d0f0"></a>

## Type `type:$defs/Logical:ProtocolDiscrepancy`

Meaning: A stated difference between a protocol and what was done: its `kind`, `details` and source `locators`.

Representation: Use Form 1.
- Form 1: type "object"; members `details`, `kind`, `locators`; required `details`, `kind`, `locators`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.appendix.source_extensions`][r2892ea3e], [`author: author.appendix.source_extensions`][r41bf32b7].

<a id="contract-b1ee3d91a1a2aa16"></a>

## Type `type:$defs/Logical:Qualifier`

Meaning: Qualification retained as source text or as the closed kind-and-text record; it does not silently change the qualified claim.

Representation: Use Form 1.
- Form 1: anyOf [Form 2, Form 3].
- Form 2: the [$defs/Logical:SourceText](serialized-types.md#contract-5f4e9caba2d3f99d) representation.
- Form 3: type "object"; members `kind`, `text`; required `kind`, `text`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: core.atoms.context_override`][r5f51b6e2], [`added: added.core.context`][rcceabc31], [`added: mechanism.steps.context`][re52f0934], [`author: core.atoms.context_override`][r3710917d], [`author: author.core.context`][r5e16e159], [`author: mechanism.steps.context`][ra55d0f3d].

<a id="contract-1455031b13a5c917"></a>

## Type `type:$defs/Logical:Quantity`

Meaning: Source-literal amount with the stated unit, denominator and administration or measurement basis.

Representation: Use Form 1.
- Form 1: the [$defs/Logical:SourceText](serialized-types.md#contract-5f4e9caba2d3f99d) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: lines.intervention.dose`][r7f9b8f4b], [`added: lines.intervention.nominal_concentration`][r502f7cf8], [`added: predictions.intervention.dose`][rdbe88121], [`added: predictions.intervention.nominal_concentration`][r96933f80], [`author: lines.intervention.dose`][r260bf677], [`author: lines.intervention.nominal_concentration`][rf67b203c], [`author: predictions.intervention.dose`][r06fb2411], [`author: predictions.intervention.nominal_concentration`][rb7737977].

<a id="contract-c861c8a59e3f1630"></a>

## Type `type:$defs/Logical:QuantityAndSource`

Meaning: Source-literal amount or count, with its source binding retained by the surrounding record.

Representation: Use Form 1.
- Form 1: the [$defs/Logical:SourceText](serialized-types.md#contract-5f4e9caba2d3f99d) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: lines.intervention.intake`][r758ef22f], [`added: lines.intervention.measured_concentration`][rf2fada1b], [`added: lines.intervention.systemic_exposure`][ra3f19edf], [`added: evidence.lines.result_estimate`][r95e28fb4], [`added: predictions.intervention.intake`][r6716f1ca], [`added: predictions.intervention.measured_concentration`][r34c952c4], [`added: predictions.intervention.systemic_exposure`][r8693417e], [`author: lines.intervention.intake`][r5fb43598], [`author: lines.intervention.measured_concentration`][rd426ca4a], [`author: lines.intervention.systemic_exposure`][r7bbc68d0], [`author: evidence.lines.result_estimate`][r38d36298], [`author: predictions.intervention.intake`][r8083ea50], [`author: predictions.intervention.measured_concentration`][ree3ba5ec], [`author: predictions.intervention.systemic_exposure`][r9f885021].

<a id="contract-3d9142ac58c48f21"></a>

## Type `type:$defs/Logical:QuantityInterval`

Meaning: Dose range and conditions to which that shape applies.

Representation: Use Form 1.
- Form 1: the [$defs/Logical:SourceText](serialized-types.md#contract-5f4e9caba2d3f99d) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: profile.dose_response.range`][r4cec09ab], [`author: profile.dose_response.range`][r092d814a].

<a id="contract-8c318e09adcd03dc"></a>

## Type `type:$defs/Logical:QuantityOrInterval`

Meaning: Source-literal quantity or interval, keeping its unit, origin and stated precision rather than introducing normalized numbers.

Representation: Use Form 1.
- Form 1: the [$defs/Logical:SourceText](serialized-types.md#contract-5f4e9caba2d3f99d) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: lines.intervention.duration`][rb375d9a3], [`added: lines.system.age_at_start`][r59f3653e], [`added: lines.system.assessment_age`][rb42288d2], [`added: added.predictions.horizon`][r797ce0a7], [`added: predictions.intervention.duration`][r23b67d0c], [`added: predictions.system.age_at_start`][r4ac4a998], [`added: predictions.system.assessment_age`][rbe3b125f], [`author: lines.intervention.duration`][r405ba2d5], [`author: lines.system.age_at_start`][rc0670a59], [`author: lines.system.assessment_age`][r75a0aa19], [`author: author.predictions.horizon`][r1055a967], [`author: predictions.intervention.duration`][r5aaa4385], [`author: predictions.system.age_at_start`][r844f45e8], [`author: predictions.system.assessment_age`][r02952cf0].

<a id="contract-55cadf2295c068b1"></a>

## Type `type:$defs/Logical:QuantityOrRule`

Meaning: Source-literal decision threshold or rule, retaining units and strictness as stated.

Representation: Use Form 1.
- Form 1: the [$defs/Logical:SourceText](serialized-types.md#contract-5f4e9caba2d3f99d) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.predictions.threshold`][r6c6a5998], [`author: author.predictions.threshold`][r91c05585].

<a id="contract-2fdc5f73fbc53d22"></a>

## Type `type:$defs/Logical:Reference`

Meaning: Reference to another value, retained artifact, external resource or unavailable source; a source-literal reference may also be retained as text.

Representation: Use Form 1.
- Form 1: anyOf [Form 2, Form 3].
- Form 2: the [$defs/Logical:SourceText](serialized-types.md#contract-5f4e9caba2d3f99d) representation.
- Form 3: the [$defs/reference](serialized-types.md#contract-fcabd8185281480c) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`$.identity`][ra1367499], [`evidence.excluded.target_ref`][r2e62e4b5], [`added: core.atoms.parent_ref`][rf4c2f8a0], [`added: lines.system.site`][racb935b4], [`added: evidence.lines.target_ref`][rb7090d21], [`added: mechanism.steps.evidence_refs`][r119d3a62], [`added: mechanism.steps.object_ref`][r25515d0f], [`added: mechanism.steps.subject_ref`][rb47ca6f9], [`added: predictions.system.site`][r3b5e078a], [`added: added.predictions.test_plan_ref`][re4c07c53], [`added: profile.dose_response.endpoint_ref`][ra0bb9343], [`added: added.profile.harm`][r67bc5046], [`added: added.provenance.claim_author`][r9302ccef], [`added: added.provenance.inspiration_refs`][r3240137a], [`author: core.atoms.parent_ref`][re745f683], [`author: lines.system.site`][rdbbfb242], [`author: evidence.lines.target_ref`][rc5018ecf], [`author: mechanism.steps.evidence_refs`][rb53bfa94], [`author: mechanism.steps.object_ref`][rc50fffc5], [`author: mechanism.steps.subject_ref`][rfd5d1f7a], [`author: predictions.system.site`][r3a2ca2af], [`author: author.predictions.test_plan_ref`][rb0a83226], [`author: profile.dose_response.endpoint_ref`][r3fe5edd2], [`author: author.profile.harm`][r8ea42e6a], [`author: author.provenance.claim_author`][r486b2c60], [`author: author.provenance.inspiration_refs`][rba6ae634].

<a id="contract-48880576b1a013f7"></a>

## Type `type:$defs/Logical:RelatedArtifact`

Meaning: A related artifact with its `role` and the SHA-256 of its retained bytes.

Representation: Use Form 1.
- Form 1: type "object"; members `artifact`, `retained_bytes_sha256`, `role`; required `artifact`, `retained_bytes_sha256`, `role`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.appendix.source_extensions`][r2892ea3e], [`author: author.appendix.source_extensions`][r41bf32b7].

<a id="contract-21978b3bb9613cde"></a>

## Type `type:$defs/Logical:RelationRecord`

Meaning: Source-literal description of a multi-arm ordering or interaction contrast, not a second store of inter-card edges.

Representation: Use Form 1.
- Form 1: the [$defs/Logical:SourceText](serialized-types.md#contract-5f4e9caba2d3f99d) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.predictions.relational_prediction`][r16d3ff20], [`author: author.predictions.relational_prediction`][r891ef2f0].

<a id="contract-8dc6cd3cf8c3b282"></a>

## Type `type:$defs/Logical:Retraction`

Meaning: Retraction information retained either as nonblank source text or by a reference to retained artifact bytes.

Representation: Use Form 1.
- Form 1: anyOf [Form 2, Form 3].
- Form 2: the [$defs/Logical:SourceText](serialized-types.md#contract-5f4e9caba2d3f99d) representation.
- Form 3: the [$defs/artifact_ref](serialized-types.md#contract-fcb6148ec97a0857) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`$.identity`][ra1367499].

<a id="contract-cfd2a09e683ae269"></a>

## Type `type:$defs/Logical:RightsRecord`

Meaning: Source-stated rights text or an explicit RightsTerms record describing what the retained terms establish.

Representation: Use Form 1.
- Form 1: anyOf [Form 2, Form 3].
- Form 2: the [$defs/Logical:SourceText](serialized-types.md#contract-5f4e9caba2d3f99d) representation.
- Form 3: the [$defs/Logical:RightsTerms](serialized-types.md#contract-a6c1313afda334f4) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.provenance.licence`][rad856826], [`author: author.provenance.licence`][r0dc80d7e].

<a id="contract-a6c1313afda334f4"></a>

## Type `type:$defs/Logical:RightsTerms`

Meaning: Recorded rights and permission conditions, with publication_allowed, spdx, basis and conditions; the record does not itself grant permission.

Representation: Use Form 1.
- Form 1: type "object"; members `attribution`, `basis`, `conditions`, `label`, `publication_allowed`, `scope`, `spdx`, `url`, `usage`; required `basis`, `conditions`, `publication_allowed`, `spdx`; allOf [Form 2, Form 3, Form 4, Form 5, Form 6]; additional properties forbidden.
- Form 2: then Form 7 when [has `this record.usage` and if `this record.usage` is present, it equals `"publication_permitted_under_recorded_terms"`].
- Form 3: then Form 8 when [has `this record.usage` and if `this record.usage` is present, it is one of `"publication_not_permitted"`, `"internal_only"`].
- Form 4: then Form 9 when [has `this record.usage` and if `this record.usage` is present, it equals `"publication_not_confirmed"`].
- Form 5: then Form 10 when [has `this record.basis` and if `this record.basis` is present, it equals `"permission_with_attribution"`].
- Form 6: then Form 11 when [has `this record.publication_allowed` and if `this record.publication_allowed` is present, it equals `true`].
- Form 7: members `basis`, `publication_allowed`; `basis` is one of `"license"`, `"permission_with_attribution"`, `"public_domain_term"`; `publication_allowed` equals `true`; `basis` follows Form 12; `publication_allowed` follows Form 13.
- Form 8: members `publication_allowed`; `publication_allowed` equals `false`; `publication_allowed` follows Form 14.
- Form 9: members `publication_allowed`; `publication_allowed` is one of `false`, `null`; `publication_allowed` follows Form 15.
- Form 10: members `spdx`; `spdx` equals `null`; `spdx` follows Form 16.
- Form 11: members `basis`; `basis` is one of `"license"`, `"permission_with_attribution"`, `"public_domain_term"`; `basis` follows Form 12.
- Form 12: enum ["license","permission_with_attribution","public_domain_term"].
- Form 13: const true.
- Form 14: const false.
- Form 15: enum [false,null].
- Form 16: const null.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.provenance.licence`][rad856826], [`author: author.provenance.licence`][r0dc80d7e].

<a id="contract-c246a8f0984cca3a"></a>

## Type `type:$defs/Logical:SourceBoundRecord`

Meaning: Source-literal record whose provenance remains attached to the containing field rather than inferred from a label.

Representation: Use Form 1.
- Form 1: the [$defs/Logical:SourceText](serialized-types.md#contract-5f4e9caba2d3f99d) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: evidence.lines.retraction_status`][r6ad26fad], [`added: added.predictions.control_reference`][rf3a2c1c3], [`added: added.provenance.foreknowledge`][rdda09d9c], [`added: added.provenance.model`][r00d2da8d], [`added: added.provenance.registration`][r770f2637], [`added: added.provenance.transformation`][r626594f9], [`author: evidence.lines.retraction_status`][r656a4e91], [`author: author.predictions.control_reference`][r1297235f], [`author: author.provenance.foreknowledge`][r4c6aa0ad], [`author: author.provenance.model`][rf0f7f91a], [`author: author.provenance.registration`][r075ca6af], [`author: author.provenance.transformation`][r356656fb].

<a id="contract-86567fd1dde7ba35"></a>

## Type `type:$defs/Logical:SourceExtension`

Meaning: One retained external section in `appendix.source_extensions`: source text, a `Logical:ProtocolDiscrepancy` or a `Logical:RelatedArtifact`.

Representation: Use Form 1.
- Form 1: anyOf [Form 2, Form 3, Form 4].
- Form 2: the [$defs/Logical:SourceText](serialized-types.md#contract-5f4e9caba2d3f99d) representation.
- Form 3: the [$defs/Logical:ProtocolDiscrepancy](serialized-types.md#contract-55fe31d3c004d0f0) representation.
- Form 4: the [$defs/Logical:RelatedArtifact](serialized-types.md#contract-48880576b1a013f7) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.appendix.source_extensions`][r2892ea3e], [`author: author.appendix.source_extensions`][r41bf32b7].

<a id="contract-5f4e9caba2d3f99d"></a>

## Type `type:$defs/Logical:SourceText`

Meaning: A nonblank string, kept as the source gives it.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`$.identity`][ra1367499], [`identity.lifecycle`][rc9842110], [`identity.proposition_id`][r1f87d399], [`evidence.excluded.target_ref`][r2e62e4b5], [`predictions.id`][ree9f2378], [`added: added.appendix.experiment_plan`][r551924ae], [`added: added.appendix.limitations`][r6c721a51], [`added: added.appendix.source_extensions`][r2892ea3e], [`added: core.assumptions.assessment`][r8887ee5b], [`added: core.assumptions.id`][rb3e3cec0], [`added: core.atoms.context_override`][r5f51b6e2], [`added: core.atoms.id`][ra663a581], [`added: core.atoms.parent_ref`][rf4c2f8a0], [`added: added.core.context`][rcceabc31], [`added: added.core.names`][r57182733], [`added: evidence.lines.confidence_interval`][rd6effd0c], [`added: evidence.lines.direction`][rebef7f3d], [`added: evidence.lines.evidence_type`][rdba7d898], [`added: evidence.lines.id`][rc41f5158], [`added: lines.intervention.dose`][r7f9b8f4b], [`added: lines.intervention.duration`][rb375d9a3], [`added: lines.intervention.intake`][r758ef22f], [`added: lines.intervention.measured_concentration`][rf2fada1b], [`added: lines.intervention.nominal_concentration`][r502f7cf8], [`added: lines.intervention.systemic_exposure`][ra3f19edf], [`added: evidence.lines.items`][re8d4e327], [`added: evidence.lines.quote`][r227ae4fd], [`added: evidence.lines.result_estimate`][r95e28fb4], [`added: evidence.lines.retraction_status`][r6ad26fad], [`added: evidence.lines.statistical_procedure`][r53351de2], [`added: evidence.lines.strength`][r9a4a86b0], [`added: evidence.lines.study_system`][r0a395ef5], [`added: evidence.lines.study_type`][r9d364ab5], [`added: lines.system.age_at_start`][r59f3653e], [`added: lines.system.assessment_age`][rb42288d2], [`added: lines.system.site`][racb935b4], [`added: evidence.lines.target_ref`][rb7090d21], [`added: evidence.references.citation_relation`][r62650a8b], [`added: evidence.references.identifier`][r2e603ce1], [`added: mechanism.entities.id`][rd664e4ce], [`added: mechanism.steps.context`][re52f0934], [`added: mechanism.steps.evidence_refs`][r119d3a62], [`added: mechanism.steps.evidence_type`][rbab4aaf1], [`added: mechanism.steps.id`][raea12432], [`added: mechanism.steps.object_ref`][r25515d0f], [`added: mechanism.steps.relation`][re70b2f3d], [`added: mechanism.steps.subject_ref`][rb47ca6f9], [`added: added.predictions.age_window`][r80e22b0a], [`added: added.predictions.comparator`][re38efd33], [`added: added.predictions.control_quality`][r6df217f2], [`added: added.predictions.control_reference`][rf3a2c1c3], [`added: added.predictions.direction`][r87f06b61], [`added: added.predictions.equivalence_bounds`][r74d5828f], [`added: added.predictions.horizon`][r797ce0a7], [`added: predictions.intercurrent_events.justification`][r62092b9e], [`added: predictions.intervention.dose`][rdbe88121], [`added: predictions.intervention.duration`][r23b67d0c], [`added: predictions.intervention.intake`][r6716f1ca], [`added: predictions.intervention.measured_concentration`][r34c952c4], [`added: predictions.intervention.nominal_concentration`][r96933f80], [`added: predictions.intervention.systemic_exposure`][r8693417e], [`added: added.predictions.predictive_uncertainty`][r640a84a3], [`added: added.predictions.relational_prediction`][r16d3ff20], [`added: predictions.system.age_at_start`][r4ac4a998], [`added: predictions.system.assessment_age`][rbe3b125f], [`added: predictions.system.site`][r3b5e078a], [`added: added.predictions.test_plan_ref`][re4c07c53], [`added: added.predictions.threshold`][r6c6a5998], [`added: profile.biomarker.validation`][refac0341], [`added: profile.combination.components`][r95742a05], [`added: profile.combination.effect`][r95fa86ec], [`added: profile.dose_response.endpoint_ref`][ra0bb9343], [`added: profile.dose_response.range`][r4cec09ab], [`added: profile.dose_response.x_axis`][r9a5dc3ce], [`added: added.profile.harm`][r67bc5046], [`added: added.profile.transfer_scope`][r83bbb45e], [`added: added.provenance.claim_author`][r9302ccef], [`added: added.provenance.foreknowledge`][rdda09d9c], [`added: added.provenance.inspiration_refs`][r3240137a], [`added: added.provenance.licence`][rad856826], [`added: added.provenance.model`][r00d2da8d], [`added: added.provenance.original_artifact`][r2019a6e0], [`added: added.provenance.registration`][r770f2637], [`added: added.provenance.transformation`][r626594f9], [`added: added.provenance.translation`][r9b53bbc9], [`author: author.appendix.experiment_plan`][r7795c9a9], [`author: author.appendix.limitations`][rfa749201], [`author: author.appendix.rationale`][r69693979], [`author: author.appendix.source_extensions`][r41bf32b7], [`author: core.assumptions.assessment`][r7e103fd0], [`author: core.assumptions.id`][r46e3a951], [`author: core.assumptions.text`][rd02e1cf4], [`author: core.atoms.context_override`][r3710917d], [`author: core.atoms.id`][r77cbd77c], [`author: core.atoms.operator`][r755f0b43], [`author: core.atoms.parent_ref`][re745f683], [`author: core.atoms.statement`][raadb1377], [`author: author.core.context`][r5e16e159], [`author: author.core.explanandum`][r954e49e1], [`author: author.core.falsification_condition`][r030df871], [`author: author.core.kind`][re915d380], [`author: author.core.names`][r190c2f46], [`author: author.core.scope`][r7f13dabf], [`author: author.core.statement`][r22d3768c], [`author: evidence.lines.agent_type`][r9ce94641], [`author: evidence.lines.confidence_interval`][r4f43adde], [`author: evidence.lines.direction`][r85df8bbd], [`author: evidence.lines.evidence_type`][ref928399], [`author: evidence.lines.id`][r1d06a002], [`author: lines.intervention.agent`][r657bb978], [`author: lines.intervention.dose`][r260bf677], [`author: lines.intervention.duration`][r405ba2d5], [`author: lines.intervention.formulation`][rbd7256e4], [`author: lines.intervention.intake`][r5fb43598], [`author: lines.intervention.measured_concentration`][rd426ca4a], [`author: lines.intervention.nominal_concentration`][rf67b203c], [`author: lines.intervention.regimen`][rdb5a308d], [`author: lines.intervention.route`][r60308c5a], [`author: lines.intervention.systemic_exposure`][r7bbc68d0], [`author: evidence.lines.items`][r723c5e5f], [`author: evidence.lines.knowledge_level`][r689ed239], [`author: evidence.lines.quote`][rae2f16b8], [`author: evidence.lines.result_estimate`][r38d36298], [`author: evidence.lines.retraction_status`][r656a4e91], [`author: evidence.lines.statistical_procedure`][ra75fcfce], [`author: evidence.lines.strength`][rae5a8ebd], [`author: evidence.lines.study_system`][r0392d92d], [`author: evidence.lines.study_type`][rd72c2226], [`author: lines.system.age_at_start`][rc0670a59], [`author: lines.system.assessment_age`][r75a0aa19], [`author: lines.system.sex`][redf752f5], [`author: lines.system.site`][rdbbfb242], [`author: lines.system.strain_or_line`][r236ff4af], [`author: lines.system.taxon`][r51b0135b], [`author: evidence.lines.target_ref`][rc5018ecf], [`author: evidence.references.citation_relation`][r638f991d], [`author: evidence.references.identifier`][r705e0ac1], [`author: mechanism.entities.id`][r18c0c91f], [`author: mechanism.entities.label`][rab45268b], [`author: mechanism.steps.context`][ra55d0f3d], [`author: mechanism.steps.evidence_refs`][rb53bfa94], [`author: mechanism.steps.evidence_type`][r2b6ede26], [`author: mechanism.steps.id`][rf2068261], [`author: mechanism.steps.object_ref`][rc50fffc5], [`author: mechanism.steps.relation`][r776aaf57], [`author: mechanism.steps.sign`][rf1e132f2], [`author: mechanism.steps.subject_ref`][rfd5d1f7a], [`author: author.mechanism.summary`][rfe491adb], [`author: author.predictions.age_window`][rfff80fc2], [`author: author.predictions.comparator`][r4c9368f8], [`author: author.predictions.control_quality`][rb78c7a21], [`author: author.predictions.control_reference`][r1297235f], [`author: author.predictions.direction`][r60c47100], [`author: author.predictions.endpoint`][r8bef46a6], [`author: author.predictions.endpoint_kind`][r22402389], [`author: author.predictions.endpoint_orientation`][r46e3c7b3], [`author: author.predictions.equivalence_bounds`][r044f89e7], [`author: author.predictions.experimental_unit`][r8b78311c], [`author: author.predictions.horizon`][r1055a967], [`author: predictions.intercurrent_events.event`][r00c4b79c], [`author: predictions.intercurrent_events.justification`][r1f52d6fb], [`author: predictions.intercurrent_events.strategy`][rad2969d0], [`author: predictions.intervention.agent`][r4ff23520], [`author: predictions.intervention.dose`][r06fb2411], [`author: predictions.intervention.duration`][r5aaa4385], [`author: predictions.intervention.formulation`][r4284eef5], [`author: predictions.intervention.intake`][r8083ea50], [`author: predictions.intervention.measured_concentration`][ree3ba5ec], [`author: predictions.intervention.nominal_concentration`][rb7737977], [`author: predictions.intervention.regimen`][r1d35ef5f], [`author: predictions.intervention.route`][r11bc43a7], [`author: predictions.intervention.systemic_exposure`][r9f885021], [`author: author.predictions.missing_data_plan`][r9b35da42], [`author: author.predictions.population`][red2ad0e7], [`author: author.predictions.predictive_uncertainty`][rb4eaefb9], [`author: author.predictions.relational_prediction`][r891ef2f0], [`author: predictions.summary_measure.contrast`][r09c98238], [`author: predictions.summary_measure.scale`][r28af85a9], [`author: predictions.system.age_at_start`][r844f45e8], [`author: predictions.system.assessment_age`][r02952cf0], [`author: predictions.system.sex`][r93122657], [`author: predictions.system.site`][r3a2ca2af], [`author: predictions.system.strain_or_line`][r5460c9ee], [`author: predictions.system.taxon`][r85c9bf1f], [`author: author.predictions.test_plan_ref`][rb0a83226], [`author: author.predictions.threshold`][r91c05585], [`author: profile.biomarker.role`][r19255e84], [`author: profile.biomarker.validation`][r92d66c68], [`author: profile.combination.components`][r4f72dfdc], [`author: profile.combination.effect`][rf32302c6], [`author: profile.combination.reference_model`][r3659ba26], [`author: profile.dose_response.endpoint_ref`][r3fe5edd2], [`author: profile.dose_response.range`][r092d814a], [`author: profile.dose_response.shape`][ra193e83f], [`author: profile.dose_response.x_axis`][r5af7acb2], [`author: author.profile.function_process`][rfe93497e], [`author: author.profile.harm`][r8ea42e6a], [`author: author.profile.transfer_scope`][r1cfac646], [`author: author.provenance.author_type`][r164b47e6], [`author: author.provenance.claim_author`][r486b2c60], [`author: author.provenance.foreknowledge`][r4c6aa0ad], [`author: author.provenance.generation_heuristic`][r77dc3b21], [`author: author.provenance.inspiration_refs`][rba6ae634], [`author: author.provenance.licence`][r0dc80d7e], [`author: author.provenance.model`][rf0f7f91a], [`author: author.provenance.origin_method`][r31543055], [`author: author.provenance.original_artifact`][rca8ca69c], [`author: author.provenance.registration`][r075ca6af], [`author: author.provenance.transformation`][r356656fb], [`author: author.provenance.translation`][r32657d7e].

<a id="contract-c16dd742a8e70155"></a>

## Type `type:$defs/Logical:Term`

Meaning: Term kept in the source wording. A controlled designation is additionally supplied only where the particular field and format require it.

Representation: Use Form 1.
- Form 1: the [$defs/Logical:SourceText](serialized-types.md#contract-5f4e9caba2d3f99d) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`identity.lifecycle`][rc9842110], [`added: evidence.lines.direction`][rebef7f3d], [`added: evidence.lines.evidence_type`][rdba7d898], [`added: evidence.lines.study_type`][r9d364ab5], [`added: evidence.references.citation_relation`][r62650a8b], [`added: mechanism.steps.evidence_type`][rbab4aaf1], [`added: mechanism.steps.relation`][re70b2f3d], [`added: added.predictions.direction`][r87f06b61], [`author: core.atoms.operator`][r755f0b43], [`author: author.core.kind`][re915d380], [`author: evidence.lines.agent_type`][r9ce94641], [`author: evidence.lines.direction`][r85df8bbd], [`author: evidence.lines.evidence_type`][ref928399], [`author: evidence.lines.knowledge_level`][r689ed239], [`author: evidence.lines.study_type`][rd72c2226], [`author: lines.system.taxon`][r51b0135b], [`author: evidence.references.citation_relation`][r638f991d], [`author: mechanism.steps.evidence_type`][r2b6ede26], [`author: mechanism.steps.relation`][r776aaf57], [`author: mechanism.steps.sign`][rf1e132f2], [`author: author.predictions.direction`][r60c47100], [`author: author.predictions.endpoint_kind`][r22402389], [`author: predictions.intercurrent_events.strategy`][rad2969d0], [`author: predictions.system.taxon`][r85c9bf1f], [`author: profile.biomarker.role`][r19255e84], [`author: profile.combination.reference_model`][r3659ba26], [`author: profile.dose_response.shape`][ra193e83f], [`author: author.provenance.author_type`][r164b47e6], [`author: author.provenance.origin_method`][r31543055].

<a id="contract-c78b699a312e5abe"></a>

## Type `type:$defs/Logical:Text`

Meaning: Nonblank source-literal wording for the claim or description named by the field.

Representation: Use Form 1.
- Form 1: the [$defs/Logical:SourceText](serialized-types.md#contract-5f4e9caba2d3f99d) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.core.names`][r57182733], [`author: author.appendix.rationale`][r69693979], [`author: core.assumptions.text`][rd02e1cf4], [`author: core.atoms.statement`][raadb1377], [`author: author.core.explanandum`][r954e49e1], [`author: author.core.falsification_condition`][r030df871], [`author: author.core.names`][r190c2f46], [`author: author.core.scope`][r7f13dabf], [`author: author.core.statement`][r22d3768c], [`author: lines.intervention.formulation`][rbd7256e4], [`author: lines.intervention.regimen`][rdb5a308d], [`author: mechanism.entities.label`][rab45268b], [`author: author.mechanism.summary`][rfe491adb], [`author: author.predictions.endpoint_orientation`][r46e3c7b3], [`author: predictions.intervention.formulation`][r4284eef5], [`author: predictions.intervention.regimen`][r1d35ef5f], [`author: author.predictions.missing_data_plan`][r9b35da42], [`author: author.predictions.population`][red2ad0e7].

<a id="contract-c9b7ddb008296d7a"></a>

## Type `type:$defs/Logical:TextAndAttribution`

Meaning: Source-literal limitation or commentary with the surrounding record retaining who stated it.

Representation: Use Form 1.
- Form 1: the [$defs/Logical:SourceText](serialized-types.md#contract-5f4e9caba2d3f99d) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.appendix.limitations`][r6c721a51], [`author: author.appendix.limitations`][rfa749201].

<a id="contract-d1a323ac0d7f86a3"></a>

## Type `type:$defs/Logical:TextAndEvidence`

Meaning: Source-literal limitation and its evidence binding, without transferring support to a different population.

Representation: Use Form 1.
- Form 1: the [$defs/Logical:SourceText](serialized-types.md#contract-5f4e9caba2d3f99d) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.profile.transfer_scope`][r83bbb45e], [`author: author.profile.transfer_scope`][r1cfac646].

<a id="contract-04b60e40fa130fa3"></a>

## Type `type:$defs/Logical:TextAndQuantity`

Meaning: Source-literal description of what varies along the response curve and the associated quantity or unit.

Representation: Use Form 1.
- Form 1: the [$defs/Logical:SourceText](serialized-types.md#contract-5f4e9caba2d3f99d) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: profile.dose_response.x_axis`][r9a5dc3ce], [`author: profile.dose_response.x_axis`][r5af7acb2].

<a id="contract-133d5141fa289a09"></a>

## Type `type:$defs/Logical:TextAndSource`

Meaning: Source-literal procedure or justification, with the source binding supplied by its surrounding value.

Representation: Use Form 1.
- Form 1: the [$defs/Logical:SourceText](serialized-types.md#contract-5f4e9caba2d3f99d) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: evidence.lines.statistical_procedure`][r53351de2], [`added: predictions.intercurrent_events.justification`][r62092b9e], [`author: evidence.lines.statistical_procedure`][ra75fcfce], [`author: predictions.intercurrent_events.justification`][r1f52d6fb].

<a id="contract-1dd04ce622a66c35"></a>

## Type `type:$defs/Logical:TextOrArtifact`

Meaning: Source-literal proposed experiment or artifact description in the forms this type permits.

Representation: Use Form 1.
- Form 1: anyOf [Form 2, Form 3].
- Form 2: the [$defs/Logical:SourceText](serialized-types.md#contract-5f4e9caba2d3f99d) representation.
- Form 3: the [$defs/artifact_ref](serialized-types.md#contract-fcb6148ec97a0857) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.appendix.experiment_plan`][r551924ae], [`author: author.appendix.experiment_plan`][r7795c9a9].

<a id="contract-ff59728e89881512"></a>

## Type `type:$defs/Logical:TextOrRecord`

Meaning: Source-literal account of the condition or system named by its field; arbitrary replacement objects are not introduced.

Representation: Use Form 1.
- Form 1: the [$defs/Logical:SourceText](serialized-types.md#contract-5f4e9caba2d3f99d) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: evidence.lines.study_system`][r0a395ef5], [`added: added.predictions.comparator`][re38efd33], [`author: evidence.lines.study_system`][r0392d92d], [`author: author.predictions.comparator`][r4c9368f8].

<a id="contract-c0a8fd82dd2b1209"></a>

## Type `type:$defs/Logical:TextOrReference`

Meaning: Source-literal designation or reference kept as the source states it; no missing target is fabricated.

Representation: Use Form 1.
- Form 1: the [$defs/Logical:Reference](serialized-types.md#contract-2fdc5f73fbc53d22) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: lines.system.site`][racb935b4], [`added: predictions.system.site`][r3b5e078a], [`author: lines.system.site`][rdbbfb242], [`author: predictions.system.site`][r3a2ca2af].

<a id="contract-cb58de0e2486216c"></a>

## Type `type:$defs/Logical:TextOrTerm`

Meaning: Source wording of the named population characteristic or other term-bearing field, without inventing an ontology mapping.

Representation: Use Form 1.
- Form 1: the [$defs/Logical:SourceText](serialized-types.md#contract-5f4e9caba2d3f99d) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`author: lines.intervention.agent`][r657bb978], [`author: lines.intervention.route`][r60308c5a], [`author: lines.system.sex`][redf752f5], [`author: lines.system.strain_or_line`][r236ff4af], [`author: author.predictions.endpoint`][r8bef46a6], [`author: author.predictions.experimental_unit`][r8b78311c], [`author: predictions.intercurrent_events.event`][r00c4b79c], [`author: predictions.intervention.agent`][r4ff23520], [`author: predictions.intervention.route`][r11bc43a7], [`author: predictions.summary_measure.contrast`][r09c98238], [`author: predictions.summary_measure.scale`][r28af85a9], [`author: predictions.system.sex`][r93122657], [`author: predictions.system.strain_or_line`][r5460c9ee], [`author: author.profile.function_process`][rfe93497e], [`author: author.provenance.generation_heuristic`][r77dc3b21].

<a id="contract-c04b3c3ce45f6a16"></a>

## Type `type:$defs/Logical:TranslationRecord`

Meaning: Source-literal account of the original language/text, the translation and the translator attribution.

Representation: Use Form 1.
- Form 1: the [$defs/Logical:SourceText](serialized-types.md#contract-5f4e9caba2d3f99d) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.provenance.translation`][r9b53bbc9], [`author: author.provenance.translation`][r32657d7e].

<a id="contract-3fa37acd2f528212"></a>

## Type `type:$defs/Logical:SourceQuotation`

Meaning: Quoted source wording kept without silent rewriting; verification and reuse metadata remain separately recorded.

Representation: Use Form 1.
- Form 1: the [$defs/Logical:SourceText](serialized-types.md#contract-5f4e9caba2d3f99d) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: evidence.lines.quote`][r227ae4fd], [`author: evidence.lines.quote`][rae2f16b8].

<a id="contract-7a4393c1293d6c62"></a>

## Type `type:$defs/Logical:Version`

Meaning: Positive integer revision number of the record whose version this field names.

Representation: Use Form 1.
- Form 1: type "integer"; minimum `1`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`identity.version`][r11dfdd24].

<a id="contract-491e17b7e4de7742"></a>

## Type `type:$defs/Logical:VersionReference`

Meaning: Reference to a particular card revision, written as its h_ identifier, an @ sign and a positive integer version.

Representation: Use Form 1.
- Form 1: type "string"; pattern `"^h_[a-z0-9-]+@[1-9][0-9]*(?![\\s\\S])"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`$.identity`][ra1367499], [`added: added.provenance.parent_refs`][r811a1548], [`author: author.provenance.parent_refs`][r52b6009c].

<a id="contract-9cf42260f2b7f46a"></a>

## Type `type:$defs/TestRecordAdded`

Meaning: One intermediate test in `predictions[].intermediate_tests[]`, in the author or added zone: `observable`, `h0`, `h1`, `test` and `status` (`planned`, `registered`, `ongoing`, `completed`, `stopped` or `unknown`), with an optional `validity_justification`.

Representation: Use Form 1.
- Form 1: type "object"; members `h0`, `h1`, `observable`, `status`, `test`, `validity_justification`; required `h0`, `h1`, `observable`, `status`, `test`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`layers.predictions`][rddf39d9c].

<a id="contract-1cb09a5f924746d5"></a>

## Type `type:$defs/TestRecordAuthor`

Meaning: One intermediate test in `predictions[].intermediate_tests[]`, in the author or added zone: `observable`, `h0`, `h1`, `test` and `status` (`planned`, `registered`, `ongoing`, `completed`, `stopped` or `unknown`), with an optional `validity_justification`.

Representation: Use Form 1.
- Form 1: type "object"; members `h0`, `h1`, `observable`, `status`, `test`, `validity_justification`; required `h0`, `h1`, `observable`, `status`, `test`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`layers.predictions`][rddf39d9c].

<a id="contract-a74f0228af839550"></a>

## Type `type:$defs/added:core.alternative_explanations[]`

Meaning: added-zone representation of this field: Source-grounded alternative explanations outside the pinned comparison pool, retaining shared observations and distinguishing predictions. In-pool comparisons use pair-level diagnostics.

Representation: Use Form 1.
- Form 1: type "object"; members `assessment`, `src`, `value`; required `src`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.core.alternative_explanations`][r4eb1a5db].

<a id="contract-b101f15c66c4c26f"></a>

## Type `type:$defs/added:core.explains[]`

Meaning: added-zone representation of this field: Observations the hypothesis accounts for. Each item records the observation, its current status (unexplained, contested, explained by a rival hypothesis, or explained by an accepted account), whether the hypothesis explains it directly or as a consequence, and the atoms or predictions that do the explaining. Only unexplained and contested observations count as gaps in knowledge. Serves the question: which gaps in knowledge would the hypothesis close if confirmed?

Representation: Use Form 1.
- Form 1: type "object"; members `assessment`, `src`, `value`; required `src`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.core.explains`][r7ebfb159].

<a id="contract-94eddaa1c06d9be1"></a>

## Type `type:$defs/added:core.first_proposed`

Meaning: added-zone representation of this field: When the idea was first proposed: a date at the stated precision, the record that shows it, and whether the date comes from the author's statement or from a bounded search. A bounded search names its search scope.

Representation: Use Form 1.
- Form 1: type "object"; members `assessment`, `src`, `value`; required `src`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.core.first_proposed`][r894a8c1e].

<a id="contract-bc5b80ea6121b487"></a>

## Type `type:$defs/added:core.novelty_assessment`

Meaning: added-zone representation of this field: Bounded, source-grounded assessment of new and shared content with retained search or review evidence.

Representation: Use Form 1.
- Form 1: type "object"; members `assessment`, `src`, `value`; required `src`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.core.novelty_assessment`][r19f5128c].

<a id="contract-997116e471edfeea"></a>

## Type `type:$defs/added:core.opens[]`

Meaning: added-zone representation of this field: New questions that the hypothesis makes worth asking, why they are not asked today and, when known, the method that would answer them. Serves the question: which new directions would the hypothesis open?

Representation: Use Form 1.
- Form 1: type "object"; members `assessment`, `src`, `value`; required `src`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.core.opens`][r81fba494].

<a id="contract-3686b254d270680e"></a>

## Type `type:$defs/added:core.potential_benefit`

Meaning: added-zone representation of this field: Source-grounded potential benefit, target system, causal bridge, horizon and constraints without an unsupported effect estimate.

Representation: Use Form 1.
- Form 1: type "object"; members `assessment`, `src`, `value`; required `src`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.core.potential_benefit`][r4a2a843d].

<a id="contract-aa548ffb2ac96596"></a>

## Type `type:$defs/added:core.reinterprets[]`

Meaning: added-zone representation of this field: Existing findings that the hypothesis reads differently: the finding, its current interpretation, the proposed interpretation and the atoms that ground it. Serves the question: which existing data would the hypothesis make us reinterpret?

Representation: Use Form 1.
- Form 1: type "object"; members `assessment`, `src`, `value`; required `src`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.core.reinterprets`][r6d7aba3e].

<a id="contract-ce7a5d27a3f2e069"></a>

## Type `type:$defs/added:core.testability`

Meaning: added-zone representation of this field: Whether the claim can be tested in any system, in principle and in practice, with a justification and the cheapest known test. When a human study is the cheapest test, the test refers to profile.human_testability instead of restating it.

Representation: Use Form 1.
- Form 1: type "object"; members `assessment`, `src`, `value`; required `src`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.core.testability`][r9a3069aa].

<a id="contract-ebecbcdb25591864"></a>

## Type `type:$defs/added:core.uncertainties[]`

Meaning: added-zone representation of this field: Explicit unresolved scientific questions and their consequences, targets and possible resolution tests.

Representation: Use Form 1.
- Form 1: type "object"; members `assessment`, `src`, `value`; required `src`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.core.uncertainties`][rce21d76a].

<a id="contract-91e4cfb471effc5e"></a>

## Type `type:$defs/added:evidence.references[].access_context`

Meaning: added-zone representation of this field: Retained retrieval and inspection context distinguishing available material from material actually inspected.

Representation: Use Form 1.
- Form 1: type "object"; members `src`, `value`; required `src`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: evidence.references.access_context`][r9e4ebd94].

<a id="contract-f21ab947262c5a59"></a>

## Type `type:$defs/added:intervention`

Meaning: Intervention conditions in the added zone; supplied details retain their source bindings and controlled terms where required.

Representation: Use Form 1.
- Form 1: type "object"; members `agent`, `dose`, `duration`, `formulation`, `intake`, `measured_concentration`, `nominal_concentration`, `regimen`, `route`, `systemic_exposure`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`layers.evidence`][ra0fe4ad6], [`layers.predictions`][rddf39d9c].

<a id="contract-739feaaee8f3fd2b"></a>

## Type `type:$defs/added:system`

Meaning: Added-zone conditions of the test system or population, with source bindings for supplied details.

Representation: Use Form 1.
- Form 1: type "object"; members `age_at_start`, `assessment_age`, `environment`, `kind`, `sex`, `site`, `spatial_scale`, `strain_or_line`, `taxon`, `taxon_id`, `temporal_scale`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`layers.evidence`][ra0fe4ad6], [`layers.predictions`][rddf39d9c].

<a id="contract-fcb6148ec97a0857"></a>

## Type `type:$defs/artifact_ref`

Meaning: A reference to retained bytes: `kind: "artifact"`, their `sha256` and an optional JSON pointer into them.

Representation: Use Form 1.
- Form 1: type "object"; members `json_pointer`, `kind`, `sha256`; required `kind`, `sha256`; `kind` equals `"artifact"`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`$.identity`][ra1367499], [`author.generator`][r1ff294f5], [`core.atoms.role`][r0fff25f4], [`core.first_proposed.search_scope_ref`][rdb62998a], [`core.novelty_assessment.review_ref`][ra479aeaf], [`core.novelty_assessment.search_scope_ref`][r93ffd5e2], [`references.access_context.retrieval_record_ref`][r8d1da969], [`references.access_context.source_ref`][r0a8e72e3], [`added: added.appendix.experiment_plan`][r551924ae], [`added: added.core.alternative_explanations`][r4eb1a5db], [`added: added.core.explains`][r7ebfb159], [`added: added.core.first_proposed`][r894a8c1e], [`added: added.core.novelty_assessment`][r19f5128c], [`added: added.core.opens`][r81fba494], [`added: added.core.potential_benefit`][r4a2a843d], [`added: added.core.reinterprets`][r6d7aba3e], [`added: added.core.testability`][r9a3069aa], [`added: added.core.uncertainties`][rce21d76a], [`added: evidence.lines.argument_kind`][r67ae9b66], [`added: evidence.lines.independence_group`][rf73fa9e2], [`added: evidence.lines.indirectness`][r11110f67], [`added: evidence.lines.risk_of_bias`][rb309f8a1], [`added: added.evidence.selection_record`][r393b06fb], [`added: added.predictions.discrimination`][r8450cbdf], [`added: added.provenance.original_artifact`][r2019a6e0], [`author: author.appendix.experiment_plan`][r7795c9a9], [`author: author.provenance.original_artifact`][rca8ca69c].

<a id="contract-e185a8e0c904a691"></a>

## Type `type:$defs/assessment`

Meaning: Who made a judgement and on what: the `assessor`, the `assessed_at` time and an `evidence_ref` to the retained bytes it was made from.

Representation: Use Form 1.
- Form 1: type "object"; members `assessed_at`, `assessor`, `evidence_ref`; required `assessed_at`, `assessor`, `evidence_ref`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`core.atoms.role`][r0fff25f4], [`added: added.core.alternative_explanations`][r4eb1a5db], [`added: added.core.explains`][r7ebfb159], [`added: added.core.first_proposed`][r894a8c1e], [`added: added.core.novelty_assessment`][r19f5128c], [`added: added.core.opens`][r81fba494], [`added: added.core.potential_benefit`][r4a2a843d], [`added: added.core.reinterprets`][r6d7aba3e], [`added: added.core.testability`][r9a3069aa], [`added: added.core.uncertainties`][rce21d76a], [`added: evidence.lines.argument_kind`][r67ae9b66], [`added: evidence.lines.independence_group`][rf73fa9e2], [`added: evidence.lines.indirectness`][r11110f67], [`added: evidence.lines.risk_of_bias`][rb309f8a1], [`added: added.evidence.selection_record`][r393b06fb], [`added: added.predictions.discrimination`][r8450cbdf].

<a id="contract-91657139e169d6fe"></a>

## Type `type:$defs/author:core.alternative_explanations[]`

Meaning: author-zone representation of this field: Source-grounded alternative explanations outside the pinned comparison pool, retaining shared observations and distinguishing predictions. In-pool comparisons use pair-level diagnostics.

Representation: Use Form 1.
- Form 1: type "object"; members `locator`, `value`; required `locator`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`author: author.core.alternative_explanations`][r18febd1a].

<a id="contract-551c44bfb9132537"></a>

## Type `type:$defs/author:core.explains[]`

Meaning: author-zone representation of this field: Observations the hypothesis accounts for. Each item records the observation, its current status (unexplained, contested, explained by a rival hypothesis, or explained by an accepted account), whether the hypothesis explains it directly or as a consequence, and the atoms or predictions that do the explaining. Only unexplained and contested observations count as gaps in knowledge. Serves the question: which gaps in knowledge would the hypothesis close if confirmed?

Representation: Use Form 1.
- Form 1: type "object"; members `locator`, `value`; required `locator`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`author: author.core.explains`][r9060a7aa].

<a id="contract-7113e962a952f91c"></a>

## Type `type:$defs/author:core.first_proposed`

Meaning: author-zone representation of this field: When the idea was first proposed: a date at the stated precision, the record that shows it, and whether the date comes from the author's statement or from a bounded search. A bounded search names its search scope.

Representation: Use Form 1.
- Form 1: type "object"; members `locator`, `value`; required `locator`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`author: author.core.first_proposed`][r6f31bebe].

<a id="contract-ec03f6dcebd67897"></a>

## Type `type:$defs/author:core.novelty_assessment`

Meaning: author-zone representation of this field: Bounded, source-grounded assessment of new and shared content with retained search or review evidence.

Representation: Use Form 1.
- Form 1: type "object"; members `locator`, `value`; required `locator`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`author: author.core.novelty_assessment`][ra75c6ab2].

<a id="contract-aa76938bd4a6e957"></a>

## Type `type:$defs/author:core.opens[]`

Meaning: author-zone representation of this field: New questions that the hypothesis makes worth asking, why they are not asked today and, when known, the method that would answer them. Serves the question: which new directions would the hypothesis open?

Representation: Use Form 1.
- Form 1: type "object"; members `locator`, `value`; required `locator`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`author: author.core.opens`][r7c1796d5].

<a id="contract-4860b51781386212"></a>

## Type `type:$defs/author:core.potential_benefit`

Meaning: author-zone representation of this field: Source-grounded potential benefit, target system, causal bridge, horizon and constraints without an unsupported effect estimate.

Representation: Use Form 1.
- Form 1: type "object"; members `locator`, `value`; required `locator`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`author: author.core.potential_benefit`][r3d19b23d].

<a id="contract-6569b81b8267ec61"></a>

## Type `type:$defs/author:core.reinterprets[]`

Meaning: author-zone representation of this field: Existing findings that the hypothesis reads differently: the finding, its current interpretation, the proposed interpretation and the atoms that ground it. Serves the question: which existing data would the hypothesis make us reinterpret?

Representation: Use Form 1.
- Form 1: type "object"; members `locator`, `value`; required `locator`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`author: author.core.reinterprets`][r7831cd2e].

<a id="contract-89c09148d33bbff2"></a>

## Type `type:$defs/author:core.testability`

Meaning: author-zone representation of this field: Whether the claim can be tested in any system, in principle and in practice, with a justification and the cheapest known test. When a human study is the cheapest test, the test refers to profile.human_testability instead of restating it.

Representation: Use Form 1.
- Form 1: type "object"; members `locator`, `value`; required `locator`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`author: author.core.testability`][r0d73818c].

<a id="contract-a80308db671e9a70"></a>

## Type `type:$defs/author:core.uncertainties[]`

Meaning: author-zone representation of this field: Explicit unresolved scientific questions and their consequences, targets and possible resolution tests.

Representation: Use Form 1.
- Form 1: type "object"; members `locator`, `value`; required `locator`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`author: author.core.uncertainties`][r6be193ff].

<a id="contract-4b5a9e9e8a7cae9e"></a>

## Type `type:$defs/author:evidence.references[].access_context`

Meaning: author-zone representation of this field: Retained retrieval and inspection context distinguishing available material from material actually inspected.

Representation: Use Form 1.
- Form 1: type "object"; members `locator`, `value`; required `locator`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`author: evidence.references.access_context`][ra3973029].

<a id="contract-7db223153e84d113"></a>

## Type `type:$defs/author:intervention`

Meaning: Intervention conditions in the author zone; supplied details retain the source wording and locators.

Representation: Use Form 1.
- Form 1: type "object"; members `agent`, `dose`, `duration`, `formulation`, `intake`, `measured_concentration`, `nominal_concentration`, `regimen`, `route`, `systemic_exposure`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`layers.evidence`][ra0fe4ad6], [`layers.predictions`][rddf39d9c].

<a id="contract-ac455a10f335a496"></a>

## Type `type:$defs/author:system`

Meaning: Author-zone conditions of the test system or population, with source locators for supplied details.

Representation: Use Form 1.
- Form 1: type "object"; members `age_at_start`, `assessment_age`, `environment`, `kind`, `sex`, `site`, `spatial_scale`, `strain_or_line`, `taxon`, `temporal_scale`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`layers.evidence`][ra0fe4ad6], [`layers.predictions`][rddf39d9c].

<a id="contract-5bbc7d13a83ad6e3"></a>

## Type `type:$defs/extended:Duration`

Meaning: A positive `value` with its `unit`.

Representation: Use Form 1.
- Form 1: type "object"; members `unit`, `value`; required `unit`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.predictions.existing_data_tests`][r2d497ae5], [`author: author.predictions.existing_data_tests`][re332662e].

<a id="contract-9f657f299f7d22ef"></a>

## Type `type:$defs/extended:MoneyRange`

Meaning: A cost range: `low` and `high` (not negative), a three-letter `currency` code and the price `year`.

Representation: Use Form 1.
- Form 1: type "object"; members `currency`, `high`, `low`, `year`; required `currency`, `high`, `low`, `year`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.predictions.existing_data_tests`][r2d497ae5], [`author: author.predictions.existing_data_tests`][re332662e].

<a id="contract-d5e5012ac1307fb8"></a>

## Type `type:$defs/extended:added:core.base_rate`

Meaning: added-zone representation of this field: Source-grounded rate in an explicit reference class, with denominator and source horizon preserving its stated precision.

Representation: Use Form 1.
- Form 1: type "object"; members `assessment`, `component_sources`, `src`, `value`; required `src`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.core.base_rate`][r0993bc7b].

<a id="contract-1baadd67b6fb1667"></a>

## Type `type:$defs/extended:added:evidence.lines[].replication`

Meaning: added-zone representation of this field: Source-supported independent and failed replication evidence with an explicit assessment status.

Representation: Use Form 1.
- Form 1: type "object"; members `assessment`, `component_sources`, `src`, `value`; required `src`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: evidence.lines.replication`][rcb879aca].

<a id="contract-4bc4594517e8a41b"></a>

## Type `type:$defs/extended:added:evidence.references[].funding_coi`

Meaning: added-zone representation of this field: Source-reported funding and conflict-of-interest declarations, distinguishing explicit absence from unreported information.

Representation: Use Form 1.
- Form 1: type "object"; members `assessment`, `component_sources`, `src`, `value`; required `src`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: evidence.references.funding_coi`][r020a59da], [`added: added.provenance.claim_author_coi`][rea6f96b6].

<a id="contract-743502fb04b3b103"></a>

## Type `type:$defs/extended:added:predictions[].existing_data_tests[]`

Meaning: added-zone representation of this field: Identified existing datasets and what each could test, with source-supported access and partial duration or cost estimates. Retaining a reference or access record does not imply possession of the dataset.

Representation: Use Form 1.
- Form 1: type "object"; members `assessment`, `component_sources`, `src`, `value`; required `src`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.predictions.existing_data_tests`][r2d497ae5].

<a id="contract-d1afa63489dd757c"></a>

## Type `type:$defs/extended:added:predictions[].resolution`

Meaning: added-zone representation of this field: Source-supported resolution criterion, event or check location, official outcome and separately attributed candidate observations; unavailable components remain gaps.

Representation: Use Form 1.
- Form 1: type "object"; members `assessment`, `component_sources`, `src`, `value`; required `src`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.predictions.resolution`][rfe9875aa].

<a id="contract-c6102fb9143f0c83"></a>

## Type `type:$defs/extended:added:profile.human_testability`

Meaning: added-zone representation of this field: Source-supported human feasibility, ethical constraints, regulatory path and prerequisites, preserving unknown components.

Representation: Use Form 1.
- Form 1: type "object"; members `assessment`, `component_sources`, `src`, `value`; required `src`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.profile.human_testability`][re37a6964].

<a id="contract-aa64da26119903a1"></a>

## Type `type:$defs/extended:artifact_ref`

Meaning: A reference to retained bytes: `kind: "artifact"`, their `sha256` and an optional JSON pointer into them.

Representation: Use Form 1.
- Form 1: type "object"; members `json_pointer`, `kind`, `sha256`; required `kind`, `sha256`; `kind` equals `"artifact"`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`resolution.outcome.evidence_ref`][r7e82f561], [`resolution.outcome_candidates.evidence_ref`][r403ab54c], [`added: added.core.base_rate`][r0993bc7b], [`added: evidence.lines.replication`][rcb879aca], [`added: evidence.references.funding_coi`][r020a59da], [`added: added.predictions.existing_data_tests`][r2d497ae5], [`added: added.predictions.resolution`][rfe9875aa], [`added: added.profile.human_testability`][re37a6964], [`added: added.provenance.claim_author_coi`][rea6f96b6].

<a id="contract-e821c2899e0b0e87"></a>

## Type `type:$defs/extended:assessment`

Meaning: Who made a judgement and on what: the `assessor`, the `assessed_at` time and an `evidence_ref` to the retained bytes it was made from.

Representation: Use Form 1.
- Form 1: type "object"; members `assessed_at`, `assessor`, `evidence_ref`; required `assessed_at`, `assessor`, `evidence_ref`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.core.base_rate`][r0993bc7b], [`added: evidence.lines.replication`][rcb879aca], [`added: evidence.references.funding_coi`][r020a59da], [`added: added.predictions.existing_data_tests`][r2d497ae5], [`added: added.predictions.resolution`][rfe9875aa], [`added: added.profile.human_testability`][re37a6964], [`added: added.provenance.claim_author_coi`][rea6f96b6].

<a id="contract-bd1350b38c3096d8"></a>

## Type `type:$defs/extended:author:core.base_rate`

Meaning: author-zone representation of this field: Source-grounded rate in an explicit reference class, with denominator and source horizon preserving its stated precision.

Representation: Use Form 1.
- Form 1: type "object"; members `component_locators`, `locator`, `value`; required `locator`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`author: author.core.base_rate`][r784cd024].

<a id="contract-73a65d4ce92a7035"></a>

## Type `type:$defs/extended:author:evidence.lines[].replication`

Meaning: author-zone representation of this field: Source-supported independent and failed replication evidence with an explicit assessment status.

Representation: Use Form 1.
- Form 1: type "object"; members `component_locators`, `locator`, `value`; required `locator`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`author: evidence.lines.replication`][rf52a2fd4].

<a id="contract-cb6029d5ea274f42"></a>

## Type `type:$defs/extended:author:evidence.references[].funding_coi`

Meaning: author-zone representation of this field: Source-reported funding and conflict-of-interest declarations, distinguishing explicit absence from unreported information.

Representation: Use Form 1.
- Form 1: type "object"; members `component_locators`, `locator`, `value`; required `locator`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`author: evidence.references.funding_coi`][r78eda25b].

<a id="contract-677f43c9bad0582f"></a>

## Type `type:$defs/extended:author:predictions[].existing_data_tests[]`

Meaning: author-zone representation of this field: Identified existing datasets and what each could test, with source-supported access and partial duration or cost estimates. Retaining a reference or access record does not imply possession of the dataset.

Representation: Use Form 1.
- Form 1: type "object"; members `component_locators`, `locator`, `value`; required `locator`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`author: author.predictions.existing_data_tests`][re332662e].

<a id="contract-a4f78ffcc1bf1b1f"></a>

## Type `type:$defs/extended:author:predictions[].resolution`

Meaning: author-zone representation of this field: Source-supported resolution criterion, event or check location, official outcome and separately attributed candidate observations; unavailable components remain gaps.

Representation: Use Form 1.
- Form 1: type "object"; members `component_locators`, `locator`, `value`; required `locator`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`author: author.predictions.resolution`][rff7573e1].

<a id="contract-d1747be5cf676a3f"></a>

## Type `type:$defs/extended:author:profile.human_testability`

Meaning: author-zone representation of this field: Source-supported human feasibility, ethical constraints, regulatory path and prerequisites, preserving unknown components.

Representation: Use Form 1.
- Form 1: type "object"; members `component_locators`, `locator`, `value`; required `locator`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`author: author.profile.human_testability`][r41a7b478].

<a id="contract-2334c7b022574eac"></a>

## Type `type:$defs/extended:reference`

Meaning: A reference to one of four targets, named by `kind`: a value in the same card (`card`, with a JSON `pointer`), retained bytes (`artifact`, as `artifact_ref`), an external resource (`external`, with a `uri` and a `limitation`), or a source that could not be obtained (`unavailable`, with a `label` and a `reason`).

Representation: Use Form 1.
- Form 1: oneOf [Form 2, Form 3, Form 4, Form 5].
- Form 2: type "object"; members `kind`, `pointer`; required `kind`, `pointer`; `kind` equals `"card"`; additional properties forbidden.
- Form 3: type "object"; members `json_pointer`, `kind`, `sha256`; required `kind`, `sha256`; `kind` equals `"artifact"`; additional properties forbidden.
- Form 4: type "object"; members `kind`, `limitation`, `uri`; required `kind`, `limitation`, `uri`; `kind` equals `"external"`; additional properties forbidden.
- Form 5: type "object"; members `kind`, `label`, `reason`; required `kind`, `label`, `reason`; `kind` equals `"unavailable"`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`core.base_rate.source`][r73027f60], [`lines.replication.failed`][rfd548984], [`lines.replication.independent`][r4d36ba21], [`existing_data_tests.dataset.ref`][ra4831d55], [`predictions.resolution.check_where`][r69dae2d0], [`predictions.resolution.resolves_by`][r16b0ba33].

<a id="contract-fcabd8185281480c"></a>

## Type `type:$defs/reference`

Meaning: A reference to one of four targets, named by `kind`: a value in the same card (`card`, with a JSON `pointer`), retained bytes (`artifact`, as `artifact_ref`), an external resource (`external`, with a `uri` and a `limitation`), or a source that could not be obtained (`unavailable`, with a `label` and a `reason`).

Representation: Use Form 1.
- Form 1: oneOf [Form 2, Form 3, Form 4, Form 5].
- Form 2: type "object"; members `kind`, `pointer`; required `kind`, `pointer`; `kind` equals `"card"`; additional properties forbidden.
- Form 3: type "object"; members `json_pointer`, `kind`, `sha256`; required `kind`, `sha256`; `kind` equals `"artifact"`; additional properties forbidden.
- Form 4: type "object"; members `kind`, `limitation`, `uri`; required `kind`, `limitation`, `uri`; `kind` equals `"external"`; additional properties forbidden.
- Form 5: type "object"; members `kind`, `label`, `reason`; required `kind`, `label`, `reason`; `kind` equals `"unavailable"`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`$.identity`][ra1367499], [`alternative_explanations.claim_or_ref.ref`][r2447f800], [`core.explains.rival_ref`][r5caf4c5c], [`core.first_proposed.source_ref`][r42ab80c5], [`core.novelty_assessment.prior_claim_refs`][r8c48dd7b], [`testability.cheapest_test.ref`][rcf93377c], [`evidence.excluded.target_ref`][r2e62e4b5], [`predictions.also_expected_under.ref`][rf392840b], [`predictions.known_result_ref`][rfb3cd935], [`added: added.core.alternative_explanations`][r4eb1a5db], [`added: core.atoms.parent_ref`][rf4c2f8a0], [`added: added.core.explains`][r7ebfb159], [`added: added.core.potential_benefit`][r4a2a843d], [`added: added.core.reinterprets`][r6d7aba3e], [`added: added.core.uncertainties`][rce21d76a], [`added: evidence.lines.risk_of_bias`][rb309f8a1], [`added: lines.system.site`][racb935b4], [`added: evidence.lines.target_ref`][rb7090d21], [`added: evidence.references.access_context`][r9e4ebd94], [`added: mechanism.steps.evidence_refs`][r119d3a62], [`added: mechanism.steps.object_ref`][r25515d0f], [`added: mechanism.steps.subject_ref`][rb47ca6f9], [`added: predictions.system.site`][r3b5e078a], [`added: added.predictions.test_plan_ref`][re4c07c53], [`added: profile.dose_response.endpoint_ref`][ra0bb9343], [`added: added.profile.harm`][r67bc5046], [`added: added.provenance.claim_author`][r9302ccef], [`added: added.provenance.inspiration_refs`][r3240137a], [`author: author.core.alternative_explanations`][r18febd1a], [`author: core.atoms.parent_ref`][re745f683], [`author: author.core.explains`][r9060a7aa], [`author: author.core.potential_benefit`][r3d19b23d], [`author: author.core.reinterprets`][r7831cd2e], [`author: author.core.uncertainties`][r6be193ff], [`author: lines.system.site`][rdbbfb242], [`author: evidence.lines.target_ref`][rc5018ecf], [`author: evidence.references.access_context`][ra3973029], [`author: mechanism.steps.evidence_refs`][rb53bfa94], [`author: mechanism.steps.object_ref`][rc50fffc5], [`author: mechanism.steps.subject_ref`][rfd5d1f7a], [`author: predictions.system.site`][r3a2ca2af], [`author: author.predictions.test_plan_ref`][rb0a83226], [`author: profile.dose_response.endpoint_ref`][r3fe5edd2], [`author: author.profile.harm`][r8ea42e6a], [`author: author.provenance.claim_author`][r486b2c60], [`author: author.provenance.inspiration_refs`][rba6ae634].

<a id="contract-917982bba6e0c454"></a>

## Field `type:ChallengeSearch/evidence_refs`

Meaning: Typed references to the disputing evidence lines found by the challenge search.

Representation: Use Form 1.
- Form 1: type "array"; items Form 2; minItems `0`; uniqueItems `true`.
- Form 2: type "object"; members `kind`, `pointer`; required `kind`, `pointer`; `kind` equals `"card"`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/ChallengeSearch](serialized-types.md#contract-32d313b727f157b2).
- Using fields: [`$.added`][re3eafc1d].

<a id="contract-2ef59807fbde6b4e"></a>

## Field `type:ChallengeSearch/inspected_artifacts`

Meaning: Retained artifacts actually inspected during the recorded search, each identified by kind and digest.

Representation: Use Form 1.
- Form 1: type "array"; items Form 2; minItems `0`; uniqueItems `true`.
- Form 2: type "object"; members `json_pointer`, `kind`, `sha256`; required `kind`, `sha256`; `kind` equals `"artifact"`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/ChallengeSearch](serialized-types.md#contract-32d313b727f157b2).
- Using fields: [`$.added`][re3eafc1d].

<a id="contract-81fe137a12236eaa"></a>

## Field `type:ChallengeSearch/outcome`

Meaning: Result or state described by this record; the listed representation distinguishes its possible forms.

Representation: Use Form 1.
- Form 1: enum ["found","not_found","incomplete"].

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/ChallengeSearch](serialized-types.md#contract-32d313b727f157b2).
- Using fields: [`$.added`][re3eafc1d].

<a id="contract-4f4cd3d29ab3fb09"></a>

## Field `type:ChallengeSearch/query_ids`

Meaning: Identifiers of the actual search queries behind this search or gap record.

Representation: Use Form 1.
- Form 1: type "array"; items Form 2; minItems `0`; uniqueItems `true`.
- Form 2: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/ChallengeSearch](serialized-types.md#contract-32d313b727f157b2).
- Using fields: [`$.added`][re3eafc1d].

<a id="contract-5e6e889a75b89dd2"></a>

## Field `type:ChallengeSearch:evidence_refs[]/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories.

Representation: Use Form 1.
- Form 1: const "card".

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/ChallengeSearch](serialized-types.md#contract-32d313b727f157b2).
- Using fields: [`$.added`][re3eafc1d].

<a id="contract-86697a261f239072"></a>

## Field `type:ChallengeSearch:evidence_refs[]/pointer`

Meaning: JSON pointer to the particular value or artifact portion referenced by this record.

Representation: Use Form 1.
- Form 1: type "string"; pattern `"^(?:/(?:[^~/]|~[01])*)*(?![\\s\\S])"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/ChallengeSearch](serialized-types.md#contract-32d313b727f157b2).
- Using fields: [`$.added`][re3eafc1d].

<a id="contract-8a94506fa31a67d8"></a>

## Field `type:ChallengeSearch:inspected_artifacts[]/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories.

Representation: Use Form 1.
- Form 1: const "artifact".

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/ChallengeSearch](serialized-types.md#contract-32d313b727f157b2).
- Using fields: [`$.added`][re3eafc1d].

<a id="contract-1cdd967bce987a0f"></a>

## Field `type:ChallengeSearch:inspected_artifacts[]/sha256`

Meaning: SHA-256 identity of exact retained bytes, written with the sha256 prefix.

Representation: Use Form 1.
- Form 1: type "string"; pattern `"^sha256:[0-9a-f]{64}(?![\\s\\S])"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/ChallengeSearch](serialized-types.md#contract-32d313b727f157b2).
- Using fields: [`$.added`][re3eafc1d].

<a id="contract-762b3c26bc246554"></a>

## Field `type:Gap/disposition`

Meaning: Reason a catalogue value is missing, chosen under the gap rules rather than inferred from an empty field.

Representation: Use Form 1.
- Form 1: enum ["not_applicable_contract","not_applicable_scope","searched_not_found","not_supplied","budget_exhausted","blocked","source_excluded","unknown_source_scope","converter_error"].

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Gap](serialized-types.md#contract-45679992d9c63715).
- Using fields: [`added.gaps`][r0db65648].

<a id="contract-da4a26eca00d5713"></a>

## Field `type:Gap/inspected_artifacts`

Meaning: Retained artifacts actually inspected during the recorded search, each identified by kind and digest.

Representation: Use Form 1.
- Form 1: type "array"; items Form 2; minItems `0`; uniqueItems `true`.
- Form 2: type "object"; members `json_pointer`, `kind`, `sha256`; required `kind`, `sha256`; `kind` equals `"artifact"`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Gap](serialized-types.md#contract-45679992d9c63715).
- Using fields: [`added.gaps`][r0db65648].

<a id="contract-1b39d5dc109762c4"></a>

## Field `type:Gap/path`

Meaning: Logical catalogue path to which this missing-value or field-source record applies.

Representation: A nonblank string naming the missing logical field. Use the catalogue paths and disposition rules in [Gaps](README.md#gaps) and [the path policy](gap-path-policy.json); instantiate an array slot with its decimal index. The retained indexed forms specify the permitted path families and format exclusions.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Gap](serialized-types.md#contract-45679992d9c63715).
- Using fields: [`added.gaps`][r0db65648].

<a id="contract-60ec5dd2a40e7455"></a>

## Field `type:Gap/query_ids`

Meaning: Identifiers of the actual search queries behind this search or gap record.

Representation: Use Form 1.
- Form 1: type "array"; items Form 2; minItems `0`; uniqueItems `true`.
- Form 2: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Gap](serialized-types.md#contract-45679992d9c63715).
- Using fields: [`added.gaps`][r0db65648].

<a id="contract-035ae4afdd25389d"></a>

## Field `type:Gap/reason`

Meaning: Explanation for the selected disposition, restriction or outcome, grounded in what was actually established.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Gap](serialized-types.md#contract-45679992d9c63715).
- Using fields: [`added.gaps`][r0db65648].

<a id="contract-3117ba0b620c6551"></a>

## Field `type:Gap/scope_ref`

Meaning: Reference to filled card content establishing the stated applicability scope.

Representation: Use Form 1.
- Form 1: type "object"; members `kind`, `pointer`; required `kind`, `pointer`; `kind` equals `"card"`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Gap](serialized-types.md#contract-45679992d9c63715).
- Using fields: [`added.gaps`][r0db65648].

<a id="contract-39c9b4df730ecb98"></a>

## Field `type:Gap:inspected_artifacts[]/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories.

Representation: Use Form 1.
- Form 1: const "artifact".

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Gap](serialized-types.md#contract-45679992d9c63715).
- Using fields: [`added.gaps`][r0db65648].

<a id="contract-ad126c8bd637f624"></a>

## Field `type:Gap:inspected_artifacts[]/sha256`

Meaning: SHA-256 identity of exact retained bytes, written with the sha256 prefix.

Representation: Use Form 1.
- Form 1: type "string"; pattern `"^sha256:[0-9a-f]{64}(?![\\s\\S])"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Gap](serialized-types.md#contract-45679992d9c63715).
- Using fields: [`added.gaps`][r0db65648].

<a id="contract-a22f9f32a382928b"></a>

## Field `type:Gap:scope_ref/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories.

Representation: Use Form 1.
- Form 1: const "card".

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Gap](serialized-types.md#contract-45679992d9c63715).
- Using fields: [`added.gaps`][r0db65648].

<a id="contract-2fdcf991f4d4d786"></a>

## Field `type:Gap:scope_ref/pointer`

Meaning: JSON pointer to the particular value or artifact portion referenced by this record.

Representation: Use Form 1.
- Form 1: type "string"; pattern `"^(?:/(?:[^~/]|~[01])*)*(?![\\s\\S])"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Gap](serialized-types.md#contract-45679992d9c63715).
- Using fields: [`added.gaps`][r0db65648].

<a id="contract-62c6f74490377e6a"></a>

## Field `type:Logical:Contribution/agent`

Meaning: Person, organization or system responsible for the contribution described by this record.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Logical:Contribution](serialized-types.md#contract-2f35fd3ebe3ba0cc).
- Using fields: [`added: added.provenance.contributions`][r34206ea9], [`author: author.provenance.contributions`][r4bf1c75a].

<a id="contract-8d0ad2432f497c44"></a>

## Field `type:Logical:Contribution/role`

Meaning: Contribution or claim-atom role assigned in the vocabulary of this record.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Logical:Contribution](serialized-types.md#contract-2f35fd3ebe3ba0cc).
- Using fields: [`added: added.provenance.contributions`][r34206ea9], [`author: author.provenance.contributions`][r4bf1c75a].

<a id="contract-fc6667fa8dd28c3a"></a>

## Field `type:Logical:Contribution/scope`

Meaning: Part of the claim, artifact or contribution to which this declaration applies.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Logical:Contribution](serialized-types.md#contract-2f35fd3ebe3ba0cc).
- Using fields: [`added: added.provenance.contributions`][r34206ea9], [`author: author.provenance.contributions`][r4bf1c75a].

<a id="contract-784f3dd54b991955"></a>

## Field `type:Logical:EvidenceArtifact/artifact`

Meaning: The retained artifact on which this record relies, identified in the representation stated below.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Logical:EvidenceArtifact](serialized-types.md#contract-dbb3ec5718ebc2f5).
- Using fields: [`evidence.excluded.artifact`][ra54292dc], [`added: evidence.lines.items`][re8d4e327], [`author: evidence.lines.items`][r723c5e5f].

<a id="contract-eec3cce5069bfaac"></a>

## Field `type:Logical:EvidenceArtifact/locator`

Meaning: Address of the source passage or artifact portion used for this value.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Logical:EvidenceArtifact](serialized-types.md#contract-dbb3ec5718ebc2f5).
- Using fields: [`evidence.excluded.artifact`][ra54292dc], [`added: evidence.lines.items`][re8d4e327], [`author: evidence.lines.items`][r723c5e5f].

<a id="contract-5fdbae13b020d5db"></a>

## Field `type:Logical:EvidenceArtifact/sha256`

Meaning: SHA-256 identity of exact retained bytes, written with the sha256 prefix.

Representation: Use Form 1.
- Form 1: type "string"; maxLength `71`; minLength `71`; pattern `"^sha256:[0-9a-f]{64}(?![\\s\\S])"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Logical:EvidenceArtifact](serialized-types.md#contract-dbb3ec5718ebc2f5).
- Using fields: [`evidence.excluded.artifact`][ra54292dc], [`added: evidence.lines.items`][re8d4e327], [`author: evidence.lines.items`][r723c5e5f].

<a id="contract-bd51edf4ad8b68b7"></a>

## Field `type:Logical:EvidenceAttribution/agent_justification`

Meaning: Explanation for attributing the evidence line to the stated agent or class of agents.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Logical:EvidenceAttribution](serialized-types.md#contract-193ef698efa46495).
- Using fields: [`added: evidence.lines.items`][re8d4e327], [`author: evidence.lines.items`][r723c5e5f].

<a id="contract-9deb7c7ba80267a0"></a>

## Field `type:Logical:EvidenceAttribution/agent_type_scope`

Meaning: Which agent type and portion of the evidence line the attribution describes.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Logical:EvidenceAttribution](serialized-types.md#contract-193ef698efa46495).
- Using fields: [`added: evidence.lines.items`][re8d4e327], [`author: evidence.lines.items`][r723c5e5f].

<a id="contract-0c903f40c4f8f7cb"></a>

## Field `type:Logical:EvidenceAttribution/knowledge_level_justification`

Meaning: Reason for assigning this knowledge level to the evidence line.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Logical:EvidenceAttribution](serialized-types.md#contract-193ef698efa46495).
- Using fields: [`added: evidence.lines.items`][re8d4e327], [`author: evidence.lines.items`][r723c5e5f].

<a id="contract-4cbe4565c1a86a0a"></a>

## Field `type:Logical:EvidenceAttribution/line_id`

Meaning: Card-local identifier of the evidence line whose attribution is described.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Logical:EvidenceAttribution](serialized-types.md#contract-193ef698efa46495).
- Using fields: [`added: evidence.lines.items`][re8d4e327], [`author: evidence.lines.items`][r723c5e5f].

<a id="contract-903d5dc57356fa30"></a>

## Field `type:Logical:FieldSource/artifact_sha256`

Meaning: Digest of the artifact from which this field was taken; it binds the field source to exact retained bytes.

Representation: Use Form 1.
- Form 1: type "string"; maxLength `71`; minLength `71`; pattern `"^sha256:[0-9a-f]{64}(?![\\s\\S])"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Logical:FieldSource](serialized-types.md#contract-5920e6aae7b75814).
- Using fields: [`added: added.provenance.field_sources`][r1d4aaea1], [`author: author.provenance.field_sources`][r754748b6].

<a id="contract-9b1279021ad0e426"></a>

## Field `type:Logical:FieldSource/locator`

Meaning: Address of the source passage or artifact portion used for this value.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Logical:FieldSource](serialized-types.md#contract-5920e6aae7b75814).
- Using fields: [`added: added.provenance.field_sources`][r1d4aaea1], [`author: author.provenance.field_sources`][r754748b6].

<a id="contract-b97c7f155694ea1f"></a>

## Field `type:Logical:FieldSource/path`

Meaning: Logical catalogue path to which this missing-value or field-source record applies.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Logical:FieldSource](serialized-types.md#contract-5920e6aae7b75814).
- Using fields: [`added: added.provenance.field_sources`][r1d4aaea1], [`author: author.provenance.field_sources`][r754748b6].

<a id="contract-9a50040d615bead7"></a>

## Field `type:Logical:IntervalAndSource/contrast`

Meaning: The groups, quantities or conditions compared by the reported result.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Logical:IntervalAndSource](serialized-types.md#contract-7eda7918ed2b5b70).
- Using fields: [`added: evidence.lines.confidence_interval`][rd6effd0c], [`author: evidence.lines.confidence_interval`][r4f43adde].

<a id="contract-b906cc117094a8e0"></a>

## Field `type:Logical:IntervalAndSource/level`

Meaning: Assessment level or completeness level in the vocabulary of this particular record.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Logical:IntervalAndSource](serialized-types.md#contract-7eda7918ed2b5b70).
- Using fields: [`added: evidence.lines.confidence_interval`][rd6effd0c], [`author: evidence.lines.confidence_interval`][r4f43adde].

<a id="contract-8f9a3a68854f1951"></a>

## Field `type:Logical:IntervalAndSource/lower`

Meaning: Lower endpoint of the reported confidence interval.

Representation: Use Form 1.
- Form 1: type "number".

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Logical:IntervalAndSource](serialized-types.md#contract-7eda7918ed2b5b70).
- Using fields: [`added: evidence.lines.confidence_interval`][rd6effd0c], [`author: evidence.lines.confidence_interval`][r4f43adde].

<a id="contract-f111babd3d6a2107"></a>

## Field `type:Logical:IntervalAndSource/scale`

Meaning: Scale on which the reported contrast or interval is expressed.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Logical:IntervalAndSource](serialized-types.md#contract-7eda7918ed2b5b70).
- Using fields: [`added: evidence.lines.confidence_interval`][rd6effd0c], [`author: evidence.lines.confidence_interval`][r4f43adde].

<a id="contract-199cc616cd8217a1"></a>

## Field `type:Logical:IntervalAndSource/upper`

Meaning: Upper endpoint of the reported confidence interval.

Representation: Use Form 1.
- Form 1: type "number".

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Logical:IntervalAndSource](serialized-types.md#contract-7eda7918ed2b5b70).
- Using fields: [`added: evidence.lines.confidence_interval`][rd6effd0c], [`author: evidence.lines.confidence_interval`][r4f43adde].

<a id="contract-da27c1993c13e42b"></a>

## Field `type:Logical:ProtocolDiscrepancy/details`

Meaning: Source-stated details of the discrepancy between a protocol and what was done.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Logical:ProtocolDiscrepancy](serialized-types.md#contract-55fe31d3c004d0f0).
- Using fields: [`added: added.appendix.source_extensions`][r2892ea3e], [`author: author.appendix.source_extensions`][r41bf32b7].

<a id="contract-f50cd8bbe9ea9d9d"></a>

## Field `type:Logical:ProtocolDiscrepancy/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Logical:ProtocolDiscrepancy](serialized-types.md#contract-55fe31d3c004d0f0).
- Using fields: [`added: added.appendix.source_extensions`][r2892ea3e], [`author: author.appendix.source_extensions`][r41bf32b7].

<a id="contract-c21f5fcb12d198f5"></a>

## Field `type:Logical:ProtocolDiscrepancy/locators`

Meaning: Source locations supporting the recorded protocol discrepancy.

Representation: Use Form 1.
- Form 1: type "array"; items Form 2; minItems `1`.
- Form 2: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Logical:ProtocolDiscrepancy](serialized-types.md#contract-55fe31d3c004d0f0).
- Using fields: [`added: added.appendix.source_extensions`][r2892ea3e], [`author: author.appendix.source_extensions`][r41bf32b7].

<a id="contract-75588e960e53cbf5"></a>

## Field `type:Logical:Qualifier/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Logical:Qualifier](serialized-types.md#contract-b1ee3d91a1a2aa16).
- Using fields: [`added: core.atoms.context_override`][r5f51b6e2], [`added: added.core.context`][rcceabc31], [`added: mechanism.steps.context`][re52f0934], [`author: core.atoms.context_override`][r3710917d], [`author: author.core.context`][r5e16e159], [`author: mechanism.steps.context`][ra55d0f3d].

<a id="contract-5e5a86e9833748d0"></a>

## Field `type:Logical:Qualifier/text`

Meaning: Literal claim or description selected by this record form, rather than a reference to another value.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Logical:Qualifier](serialized-types.md#contract-b1ee3d91a1a2aa16).
- Using fields: [`added: core.atoms.context_override`][r5f51b6e2], [`added: added.core.context`][rcceabc31], [`added: mechanism.steps.context`][re52f0934], [`author: core.atoms.context_override`][r3710917d], [`author: author.core.context`][r5e16e159], [`author: mechanism.steps.context`][ra55d0f3d].

<a id="contract-306b8d578f6f11fe"></a>

## Field `type:Logical:RelatedArtifact/artifact`

Meaning: The retained artifact on which this record relies, identified in the representation stated below.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Logical:RelatedArtifact](serialized-types.md#contract-48880576b1a013f7).
- Using fields: [`added: added.appendix.source_extensions`][r2892ea3e], [`author: author.appendix.source_extensions`][r41bf32b7].

<a id="contract-45169a613b61925f"></a>

## Field `type:Logical:RelatedArtifact/retained_bytes_sha256`

Meaning: Digest of the exact retained bytes of the related artifact.

Representation: Use Form 1.
- Form 1: type "string"; maxLength `71`; minLength `71`; pattern `"^sha256:[0-9a-f]{64}(?![\\s\\S])"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Logical:RelatedArtifact](serialized-types.md#contract-48880576b1a013f7).
- Using fields: [`added: added.appendix.source_extensions`][r2892ea3e], [`author: author.appendix.source_extensions`][r41bf32b7].

<a id="contract-0e53c3ebf857c1ab"></a>

## Field `type:Logical:RelatedArtifact/role`

Meaning: Contribution or claim-atom role assigned in the vocabulary of this record.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Logical:RelatedArtifact](serialized-types.md#contract-48880576b1a013f7).
- Using fields: [`added: added.appendix.source_extensions`][r2892ea3e], [`author: author.appendix.source_extensions`][r41bf32b7].

<a id="contract-6cdbfb8f58a76b8b"></a>

## Field `type:Logical:RightsTerms/basis`

Meaning: Ground on which this declaration is made; choose the stated basis rather than inventing support for an unknown fact.

Representation: Use Form 1.
- Form 1: anyOf [Form 2, Form 3].
- Form 2: enum ["license","permission_with_attribution","public_domain_term","unknown"].
- Form 3: type "null".

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Logical:RightsTerms](serialized-types.md#contract-a6c1313afda334f4).
- Using fields: [`added: added.provenance.licence`][rad856826], [`author: author.provenance.licence`][r0dc80d7e].

<a id="contract-3a6df10115abd916"></a>

## Field `type:Logical:RightsTerms/conditions`

Meaning: Conditions under which the recorded rights or permission statement applies.

Representation: Use Form 1.
- Form 1: type "array"; items Form 2.
- Form 2: type "string".

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Logical:RightsTerms](serialized-types.md#contract-a6c1313afda334f4).
- Using fields: [`added: added.provenance.licence`][rad856826], [`author: author.provenance.licence`][r0dc80d7e].

<a id="contract-cce4e073f905e692"></a>

## Field `type:Logical:RightsTerms/publication_allowed`

Meaning: Whether the recorded terms allow publication; null preserves that permission is not established.

Representation: Use Form 1.
- Form 1: type ["boolean","null"].

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Logical:RightsTerms](serialized-types.md#contract-a6c1313afda334f4).
- Using fields: [`added: added.provenance.licence`][rad856826], [`author: author.provenance.licence`][r0dc80d7e].

<a id="contract-ad865f146f79234e"></a>

## Field `type:Logical:RightsTerms/spdx`

Meaning: SPDX licence identifier where the recorded basis is a licence; null is retained where that basis is not established.

Representation: Use Form 1.
- Form 1: type ["string","null"].

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/Logical:RightsTerms](serialized-types.md#contract-a6c1313afda334f4).
- Using fields: [`added: added.provenance.licence`][rad856826], [`author: author.provenance.licence`][r0dc80d7e].

<a id="contract-59e6846c1f7147a1"></a>

## Field `type:TestRecordAdded/h0`

Meaning: Null claim in this test record, retained with the source binding of the containing value.

Representation: Use Form 1.
- Form 1: type "object"; members `basis_quote`, `paraphrase`, `src`, `value`; required `src`, `value`; `paraphrase` equals `true`; allOf [Form 2]; additional properties forbidden; when `basis_quote` exists, requires `paraphrase`.
- Form 2: then Form 3 when [has `this record.paraphrase`].
- Form 3: required `basis_quote`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/TestRecordAdded](serialized-types.md#contract-9cf42260f2b7f46a).
- Using fields: [`added: predictions.intermediate_tests.h0`][r7866a7ea].

<a id="contract-32d9b5b3417fc3ce"></a>

## Field `type:TestRecordAdded/h1`

Meaning: Alternative claim in this test record, retained separately from the null claim.

Representation: Use Form 1.
- Form 1: type "object"; members `basis_quote`, `paraphrase`, `src`, `value`; required `src`, `value`; `paraphrase` equals `true`; allOf [Form 2]; additional properties forbidden; when `basis_quote` exists, requires `paraphrase`.
- Form 2: then Form 3 when [has `this record.paraphrase`].
- Form 3: required `basis_quote`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/TestRecordAdded](serialized-types.md#contract-9cf42260f2b7f46a).
- Using fields: [`added: predictions.intermediate_tests.h1`][r5a371021].

<a id="contract-e23ca32ca7e350fb"></a>

## Field `type:TestRecordAdded/observable`

Meaning: Observation that distinguishes the null and alternative in this test record.

Representation: Use Form 1.
- Form 1: type "object"; members `basis_quote`, `paraphrase`, `src`, `value`; required `src`, `value`; `paraphrase` equals `true`; allOf [Form 2]; additional properties forbidden; when `basis_quote` exists, requires `paraphrase`.
- Form 2: then Form 3 when [has `this record.paraphrase`].
- Form 3: required `basis_quote`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/TestRecordAdded](serialized-types.md#contract-9cf42260f2b7f46a).
- Using fields: [`added: predictions.intermediate_tests.observable`][r8d11ee42].

<a id="contract-34e1c74083b669cf"></a>

## Field `type:TestRecordAdded/status`

Meaning: State of the activity, assessment or test described by this containing record, using its listed closed vocabulary.

Representation: Use Form 1.
- Form 1: type "object"; members `src`, `value`; required `src`, `value`; `value` is one of `"planned"`, `"registered"`, `"ongoing"`, `"completed"`, `"stopped"`, `"unknown"`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/TestRecordAdded](serialized-types.md#contract-9cf42260f2b7f46a).
- Using fields: [`added: predictions.intermediate_tests.status`][r00704707].

<a id="contract-05438e7c5bd70ff8"></a>

## Field `type:TestRecordAdded/test`

Meaning: Procedure used or proposed to distinguish h0 from h1 in this test record.

Representation: Use Form 1.
- Form 1: type "object"; members `basis_quote`, `paraphrase`, `src`, `value`; required `src`, `value`; `paraphrase` equals `true`; allOf [Form 2]; additional properties forbidden; when `basis_quote` exists, requires `paraphrase`.
- Form 2: then Form 3 when [has `this record.paraphrase`].
- Form 3: required `basis_quote`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/TestRecordAdded](serialized-types.md#contract-9cf42260f2b7f46a).
- Using fields: [`added: predictions.intermediate_tests.test`][r38d2153b].

<a id="contract-f227fd9610f33490"></a>

## Field `type:TestRecordAuthor/h0`

Meaning: Null claim in this test record, retained with the source binding of the containing value.

Representation: Use Form 1.
- Form 1: type "object"; members `locator`, `value`; required `locator`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/TestRecordAuthor](serialized-types.md#contract-1cb09a5f924746d5).
- Using fields: [`author: predictions.intermediate_tests.h0`][re4d74a04].

<a id="contract-2549298df93745d0"></a>

## Field `type:TestRecordAuthor/h1`

Meaning: Alternative claim in this test record, retained separately from the null claim.

Representation: Use Form 1.
- Form 1: type "object"; members `locator`, `value`; required `locator`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/TestRecordAuthor](serialized-types.md#contract-1cb09a5f924746d5).
- Using fields: [`author: predictions.intermediate_tests.h1`][r2041b7e6].

<a id="contract-873221c39660fcff"></a>

## Field `type:TestRecordAuthor/observable`

Meaning: Observation that distinguishes the null and alternative in this test record.

Representation: Use Form 1.
- Form 1: type "object"; members `locator`, `value`; required `locator`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/TestRecordAuthor](serialized-types.md#contract-1cb09a5f924746d5).
- Using fields: [`author: predictions.intermediate_tests.observable`][r2cc25524].

<a id="contract-2a7dd5aab0139aca"></a>

## Field `type:TestRecordAuthor/status`

Meaning: State of the activity, assessment or test described by this containing record, using its listed closed vocabulary.

Representation: Use Form 1.
- Form 1: type "object"; members `locator`, `value`; required `locator`, `value`; `value` is one of `"planned"`, `"registered"`, `"ongoing"`, `"completed"`, `"stopped"`, `"unknown"`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/TestRecordAuthor](serialized-types.md#contract-1cb09a5f924746d5).
- Using fields: [`author: predictions.intermediate_tests.status`][r17797ef6].

<a id="contract-e289a99cbd51aaf8"></a>

## Field `type:TestRecordAuthor/test`

Meaning: Procedure used or proposed to distinguish h0 from h1 in this test record.

Representation: Use Form 1.
- Form 1: type "object"; members `locator`, `value`; required `locator`, `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/TestRecordAuthor](serialized-types.md#contract-1cb09a5f924746d5).
- Using fields: [`author: predictions.intermediate_tests.test`][r53adeeab].

<a id="contract-9fb52bd75a43d859"></a>

## Field `type:artifact_ref/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories.

Representation: Use Form 1.
- Form 1: const "artifact".

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/artifact_ref](serialized-types.md#contract-fcb6148ec97a0857).
- Using fields: [`$.identity`][ra1367499], [`author.generator`][r1ff294f5], [`core.atoms.role`][r0fff25f4], [`core.first_proposed.search_scope_ref`][rdb62998a], [`core.novelty_assessment.review_ref`][ra479aeaf], [`core.novelty_assessment.search_scope_ref`][r93ffd5e2], [`access_context.source_ref.kind`][r6d72ada3], [`references.access_context.retrieval_record_ref`][r8d1da969], [`added: added.appendix.experiment_plan`][r551924ae], [`added: added.core.alternative_explanations`][r4eb1a5db], [`added: added.core.explains`][r7ebfb159], [`added: added.core.first_proposed`][r894a8c1e], [`added: added.core.novelty_assessment`][r19f5128c], [`added: added.core.opens`][r81fba494], [`added: added.core.potential_benefit`][r4a2a843d], [`added: added.core.reinterprets`][r6d7aba3e], [`added: added.core.testability`][r9a3069aa], [`added: added.core.uncertainties`][rce21d76a], [`added: evidence.lines.argument_kind`][r67ae9b66], [`added: evidence.lines.independence_group`][rf73fa9e2], [`added: evidence.lines.indirectness`][r11110f67], [`added: evidence.lines.risk_of_bias`][rb309f8a1], [`added: added.evidence.selection_record`][r393b06fb], [`added: added.predictions.discrimination`][r8450cbdf], [`added: added.provenance.original_artifact`][r2019a6e0], [`author: author.appendix.experiment_plan`][r7795c9a9], [`author: author.provenance.original_artifact`][rca8ca69c].

<a id="contract-4eb6ac81386cb7bb"></a>

## Field `type:artifact_ref/sha256`

Meaning: SHA-256 identity of exact retained bytes, written with the sha256 prefix.

Representation: Use Form 1.
- Form 1: type "string"; pattern `"^sha256:[0-9a-f]{64}(?![\\s\\S])"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/artifact_ref](serialized-types.md#contract-fcb6148ec97a0857).
- Using fields: [`$.identity`][ra1367499], [`author.generator`][r1ff294f5], [`core.atoms.role`][r0fff25f4], [`core.first_proposed.search_scope_ref`][rdb62998a], [`core.novelty_assessment.review_ref`][ra479aeaf], [`core.novelty_assessment.search_scope_ref`][r93ffd5e2], [`references.access_context.retrieval_record_ref`][r8d1da969], [`references.access_context.source_ref`][r0a8e72e3], [`added: added.appendix.experiment_plan`][r551924ae], [`added: added.core.alternative_explanations`][r4eb1a5db], [`added: added.core.explains`][r7ebfb159], [`added: added.core.first_proposed`][r894a8c1e], [`added: added.core.novelty_assessment`][r19f5128c], [`added: added.core.opens`][r81fba494], [`added: added.core.potential_benefit`][r4a2a843d], [`added: added.core.reinterprets`][r6d7aba3e], [`added: added.core.testability`][r9a3069aa], [`added: added.core.uncertainties`][rce21d76a], [`added: evidence.lines.argument_kind`][r67ae9b66], [`added: evidence.lines.independence_group`][rf73fa9e2], [`added: evidence.lines.indirectness`][r11110f67], [`added: evidence.lines.risk_of_bias`][rb309f8a1], [`added: added.evidence.selection_record`][r393b06fb], [`added: added.predictions.discrimination`][r8450cbdf], [`added: added.provenance.original_artifact`][r2019a6e0], [`author: author.appendix.experiment_plan`][r7795c9a9], [`author: author.provenance.original_artifact`][rca8ca69c].

<a id="contract-b68913e2999e27b0"></a>

## Field `type:assessment/assessed_at`

Meaning: Time at which the assessor made this particular judgement.

Representation: Use Form 1.
- Form 1: type "string"; format `"date-time"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/assessment](serialized-types.md#contract-e185a8e0c904a691).
- Using fields: [`core.atoms.role`][r0fff25f4], [`added: added.core.alternative_explanations`][r4eb1a5db], [`added: added.core.explains`][r7ebfb159], [`added: added.core.first_proposed`][r894a8c1e], [`added: added.core.novelty_assessment`][r19f5128c], [`added: added.core.opens`][r81fba494], [`added: added.core.potential_benefit`][r4a2a843d], [`added: added.core.reinterprets`][r6d7aba3e], [`added: added.core.testability`][r9a3069aa], [`added: added.core.uncertainties`][rce21d76a], [`added: evidence.lines.argument_kind`][r67ae9b66], [`added: evidence.lines.independence_group`][rf73fa9e2], [`added: evidence.lines.indirectness`][r11110f67], [`added: evidence.lines.risk_of_bias`][rb309f8a1], [`added: added.evidence.selection_record`][r393b06fb], [`added: added.predictions.discrimination`][r8450cbdf].

<a id="contract-52a84c6acb841f10"></a>

## Field `type:assessment/assessor`

Meaning: Identity of the person or system responsible for this assessment.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/assessment](serialized-types.md#contract-e185a8e0c904a691).
- Using fields: [`core.atoms.role`][r0fff25f4], [`added: added.core.alternative_explanations`][r4eb1a5db], [`added: added.core.explains`][r7ebfb159], [`added: added.core.first_proposed`][r894a8c1e], [`added: added.core.novelty_assessment`][r19f5128c], [`added: added.core.opens`][r81fba494], [`added: added.core.potential_benefit`][r4a2a843d], [`added: added.core.reinterprets`][r6d7aba3e], [`added: added.core.testability`][r9a3069aa], [`added: added.core.uncertainties`][rce21d76a], [`added: evidence.lines.argument_kind`][r67ae9b66], [`added: evidence.lines.independence_group`][rf73fa9e2], [`added: evidence.lines.indirectness`][r11110f67], [`added: evidence.lines.risk_of_bias`][rb309f8a1], [`added: added.evidence.selection_record`][r393b06fb], [`added: added.predictions.discrimination`][r8450cbdf].

<a id="contract-1ab8e2a75c22fe35"></a>

## Field `type:assessment/evidence_ref`

Meaning: Typed reference to the retained evidence on which this assessment or outcome is based.

Representation: Use Form 1.
- Form 1: the [$defs/artifact_ref](serialized-types.md#contract-fcb6148ec97a0857) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/assessment](serialized-types.md#contract-e185a8e0c904a691).
- Using fields: [`core.atoms.role`][r0fff25f4], [`added: added.core.alternative_explanations`][r4eb1a5db], [`added: added.core.explains`][r7ebfb159], [`added: added.core.first_proposed`][r894a8c1e], [`added: added.core.novelty_assessment`][r19f5128c], [`added: added.core.opens`][r81fba494], [`added: added.core.potential_benefit`][r4a2a843d], [`added: added.core.reinterprets`][r6d7aba3e], [`added: added.core.testability`][r9a3069aa], [`added: added.core.uncertainties`][rce21d76a], [`added: evidence.lines.argument_kind`][r67ae9b66], [`added: evidence.lines.independence_group`][rf73fa9e2], [`added: evidence.lines.indirectness`][r11110f67], [`added: evidence.lines.risk_of_bias`][rb309f8a1], [`added: added.evidence.selection_record`][r393b06fb], [`added: added.predictions.discrimination`][r8450cbdf].

<a id="contract-1d26a717d76e3dc4"></a>

## Field `type:extended:Duration/unit`

Meaning: Unit in which this duration, quantity or locator position is expressed.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/extended:Duration](serialized-types.md#contract-5bbc7d13a83ad6e3).
- Using fields: [`added: added.predictions.existing_data_tests`][r2d497ae5], [`author: author.predictions.existing_data_tests`][re332662e].

<a id="contract-29251fda04f9f84c"></a>

## Field `type:extended:Duration/value`

Meaning: Value of the named logical field in its declared representation; source-literal wording and explicit paraphrase rules are preserved.

Representation: Use Form 1.
- Form 1: type "number"; exclusiveMinimum `0`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/extended:Duration](serialized-types.md#contract-5bbc7d13a83ad6e3).
- Using fields: [`added: added.predictions.existing_data_tests`][r2d497ae5], [`author: author.predictions.existing_data_tests`][re332662e].

<a id="contract-87be4fea3d6e7bd5"></a>

## Field `type:extended:MoneyRange/currency`

Meaning: Currency of the monetary estimate, together with its stated price year.

Representation: Use Form 1.
- Form 1: type "string"; pattern `"^[A-Z]{3}(?![\\s\\S])"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/extended:MoneyRange](serialized-types.md#contract-9f657f299f7d22ef).
- Using fields: [`added: added.predictions.existing_data_tests`][r2d497ae5], [`author: author.predictions.existing_data_tests`][re332662e].

<a id="contract-4bb3df9189f68d95"></a>

## Field `type:extended:MoneyRange/high`

Meaning: Upper bound of the monetary estimate, without inventing precision that the estimate does not supply.

Representation: Use Form 1.
- Form 1: type "number"; minimum `0`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/extended:MoneyRange](serialized-types.md#contract-9f657f299f7d22ef).
- Using fields: [`added: added.predictions.existing_data_tests`][r2d497ae5], [`author: author.predictions.existing_data_tests`][re332662e].

<a id="contract-9856c1afd61dc68a"></a>

## Field `type:extended:MoneyRange/low`

Meaning: Lower bound of the monetary estimate in the stated currency and price year.

Representation: Use Form 1.
- Form 1: type "number"; minimum `0`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/extended:MoneyRange](serialized-types.md#contract-9f657f299f7d22ef).
- Using fields: [`added: added.predictions.existing_data_tests`][r2d497ae5], [`author: author.predictions.existing_data_tests`][re332662e].

<a id="contract-7959bb08d325ce10"></a>

## Field `type:extended:MoneyRange/year`

Meaning: Price year of the monetary estimate, so amounts are not compared as if they had the same purchasing context.

Representation: Use Form 1.
- Form 1: type "integer"; minimum `1`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/extended:MoneyRange](serialized-types.md#contract-9f657f299f7d22ef).
- Using fields: [`added: added.predictions.existing_data_tests`][r2d497ae5], [`author: author.predictions.existing_data_tests`][re332662e].

<a id="contract-dcf5f7b3cecd7baf"></a>

## Field `type:extended:artifact_ref/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories.

Representation: Use Form 1.
- Form 1: const "artifact".

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/extended:artifact_ref](serialized-types.md#contract-aa64da26119903a1).
- Using fields: [`resolution.outcome.evidence_ref`][r7e82f561], [`resolution.outcome_candidates.evidence_ref`][r403ab54c], [`added: added.core.base_rate`][r0993bc7b], [`added: evidence.lines.replication`][rcb879aca], [`added: evidence.references.funding_coi`][r020a59da], [`added: added.predictions.existing_data_tests`][r2d497ae5], [`added: added.predictions.resolution`][rfe9875aa], [`added: added.profile.human_testability`][re37a6964], [`added: added.provenance.claim_author_coi`][rea6f96b6].

<a id="contract-e7c73843572f240e"></a>

## Field `type:extended:artifact_ref/sha256`

Meaning: SHA-256 identity of exact retained bytes, written with the sha256 prefix.

Representation: Use Form 1.
- Form 1: type "string"; pattern `"^sha256:[0-9a-f]{64}(?![\\s\\S])"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/extended:artifact_ref](serialized-types.md#contract-aa64da26119903a1).
- Using fields: [`resolution.outcome.evidence_ref`][r7e82f561], [`resolution.outcome_candidates.evidence_ref`][r403ab54c], [`added: added.core.base_rate`][r0993bc7b], [`added: evidence.lines.replication`][rcb879aca], [`added: evidence.references.funding_coi`][r020a59da], [`added: added.predictions.existing_data_tests`][r2d497ae5], [`added: added.predictions.resolution`][rfe9875aa], [`added: added.profile.human_testability`][re37a6964], [`added: added.provenance.claim_author_coi`][rea6f96b6].

<a id="contract-038ce69686312ee4"></a>

## Field `type:extended:assessment/assessed_at`

Meaning: Time at which the assessor made this particular judgement.

Representation: Use Form 1.
- Form 1: type "string"; format `"date-time"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/extended:assessment](serialized-types.md#contract-e821c2899e0b0e87).
- Using fields: [`added: added.core.base_rate`][r0993bc7b], [`added: evidence.lines.replication`][rcb879aca], [`added: evidence.references.funding_coi`][r020a59da], [`added: added.predictions.existing_data_tests`][r2d497ae5], [`added: added.predictions.resolution`][rfe9875aa], [`added: added.profile.human_testability`][re37a6964], [`added: added.provenance.claim_author_coi`][rea6f96b6].

<a id="contract-3f0fa4b7f38f8f16"></a>

## Field `type:extended:assessment/assessor`

Meaning: Identity of the person or system responsible for this assessment.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/extended:assessment](serialized-types.md#contract-e821c2899e0b0e87).
- Using fields: [`added: added.core.base_rate`][r0993bc7b], [`added: evidence.lines.replication`][rcb879aca], [`added: evidence.references.funding_coi`][r020a59da], [`added: added.predictions.existing_data_tests`][r2d497ae5], [`added: added.predictions.resolution`][rfe9875aa], [`added: added.profile.human_testability`][re37a6964], [`added: added.provenance.claim_author_coi`][rea6f96b6].

<a id="contract-0f24210bf2a23e9f"></a>

## Field `type:extended:assessment/evidence_ref`

Meaning: Typed reference to the retained evidence on which this assessment or outcome is based.

Representation: Use Form 1.
- Form 1: the [$defs/extended:artifact_ref](serialized-types.md#contract-aa64da26119903a1) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/extended:assessment](serialized-types.md#contract-e821c2899e0b0e87).
- Using fields: [`added: added.core.base_rate`][r0993bc7b], [`added: evidence.lines.replication`][rcb879aca], [`added: evidence.references.funding_coi`][r020a59da], [`added: added.predictions.existing_data_tests`][r2d497ae5], [`added: added.predictions.resolution`][rfe9875aa], [`added: added.profile.human_testability`][re37a6964], [`added: added.provenance.claim_author_coi`][rea6f96b6].

<a id="contract-270e2abef5292778"></a>

## Field `type:extended:reference/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories.

Representation: Use Form 1 or Form 2 or Form 3 or Form 4.
- Form 1: const "artifact".
- Form 2: const "card".
- Form 3: const "external".
- Form 4: const "unavailable".

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/extended:reference](serialized-types.md#contract-2334c7b022574eac).
- Using fields: [`core.base_rate.source`][r73027f60], [`lines.replication.failed`][rfd548984], [`lines.replication.independent`][r4d36ba21], [`existing_data_tests.dataset.ref`][ra4831d55], [`predictions.resolution.check_where`][r69dae2d0], [`predictions.resolution.resolves_by`][r16b0ba33].

<a id="contract-f9092d0bae58d99b"></a>

## Field `type:extended:reference/label`

Meaning: Human-readable designation of the entity or unavailable record; it does not replace its identifier.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/extended:reference](serialized-types.md#contract-2334c7b022574eac).
- Using fields: [`core.base_rate.source`][r73027f60], [`lines.replication.failed`][rfd548984], [`lines.replication.independent`][r4d36ba21], [`existing_data_tests.dataset.ref`][ra4831d55], [`predictions.resolution.check_where`][r69dae2d0], [`predictions.resolution.resolves_by`][r16b0ba33].

<a id="contract-5c69564c341ab77e"></a>

## Field `type:extended:reference/limitation`

Meaning: Restriction on interpreting or retrieving the referenced resource; it remains explicit even when a URI is known.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/extended:reference](serialized-types.md#contract-2334c7b022574eac).
- Using fields: [`core.base_rate.source`][r73027f60], [`lines.replication.failed`][rfd548984], [`lines.replication.independent`][r4d36ba21], [`existing_data_tests.dataset.ref`][ra4831d55], [`predictions.resolution.check_where`][r69dae2d0], [`predictions.resolution.resolves_by`][r16b0ba33].

<a id="contract-9c88166c4907373e"></a>

## Field `type:extended:reference/pointer`

Meaning: JSON pointer to the particular value or artifact portion referenced by this record.

Representation: Use Form 1.
- Form 1: type "string"; pattern `"^(?:/(?:[^~/]|~[01])*)*(?![\\s\\S])"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/extended:reference](serialized-types.md#contract-2334c7b022574eac).
- Using fields: [`core.base_rate.source`][r73027f60], [`lines.replication.failed`][rfd548984], [`lines.replication.independent`][r4d36ba21], [`existing_data_tests.dataset.ref`][ra4831d55], [`predictions.resolution.check_where`][r69dae2d0], [`predictions.resolution.resolves_by`][r16b0ba33].

<a id="contract-b7ba74c2ff1aef06"></a>

## Field `type:extended:reference/reason`

Meaning: Explanation for the selected disposition, restriction or outcome, grounded in what was actually established.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/extended:reference](serialized-types.md#contract-2334c7b022574eac).
- Using fields: [`core.base_rate.source`][r73027f60], [`lines.replication.failed`][rfd548984], [`lines.replication.independent`][r4d36ba21], [`existing_data_tests.dataset.ref`][ra4831d55], [`predictions.resolution.check_where`][r69dae2d0], [`predictions.resolution.resolves_by`][r16b0ba33].

<a id="contract-d36f1f6bef1a1da0"></a>

## Field `type:extended:reference/sha256`

Meaning: SHA-256 identity of exact retained bytes, written with the sha256 prefix.

Representation: Use Form 1.
- Form 1: type "string"; pattern `"^sha256:[0-9a-f]{64}(?![\\s\\S])"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/extended:reference](serialized-types.md#contract-2334c7b022574eac).
- Using fields: [`core.base_rate.source`][r73027f60], [`lines.replication.failed`][rfd548984], [`lines.replication.independent`][r4d36ba21], [`existing_data_tests.dataset.ref`][ra4831d55], [`predictions.resolution.check_where`][r69dae2d0], [`predictions.resolution.resolves_by`][r16b0ba33].

<a id="contract-a2cee26dfe559c56"></a>

## Field `type:extended:reference/uri`

Meaning: Address identifying the referenced external resource.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/extended:reference](serialized-types.md#contract-2334c7b022574eac).
- Using fields: [`core.base_rate.source`][r73027f60], [`lines.replication.failed`][rfd548984], [`lines.replication.independent`][r4d36ba21], [`existing_data_tests.dataset.ref`][ra4831d55], [`predictions.resolution.check_where`][r69dae2d0], [`predictions.resolution.resolves_by`][r16b0ba33].

<a id="contract-605b48c20e2a0740"></a>

## Field `type:reference/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories.

Representation: Use Form 1 or Form 2 or Form 3 or Form 4.
- Form 1: const "artifact".
- Form 2: const "card".
- Form 3: const "external".
- Form 4: const "unavailable".

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/reference](serialized-types.md#contract-fcabd8185281480c).
- Using fields: [`$.identity`][ra1367499], [`alternative_explanations.claim_or_ref.ref`][r2447f800], [`core.explains.rival_ref`][r5caf4c5c], [`core.first_proposed.source_ref`][r42ab80c5], [`core.novelty_assessment.prior_claim_refs`][r8c48dd7b], [`testability.cheapest_test.ref`][rcf93377c], [`evidence.excluded.target_ref`][r2e62e4b5], [`predictions.also_expected_under.ref`][rf392840b], [`predictions.known_result_ref`][rfb3cd935], [`added: added.core.alternative_explanations`][r4eb1a5db], [`added: core.atoms.parent_ref`][rf4c2f8a0], [`added: added.core.explains`][r7ebfb159], [`added: added.core.potential_benefit`][r4a2a843d], [`added: added.core.reinterprets`][r6d7aba3e], [`added: added.core.uncertainties`][rce21d76a], [`added: evidence.lines.risk_of_bias`][rb309f8a1], [`added: lines.system.site`][racb935b4], [`added: evidence.lines.target_ref`][rb7090d21], [`added: evidence.references.access_context`][r9e4ebd94], [`added: mechanism.steps.evidence_refs`][r119d3a62], [`added: mechanism.steps.object_ref`][r25515d0f], [`added: mechanism.steps.subject_ref`][rb47ca6f9], [`added: predictions.system.site`][r3b5e078a], [`added: added.predictions.test_plan_ref`][re4c07c53], [`added: profile.dose_response.endpoint_ref`][ra0bb9343], [`added: added.profile.harm`][r67bc5046], [`added: added.provenance.claim_author`][r9302ccef], [`added: added.provenance.inspiration_refs`][r3240137a], [`author: author.core.alternative_explanations`][r18febd1a], [`author: core.atoms.parent_ref`][re745f683], [`author: author.core.explains`][r9060a7aa], [`author: author.core.potential_benefit`][r3d19b23d], [`author: author.core.reinterprets`][r7831cd2e], [`author: author.core.uncertainties`][r6be193ff], [`author: lines.system.site`][rdbbfb242], [`author: evidence.lines.target_ref`][rc5018ecf], [`author: evidence.references.access_context`][ra3973029], [`author: mechanism.steps.evidence_refs`][rb53bfa94], [`author: mechanism.steps.object_ref`][rc50fffc5], [`author: mechanism.steps.subject_ref`][rfd5d1f7a], [`author: predictions.system.site`][r3a2ca2af], [`author: author.predictions.test_plan_ref`][rb0a83226], [`author: profile.dose_response.endpoint_ref`][r3fe5edd2], [`author: author.profile.harm`][r8ea42e6a], [`author: author.provenance.claim_author`][r486b2c60], [`author: author.provenance.inspiration_refs`][rba6ae634].

<a id="contract-fb323399d6c22e61"></a>

## Field `type:reference/label`

Meaning: Human-readable designation of the entity or unavailable record; it does not replace its identifier.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/reference](serialized-types.md#contract-fcabd8185281480c).
- Using fields: [`$.identity`][ra1367499], [`alternative_explanations.claim_or_ref.ref`][r2447f800], [`core.explains.rival_ref`][r5caf4c5c], [`core.first_proposed.source_ref`][r42ab80c5], [`core.novelty_assessment.prior_claim_refs`][r8c48dd7b], [`testability.cheapest_test.ref`][rcf93377c], [`evidence.excluded.target_ref`][r2e62e4b5], [`predictions.also_expected_under.ref`][rf392840b], [`predictions.known_result_ref`][rfb3cd935], [`added: added.core.alternative_explanations`][r4eb1a5db], [`added: core.atoms.parent_ref`][rf4c2f8a0], [`added: added.core.explains`][r7ebfb159], [`added: added.core.potential_benefit`][r4a2a843d], [`added: added.core.reinterprets`][r6d7aba3e], [`added: added.core.uncertainties`][rce21d76a], [`added: evidence.lines.risk_of_bias`][rb309f8a1], [`added: lines.system.site`][racb935b4], [`added: evidence.lines.target_ref`][rb7090d21], [`added: evidence.references.access_context`][r9e4ebd94], [`added: mechanism.steps.evidence_refs`][r119d3a62], [`added: mechanism.steps.object_ref`][r25515d0f], [`added: mechanism.steps.subject_ref`][rb47ca6f9], [`added: predictions.system.site`][r3b5e078a], [`added: added.predictions.test_plan_ref`][re4c07c53], [`added: profile.dose_response.endpoint_ref`][ra0bb9343], [`added: added.profile.harm`][r67bc5046], [`added: added.provenance.claim_author`][r9302ccef], [`added: added.provenance.inspiration_refs`][r3240137a], [`author: author.core.alternative_explanations`][r18febd1a], [`author: core.atoms.parent_ref`][re745f683], [`author: author.core.explains`][r9060a7aa], [`author: author.core.potential_benefit`][r3d19b23d], [`author: author.core.reinterprets`][r7831cd2e], [`author: author.core.uncertainties`][r6be193ff], [`author: lines.system.site`][rdbbfb242], [`author: evidence.lines.target_ref`][rc5018ecf], [`author: evidence.references.access_context`][ra3973029], [`author: mechanism.steps.evidence_refs`][rb53bfa94], [`author: mechanism.steps.object_ref`][rc50fffc5], [`author: mechanism.steps.subject_ref`][rfd5d1f7a], [`author: predictions.system.site`][r3a2ca2af], [`author: author.predictions.test_plan_ref`][rb0a83226], [`author: profile.dose_response.endpoint_ref`][r3fe5edd2], [`author: author.profile.harm`][r8ea42e6a], [`author: author.provenance.claim_author`][r486b2c60], [`author: author.provenance.inspiration_refs`][rba6ae634].

<a id="contract-fc140c98cdd76a26"></a>

## Field `type:reference/limitation`

Meaning: Restriction on interpreting or retrieving the referenced resource; it remains explicit even when a URI is known.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/reference](serialized-types.md#contract-fcabd8185281480c).
- Using fields: [`$.identity`][ra1367499], [`alternative_explanations.claim_or_ref.ref`][r2447f800], [`core.explains.rival_ref`][r5caf4c5c], [`core.first_proposed.source_ref`][r42ab80c5], [`core.novelty_assessment.prior_claim_refs`][r8c48dd7b], [`testability.cheapest_test.ref`][rcf93377c], [`evidence.excluded.target_ref`][r2e62e4b5], [`predictions.also_expected_under.ref`][rf392840b], [`predictions.known_result_ref`][rfb3cd935], [`added: added.core.alternative_explanations`][r4eb1a5db], [`added: core.atoms.parent_ref`][rf4c2f8a0], [`added: added.core.explains`][r7ebfb159], [`added: added.core.potential_benefit`][r4a2a843d], [`added: added.core.reinterprets`][r6d7aba3e], [`added: added.core.uncertainties`][rce21d76a], [`added: evidence.lines.risk_of_bias`][rb309f8a1], [`added: lines.system.site`][racb935b4], [`added: evidence.lines.target_ref`][rb7090d21], [`added: evidence.references.access_context`][r9e4ebd94], [`added: mechanism.steps.evidence_refs`][r119d3a62], [`added: mechanism.steps.object_ref`][r25515d0f], [`added: mechanism.steps.subject_ref`][rb47ca6f9], [`added: predictions.system.site`][r3b5e078a], [`added: added.predictions.test_plan_ref`][re4c07c53], [`added: profile.dose_response.endpoint_ref`][ra0bb9343], [`added: added.profile.harm`][r67bc5046], [`added: added.provenance.claim_author`][r9302ccef], [`added: added.provenance.inspiration_refs`][r3240137a], [`author: author.core.alternative_explanations`][r18febd1a], [`author: core.atoms.parent_ref`][re745f683], [`author: author.core.explains`][r9060a7aa], [`author: author.core.potential_benefit`][r3d19b23d], [`author: author.core.reinterprets`][r7831cd2e], [`author: author.core.uncertainties`][r6be193ff], [`author: lines.system.site`][rdbbfb242], [`author: evidence.lines.target_ref`][rc5018ecf], [`author: evidence.references.access_context`][ra3973029], [`author: mechanism.steps.evidence_refs`][rb53bfa94], [`author: mechanism.steps.object_ref`][rc50fffc5], [`author: mechanism.steps.subject_ref`][rfd5d1f7a], [`author: predictions.system.site`][r3a2ca2af], [`author: author.predictions.test_plan_ref`][rb0a83226], [`author: profile.dose_response.endpoint_ref`][r3fe5edd2], [`author: author.profile.harm`][r8ea42e6a], [`author: author.provenance.claim_author`][r486b2c60], [`author: author.provenance.inspiration_refs`][rba6ae634].

<a id="contract-1c20fd9b8a148e26"></a>

## Field `type:reference/pointer`

Meaning: JSON pointer to the particular value or artifact portion referenced by this record.

Representation: Use Form 1.
- Form 1: type "string"; pattern `"^(?:/(?:[^~/]|~[01])*)*(?![\\s\\S])"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/reference](serialized-types.md#contract-fcabd8185281480c).
- Using fields: [`$.identity`][ra1367499], [`alternative_explanations.claim_or_ref.ref`][r2447f800], [`core.explains.rival_ref`][r5caf4c5c], [`core.first_proposed.source_ref`][r42ab80c5], [`core.novelty_assessment.prior_claim_refs`][r8c48dd7b], [`testability.cheapest_test.ref`][rcf93377c], [`evidence.excluded.target_ref`][r2e62e4b5], [`predictions.also_expected_under.ref`][rf392840b], [`predictions.known_result_ref`][rfb3cd935], [`added: added.core.alternative_explanations`][r4eb1a5db], [`added: core.atoms.parent_ref`][rf4c2f8a0], [`added: added.core.explains`][r7ebfb159], [`added: added.core.potential_benefit`][r4a2a843d], [`added: added.core.reinterprets`][r6d7aba3e], [`added: added.core.uncertainties`][rce21d76a], [`added: evidence.lines.risk_of_bias`][rb309f8a1], [`added: lines.system.site`][racb935b4], [`added: evidence.lines.target_ref`][rb7090d21], [`added: evidence.references.access_context`][r9e4ebd94], [`added: mechanism.steps.evidence_refs`][r119d3a62], [`added: mechanism.steps.object_ref`][r25515d0f], [`added: mechanism.steps.subject_ref`][rb47ca6f9], [`added: predictions.system.site`][r3b5e078a], [`added: added.predictions.test_plan_ref`][re4c07c53], [`added: profile.dose_response.endpoint_ref`][ra0bb9343], [`added: added.profile.harm`][r67bc5046], [`added: added.provenance.claim_author`][r9302ccef], [`added: added.provenance.inspiration_refs`][r3240137a], [`author: author.core.alternative_explanations`][r18febd1a], [`author: core.atoms.parent_ref`][re745f683], [`author: author.core.explains`][r9060a7aa], [`author: author.core.potential_benefit`][r3d19b23d], [`author: author.core.reinterprets`][r7831cd2e], [`author: author.core.uncertainties`][r6be193ff], [`author: lines.system.site`][rdbbfb242], [`author: evidence.lines.target_ref`][rc5018ecf], [`author: evidence.references.access_context`][ra3973029], [`author: mechanism.steps.evidence_refs`][rb53bfa94], [`author: mechanism.steps.object_ref`][rc50fffc5], [`author: mechanism.steps.subject_ref`][rfd5d1f7a], [`author: predictions.system.site`][r3a2ca2af], [`author: author.predictions.test_plan_ref`][rb0a83226], [`author: profile.dose_response.endpoint_ref`][r3fe5edd2], [`author: author.profile.harm`][r8ea42e6a], [`author: author.provenance.claim_author`][r486b2c60], [`author: author.provenance.inspiration_refs`][rba6ae634].

<a id="contract-9ba873e933635bb7"></a>

## Field `type:reference/reason`

Meaning: Explanation for the selected disposition, restriction or outcome, grounded in what was actually established.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/reference](serialized-types.md#contract-fcabd8185281480c).
- Using fields: [`$.identity`][ra1367499], [`alternative_explanations.claim_or_ref.ref`][r2447f800], [`core.explains.rival_ref`][r5caf4c5c], [`core.first_proposed.source_ref`][r42ab80c5], [`core.novelty_assessment.prior_claim_refs`][r8c48dd7b], [`testability.cheapest_test.ref`][rcf93377c], [`evidence.excluded.target_ref`][r2e62e4b5], [`predictions.also_expected_under.ref`][rf392840b], [`predictions.known_result_ref`][rfb3cd935], [`added: added.core.alternative_explanations`][r4eb1a5db], [`added: core.atoms.parent_ref`][rf4c2f8a0], [`added: added.core.explains`][r7ebfb159], [`added: added.core.potential_benefit`][r4a2a843d], [`added: added.core.reinterprets`][r6d7aba3e], [`added: added.core.uncertainties`][rce21d76a], [`added: evidence.lines.risk_of_bias`][rb309f8a1], [`added: lines.system.site`][racb935b4], [`added: evidence.lines.target_ref`][rb7090d21], [`added: evidence.references.access_context`][r9e4ebd94], [`added: mechanism.steps.evidence_refs`][r119d3a62], [`added: mechanism.steps.object_ref`][r25515d0f], [`added: mechanism.steps.subject_ref`][rb47ca6f9], [`added: predictions.system.site`][r3b5e078a], [`added: added.predictions.test_plan_ref`][re4c07c53], [`added: profile.dose_response.endpoint_ref`][ra0bb9343], [`added: added.profile.harm`][r67bc5046], [`added: added.provenance.claim_author`][r9302ccef], [`added: added.provenance.inspiration_refs`][r3240137a], [`author: author.core.alternative_explanations`][r18febd1a], [`author: core.atoms.parent_ref`][re745f683], [`author: author.core.explains`][r9060a7aa], [`author: author.core.potential_benefit`][r3d19b23d], [`author: author.core.reinterprets`][r7831cd2e], [`author: author.core.uncertainties`][r6be193ff], [`author: lines.system.site`][rdbbfb242], [`author: evidence.lines.target_ref`][rc5018ecf], [`author: evidence.references.access_context`][ra3973029], [`author: mechanism.steps.evidence_refs`][rb53bfa94], [`author: mechanism.steps.object_ref`][rc50fffc5], [`author: mechanism.steps.subject_ref`][rfd5d1f7a], [`author: predictions.system.site`][r3a2ca2af], [`author: author.predictions.test_plan_ref`][rb0a83226], [`author: profile.dose_response.endpoint_ref`][r3fe5edd2], [`author: author.profile.harm`][r8ea42e6a], [`author: author.provenance.claim_author`][r486b2c60], [`author: author.provenance.inspiration_refs`][rba6ae634].

<a id="contract-ba790b597c599c25"></a>

## Field `type:reference/sha256`

Meaning: SHA-256 identity of exact retained bytes, written with the sha256 prefix.

Representation: Use Form 1.
- Form 1: type "string"; pattern `"^sha256:[0-9a-f]{64}(?![\\s\\S])"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/reference](serialized-types.md#contract-fcabd8185281480c).
- Using fields: [`$.identity`][ra1367499], [`alternative_explanations.claim_or_ref.ref`][r2447f800], [`core.explains.rival_ref`][r5caf4c5c], [`core.first_proposed.source_ref`][r42ab80c5], [`core.novelty_assessment.prior_claim_refs`][r8c48dd7b], [`testability.cheapest_test.ref`][rcf93377c], [`evidence.excluded.target_ref`][r2e62e4b5], [`predictions.also_expected_under.ref`][rf392840b], [`predictions.known_result_ref`][rfb3cd935], [`added: added.core.alternative_explanations`][r4eb1a5db], [`added: core.atoms.parent_ref`][rf4c2f8a0], [`added: added.core.explains`][r7ebfb159], [`added: added.core.potential_benefit`][r4a2a843d], [`added: added.core.reinterprets`][r6d7aba3e], [`added: added.core.uncertainties`][rce21d76a], [`added: evidence.lines.risk_of_bias`][rb309f8a1], [`added: lines.system.site`][racb935b4], [`added: evidence.lines.target_ref`][rb7090d21], [`added: evidence.references.access_context`][r9e4ebd94], [`added: mechanism.steps.evidence_refs`][r119d3a62], [`added: mechanism.steps.object_ref`][r25515d0f], [`added: mechanism.steps.subject_ref`][rb47ca6f9], [`added: predictions.system.site`][r3b5e078a], [`added: added.predictions.test_plan_ref`][re4c07c53], [`added: profile.dose_response.endpoint_ref`][ra0bb9343], [`added: added.profile.harm`][r67bc5046], [`added: added.provenance.claim_author`][r9302ccef], [`added: added.provenance.inspiration_refs`][r3240137a], [`author: author.core.alternative_explanations`][r18febd1a], [`author: core.atoms.parent_ref`][re745f683], [`author: author.core.explains`][r9060a7aa], [`author: author.core.potential_benefit`][r3d19b23d], [`author: author.core.reinterprets`][r7831cd2e], [`author: author.core.uncertainties`][r6be193ff], [`author: lines.system.site`][rdbbfb242], [`author: evidence.lines.target_ref`][rc5018ecf], [`author: evidence.references.access_context`][ra3973029], [`author: mechanism.steps.evidence_refs`][rb53bfa94], [`author: mechanism.steps.object_ref`][rc50fffc5], [`author: mechanism.steps.subject_ref`][rfd5d1f7a], [`author: predictions.system.site`][r3a2ca2af], [`author: author.predictions.test_plan_ref`][rb0a83226], [`author: profile.dose_response.endpoint_ref`][r3fe5edd2], [`author: author.profile.harm`][r8ea42e6a], [`author: author.provenance.claim_author`][r486b2c60], [`author: author.provenance.inspiration_refs`][rba6ae634].

<a id="contract-045137d4de97cf69"></a>

## Field `type:reference/uri`

Meaning: Address identifying the referenced external resource.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/reference](serialized-types.md#contract-fcabd8185281480c).
- Using fields: [`$.identity`][ra1367499], [`alternative_explanations.claim_or_ref.ref`][r2447f800], [`core.explains.rival_ref`][r5caf4c5c], [`core.first_proposed.source_ref`][r42ab80c5], [`core.novelty_assessment.prior_claim_refs`][r8c48dd7b], [`testability.cheapest_test.ref`][rcf93377c], [`evidence.excluded.target_ref`][r2e62e4b5], [`predictions.also_expected_under.ref`][rf392840b], [`predictions.known_result_ref`][rfb3cd935], [`added: added.core.alternative_explanations`][r4eb1a5db], [`added: core.atoms.parent_ref`][rf4c2f8a0], [`added: added.core.explains`][r7ebfb159], [`added: added.core.potential_benefit`][r4a2a843d], [`added: added.core.reinterprets`][r6d7aba3e], [`added: added.core.uncertainties`][rce21d76a], [`added: evidence.lines.risk_of_bias`][rb309f8a1], [`added: lines.system.site`][racb935b4], [`added: evidence.lines.target_ref`][rb7090d21], [`added: evidence.references.access_context`][r9e4ebd94], [`added: mechanism.steps.evidence_refs`][r119d3a62], [`added: mechanism.steps.object_ref`][r25515d0f], [`added: mechanism.steps.subject_ref`][rb47ca6f9], [`added: predictions.system.site`][r3b5e078a], [`added: added.predictions.test_plan_ref`][re4c07c53], [`added: profile.dose_response.endpoint_ref`][ra0bb9343], [`added: added.profile.harm`][r67bc5046], [`added: added.provenance.claim_author`][r9302ccef], [`added: added.provenance.inspiration_refs`][r3240137a], [`author: author.core.alternative_explanations`][r18febd1a], [`author: core.atoms.parent_ref`][re745f683], [`author: author.core.explains`][r9060a7aa], [`author: author.core.potential_benefit`][r3d19b23d], [`author: author.core.reinterprets`][r7831cd2e], [`author: author.core.uncertainties`][r6be193ff], [`author: lines.system.site`][rdbbfb242], [`author: evidence.lines.target_ref`][rc5018ecf], [`author: evidence.references.access_context`][ra3973029], [`author: mechanism.steps.evidence_refs`][rb53bfa94], [`author: mechanism.steps.object_ref`][rc50fffc5], [`author: mechanism.steps.subject_ref`][rfd5d1f7a], [`author: predictions.system.site`][r3a2ca2af], [`author: author.predictions.test_plan_ref`][rb0a83226], [`author: profile.dose_response.endpoint_ref`][r3fe5edd2], [`author: author.profile.harm`][r8ea42e6a], [`author: author.provenance.claim_author`][r486b2c60], [`author: author.provenance.inspiration_refs`][rba6ae634].

<a id="contract-b9d618c0665734b2"></a>

## Field `wrapper:added/assessment`

Meaning: Who made the judgement, when it was made and which retained evidence was used.

Representation: Use Form 1.
- Form 1: the [$defs/assessment](serialized-types.md#contract-e185a8e0c904a691) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [wrapper-form:6131b996f6ef47e4](serialized-types.md#contract-7e18ad0315a5bda5).
- Using fields: [`added: evidence.lines.indirectness`][r11110f67], [`added: evidence.lines.risk_of_bias`][rb309f8a1], [`added: added.predictions.discrimination`][r8450cbdf].

<a id="contract-7549fcfe0a0ffb09"></a>

## Field `wrapper:added/basis_quote`

Meaning: Exact passage that supports a restatement; it accompanies the explicit paraphrase marker.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [wrapper-form:001fdbf3be4c147e](serialized-types.md#contract-ec778b7b3047c1c4), [wrapper-form:23f9e16109d5f82b](serialized-types.md#contract-d8757858224fb90f), [wrapper-form:43c2ef07bfe2d0b0](serialized-types.md#contract-cba67b857b196338), [wrapper-form:47e711d67de6bd31](serialized-types.md#contract-a0cf285ea7f32eb8), [wrapper-form:56a072938ba8d031](serialized-types.md#contract-424a7779ab7a6745), [wrapper-form:56bb6a3066681809](serialized-types.md#contract-392d5d9cb115120d), [wrapper-form:7ab757ead55f849a](serialized-types.md#contract-fedc4f02b2eebe58), [wrapper-form:b28002b9755f367d](serialized-types.md#contract-e380c557a6a00f8d), [wrapper-form:bf5024e74d84c9d7](serialized-types.md#contract-059e742506e23fe2), [wrapper-form:d25156d74de0b671](serialized-types.md#contract-8b139bd158b8a0e4), [wrapper-form:dc79063ac4e6a340](serialized-types.md#contract-58d36c9063368ff0).
- Using fields: [`core.atoms.modality`][r36bad89b], [`predictions.known_result_ref`][rfb3cd935], [`added: added.appendix.limitations`][r6c721a51], [`added: added.appendix.rationale`][rcbb9552b], [`added: added.appendix.source_extensions`][r2892ea3e], [`added: core.assumptions.assessment`][r8887ee5b], [`added: core.assumptions.text`][r4b146f81], [`added: core.atoms.context_override`][r5f51b6e2], [`added: core.atoms.operator`][rfebcacea], [`added: core.atoms.scope`][r83900c62], [`added: core.atoms.statement`][rac25214c], [`added: added.core.context`][rcceabc31], [`added: added.core.explanandum`][ra9042046], [`added: added.core.falsification_condition`][r78905205], [`added: added.core.kind`][r8876245e], [`added: added.core.scope`][r20f45f69], [`added: added.core.statement`][rc48a29c5], [`added: evidence.lines.agent_type`][r598744b1], [`added: evidence.lines.confidence_interval`][rd6effd0c], [`added: evidence.lines.direction`][rebef7f3d], [`added: evidence.lines.endpoint_kind`][r0b84bc23], [`added: evidence.lines.evidence_type`][rdba7d898], [`added: lines.intervention.agent`][r904ce700], [`added: lines.intervention.dose`][r7f9b8f4b], [`added: lines.intervention.duration`][rb375d9a3], [`added: lines.intervention.formulation`][r50d5aed1], [`added: lines.intervention.intake`][r758ef22f], [`added: lines.intervention.measured_concentration`][rf2fada1b], [`added: lines.intervention.nominal_concentration`][r502f7cf8], [`added: lines.intervention.regimen`][rf0ab970d], [`added: lines.intervention.route`][r93a7df0a], [`added: lines.intervention.systemic_exposure`][ra3f19edf], [`added: evidence.lines.items`][re8d4e327], [`added: evidence.lines.knowledge_level`][rcaaa6a5a], [`added: evidence.lines.result_estimate`][r95e28fb4], [`added: evidence.lines.retraction_status`][r6ad26fad], [`added: evidence.lines.statistical_procedure`][r53351de2], [`added: evidence.lines.strength`][r9a4a86b0], [`added: evidence.lines.study_system`][r0a395ef5], [`added: evidence.lines.study_type`][r9d364ab5], [`added: lines.system.age_at_start`][r59f3653e], [`added: lines.system.assessment_age`][rb42288d2], [`added: lines.system.environment`][r063ca88d], [`added: lines.system.kind`][r49add4c8], [`added: lines.system.sex`][r65144d26], [`added: lines.system.spatial_scale`][rdb4c3c92], [`added: lines.system.strain_or_line`][reb60823a], [`added: lines.system.taxon`][r88ae8309], [`added: lines.system.temporal_scale`][r11e8ee2e], [`added: evidence.references.citation_relation`][r62650a8b], [`added: mechanism.entities.label`][ra21b760c], [`added: mechanism.steps.context`][re52f0934], [`added: mechanism.steps.evidence_type`][rbab4aaf1], [`added: mechanism.steps.relation`][re70b2f3d], [`added: mechanism.steps.sign`][re5da7d1d], [`added: added.mechanism.summary`][rb88e3ba9], [`added: added.predictions.age_window`][r80e22b0a], [`added: added.predictions.also_expected_under`][r64acc83d], [`added: added.predictions.comparator`][re38efd33], [`added: added.predictions.control_quality`][r6df217f2], [`added: added.predictions.control_reference`][rf3a2c1c3], [`added: added.predictions.derives_from_atom_refs`][r434fabbb], [`added: added.predictions.direction`][r87f06b61], [`added: added.predictions.endpoint`][rb54d9ae4], [`added: added.predictions.endpoint_kind`][r54f0d370], [`added: added.predictions.endpoint_orientation`][rb0949681], [`added: added.predictions.epistemic_status`][rc16d44b8], [`added: added.predictions.equivalence_bounds`][r74d5828f], [`added: added.predictions.experimental_unit`][r42abe999], [`added: added.predictions.form`][r1a5af6f1], [`added: added.predictions.horizon`][r797ce0a7], [`added: predictions.intercurrent_events.event`][rde215dd5], [`added: predictions.intercurrent_events.justification`][r62092b9e], [`added: predictions.intercurrent_events.strategy`][r630ddc93], [`added: predictions.intermediate_tests.h0`][r7866a7ea], [`added: predictions.intermediate_tests.h1`][r5a371021], [`added: predictions.intermediate_tests.observable`][r8d11ee42], [`added: predictions.intermediate_tests.test`][r38d2153b], [`added: predictions.intermediate_tests.validity_justification`][r1b3cb590], [`added: predictions.intervention.agent`][r5f3886d9], [`added: predictions.intervention.dose`][rdbe88121], [`added: predictions.intervention.duration`][r23b67d0c], [`added: predictions.intervention.formulation`][r358f697e], [`added: predictions.intervention.intake`][r6716f1ca], [`added: predictions.intervention.measured_concentration`][r34c952c4], [`added: predictions.intervention.nominal_concentration`][r96933f80], [`added: predictions.intervention.regimen`][r68f400cb], [`added: predictions.intervention.route`][rb9e76e7f], [`added: predictions.intervention.systemic_exposure`][r8693417e], [`added: added.predictions.missing_data_plan`][r61d11019], [`added: added.predictions.population`][r198e2efa], [`added: added.predictions.predictive_uncertainty`][r640a84a3], [`added: added.predictions.relational_prediction`][r16d3ff20], [`added: predictions.summary_measure.contrast`][r322565b7], [`added: predictions.summary_measure.scale`][r0389b98b], [`added: predictions.system.age_at_start`][r4ac4a998], [`added: predictions.system.assessment_age`][rbe3b125f], [`added: predictions.system.environment`][r0d8d5bc9], [`added: predictions.system.kind`][r817d70ce], [`added: predictions.system.sex`][r97e8ee3a], [`added: predictions.system.spatial_scale`][r2894bec7], [`added: predictions.system.strain_or_line`][rbe906830], [`added: predictions.system.taxon`][rc2db5ad3], [`added: predictions.system.temporal_scale`][rdeea4577], [`added: added.predictions.threshold`][r6c6a5998], [`added: profile.biomarker.role`][r5aaffc96], [`added: profile.biomarker.validation`][refac0341], [`added: profile.combination.components`][r95742a05], [`added: profile.combination.effect`][r95fa86ec], [`added: profile.combination.reference_model`][r757f9ce2], [`added: profile.dose_response.range`][r4cec09ab], [`added: profile.dose_response.shape`][r960167d0], [`added: profile.dose_response.x_axis`][r9a5dc3ce], [`added: added.profile.function_process`][r2b5e425b], [`added: added.profile.transfer_scope`][r83bbb45e], [`added: added.provenance.author_type`][r4759b59c], [`added: added.provenance.foreknowledge`][rdda09d9c], [`added: added.provenance.generation_heuristic`][r0bcbf4cb], [`added: added.provenance.model`][r00d2da8d], [`added: added.provenance.origin_method`][rd82997b1], [`added: added.provenance.registration`][r770f2637], [`added: added.provenance.transformation`][r626594f9], [`added: added.provenance.translation`][r9b53bbc9].

<a id="contract-38958b21dd21eda0"></a>

## Field `wrapper:added/note`

Meaning: Additional explanation required by the selected other, partial or no form; it remains tied to this record.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [wrapper-form:43c2ef07bfe2d0b0](serialized-types.md#contract-cba67b857b196338), [wrapper-form:69ea43222dfeea62](serialized-types.md#contract-bb116f96ecad4920), [wrapper-form:dc79063ac4e6a340](serialized-types.md#contract-58d36c9063368ff0), [wrapper-form:de96428d4c58a555](serialized-types.md#contract-b9c33d63c459e0ca).
- Using fields: [`core.atoms.claim_type`][r6cc5a0bb], [`added: evidence.lines.endpoint_kind`][r0b84bc23], [`added: lines.intervention.route`][r93a7df0a], [`added: added.predictions.control_type`][re43736ee], [`added: added.predictions.endpoint_kind`][r54f0d370], [`added: predictions.intervention.route`][rb9e76e7f].

<a id="contract-3ad4d8e49bbf8b9e"></a>

## Field `wrapper:added/paraphrase`

Meaning: Explicit true marker that the added value is a restatement rather than a literal quotation; basis_quote gives the supporting passage.

Representation: Use Form 1.
- Form 1: const true.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [wrapper-form:001fdbf3be4c147e](serialized-types.md#contract-ec778b7b3047c1c4), [wrapper-form:23f9e16109d5f82b](serialized-types.md#contract-d8757858224fb90f), [wrapper-form:43c2ef07bfe2d0b0](serialized-types.md#contract-cba67b857b196338), [wrapper-form:47e711d67de6bd31](serialized-types.md#contract-a0cf285ea7f32eb8), [wrapper-form:56a072938ba8d031](serialized-types.md#contract-424a7779ab7a6745), [wrapper-form:56bb6a3066681809](serialized-types.md#contract-392d5d9cb115120d), [wrapper-form:b28002b9755f367d](serialized-types.md#contract-e380c557a6a00f8d), [wrapper-form:bf5024e74d84c9d7](serialized-types.md#contract-059e742506e23fe2), [wrapper-form:d25156d74de0b671](serialized-types.md#contract-8b139bd158b8a0e4), [wrapper-form:dc79063ac4e6a340](serialized-types.md#contract-58d36c9063368ff0).
- Using fields: [`predictions.known_result_ref`][rfb3cd935], [`added: added.appendix.limitations`][r6c721a51], [`added: added.appendix.rationale`][rcbb9552b], [`added: added.appendix.source_extensions`][r2892ea3e], [`added: core.assumptions.assessment`][r8887ee5b], [`added: core.assumptions.text`][r4b146f81], [`added: core.atoms.context_override`][r5f51b6e2], [`added: core.atoms.operator`][rfebcacea], [`added: core.atoms.scope`][r83900c62], [`added: core.atoms.statement`][rac25214c], [`added: added.core.context`][rcceabc31], [`added: added.core.explanandum`][ra9042046], [`added: added.core.falsification_condition`][r78905205], [`added: added.core.kind`][r8876245e], [`added: added.core.scope`][r20f45f69], [`added: added.core.statement`][rc48a29c5], [`added: evidence.lines.agent_type`][r598744b1], [`added: evidence.lines.confidence_interval`][rd6effd0c], [`added: evidence.lines.direction`][rebef7f3d], [`added: evidence.lines.endpoint_kind`][r0b84bc23], [`added: evidence.lines.evidence_type`][rdba7d898], [`added: lines.intervention.agent`][r904ce700], [`added: lines.intervention.dose`][r7f9b8f4b], [`added: lines.intervention.duration`][rb375d9a3], [`added: lines.intervention.formulation`][r50d5aed1], [`added: lines.intervention.intake`][r758ef22f], [`added: lines.intervention.measured_concentration`][rf2fada1b], [`added: lines.intervention.nominal_concentration`][r502f7cf8], [`added: lines.intervention.regimen`][rf0ab970d], [`added: lines.intervention.route`][r93a7df0a], [`added: lines.intervention.systemic_exposure`][ra3f19edf], [`added: evidence.lines.items`][re8d4e327], [`added: evidence.lines.knowledge_level`][rcaaa6a5a], [`added: evidence.lines.result_estimate`][r95e28fb4], [`added: evidence.lines.retraction_status`][r6ad26fad], [`added: evidence.lines.statistical_procedure`][r53351de2], [`added: evidence.lines.strength`][r9a4a86b0], [`added: evidence.lines.study_system`][r0a395ef5], [`added: evidence.lines.study_type`][r9d364ab5], [`added: lines.system.age_at_start`][r59f3653e], [`added: lines.system.assessment_age`][rb42288d2], [`added: lines.system.environment`][r063ca88d], [`added: lines.system.kind`][r49add4c8], [`added: lines.system.sex`][r65144d26], [`added: lines.system.spatial_scale`][rdb4c3c92], [`added: lines.system.strain_or_line`][reb60823a], [`added: lines.system.taxon`][r88ae8309], [`added: lines.system.temporal_scale`][r11e8ee2e], [`added: evidence.references.citation_relation`][r62650a8b], [`added: mechanism.entities.label`][ra21b760c], [`added: mechanism.steps.context`][re52f0934], [`added: mechanism.steps.evidence_type`][rbab4aaf1], [`added: mechanism.steps.relation`][re70b2f3d], [`added: mechanism.steps.sign`][re5da7d1d], [`added: added.mechanism.summary`][rb88e3ba9], [`added: added.predictions.age_window`][r80e22b0a], [`added: added.predictions.also_expected_under`][r64acc83d], [`added: added.predictions.comparator`][re38efd33], [`added: added.predictions.control_quality`][r6df217f2], [`added: added.predictions.control_reference`][rf3a2c1c3], [`added: added.predictions.derives_from_atom_refs`][r434fabbb], [`added: added.predictions.direction`][r87f06b61], [`added: added.predictions.endpoint`][rb54d9ae4], [`added: added.predictions.endpoint_kind`][r54f0d370], [`added: added.predictions.endpoint_orientation`][rb0949681], [`added: added.predictions.epistemic_status`][rc16d44b8], [`added: added.predictions.equivalence_bounds`][r74d5828f], [`added: added.predictions.experimental_unit`][r42abe999], [`added: added.predictions.form`][r1a5af6f1], [`added: added.predictions.horizon`][r797ce0a7], [`added: predictions.intercurrent_events.event`][rde215dd5], [`added: predictions.intercurrent_events.justification`][r62092b9e], [`added: predictions.intercurrent_events.strategy`][r630ddc93], [`added: predictions.intermediate_tests.h0`][r7866a7ea], [`added: predictions.intermediate_tests.h1`][r5a371021], [`added: predictions.intermediate_tests.observable`][r8d11ee42], [`added: predictions.intermediate_tests.test`][r38d2153b], [`added: predictions.intermediate_tests.validity_justification`][r1b3cb590], [`added: predictions.intervention.agent`][r5f3886d9], [`added: predictions.intervention.dose`][rdbe88121], [`added: predictions.intervention.duration`][r23b67d0c], [`added: predictions.intervention.formulation`][r358f697e], [`added: predictions.intervention.intake`][r6716f1ca], [`added: predictions.intervention.measured_concentration`][r34c952c4], [`added: predictions.intervention.nominal_concentration`][r96933f80], [`added: predictions.intervention.regimen`][r68f400cb], [`added: predictions.intervention.route`][rb9e76e7f], [`added: predictions.intervention.systemic_exposure`][r8693417e], [`added: added.predictions.missing_data_plan`][r61d11019], [`added: added.predictions.population`][r198e2efa], [`added: added.predictions.predictive_uncertainty`][r640a84a3], [`added: added.predictions.relational_prediction`][r16d3ff20], [`added: predictions.summary_measure.contrast`][r322565b7], [`added: predictions.summary_measure.scale`][r0389b98b], [`added: predictions.system.age_at_start`][r4ac4a998], [`added: predictions.system.assessment_age`][rbe3b125f], [`added: predictions.system.environment`][r0d8d5bc9], [`added: predictions.system.kind`][r817d70ce], [`added: predictions.system.sex`][r97e8ee3a], [`added: predictions.system.spatial_scale`][r2894bec7], [`added: predictions.system.strain_or_line`][rbe906830], [`added: predictions.system.taxon`][rc2db5ad3], [`added: predictions.system.temporal_scale`][rdeea4577], [`added: added.predictions.threshold`][r6c6a5998], [`added: profile.biomarker.role`][r5aaffc96], [`added: profile.biomarker.validation`][refac0341], [`added: profile.combination.components`][r95742a05], [`added: profile.combination.effect`][r95fa86ec], [`added: profile.combination.reference_model`][r757f9ce2], [`added: profile.dose_response.range`][r4cec09ab], [`added: profile.dose_response.shape`][r960167d0], [`added: profile.dose_response.x_axis`][r9a5dc3ce], [`added: added.profile.function_process`][r2b5e425b], [`added: added.profile.transfer_scope`][r83bbb45e], [`added: added.provenance.author_type`][r4759b59c], [`added: added.provenance.foreknowledge`][rdda09d9c], [`added: added.provenance.generation_heuristic`][r0bcbf4cb], [`added: added.provenance.model`][r00d2da8d], [`added: added.provenance.origin_method`][rd82997b1], [`added: added.provenance.registration`][r770f2637], [`added: added.provenance.transformation`][r626594f9], [`added: added.provenance.translation`][r9b53bbc9].

<a id="contract-26841924b46f6fb1"></a>

## Field `wrapper:added/src`

Meaning: Card-local key of the added.sources record that supplies this added value.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 2, Form 3].
- Form 2: type "string"; minLength `1`; pattern `"\\S"`.
- Form 3: type "null".

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [wrapper-form:001fdbf3be4c147e](serialized-types.md#contract-ec778b7b3047c1c4), [wrapper-form:23f9e16109d5f82b](serialized-types.md#contract-d8757858224fb90f), [wrapper-form:43c2ef07bfe2d0b0](serialized-types.md#contract-cba67b857b196338), [wrapper-form:47e711d67de6bd31](serialized-types.md#contract-a0cf285ea7f32eb8), [wrapper-form:56a072938ba8d031](serialized-types.md#contract-424a7779ab7a6745), [wrapper-form:56bb6a3066681809](serialized-types.md#contract-392d5d9cb115120d), [wrapper-form:5c4657a73c8dfd2f](serialized-types.md#contract-99e41c30d946f032), [wrapper-form:6131b996f6ef47e4](serialized-types.md#contract-7e18ad0315a5bda5), [wrapper-form:69ea43222dfeea62](serialized-types.md#contract-bb116f96ecad4920), [wrapper-form:7ab757ead55f849a](serialized-types.md#contract-fedc4f02b2eebe58), [wrapper-form:8b5753f65c122c20](serialized-types.md#contract-f0cc6fb5733b2627), [wrapper-form:9b237cd3864b7977](serialized-types.md#contract-fbd1f31b11b877af), [wrapper-form:ac7bc778970f38be](serialized-types.md#contract-d7eebf56e07dc638), [wrapper-form:b28002b9755f367d](serialized-types.md#contract-e380c557a6a00f8d), [wrapper-form:bf5024e74d84c9d7](serialized-types.md#contract-059e742506e23fe2), [wrapper-form:d25156d74de0b671](serialized-types.md#contract-8b139bd158b8a0e4), [wrapper-form:dc79063ac4e6a340](serialized-types.md#contract-58d36c9063368ff0), [wrapper-form:de96428d4c58a555](serialized-types.md#contract-b9c33d63c459e0ca).
- Using fields: [`core.atoms.claim_type`][r6cc5a0bb], [`core.atoms.modality`][r36bad89b], [`core.atoms.role`][r0fff25f4], [`predictions.id`][ree9f2378], [`predictions.known_result_ref`][rfb3cd935], [`added: added.appendix.experiment_plan`][r551924ae], [`added: added.appendix.limitations`][r6c721a51], [`added: added.appendix.rationale`][rcbb9552b], [`added: added.appendix.source_extensions`][r2892ea3e], [`added: added.core.alternative_explanations`][r4eb1a5db], [`added: core.assumptions.assessment`][r8887ee5b], [`added: core.assumptions.fundamental`][r60814368], [`added: core.assumptions.id`][rb3e3cec0], [`added: core.assumptions.text`][r4b146f81], [`added: core.atoms.context_override`][r5f51b6e2], [`added: core.atoms.contradicts`][r772f7a6f], [`added: core.atoms.id`][ra663a581], [`added: core.atoms.operator`][rfebcacea], [`added: core.atoms.parent_ref`][rf4c2f8a0], [`added: core.atoms.requires`][r276f3ad8], [`added: core.atoms.scope`][r83900c62], [`added: core.atoms.statement`][rac25214c], [`added: core.atoms.triple`][rb0abbf72], [`added: added.core.base_rate`][r0993bc7b], [`added: added.core.context`][rcceabc31], [`added: added.core.explains`][r7ebfb159], [`added: added.core.explanandum`][ra9042046], [`added: added.core.falsification_condition`][r78905205], [`added: added.core.first_proposed`][r894a8c1e], [`added: added.core.kind`][r8876245e], [`added: added.core.names`][r57182733], [`added: added.core.novelty_assessment`][r19f5128c], [`added: added.core.opens`][r81fba494], [`added: added.core.potential_benefit`][r4a2a843d], [`added: added.core.reinterprets`][r6d7aba3e], [`added: added.core.scope`][r20f45f69], [`added: added.core.statement`][rc48a29c5], [`added: added.core.testability`][r9a3069aa], [`added: added.core.uncertainties`][rce21d76a], [`added: evidence.lines.agent_type`][r598744b1], [`added: evidence.lines.argument_kind`][r67ae9b66], [`added: evidence.lines.confidence_interval`][rd6effd0c], [`added: evidence.lines.data_availability`][rd183da1e], [`added: evidence.lines.direction`][rebef7f3d], [`added: evidence.lines.endpoint_kind`][r0b84bc23], [`added: evidence.lines.evidence_type`][rdba7d898], [`added: evidence.lines.human_proximity`][ra9474fba], [`added: evidence.lines.hypothesis_flag`][rc51d7008], [`added: evidence.lines.id`][rc41f5158], [`added: evidence.lines.independence_group`][rf73fa9e2], [`added: evidence.lines.indirectness`][r11110f67], [`added: lines.intervention.agent`][r904ce700], [`added: lines.intervention.dose`][r7f9b8f4b], [`added: lines.intervention.duration`][rb375d9a3], [`added: lines.intervention.formulation`][r50d5aed1], [`added: lines.intervention.intake`][r758ef22f], [`added: lines.intervention.measured_concentration`][rf2fada1b], [`added: lines.intervention.nominal_concentration`][r502f7cf8], [`added: lines.intervention.regimen`][rf0ab970d], [`added: lines.intervention.route`][r93a7df0a], [`added: lines.intervention.systemic_exposure`][ra3f19edf], [`added: evidence.lines.items`][re8d4e327], [`added: evidence.lines.knowledge_level`][rcaaa6a5a], [`added: evidence.lines.multi_site_program`][r98bb9e81], [`added: evidence.lines.negated_flag`][rbc528cdc], [`added: evidence.lines.quote`][r227ae4fd], [`added: evidence.lines.quote_withheld`][rd742dbcc], [`added: evidence.lines.replication`][rcb879aca], [`added: evidence.lines.result_estimate`][r95e28fb4], [`added: evidence.lines.retraction_status`][r6ad26fad], [`added: evidence.lines.risk_of_bias`][rb309f8a1], [`added: evidence.lines.sample`][r2b3287f6], [`added: evidence.lines.sample_size`][r28b7a1bc], [`added: evidence.lines.statistical_procedure`][r53351de2], [`added: evidence.lines.strength`][r9a4a86b0], [`added: evidence.lines.study_system`][r0a395ef5], [`added: evidence.lines.study_type`][r9d364ab5], [`added: lines.system.age_at_start`][r59f3653e], [`added: lines.system.assessment_age`][rb42288d2], [`added: lines.system.environment`][r063ca88d], [`added: lines.system.kind`][r49add4c8], [`added: lines.system.sex`][r65144d26], [`added: lines.system.site`][racb935b4], [`added: lines.system.spatial_scale`][rdb4c3c92], [`added: lines.system.strain_or_line`][reb60823a], [`added: lines.system.taxon`][r88ae8309], [`added: lines.system.taxon_id`][rc30a4144], [`added: lines.system.temporal_scale`][r11e8ee2e], [`added: evidence.lines.target_ref`][rb7090d21], [`added: evidence.references.access_context`][r9e4ebd94], [`added: evidence.references.citation_relation`][r62650a8b], [`added: evidence.references.funding_coi`][r020a59da], [`added: evidence.references.identifier`][r2e603ce1], [`added: added.evidence.selection_record`][r393b06fb], [`added: added.mechanism.black_box`][r503758b6], [`added: mechanism.entities.id`][rd664e4ce], [`added: mechanism.entities.label`][ra21b760c], [`added: added.mechanism.molecular_targets`][re12de5a4], [`added: mechanism.steps.context`][re52f0934], [`added: mechanism.steps.evidence_refs`][r119d3a62], [`added: mechanism.steps.evidence_type`][rbab4aaf1], [`added: mechanism.steps.id`][raea12432], [`added: mechanism.steps.object_ref`][r25515d0f], [`added: mechanism.steps.relation`][re70b2f3d], [`added: mechanism.steps.sign`][re5da7d1d], [`added: mechanism.steps.subject_ref`][rb47ca6f9], [`added: added.mechanism.summary`][rb88e3ba9], [`added: added.predictions.age_window`][r80e22b0a], [`added: added.predictions.also_expected_under`][r64acc83d], [`added: added.predictions.comparator`][re38efd33], [`added: added.predictions.control_quality`][r6df217f2], [`added: added.predictions.control_reference`][rf3a2c1c3], [`added: added.predictions.control_type`][re43736ee], [`added: added.predictions.derives_from_atom_refs`][r434fabbb], [`added: added.predictions.direction`][r87f06b61], [`added: added.predictions.discrimination`][r8450cbdf], [`added: added.predictions.effect_modifiers`][r0426aa2c], [`added: added.predictions.endpoint`][rb54d9ae4], [`added: added.predictions.endpoint_kind`][r54f0d370], [`added: added.predictions.endpoint_orientation`][rb0949681], [`added: added.predictions.epistemic_status`][rc16d44b8], [`added: added.predictions.equivalence_bounds`][r74d5828f], [`added: added.predictions.existing_data_tests`][r2d497ae5], [`added: added.predictions.experimental_unit`][r42abe999], [`added: added.predictions.form`][r1a5af6f1], [`added: added.predictions.horizon`][r797ce0a7], [`added: predictions.intercurrent_events.event`][rde215dd5], [`added: predictions.intercurrent_events.justification`][r62092b9e], [`added: predictions.intercurrent_events.strategy`][r630ddc93], [`added: predictions.intermediate_tests.h0`][r7866a7ea], [`added: predictions.intermediate_tests.h1`][r5a371021], [`added: predictions.intermediate_tests.observable`][r8d11ee42], [`added: predictions.intermediate_tests.status`][r00704707], [`added: predictions.intermediate_tests.test`][r38d2153b], [`added: predictions.intermediate_tests.validity_justification`][r1b3cb590], [`added: predictions.intervention.agent`][r5f3886d9], [`added: predictions.intervention.dose`][rdbe88121], [`added: predictions.intervention.duration`][r23b67d0c], [`added: predictions.intervention.formulation`][r358f697e], [`added: predictions.intervention.intake`][r6716f1ca], [`added: predictions.intervention.measured_concentration`][r34c952c4], [`added: predictions.intervention.nominal_concentration`][r96933f80], [`added: predictions.intervention.regimen`][r68f400cb], [`added: predictions.intervention.route`][rb9e76e7f], [`added: predictions.intervention.systemic_exposure`][r8693417e], [`added: added.predictions.missing_data_plan`][r61d11019], [`added: added.predictions.population`][r198e2efa], [`added: added.predictions.predictive_uncertainty`][r640a84a3], [`added: added.predictions.relational_prediction`][r16d3ff20], [`added: added.predictions.resolution`][rfe9875aa], [`added: added.predictions.role`][r40b0dac4], [`added: predictions.summary_measure.contrast`][r322565b7], [`added: predictions.summary_measure.scale`][r0389b98b], [`added: predictions.system.age_at_start`][r4ac4a998], [`added: predictions.system.assessment_age`][rbe3b125f], [`added: predictions.system.environment`][r0d8d5bc9], [`added: predictions.system.kind`][r817d70ce], [`added: predictions.system.sex`][r97e8ee3a], [`added: predictions.system.site`][r3b5e078a], [`added: predictions.system.spatial_scale`][r2894bec7], [`added: predictions.system.strain_or_line`][rbe906830], [`added: predictions.system.taxon`][rc2db5ad3], [`added: predictions.system.taxon_id`][re6eb6225], [`added: predictions.system.temporal_scale`][rdeea4577], [`added: added.predictions.test_cost`][r130036cb], [`added: added.predictions.test_plan_ref`][re4c07c53], [`added: added.predictions.threshold`][r6c6a5998], [`added: added.profile.aging_hallmarks`][r07491351], [`added: profile.biomarker.role`][r5aaffc96], [`added: profile.biomarker.validation`][refac0341], [`added: profile.combination.components`][r95742a05], [`added: profile.combination.effect`][r95fa86ec], [`added: profile.combination.reference_model`][r757f9ce2], [`added: profile.dose_response.endpoint_ref`][ra0bb9343], [`added: profile.dose_response.range`][r4cec09ab], [`added: profile.dose_response.shape`][r960167d0], [`added: profile.dose_response.x_axis`][r9a5dc3ce], [`added: added.profile.function_process`][r2b5e425b], [`added: added.profile.harm`][r67bc5046], [`added: added.profile.human_testability`][re37a6964], [`added: added.profile.transfer_scope`][r83bbb45e], [`added: added.provenance.author_type`][r4759b59c], [`added: added.provenance.claim_author`][r9302ccef], [`added: added.provenance.claim_author_coi`][rea6f96b6], [`added: added.provenance.contributions`][r34206ea9], [`added: added.provenance.field_sources`][r1d4aaea1], [`added: added.provenance.foreknowledge`][rdda09d9c], [`added: added.provenance.generation_heuristic`][r0bcbf4cb], [`added: added.provenance.heuristic_principle`][r9b91d427], [`added: added.provenance.inspiration_refs`][r3240137a], [`added: added.provenance.licence`][rad856826], [`added: added.provenance.model`][r00d2da8d], [`added: added.provenance.origin_method`][rd82997b1], [`added: added.provenance.original_artifact`][r2019a6e0], [`added: added.provenance.parent_refs`][r811a1548], [`added: added.provenance.registration`][r770f2637], [`added: added.provenance.transformation`][r626594f9], [`added: added.provenance.translation`][r9b53bbc9].

<a id="contract-2ef5cabef67cb31a"></a>

## Field `wrapper:added/term`

Meaning: Closed-vocabulary designation for the source value, using the pinned vocabulary and its slot.

Representation: Use Form 1 or Form 2.
- Form 1: enum ["diet","drinking_water","oral","intraperitoneal","subcutaneous","intravenous","intramuscular","topical","inhalation","in_culture_medium","environmental_release","genetic","not_stated","other"].
- Form 2: enum ["lifespan","mortality","function","disease","biomarker","physiological","molecular","behaviour","adverse_event","other"].

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [wrapper-form:43c2ef07bfe2d0b0](serialized-types.md#contract-cba67b857b196338), [wrapper-form:dc79063ac4e6a340](serialized-types.md#contract-58d36c9063368ff0).
- Using fields: [`added: evidence.lines.endpoint_kind`][r0b84bc23], [`added: lines.intervention.route`][r93a7df0a], [`added: added.predictions.endpoint_kind`][r54f0d370], [`added: predictions.intervention.route`][rb9e76e7f].

<a id="contract-87874679f35bc3c4"></a>

## Field `wrapper:added/value`

Meaning: Value of the named logical field in its declared representation; source-literal wording and explicit paraphrase rules are preserved.

Representation: The logical value representation is stated by the linked using field. Its selected field and format determine the value type; forms from another logical field are not interchangeable.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [wrapper-form:001fdbf3be4c147e](serialized-types.md#contract-ec778b7b3047c1c4), [wrapper-form:23f9e16109d5f82b](serialized-types.md#contract-d8757858224fb90f), [wrapper-form:43c2ef07bfe2d0b0](serialized-types.md#contract-cba67b857b196338), [wrapper-form:47e711d67de6bd31](serialized-types.md#contract-a0cf285ea7f32eb8), [wrapper-form:56a072938ba8d031](serialized-types.md#contract-424a7779ab7a6745), [wrapper-form:56bb6a3066681809](serialized-types.md#contract-392d5d9cb115120d), [wrapper-form:5c4657a73c8dfd2f](serialized-types.md#contract-99e41c30d946f032), [wrapper-form:6131b996f6ef47e4](serialized-types.md#contract-7e18ad0315a5bda5), [wrapper-form:69ea43222dfeea62](serialized-types.md#contract-bb116f96ecad4920), [wrapper-form:7ab757ead55f849a](serialized-types.md#contract-fedc4f02b2eebe58), [wrapper-form:8b5753f65c122c20](serialized-types.md#contract-f0cc6fb5733b2627), [wrapper-form:9b237cd3864b7977](serialized-types.md#contract-fbd1f31b11b877af), [wrapper-form:ac7bc778970f38be](serialized-types.md#contract-d7eebf56e07dc638), [wrapper-form:b28002b9755f367d](serialized-types.md#contract-e380c557a6a00f8d), [wrapper-form:bf5024e74d84c9d7](serialized-types.md#contract-059e742506e23fe2), [wrapper-form:d25156d74de0b671](serialized-types.md#contract-8b139bd158b8a0e4), [wrapper-form:dc79063ac4e6a340](serialized-types.md#contract-58d36c9063368ff0), [wrapper-form:de96428d4c58a555](serialized-types.md#contract-b9c33d63c459e0ca).
- Using fields: [`core.atoms.claim_type`][r6cc5a0bb], [`core.atoms.modality`][r36bad89b], [`core.atoms.role`][r0fff25f4], [`predictions.id`][ree9f2378], [`predictions.known_result_ref`][rfb3cd935], [`added: added.appendix.experiment_plan`][r551924ae], [`added: added.appendix.limitations`][r6c721a51], [`added: added.appendix.rationale`][rcbb9552b], [`added: added.appendix.source_extensions`][r2892ea3e], [`added: added.core.alternative_explanations`][r4eb1a5db], [`added: core.assumptions.assessment`][r8887ee5b], [`added: core.assumptions.fundamental`][r60814368], [`added: core.assumptions.id`][rb3e3cec0], [`added: core.assumptions.text`][r4b146f81], [`added: core.atoms.context_override`][r5f51b6e2], [`added: core.atoms.contradicts`][r772f7a6f], [`added: core.atoms.id`][ra663a581], [`added: core.atoms.operator`][rfebcacea], [`added: core.atoms.parent_ref`][rf4c2f8a0], [`added: core.atoms.requires`][r276f3ad8], [`added: core.atoms.scope`][r83900c62], [`added: core.atoms.statement`][rac25214c], [`added: core.atoms.triple`][rb0abbf72], [`added: added.core.base_rate`][r0993bc7b], [`added: added.core.context`][rcceabc31], [`added: added.core.explains`][r7ebfb159], [`added: added.core.explanandum`][ra9042046], [`added: added.core.falsification_condition`][r78905205], [`added: added.core.first_proposed`][r894a8c1e], [`added: added.core.kind`][r8876245e], [`added: added.core.names`][r57182733], [`added: added.core.novelty_assessment`][r19f5128c], [`added: added.core.opens`][r81fba494], [`added: added.core.potential_benefit`][r4a2a843d], [`added: added.core.reinterprets`][r6d7aba3e], [`added: added.core.scope`][r20f45f69], [`added: added.core.statement`][rc48a29c5], [`added: added.core.testability`][r9a3069aa], [`added: added.core.uncertainties`][rce21d76a], [`added: evidence.lines.agent_type`][r598744b1], [`added: evidence.lines.argument_kind`][r67ae9b66], [`added: evidence.lines.confidence_interval`][rd6effd0c], [`added: evidence.lines.data_availability`][rd183da1e], [`added: evidence.lines.direction`][rebef7f3d], [`added: evidence.lines.endpoint_kind`][r0b84bc23], [`added: evidence.lines.evidence_type`][rdba7d898], [`added: evidence.lines.human_proximity`][ra9474fba], [`added: evidence.lines.hypothesis_flag`][rc51d7008], [`added: evidence.lines.id`][rc41f5158], [`added: evidence.lines.independence_group`][rf73fa9e2], [`added: evidence.lines.indirectness`][r11110f67], [`added: lines.intervention.agent`][r904ce700], [`added: lines.intervention.dose`][r7f9b8f4b], [`added: lines.intervention.duration`][rb375d9a3], [`added: lines.intervention.formulation`][r50d5aed1], [`added: lines.intervention.intake`][r758ef22f], [`added: lines.intervention.measured_concentration`][rf2fada1b], [`added: lines.intervention.nominal_concentration`][r502f7cf8], [`added: lines.intervention.regimen`][rf0ab970d], [`added: lines.intervention.route`][r93a7df0a], [`added: lines.intervention.systemic_exposure`][ra3f19edf], [`added: evidence.lines.items`][re8d4e327], [`added: evidence.lines.knowledge_level`][rcaaa6a5a], [`added: evidence.lines.multi_site_program`][r98bb9e81], [`added: evidence.lines.negated_flag`][rbc528cdc], [`added: evidence.lines.quote`][r227ae4fd], [`added: evidence.lines.quote_withheld`][rd742dbcc], [`added: evidence.lines.replication`][rcb879aca], [`added: evidence.lines.result_estimate`][r95e28fb4], [`added: evidence.lines.retraction_status`][r6ad26fad], [`added: evidence.lines.risk_of_bias`][rb309f8a1], [`added: evidence.lines.sample`][r2b3287f6], [`added: evidence.lines.sample_size`][r28b7a1bc], [`added: evidence.lines.statistical_procedure`][r53351de2], [`added: evidence.lines.strength`][r9a4a86b0], [`added: evidence.lines.study_system`][r0a395ef5], [`added: evidence.lines.study_type`][r9d364ab5], [`added: lines.system.age_at_start`][r59f3653e], [`added: lines.system.assessment_age`][rb42288d2], [`added: lines.system.environment`][r063ca88d], [`added: lines.system.kind`][r49add4c8], [`added: lines.system.sex`][r65144d26], [`added: lines.system.site`][racb935b4], [`added: lines.system.spatial_scale`][rdb4c3c92], [`added: lines.system.strain_or_line`][reb60823a], [`added: lines.system.taxon`][r88ae8309], [`added: lines.system.taxon_id`][rc30a4144], [`added: lines.system.temporal_scale`][r11e8ee2e], [`added: evidence.lines.target_ref`][rb7090d21], [`added: evidence.references.access_context`][r9e4ebd94], [`added: evidence.references.citation_relation`][r62650a8b], [`added: evidence.references.funding_coi`][r020a59da], [`added: evidence.references.identifier`][r2e603ce1], [`added: added.evidence.selection_record`][r393b06fb], [`added: added.mechanism.black_box`][r503758b6], [`added: mechanism.entities.id`][rd664e4ce], [`added: mechanism.entities.label`][ra21b760c], [`added: added.mechanism.molecular_targets`][re12de5a4], [`added: mechanism.steps.context`][re52f0934], [`added: mechanism.steps.evidence_refs`][r119d3a62], [`added: mechanism.steps.evidence_type`][rbab4aaf1], [`added: mechanism.steps.id`][raea12432], [`added: mechanism.steps.object_ref`][r25515d0f], [`added: mechanism.steps.relation`][re70b2f3d], [`added: mechanism.steps.sign`][re5da7d1d], [`added: mechanism.steps.subject_ref`][rb47ca6f9], [`added: added.mechanism.summary`][rb88e3ba9], [`added: added.predictions.age_window`][r80e22b0a], [`added: added.predictions.also_expected_under`][r64acc83d], [`added: added.predictions.comparator`][re38efd33], [`added: added.predictions.control_quality`][r6df217f2], [`added: added.predictions.control_reference`][rf3a2c1c3], [`added: added.predictions.control_type`][re43736ee], [`added: added.predictions.derives_from_atom_refs`][r434fabbb], [`added: added.predictions.direction`][r87f06b61], [`added: added.predictions.discrimination`][r8450cbdf], [`added: added.predictions.effect_modifiers`][r0426aa2c], [`added: added.predictions.endpoint`][rb54d9ae4], [`added: added.predictions.endpoint_kind`][r54f0d370], [`added: added.predictions.endpoint_orientation`][rb0949681], [`added: added.predictions.epistemic_status`][rc16d44b8], [`added: added.predictions.equivalence_bounds`][r74d5828f], [`added: added.predictions.existing_data_tests`][r2d497ae5], [`added: added.predictions.experimental_unit`][r42abe999], [`added: added.predictions.form`][r1a5af6f1], [`added: added.predictions.horizon`][r797ce0a7], [`added: predictions.intercurrent_events.event`][rde215dd5], [`added: predictions.intercurrent_events.justification`][r62092b9e], [`added: predictions.intercurrent_events.strategy`][r630ddc93], [`added: predictions.intermediate_tests.h0`][r7866a7ea], [`added: predictions.intermediate_tests.h1`][r5a371021], [`added: predictions.intermediate_tests.observable`][r8d11ee42], [`added: predictions.intermediate_tests.status`][r00704707], [`added: predictions.intermediate_tests.test`][r38d2153b], [`added: predictions.intermediate_tests.validity_justification`][r1b3cb590], [`added: predictions.intervention.agent`][r5f3886d9], [`added: predictions.intervention.dose`][rdbe88121], [`added: predictions.intervention.duration`][r23b67d0c], [`added: predictions.intervention.formulation`][r358f697e], [`added: predictions.intervention.intake`][r6716f1ca], [`added: predictions.intervention.measured_concentration`][r34c952c4], [`added: predictions.intervention.nominal_concentration`][r96933f80], [`added: predictions.intervention.regimen`][r68f400cb], [`added: predictions.intervention.route`][rb9e76e7f], [`added: predictions.intervention.systemic_exposure`][r8693417e], [`added: added.predictions.missing_data_plan`][r61d11019], [`added: added.predictions.population`][r198e2efa], [`added: added.predictions.predictive_uncertainty`][r640a84a3], [`added: added.predictions.relational_prediction`][r16d3ff20], [`added: added.predictions.resolution`][rfe9875aa], [`added: added.predictions.role`][r40b0dac4], [`added: predictions.summary_measure.contrast`][r322565b7], [`added: predictions.summary_measure.scale`][r0389b98b], [`added: predictions.system.age_at_start`][r4ac4a998], [`added: predictions.system.assessment_age`][rbe3b125f], [`added: predictions.system.environment`][r0d8d5bc9], [`added: predictions.system.kind`][r817d70ce], [`added: predictions.system.sex`][r97e8ee3a], [`added: predictions.system.site`][r3b5e078a], [`added: predictions.system.spatial_scale`][r2894bec7], [`added: predictions.system.strain_or_line`][rbe906830], [`added: predictions.system.taxon`][rc2db5ad3], [`added: predictions.system.taxon_id`][re6eb6225], [`added: predictions.system.temporal_scale`][rdeea4577], [`added: added.predictions.test_cost`][r130036cb], [`added: added.predictions.test_plan_ref`][re4c07c53], [`added: added.predictions.threshold`][r6c6a5998], [`added: added.profile.aging_hallmarks`][r07491351], [`added: profile.biomarker.role`][r5aaffc96], [`added: profile.biomarker.validation`][refac0341], [`added: profile.combination.components`][r95742a05], [`added: profile.combination.effect`][r95fa86ec], [`added: profile.combination.reference_model`][r757f9ce2], [`added: profile.dose_response.endpoint_ref`][ra0bb9343], [`added: profile.dose_response.range`][r4cec09ab], [`added: profile.dose_response.shape`][r960167d0], [`added: profile.dose_response.x_axis`][r9a5dc3ce], [`added: added.profile.function_process`][r2b5e425b], [`added: added.profile.harm`][r67bc5046], [`added: added.profile.human_testability`][re37a6964], [`added: added.profile.transfer_scope`][r83bbb45e], [`added: added.provenance.author_type`][r4759b59c], [`added: added.provenance.claim_author`][r9302ccef], [`added: added.provenance.claim_author_coi`][rea6f96b6], [`added: added.provenance.contributions`][r34206ea9], [`added: added.provenance.field_sources`][r1d4aaea1], [`added: added.provenance.foreknowledge`][rdda09d9c], [`added: added.provenance.generation_heuristic`][r0bcbf4cb], [`added: added.provenance.heuristic_principle`][r9b91d427], [`added: added.provenance.inspiration_refs`][r3240137a], [`added: added.provenance.licence`][rad856826], [`added: added.provenance.model`][r00d2da8d], [`added: added.provenance.origin_method`][rd82997b1], [`added: added.provenance.original_artifact`][r2019a6e0], [`added: added.provenance.parent_refs`][r811a1548], [`added: added.provenance.registration`][r770f2637], [`added: added.provenance.transformation`][r626594f9], [`added: added.provenance.translation`][r9b53bbc9].

<a id="contract-c4c1ffca603a6096"></a>

## Field `wrapper:added:key/id`

Meaning: Identifier of that data/source identity; matching a key records shared identity rather than proving scientific independence.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [wrapper-form:ac7bc778970f38be](serialized-types.md#contract-d7eebf56e07dc638).
- Using fields: [`added: evidence.lines.independence_group`][rf73fa9e2].

<a id="contract-842317e64aa87317"></a>

## Field `wrapper:added:key/scheme`

Meaning: Namespace of the data/source identity used as the evidence independence-group key.

Representation: Use Form 1.
- Form 1: enum ["doi","pmid","pmcid","registry","accession"].

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [wrapper-form:ac7bc778970f38be](serialized-types.md#contract-d7eebf56e07dc638).
- Using fields: [`added: evidence.lines.independence_group`][rf73fa9e2].

<a id="contract-d099a07d850b6ad2"></a>

## Field `wrapper:author/locator`

Meaning: Address of the source passage or artifact portion used for this value.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [wrapper-form:4412522568cea366](serialized-types.md#contract-5a2d697748b112ac), [wrapper-form:96ac0c1dc61df172](serialized-types.md#contract-5663a3d864e58ea5), [wrapper-form:ce270c703814015c](serialized-types.md#contract-7e165fe1ce1c4e12).
- Using fields: [`predictions.id`][ree9f2378], [`predictions.known_result_ref`][rfb3cd935], [`author: author.appendix.experiment_plan`][r7795c9a9], [`author: author.appendix.limitations`][rfa749201], [`author: author.appendix.rationale`][r69693979], [`author: author.appendix.source_extensions`][r41bf32b7], [`author: author.core.alternative_explanations`][r18febd1a], [`author: core.assumptions.assessment`][r7e103fd0], [`author: core.assumptions.fundamental`][r929751d5], [`author: core.assumptions.id`][r46e3a951], [`author: core.assumptions.text`][rd02e1cf4], [`author: core.atoms.context_override`][r3710917d], [`author: core.atoms.id`][r77cbd77c], [`author: core.atoms.operator`][r755f0b43], [`author: core.atoms.parent_ref`][re745f683], [`author: core.atoms.statement`][raadb1377], [`author: author.core.base_rate`][r784cd024], [`author: author.core.context`][r5e16e159], [`author: author.core.explains`][r9060a7aa], [`author: author.core.explanandum`][r954e49e1], [`author: author.core.falsification_condition`][r030df871], [`author: author.core.first_proposed`][r6f31bebe], [`author: author.core.kind`][re915d380], [`author: author.core.names`][r190c2f46], [`author: author.core.novelty_assessment`][ra75c6ab2], [`author: author.core.opens`][r7c1796d5], [`author: author.core.potential_benefit`][r3d19b23d], [`author: author.core.reinterprets`][r7831cd2e], [`author: author.core.scope`][r7f13dabf], [`author: author.core.statement`][r22d3768c], [`author: author.core.testability`][r0d73818c], [`author: author.core.uncertainties`][r6be193ff], [`author: evidence.lines.agent_type`][r9ce94641], [`author: evidence.lines.confidence_interval`][r4f43adde], [`author: evidence.lines.direction`][r85df8bbd], [`author: evidence.lines.evidence_type`][ref928399], [`author: evidence.lines.hypothesis_flag`][r7d17c823], [`author: evidence.lines.id`][r1d06a002], [`author: lines.intervention.agent`][r657bb978], [`author: lines.intervention.dose`][r260bf677], [`author: lines.intervention.duration`][r405ba2d5], [`author: lines.intervention.formulation`][rbd7256e4], [`author: lines.intervention.intake`][r5fb43598], [`author: lines.intervention.measured_concentration`][rd426ca4a], [`author: lines.intervention.nominal_concentration`][rf67b203c], [`author: lines.intervention.regimen`][rdb5a308d], [`author: lines.intervention.route`][r60308c5a], [`author: lines.intervention.systemic_exposure`][r7bbc68d0], [`author: evidence.lines.items`][r723c5e5f], [`author: evidence.lines.knowledge_level`][r689ed239], [`author: evidence.lines.negated_flag`][rbf403e3b], [`author: evidence.lines.quote`][rae2f16b8], [`author: evidence.lines.replication`][rf52a2fd4], [`author: evidence.lines.result_estimate`][r38d36298], [`author: evidence.lines.retraction_status`][r656a4e91], [`author: evidence.lines.statistical_procedure`][ra75fcfce], [`author: evidence.lines.strength`][rae5a8ebd], [`author: evidence.lines.study_system`][r0392d92d], [`author: evidence.lines.study_type`][rd72c2226], [`author: lines.system.age_at_start`][rc0670a59], [`author: lines.system.assessment_age`][r75a0aa19], [`author: lines.system.environment`][ra9353767], [`author: lines.system.kind`][rb4d5c87f], [`author: lines.system.sex`][redf752f5], [`author: lines.system.site`][rdbbfb242], [`author: lines.system.spatial_scale`][r17f69ee5], [`author: lines.system.strain_or_line`][r236ff4af], [`author: lines.system.taxon`][r51b0135b], [`author: lines.system.temporal_scale`][rafcf02ec], [`author: evidence.lines.target_ref`][rc5018ecf], [`author: evidence.references.access_context`][ra3973029], [`author: evidence.references.citation_relation`][r638f991d], [`author: evidence.references.funding_coi`][r78eda25b], [`author: evidence.references.identifier`][r705e0ac1], [`author: author.mechanism.black_box`][re36266c2], [`author: mechanism.entities.id`][r18c0c91f], [`author: mechanism.entities.label`][rab45268b], [`author: author.mechanism.molecular_targets`][r4d161d65], [`author: mechanism.steps.context`][ra55d0f3d], [`author: mechanism.steps.evidence_refs`][rb53bfa94], [`author: mechanism.steps.evidence_type`][r2b6ede26], [`author: mechanism.steps.id`][rf2068261], [`author: mechanism.steps.object_ref`][rc50fffc5], [`author: mechanism.steps.relation`][r776aaf57], [`author: mechanism.steps.sign`][rf1e132f2], [`author: mechanism.steps.subject_ref`][rfd5d1f7a], [`author: author.mechanism.summary`][rfe491adb], [`author: author.predictions.age_window`][rfff80fc2], [`author: author.predictions.also_expected_under`][r855b1905], [`author: author.predictions.comparator`][r4c9368f8], [`author: author.predictions.control_quality`][rb78c7a21], [`author: author.predictions.control_reference`][r1297235f], [`author: author.predictions.derives_from_atom_refs`][r188ca2c1], [`author: author.predictions.direction`][r60c47100], [`author: author.predictions.effect_modifiers`][r3b309c3e], [`author: author.predictions.endpoint`][r8bef46a6], [`author: author.predictions.endpoint_kind`][r22402389], [`author: author.predictions.endpoint_orientation`][r46e3c7b3], [`author: author.predictions.epistemic_status`][r2f985989], [`author: author.predictions.equivalence_bounds`][r044f89e7], [`author: author.predictions.existing_data_tests`][re332662e], [`author: author.predictions.experimental_unit`][r8b78311c], [`author: author.predictions.form`][r97ae8784], [`author: author.predictions.horizon`][r1055a967], [`author: predictions.intercurrent_events.event`][r00c4b79c], [`author: predictions.intercurrent_events.justification`][r1f52d6fb], [`author: predictions.intercurrent_events.strategy`][rad2969d0], [`author: predictions.intermediate_tests.h0`][re4d74a04], [`author: predictions.intermediate_tests.h1`][r2041b7e6], [`author: predictions.intermediate_tests.observable`][r2cc25524], [`author: predictions.intermediate_tests.status`][r17797ef6], [`author: predictions.intermediate_tests.test`][r53adeeab], [`author: predictions.intermediate_tests.validity_justification`][ra163528f], [`author: predictions.intervention.agent`][r4ff23520], [`author: predictions.intervention.dose`][r06fb2411], [`author: predictions.intervention.duration`][r5aaa4385], [`author: predictions.intervention.formulation`][r4284eef5], [`author: predictions.intervention.intake`][r8083ea50], [`author: predictions.intervention.measured_concentration`][ree3ba5ec], [`author: predictions.intervention.nominal_concentration`][rb7737977], [`author: predictions.intervention.regimen`][r1d35ef5f], [`author: predictions.intervention.route`][r11bc43a7], [`author: predictions.intervention.systemic_exposure`][r9f885021], [`author: author.predictions.missing_data_plan`][r9b35da42], [`author: author.predictions.population`][red2ad0e7], [`author: author.predictions.predictive_uncertainty`][rb4eaefb9], [`author: author.predictions.relational_prediction`][r891ef2f0], [`author: author.predictions.resolution`][rff7573e1], [`author: author.predictions.role`][r083579f7], [`author: predictions.summary_measure.contrast`][r09c98238], [`author: predictions.summary_measure.scale`][r28af85a9], [`author: predictions.system.age_at_start`][r844f45e8], [`author: predictions.system.assessment_age`][r02952cf0], [`author: predictions.system.environment`][re9b46a83], [`author: predictions.system.kind`][ra0bb1325], [`author: predictions.system.sex`][r93122657], [`author: predictions.system.site`][r3a2ca2af], [`author: predictions.system.spatial_scale`][r3025d9ec], [`author: predictions.system.strain_or_line`][r5460c9ee], [`author: predictions.system.taxon`][r85c9bf1f], [`author: predictions.system.temporal_scale`][r1510ba37], [`author: author.predictions.test_cost`][r2044d483], [`author: author.predictions.test_plan_ref`][rb0a83226], [`author: author.predictions.threshold`][r91c05585], [`author: profile.biomarker.role`][r19255e84], [`author: profile.biomarker.validation`][r92d66c68], [`author: profile.combination.components`][r4f72dfdc], [`author: profile.combination.effect`][rf32302c6], [`author: profile.combination.reference_model`][r3659ba26], [`author: profile.dose_response.endpoint_ref`][r3fe5edd2], [`author: profile.dose_response.range`][r092d814a], [`author: profile.dose_response.shape`][ra193e83f], [`author: profile.dose_response.x_axis`][r5af7acb2], [`author: author.profile.function_process`][rfe93497e], [`author: author.profile.harm`][r8ea42e6a], [`author: author.profile.human_testability`][r41a7b478], [`author: author.profile.transfer_scope`][r1cfac646], [`author: author.provenance.author_type`][r164b47e6], [`author: author.provenance.claim_author`][r486b2c60], [`author: author.provenance.contributions`][r4bf1c75a], [`author: author.provenance.field_sources`][r754748b6], [`author: author.provenance.foreknowledge`][r4c6aa0ad], [`author: author.provenance.generation_heuristic`][r77dc3b21], [`author: author.provenance.heuristic_principle`][rda57f633], [`author: author.provenance.inspiration_refs`][rba6ae634], [`author: author.provenance.licence`][r0dc80d7e], [`author: author.provenance.model`][rf0f7f91a], [`author: author.provenance.origin_method`][r31543055], [`author: author.provenance.original_artifact`][rca8ca69c], [`author: author.provenance.parent_refs`][r52b6009c], [`author: author.provenance.registration`][r075ca6af], [`author: author.provenance.transformation`][r356656fb], [`author: author.provenance.translation`][r32657d7e].

<a id="contract-af5df8e2daf4c87a"></a>

## Field `wrapper:author/value`

Meaning: Value of the named logical field in its declared representation; source-literal wording and explicit paraphrase rules are preserved.

Representation: The logical value representation is stated by the linked using field. Its selected field and format determine the value type; forms from another logical field are not interchangeable.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [wrapper-form:4412522568cea366](serialized-types.md#contract-5a2d697748b112ac), [wrapper-form:96ac0c1dc61df172](serialized-types.md#contract-5663a3d864e58ea5), [wrapper-form:ce270c703814015c](serialized-types.md#contract-7e165fe1ce1c4e12).
- Using fields: [`predictions.id`][ree9f2378], [`predictions.known_result_ref`][rfb3cd935], [`author: author.appendix.experiment_plan`][r7795c9a9], [`author: author.appendix.limitations`][rfa749201], [`author: author.appendix.rationale`][r69693979], [`author: author.appendix.source_extensions`][r41bf32b7], [`author: author.core.alternative_explanations`][r18febd1a], [`author: core.assumptions.assessment`][r7e103fd0], [`author: core.assumptions.fundamental`][r929751d5], [`author: core.assumptions.id`][r46e3a951], [`author: core.assumptions.text`][rd02e1cf4], [`author: core.atoms.context_override`][r3710917d], [`author: core.atoms.id`][r77cbd77c], [`author: core.atoms.operator`][r755f0b43], [`author: core.atoms.parent_ref`][re745f683], [`author: core.atoms.statement`][raadb1377], [`author: author.core.base_rate`][r784cd024], [`author: author.core.context`][r5e16e159], [`author: author.core.explains`][r9060a7aa], [`author: author.core.explanandum`][r954e49e1], [`author: author.core.falsification_condition`][r030df871], [`author: author.core.first_proposed`][r6f31bebe], [`author: author.core.kind`][re915d380], [`author: author.core.names`][r190c2f46], [`author: author.core.novelty_assessment`][ra75c6ab2], [`author: author.core.opens`][r7c1796d5], [`author: author.core.potential_benefit`][r3d19b23d], [`author: author.core.reinterprets`][r7831cd2e], [`author: author.core.scope`][r7f13dabf], [`author: author.core.statement`][r22d3768c], [`author: author.core.testability`][r0d73818c], [`author: author.core.uncertainties`][r6be193ff], [`author: evidence.lines.agent_type`][r9ce94641], [`author: evidence.lines.confidence_interval`][r4f43adde], [`author: evidence.lines.direction`][r85df8bbd], [`author: evidence.lines.evidence_type`][ref928399], [`author: evidence.lines.hypothesis_flag`][r7d17c823], [`author: evidence.lines.id`][r1d06a002], [`author: lines.intervention.agent`][r657bb978], [`author: lines.intervention.dose`][r260bf677], [`author: lines.intervention.duration`][r405ba2d5], [`author: lines.intervention.formulation`][rbd7256e4], [`author: lines.intervention.intake`][r5fb43598], [`author: lines.intervention.measured_concentration`][rd426ca4a], [`author: lines.intervention.nominal_concentration`][rf67b203c], [`author: lines.intervention.regimen`][rdb5a308d], [`author: lines.intervention.route`][r60308c5a], [`author: lines.intervention.systemic_exposure`][r7bbc68d0], [`author: evidence.lines.items`][r723c5e5f], [`author: evidence.lines.knowledge_level`][r689ed239], [`author: evidence.lines.negated_flag`][rbf403e3b], [`author: evidence.lines.quote`][rae2f16b8], [`author: evidence.lines.replication`][rf52a2fd4], [`author: evidence.lines.result_estimate`][r38d36298], [`author: evidence.lines.retraction_status`][r656a4e91], [`author: evidence.lines.statistical_procedure`][ra75fcfce], [`author: evidence.lines.strength`][rae5a8ebd], [`author: evidence.lines.study_system`][r0392d92d], [`author: evidence.lines.study_type`][rd72c2226], [`author: lines.system.age_at_start`][rc0670a59], [`author: lines.system.assessment_age`][r75a0aa19], [`author: lines.system.environment`][ra9353767], [`author: lines.system.kind`][rb4d5c87f], [`author: lines.system.sex`][redf752f5], [`author: lines.system.site`][rdbbfb242], [`author: lines.system.spatial_scale`][r17f69ee5], [`author: lines.system.strain_or_line`][r236ff4af], [`author: lines.system.taxon`][r51b0135b], [`author: lines.system.temporal_scale`][rafcf02ec], [`author: evidence.lines.target_ref`][rc5018ecf], [`author: evidence.references.access_context`][ra3973029], [`author: evidence.references.citation_relation`][r638f991d], [`author: evidence.references.funding_coi`][r78eda25b], [`author: evidence.references.identifier`][r705e0ac1], [`author: author.mechanism.black_box`][re36266c2], [`author: mechanism.entities.id`][r18c0c91f], [`author: mechanism.entities.label`][rab45268b], [`author: author.mechanism.molecular_targets`][r4d161d65], [`author: mechanism.steps.context`][ra55d0f3d], [`author: mechanism.steps.evidence_refs`][rb53bfa94], [`author: mechanism.steps.evidence_type`][r2b6ede26], [`author: mechanism.steps.id`][rf2068261], [`author: mechanism.steps.object_ref`][rc50fffc5], [`author: mechanism.steps.relation`][r776aaf57], [`author: mechanism.steps.sign`][rf1e132f2], [`author: mechanism.steps.subject_ref`][rfd5d1f7a], [`author: author.mechanism.summary`][rfe491adb], [`author: author.predictions.age_window`][rfff80fc2], [`author: author.predictions.also_expected_under`][r855b1905], [`author: author.predictions.comparator`][r4c9368f8], [`author: author.predictions.control_quality`][rb78c7a21], [`author: author.predictions.control_reference`][r1297235f], [`author: author.predictions.derives_from_atom_refs`][r188ca2c1], [`author: author.predictions.direction`][r60c47100], [`author: author.predictions.effect_modifiers`][r3b309c3e], [`author: author.predictions.endpoint`][r8bef46a6], [`author: author.predictions.endpoint_kind`][r22402389], [`author: author.predictions.endpoint_orientation`][r46e3c7b3], [`author: author.predictions.epistemic_status`][r2f985989], [`author: author.predictions.equivalence_bounds`][r044f89e7], [`author: author.predictions.existing_data_tests`][re332662e], [`author: author.predictions.experimental_unit`][r8b78311c], [`author: author.predictions.form`][r97ae8784], [`author: author.predictions.horizon`][r1055a967], [`author: predictions.intercurrent_events.event`][r00c4b79c], [`author: predictions.intercurrent_events.justification`][r1f52d6fb], [`author: predictions.intercurrent_events.strategy`][rad2969d0], [`author: predictions.intermediate_tests.h0`][re4d74a04], [`author: predictions.intermediate_tests.h1`][r2041b7e6], [`author: predictions.intermediate_tests.observable`][r2cc25524], [`author: predictions.intermediate_tests.status`][r17797ef6], [`author: predictions.intermediate_tests.test`][r53adeeab], [`author: predictions.intermediate_tests.validity_justification`][ra163528f], [`author: predictions.intervention.agent`][r4ff23520], [`author: predictions.intervention.dose`][r06fb2411], [`author: predictions.intervention.duration`][r5aaa4385], [`author: predictions.intervention.formulation`][r4284eef5], [`author: predictions.intervention.intake`][r8083ea50], [`author: predictions.intervention.measured_concentration`][ree3ba5ec], [`author: predictions.intervention.nominal_concentration`][rb7737977], [`author: predictions.intervention.regimen`][r1d35ef5f], [`author: predictions.intervention.route`][r11bc43a7], [`author: predictions.intervention.systemic_exposure`][r9f885021], [`author: author.predictions.missing_data_plan`][r9b35da42], [`author: author.predictions.population`][red2ad0e7], [`author: author.predictions.predictive_uncertainty`][rb4eaefb9], [`author: author.predictions.relational_prediction`][r891ef2f0], [`author: author.predictions.resolution`][rff7573e1], [`author: author.predictions.role`][r083579f7], [`author: predictions.summary_measure.contrast`][r09c98238], [`author: predictions.summary_measure.scale`][r28af85a9], [`author: predictions.system.age_at_start`][r844f45e8], [`author: predictions.system.assessment_age`][r02952cf0], [`author: predictions.system.environment`][re9b46a83], [`author: predictions.system.kind`][ra0bb1325], [`author: predictions.system.sex`][r93122657], [`author: predictions.system.site`][r3a2ca2af], [`author: predictions.system.spatial_scale`][r3025d9ec], [`author: predictions.system.strain_or_line`][r5460c9ee], [`author: predictions.system.taxon`][r85c9bf1f], [`author: predictions.system.temporal_scale`][r1510ba37], [`author: author.predictions.test_cost`][r2044d483], [`author: author.predictions.test_plan_ref`][rb0a83226], [`author: author.predictions.threshold`][r91c05585], [`author: profile.biomarker.role`][r19255e84], [`author: profile.biomarker.validation`][r92d66c68], [`author: profile.combination.components`][r4f72dfdc], [`author: profile.combination.effect`][rf32302c6], [`author: profile.combination.reference_model`][r3659ba26], [`author: profile.dose_response.endpoint_ref`][r3fe5edd2], [`author: profile.dose_response.range`][r092d814a], [`author: profile.dose_response.shape`][ra193e83f], [`author: profile.dose_response.x_axis`][r5af7acb2], [`author: author.profile.function_process`][rfe93497e], [`author: author.profile.harm`][r8ea42e6a], [`author: author.profile.human_testability`][r41a7b478], [`author: author.profile.transfer_scope`][r1cfac646], [`author: author.provenance.author_type`][r164b47e6], [`author: author.provenance.claim_author`][r486b2c60], [`author: author.provenance.contributions`][r4bf1c75a], [`author: author.provenance.field_sources`][r754748b6], [`author: author.provenance.foreknowledge`][r4c6aa0ad], [`author: author.provenance.generation_heuristic`][r77dc3b21], [`author: author.provenance.heuristic_principle`][rda57f633], [`author: author.provenance.inspiration_refs`][rba6ae634], [`author: author.provenance.licence`][r0dc80d7e], [`author: author.provenance.model`][rf0f7f91a], [`author: author.provenance.origin_method`][r31543055], [`author: author.provenance.original_artifact`][rca8ca69c], [`author: author.provenance.parent_refs`][r52b6009c], [`author: author.provenance.registration`][r075ca6af], [`author: author.provenance.transformation`][r356656fb], [`author: author.provenance.translation`][r32657d7e].

<a id="contract-99e41c30d946f032"></a>

## Type `wrapper-form:5c4657a73c8dfd2f`

Meaning: Reusable added source-bound object. The using field supplies its logical value; source-member constraints remain those of this form.

Representation: Use Form 1.
- Form 1: type "object"; members `src`, `value`; required `src`, `value`; `src` follows Form 2; `value` follows Form 3; additional properties forbidden.
- Form 2: type "string"; minLength `1`; pattern `"\\S"`.
- Form 3: the logical value form selected by the using field.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`predictions.id`][ree9f2378], [`added: added.appendix.experiment_plan`][r551924ae], [`added: core.assumptions.fundamental`][r60814368], [`added: core.assumptions.id`][rb3e3cec0], [`added: core.atoms.contradicts`][r772f7a6f], [`added: core.atoms.id`][ra663a581], [`added: core.atoms.parent_ref`][rf4c2f8a0], [`added: core.atoms.requires`][r276f3ad8], [`added: core.atoms.triple`][rb0abbf72], [`added: added.core.names`][r57182733], [`added: evidence.lines.data_availability`][rd183da1e], [`added: evidence.lines.human_proximity`][ra9474fba], [`added: evidence.lines.hypothesis_flag`][rc51d7008], [`added: evidence.lines.id`][rc41f5158], [`added: evidence.lines.multi_site_program`][r98bb9e81], [`added: evidence.lines.negated_flag`][rbc528cdc], [`added: evidence.lines.quote`][r227ae4fd], [`added: evidence.lines.quote_withheld`][rd742dbcc], [`added: evidence.lines.sample`][r2b3287f6], [`added: evidence.lines.sample_size`][r28b7a1bc], [`added: lines.system.site`][racb935b4], [`added: lines.system.taxon_id`][rc30a4144], [`added: evidence.lines.target_ref`][rb7090d21], [`added: evidence.references.access_context`][r9e4ebd94], [`added: evidence.references.identifier`][r2e603ce1], [`added: added.mechanism.black_box`][r503758b6], [`added: mechanism.entities.id`][rd664e4ce], [`added: added.mechanism.molecular_targets`][re12de5a4], [`added: mechanism.steps.evidence_refs`][r119d3a62], [`added: mechanism.steps.id`][raea12432], [`added: mechanism.steps.object_ref`][r25515d0f], [`added: mechanism.steps.subject_ref`][rb47ca6f9], [`added: added.predictions.effect_modifiers`][r0426aa2c], [`added: predictions.intermediate_tests.status`][r00704707], [`added: added.predictions.role`][r40b0dac4], [`added: predictions.system.site`][r3b5e078a], [`added: predictions.system.taxon_id`][re6eb6225], [`added: added.predictions.test_cost`][r130036cb], [`added: added.predictions.test_plan_ref`][re4c07c53], [`added: added.profile.aging_hallmarks`][r07491351], [`added: profile.dose_response.endpoint_ref`][ra0bb9343], [`added: added.profile.harm`][r67bc5046], [`added: added.provenance.claim_author`][r9302ccef], [`added: added.provenance.contributions`][r34206ea9], [`added: added.provenance.field_sources`][r1d4aaea1], [`added: added.provenance.heuristic_principle`][r9b91d427], [`added: added.provenance.inspiration_refs`][r3240137a], [`added: added.provenance.licence`][rad856826], [`added: added.provenance.original_artifact`][r2019a6e0], [`added: added.provenance.parent_refs`][r811a1548].

<a id="contract-5a2d697748b112ac"></a>

## Type `wrapper-form:4412522568cea366`

Meaning: Reusable author source-bound object. The using field supplies its logical value; source-member constraints remain those of this form.

Representation: Use Form 1.
- Form 1: type "object"; members `locator`, `value`; required `locator`, `value`; `locator` follows Form 2; `value` follows Form 3; additional properties forbidden.
- Form 2: type "string"; minLength `1`; pattern `"\\S"`.
- Form 3: the logical value form selected by the using field.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`predictions.id`][ree9f2378], [`predictions.known_result_ref`][rfb3cd935], [`author: author.appendix.experiment_plan`][r7795c9a9], [`author: author.appendix.limitations`][rfa749201], [`author: author.appendix.rationale`][r69693979], [`author: author.appendix.source_extensions`][r41bf32b7], [`author: author.core.alternative_explanations`][r18febd1a], [`author: core.assumptions.assessment`][r7e103fd0], [`author: core.assumptions.fundamental`][r929751d5], [`author: core.assumptions.id`][r46e3a951], [`author: core.assumptions.text`][rd02e1cf4], [`author: core.atoms.context_override`][r3710917d], [`author: core.atoms.id`][r77cbd77c], [`author: core.atoms.operator`][r755f0b43], [`author: core.atoms.parent_ref`][re745f683], [`author: core.atoms.statement`][raadb1377], [`author: author.core.explains`][r9060a7aa], [`author: author.core.explanandum`][r954e49e1], [`author: author.core.falsification_condition`][r030df871], [`author: author.core.first_proposed`][r6f31bebe], [`author: author.core.kind`][re915d380], [`author: author.core.names`][r190c2f46], [`author: author.core.novelty_assessment`][ra75c6ab2], [`author: author.core.opens`][r7c1796d5], [`author: author.core.potential_benefit`][r3d19b23d], [`author: author.core.reinterprets`][r7831cd2e], [`author: author.core.scope`][r7f13dabf], [`author: author.core.statement`][r22d3768c], [`author: author.core.testability`][r0d73818c], [`author: author.core.uncertainties`][r6be193ff], [`author: evidence.lines.agent_type`][r9ce94641], [`author: evidence.lines.confidence_interval`][r4f43adde], [`author: evidence.lines.direction`][r85df8bbd], [`author: evidence.lines.evidence_type`][ref928399], [`author: evidence.lines.hypothesis_flag`][r7d17c823], [`author: evidence.lines.id`][r1d06a002], [`author: lines.intervention.agent`][r657bb978], [`author: lines.intervention.dose`][r260bf677], [`author: lines.intervention.duration`][r405ba2d5], [`author: lines.intervention.formulation`][rbd7256e4], [`author: lines.intervention.intake`][r5fb43598], [`author: lines.intervention.measured_concentration`][rd426ca4a], [`author: lines.intervention.nominal_concentration`][rf67b203c], [`author: lines.intervention.regimen`][rdb5a308d], [`author: lines.intervention.route`][r60308c5a], [`author: lines.intervention.systemic_exposure`][r7bbc68d0], [`author: evidence.lines.knowledge_level`][r689ed239], [`author: evidence.lines.negated_flag`][rbf403e3b], [`author: evidence.lines.quote`][rae2f16b8], [`author: evidence.lines.result_estimate`][r38d36298], [`author: evidence.lines.retraction_status`][r656a4e91], [`author: evidence.lines.statistical_procedure`][ra75fcfce], [`author: evidence.lines.strength`][rae5a8ebd], [`author: evidence.lines.study_system`][r0392d92d], [`author: evidence.lines.study_type`][rd72c2226], [`author: lines.system.age_at_start`][rc0670a59], [`author: lines.system.assessment_age`][r75a0aa19], [`author: lines.system.environment`][ra9353767], [`author: lines.system.kind`][rb4d5c87f], [`author: lines.system.sex`][redf752f5], [`author: lines.system.site`][rdbbfb242], [`author: lines.system.spatial_scale`][r17f69ee5], [`author: lines.system.strain_or_line`][r236ff4af], [`author: lines.system.taxon`][r51b0135b], [`author: lines.system.temporal_scale`][rafcf02ec], [`author: evidence.lines.target_ref`][rc5018ecf], [`author: evidence.references.access_context`][ra3973029], [`author: evidence.references.citation_relation`][r638f991d], [`author: evidence.references.identifier`][r705e0ac1], [`author: author.mechanism.black_box`][re36266c2], [`author: mechanism.entities.id`][r18c0c91f], [`author: mechanism.entities.label`][rab45268b], [`author: author.mechanism.molecular_targets`][r4d161d65], [`author: mechanism.steps.context`][ra55d0f3d], [`author: mechanism.steps.evidence_type`][r2b6ede26], [`author: mechanism.steps.id`][rf2068261], [`author: mechanism.steps.object_ref`][rc50fffc5], [`author: mechanism.steps.relation`][r776aaf57], [`author: mechanism.steps.sign`][rf1e132f2], [`author: mechanism.steps.subject_ref`][rfd5d1f7a], [`author: author.mechanism.summary`][rfe491adb], [`author: author.predictions.age_window`][rfff80fc2], [`author: author.predictions.also_expected_under`][r855b1905], [`author: author.predictions.comparator`][r4c9368f8], [`author: author.predictions.control_quality`][rb78c7a21], [`author: author.predictions.control_reference`][r1297235f], [`author: author.predictions.derives_from_atom_refs`][r188ca2c1], [`author: author.predictions.direction`][r60c47100], [`author: author.predictions.effect_modifiers`][r3b309c3e], [`author: author.predictions.endpoint`][r8bef46a6], [`author: author.predictions.endpoint_kind`][r22402389], [`author: author.predictions.endpoint_orientation`][r46e3c7b3], [`author: author.predictions.epistemic_status`][r2f985989], [`author: author.predictions.equivalence_bounds`][r044f89e7], [`author: author.predictions.experimental_unit`][r8b78311c], [`author: author.predictions.form`][r97ae8784], [`author: author.predictions.horizon`][r1055a967], [`author: predictions.intercurrent_events.event`][r00c4b79c], [`author: predictions.intercurrent_events.justification`][r1f52d6fb], [`author: predictions.intercurrent_events.strategy`][rad2969d0], [`author: predictions.intermediate_tests.h0`][re4d74a04], [`author: predictions.intermediate_tests.h1`][r2041b7e6], [`author: predictions.intermediate_tests.observable`][r2cc25524], [`author: predictions.intermediate_tests.status`][r17797ef6], [`author: predictions.intermediate_tests.test`][r53adeeab], [`author: predictions.intermediate_tests.validity_justification`][ra163528f], [`author: predictions.intervention.agent`][r4ff23520], [`author: predictions.intervention.dose`][r06fb2411], [`author: predictions.intervention.duration`][r5aaa4385], [`author: predictions.intervention.formulation`][r4284eef5], [`author: predictions.intervention.intake`][r8083ea50], [`author: predictions.intervention.measured_concentration`][ree3ba5ec], [`author: predictions.intervention.nominal_concentration`][rb7737977], [`author: predictions.intervention.regimen`][r1d35ef5f], [`author: predictions.intervention.route`][r11bc43a7], [`author: predictions.intervention.systemic_exposure`][r9f885021], [`author: author.predictions.missing_data_plan`][r9b35da42], [`author: author.predictions.population`][red2ad0e7], [`author: author.predictions.predictive_uncertainty`][rb4eaefb9], [`author: author.predictions.relational_prediction`][r891ef2f0], [`author: author.predictions.role`][r083579f7], [`author: predictions.summary_measure.contrast`][r09c98238], [`author: predictions.summary_measure.scale`][r28af85a9], [`author: predictions.system.age_at_start`][r844f45e8], [`author: predictions.system.assessment_age`][r02952cf0], [`author: predictions.system.environment`][re9b46a83], [`author: predictions.system.kind`][ra0bb1325], [`author: predictions.system.sex`][r93122657], [`author: predictions.system.site`][r3a2ca2af], [`author: predictions.system.spatial_scale`][r3025d9ec], [`author: predictions.system.strain_or_line`][r5460c9ee], [`author: predictions.system.taxon`][r85c9bf1f], [`author: predictions.system.temporal_scale`][r1510ba37], [`author: author.predictions.test_cost`][r2044d483], [`author: author.predictions.test_plan_ref`][rb0a83226], [`author: author.predictions.threshold`][r91c05585], [`author: profile.biomarker.role`][r19255e84], [`author: profile.biomarker.validation`][r92d66c68], [`author: profile.combination.effect`][rf32302c6], [`author: profile.combination.reference_model`][r3659ba26], [`author: profile.dose_response.endpoint_ref`][r3fe5edd2], [`author: profile.dose_response.range`][r092d814a], [`author: profile.dose_response.shape`][ra193e83f], [`author: profile.dose_response.x_axis`][r5af7acb2], [`author: author.profile.function_process`][rfe93497e], [`author: author.profile.harm`][r8ea42e6a], [`author: author.profile.transfer_scope`][r1cfac646], [`author: author.provenance.author_type`][r164b47e6], [`author: author.provenance.claim_author`][r486b2c60], [`author: author.provenance.foreknowledge`][r4c6aa0ad], [`author: author.provenance.generation_heuristic`][r77dc3b21], [`author: author.provenance.heuristic_principle`][rda57f633], [`author: author.provenance.licence`][r0dc80d7e], [`author: author.provenance.model`][rf0f7f91a], [`author: author.provenance.origin_method`][r31543055], [`author: author.provenance.original_artifact`][rca8ca69c], [`author: author.provenance.registration`][r075ca6af], [`author: author.provenance.transformation`][r356656fb], [`author: author.provenance.translation`][r32657d7e].

<a id="contract-059e742506e23fe2"></a>

## Type `wrapper-form:bf5024e74d84c9d7`

Meaning: Reusable added source-bound object. The using field supplies its logical value; source-member constraints remain those of this form.

Representation: Use Form 1.
- Form 1: type "object"; members `basis_quote`, `paraphrase`, `src`, `value`; required `src`, `value`; `paraphrase` equals `true`; `basis_quote` follows Form 2; `paraphrase` follows Form 3; `src` follows Form 2; `value` follows Form 4; additional properties forbidden; when `basis_quote` exists, requires `paraphrase`; when `paraphrase` exists, requires `basis_quote`.
- Form 2: type "string"; minLength `1`; pattern `"\\S"`.
- Form 3: const true.
- Form 4: the logical value form selected by the using field.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`predictions.known_result_ref`][rfb3cd935], [`added: lines.system.environment`][r063ca88d], [`added: lines.system.kind`][r49add4c8], [`added: lines.system.spatial_scale`][rdb4c3c92], [`added: lines.system.temporal_scale`][r11e8ee2e], [`added: added.predictions.also_expected_under`][r64acc83d], [`added: added.predictions.derives_from_atom_refs`][r434fabbb], [`added: added.predictions.direction`][r87f06b61], [`added: added.predictions.epistemic_status`][rc16d44b8], [`added: added.predictions.form`][r1a5af6f1], [`added: predictions.system.environment`][r0d8d5bc9], [`added: predictions.system.kind`][r817d70ce], [`added: predictions.system.spatial_scale`][r2894bec7], [`added: predictions.system.temporal_scale`][rdeea4577].

<a id="contract-b9c33d63c459e0ca"></a>

## Type `wrapper-form:de96428d4c58a555`

Meaning: Reusable added source-bound object. The using field supplies its logical value; source-member constraints remain those of this form.

Representation: Use Form 1.
- Form 1: type "object"; members `note`, `src`, `value`; required `src`, `value`; then Form 2 when [if `this record.value` is present, it equals `"other"`]; else Form 3 unless [if `this record.value` is present, it equals `"other"`]; `note` follows Form 4; `src` follows Form 4; `value` follows Form 5; additional properties forbidden.
- Form 2: required `note`.
- Form 3: not Form 2.
- Form 4: type "string"; minLength `1`; pattern `"\\S"`.
- Form 5: the logical value form selected by the using field.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`core.atoms.claim_type`][r6cc5a0bb].

<a id="contract-fedc4f02b2eebe58"></a>

## Type `wrapper-form:7ab757ead55f849a`

Meaning: Reusable added source-bound object. The using field supplies its logical value; source-member constraints remain those of this form.

Representation: Use Form 1.
- Form 1: type "object"; members `basis_quote`, `src`, `value`; required `basis_quote`, `src`, `value`; `basis_quote` follows Form 2; `src` follows Form 2; `value` follows Form 3; additional properties forbidden.
- Form 2: type "string"; minLength `1`; pattern `"\\S"`.
- Form 3: the logical value form selected by the using field.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`core.atoms.modality`][r36bad89b].

<a id="contract-f0cc6fb5733b2627"></a>

## Type `wrapper-form:8b5753f65c122c20`

Meaning: Reusable added source-bound object. The using field supplies its logical value; source-member constraints remain those of this form.

Representation: Use Form 1.
- Form 1: type "object"; members `assessment`, `src`, `value`; required `src`, `value`; `assessment` follows Form 2; `src` follows Form 3; `value` follows Form 4; additional properties forbidden.
- Form 2: the [$defs/assessment](serialized-types.md#contract-e185a8e0c904a691) representation.
- Form 3: type "string"; minLength `1`; pattern `"\\S"`.
- Form 4: the logical value form selected by the using field.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`core.atoms.role`][r0fff25f4], [`added: added.core.alternative_explanations`][r4eb1a5db], [`added: added.core.explains`][r7ebfb159], [`added: added.core.first_proposed`][r894a8c1e], [`added: added.core.novelty_assessment`][r19f5128c], [`added: added.core.opens`][r81fba494], [`added: added.core.potential_benefit`][r4a2a843d], [`added: added.core.reinterprets`][r6d7aba3e], [`added: added.core.testability`][r9a3069aa], [`added: added.core.uncertainties`][rce21d76a], [`added: evidence.lines.argument_kind`][r67ae9b66], [`added: added.evidence.selection_record`][r393b06fb].

<a id="contract-8b139bd158b8a0e4"></a>

## Type `wrapper-form:d25156d74de0b671`

Meaning: Reusable added source-bound object. The using field supplies its logical value; source-member constraints remain those of this form.

Representation: Use Form 1.
- Form 1: type "object"; members `basis_quote`, `paraphrase`, `src`, `value`; required `src`, `value`; `paraphrase` equals `true`; allOf [Form 2]; `basis_quote` follows Form 3; `paraphrase` follows Form 4; `src` follows Form 3; `value` follows Form 5; additional properties forbidden; when `basis_quote` exists, requires `paraphrase`; when `paraphrase` exists, requires `basis_quote`.
- Form 2: then Form 6 when [has `this record.paraphrase`].
- Form 3: type "string"; minLength `1`; pattern `"\\S"`.
- Form 4: const true.
- Form 5: the logical value form selected by the using field.
- Form 6: members `src`, `value`; `src` follows Form 3; `value` follows Form 7.
- Form 7: type "string".

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.appendix.limitations`][r6c721a51], [`added: added.appendix.source_extensions`][r2892ea3e], [`added: core.assumptions.assessment`][r8887ee5b], [`added: core.atoms.context_override`][r5f51b6e2], [`added: added.core.context`][rcceabc31], [`added: evidence.lines.confidence_interval`][rd6effd0c], [`added: evidence.lines.direction`][rebef7f3d], [`added: evidence.lines.evidence_type`][rdba7d898], [`added: lines.intervention.dose`][r7f9b8f4b], [`added: lines.intervention.duration`][rb375d9a3], [`added: lines.intervention.intake`][r758ef22f], [`added: lines.intervention.measured_concentration`][rf2fada1b], [`added: lines.intervention.nominal_concentration`][r502f7cf8], [`added: lines.intervention.systemic_exposure`][ra3f19edf], [`added: evidence.lines.items`][re8d4e327], [`added: evidence.lines.result_estimate`][r95e28fb4], [`added: evidence.lines.retraction_status`][r6ad26fad], [`added: evidence.lines.statistical_procedure`][r53351de2], [`added: evidence.lines.strength`][r9a4a86b0], [`added: evidence.lines.study_system`][r0a395ef5], [`added: evidence.lines.study_type`][r9d364ab5], [`added: lines.system.age_at_start`][r59f3653e], [`added: lines.system.assessment_age`][rb42288d2], [`added: evidence.references.citation_relation`][r62650a8b], [`added: mechanism.steps.context`][re52f0934], [`added: mechanism.steps.evidence_type`][rbab4aaf1], [`added: mechanism.steps.relation`][re70b2f3d], [`added: added.predictions.age_window`][r80e22b0a], [`added: added.predictions.comparator`][re38efd33], [`added: added.predictions.control_quality`][r6df217f2], [`added: added.predictions.control_reference`][rf3a2c1c3], [`added: added.predictions.equivalence_bounds`][r74d5828f], [`added: added.predictions.horizon`][r797ce0a7], [`added: predictions.intercurrent_events.justification`][r62092b9e], [`added: predictions.intervention.dose`][rdbe88121], [`added: predictions.intervention.duration`][r23b67d0c], [`added: predictions.intervention.intake`][r6716f1ca], [`added: predictions.intervention.measured_concentration`][r34c952c4], [`added: predictions.intervention.nominal_concentration`][r96933f80], [`added: predictions.intervention.systemic_exposure`][r8693417e], [`added: added.predictions.predictive_uncertainty`][r640a84a3], [`added: added.predictions.relational_prediction`][r16d3ff20], [`added: predictions.system.age_at_start`][r4ac4a998], [`added: predictions.system.assessment_age`][rbe3b125f], [`added: added.predictions.threshold`][r6c6a5998], [`added: profile.biomarker.validation`][refac0341], [`added: profile.combination.components`][r95742a05], [`added: profile.combination.effect`][r95fa86ec], [`added: profile.dose_response.range`][r4cec09ab], [`added: profile.dose_response.x_axis`][r9a5dc3ce], [`added: added.profile.transfer_scope`][r83bbb45e], [`added: added.provenance.foreknowledge`][rdda09d9c], [`added: added.provenance.model`][r00d2da8d], [`added: added.provenance.registration`][r770f2637], [`added: added.provenance.translation`][r9b53bbc9].

<a id="contract-e380c557a6a00f8d"></a>

## Type `wrapper-form:b28002b9755f367d`

Meaning: Reusable added source-bound object. The using field supplies its logical value; source-member constraints remain those of this form.

Representation: Use Form 1.
- Form 1: members `src`, `value`; `src` follows Form 2; `value` follows Form 3.
- Form 2: type "string"; minLength `1`; pattern `"\\S"`.
- Form 3: the logical value form selected by the using field.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.appendix.limitations`][r6c721a51], [`added: added.appendix.source_extensions`][r2892ea3e], [`added: core.assumptions.assessment`][r8887ee5b], [`added: core.atoms.context_override`][r5f51b6e2], [`added: core.atoms.operator`][rfebcacea], [`added: added.core.context`][rcceabc31], [`added: evidence.lines.confidence_interval`][rd6effd0c], [`added: evidence.lines.direction`][rebef7f3d], [`added: evidence.lines.evidence_type`][rdba7d898], [`added: lines.intervention.dose`][r7f9b8f4b], [`added: lines.intervention.duration`][rb375d9a3], [`added: lines.intervention.intake`][r758ef22f], [`added: lines.intervention.measured_concentration`][rf2fada1b], [`added: lines.intervention.nominal_concentration`][r502f7cf8], [`added: lines.intervention.systemic_exposure`][ra3f19edf], [`added: evidence.lines.items`][re8d4e327], [`added: evidence.lines.result_estimate`][r95e28fb4], [`added: evidence.lines.retraction_status`][r6ad26fad], [`added: evidence.lines.statistical_procedure`][r53351de2], [`added: evidence.lines.strength`][r9a4a86b0], [`added: evidence.lines.study_system`][r0a395ef5], [`added: evidence.lines.study_type`][r9d364ab5], [`added: lines.system.age_at_start`][r59f3653e], [`added: lines.system.assessment_age`][rb42288d2], [`added: evidence.references.citation_relation`][r62650a8b], [`added: mechanism.steps.context`][re52f0934], [`added: mechanism.steps.evidence_type`][rbab4aaf1], [`added: mechanism.steps.relation`][re70b2f3d], [`added: mechanism.steps.sign`][re5da7d1d], [`added: added.predictions.age_window`][r80e22b0a], [`added: added.predictions.comparator`][re38efd33], [`added: added.predictions.control_quality`][r6df217f2], [`added: added.predictions.control_reference`][rf3a2c1c3], [`added: added.predictions.equivalence_bounds`][r74d5828f], [`added: added.predictions.horizon`][r797ce0a7], [`added: predictions.intercurrent_events.justification`][r62092b9e], [`added: predictions.intervention.dose`][rdbe88121], [`added: predictions.intervention.duration`][r23b67d0c], [`added: predictions.intervention.intake`][r6716f1ca], [`added: predictions.intervention.measured_concentration`][r34c952c4], [`added: predictions.intervention.nominal_concentration`][r96933f80], [`added: predictions.intervention.systemic_exposure`][r8693417e], [`added: added.predictions.predictive_uncertainty`][r640a84a3], [`added: added.predictions.relational_prediction`][r16d3ff20], [`added: predictions.system.age_at_start`][r4ac4a998], [`added: predictions.system.assessment_age`][rbe3b125f], [`added: added.predictions.threshold`][r6c6a5998], [`added: profile.biomarker.validation`][refac0341], [`added: profile.combination.components`][r95742a05], [`added: profile.combination.effect`][r95fa86ec], [`added: profile.dose_response.range`][r4cec09ab], [`added: profile.dose_response.x_axis`][r9a5dc3ce], [`added: added.profile.transfer_scope`][r83bbb45e], [`added: added.provenance.foreknowledge`][rdda09d9c], [`added: added.provenance.model`][r00d2da8d], [`added: added.provenance.registration`][r770f2637], [`added: added.provenance.transformation`][r626594f9], [`added: added.provenance.translation`][r9b53bbc9].

<a id="contract-424a7779ab7a6745"></a>

## Type `wrapper-form:56a072938ba8d031`

Meaning: Reusable added source-bound object. The using field supplies its logical value; source-member constraints remain those of this form.

Representation: Use Form 1.
- Form 1: type "object"; members `basis_quote`, `paraphrase`, `src`, `value`; required `src`, `value`; `paraphrase` equals `true`; allOf [Form 2]; `basis_quote` follows Form 3; `paraphrase` follows Form 4; `src` follows Form 3; `value` follows Form 5; additional properties forbidden; when `basis_quote` exists, requires `paraphrase`.
- Form 2: then Form 6 when [has `this record.paraphrase`].
- Form 3: type "string"; minLength `1`; pattern `"\\S"`.
- Form 4: const true.
- Form 5: the logical value form selected by the using field.
- Form 6: required `basis_quote`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.appendix.rationale`][rcbb9552b], [`added: core.assumptions.text`][r4b146f81], [`added: core.atoms.scope`][r83900c62], [`added: core.atoms.statement`][rac25214c], [`added: added.core.explanandum`][ra9042046], [`added: added.core.falsification_condition`][r78905205], [`added: added.core.kind`][r8876245e], [`added: added.core.scope`][r20f45f69], [`added: added.core.statement`][rc48a29c5], [`added: evidence.lines.agent_type`][r598744b1], [`added: lines.intervention.agent`][r904ce700], [`added: lines.intervention.formulation`][r50d5aed1], [`added: lines.intervention.regimen`][rf0ab970d], [`added: evidence.lines.knowledge_level`][rcaaa6a5a], [`added: lines.system.sex`][r65144d26], [`added: lines.system.strain_or_line`][reb60823a], [`added: lines.system.taxon`][r88ae8309], [`added: mechanism.entities.label`][ra21b760c], [`added: added.mechanism.summary`][rb88e3ba9], [`added: added.predictions.endpoint`][rb54d9ae4], [`added: added.predictions.endpoint_orientation`][rb0949681], [`added: added.predictions.experimental_unit`][r42abe999], [`added: predictions.intercurrent_events.event`][rde215dd5], [`added: predictions.intercurrent_events.strategy`][r630ddc93], [`added: predictions.intermediate_tests.h0`][r7866a7ea], [`added: predictions.intermediate_tests.h1`][r5a371021], [`added: predictions.intermediate_tests.observable`][r8d11ee42], [`added: predictions.intermediate_tests.test`][r38d2153b], [`added: predictions.intermediate_tests.validity_justification`][r1b3cb590], [`added: predictions.intervention.agent`][r5f3886d9], [`added: predictions.intervention.formulation`][r358f697e], [`added: predictions.intervention.regimen`][r68f400cb], [`added: added.predictions.missing_data_plan`][r61d11019], [`added: added.predictions.population`][r198e2efa], [`added: predictions.summary_measure.contrast`][r322565b7], [`added: predictions.summary_measure.scale`][r0389b98b], [`added: predictions.system.sex`][r97e8ee3a], [`added: predictions.system.strain_or_line`][rbe906830], [`added: predictions.system.taxon`][rc2db5ad3], [`added: profile.biomarker.role`][r5aaffc96], [`added: profile.combination.reference_model`][r757f9ce2], [`added: profile.dose_response.shape`][r960167d0], [`added: added.profile.function_process`][r2b5e425b], [`added: added.provenance.author_type`][r4759b59c], [`added: added.provenance.generation_heuristic`][r0bcbf4cb].

<a id="contract-d8757858224fb90f"></a>

## Type `wrapper-form:23f9e16109d5f82b`

Meaning: Reusable added source-bound object. The using field supplies its logical value; source-member constraints remain those of this form.

Representation: Use Form 1.
- Form 1: type "object"; members `basis_quote`, `paraphrase`, `src`, `value`; required `src`, `value`; `paraphrase` equals `true`; allOf [Form 2]; `basis_quote` follows Form 3; `paraphrase` follows Form 4; `src` follows Form 3; `value` follows Form 5; additional properties forbidden; when `basis_quote` exists, requires `paraphrase`; when `paraphrase` exists, requires `basis_quote`.
- Form 2: then Form 6 when [has `this record.paraphrase`].
- Form 3: type "string"; minLength `1`; pattern `"\\S"`.
- Form 4: const true.
- Form 5: the logical value form selected by the using field.
- Form 6: members `src`, `value`; `value` is one of `"AND"`, `"OR"`, `"XOR"`; `src` follows Form 3; `value` follows Form 7.
- Form 7: enum ["AND","OR","XOR"].

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: core.atoms.operator`][rfebcacea].

<a id="contract-fbd1f31b11b877af"></a>

## Type `wrapper-form:9b237cd3864b7977`

Meaning: Reusable added source-bound object. The using field supplies its logical value; source-member constraints remain those of this form.

Representation: Use Form 1.
- Form 1: type "object"; members `assessment`, `component_sources`, `src`, `value`; required `src`, `value`; `assessment` follows Form 2; `component_sources` follows Form 3; `src` follows Form 4; `value` follows Form 5; additional properties forbidden.
- Form 2: the [$defs/extended:assessment](serialized-types.md#contract-e821c2899e0b0e87) representation.
- Form 3: type "object"; property_names Form 6; additional properties Form 4; minProperties `1`.
- Form 4: type "string"; minLength `1`; pattern `"\\S"`.
- Form 5: the logical value form selected by the using field.
- Form 6: type "string"; pattern `"^/(?:[^~/]|~[01])*(?:/(?:[^~/]|~[01])*)*(?![\\s\\S])"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.core.base_rate`][r0993bc7b], [`added: evidence.lines.replication`][rcb879aca], [`added: evidence.references.funding_coi`][r020a59da], [`added: added.predictions.existing_data_tests`][r2d497ae5], [`added: added.predictions.resolution`][rfe9875aa], [`added: added.profile.human_testability`][re37a6964], [`added: added.provenance.claim_author_coi`][rea6f96b6].

<a id="contract-cba67b857b196338"></a>

## Type `wrapper-form:43c2ef07bfe2d0b0`

Meaning: Reusable added source-bound object. The using field supplies its logical value; source-member constraints remain those of this form.

Representation: Use Form 1.
- Form 1: type "object"; members `basis_quote`, `note`, `paraphrase`, `src`, `term`, `value`; required `src`, `value`; `paraphrase` equals `true`; `term` is one of `"lifespan"`, `"mortality"`, `"function"`, `"disease"`, `"biomarker"`, `"physiological"`, `"molecular"`, `"behaviour"`, `"adverse_event"`, `"other"`; allOf [Form 2, Form 3]; `basis_quote` follows Form 4; `note` follows Form 4; `paraphrase` follows Form 5; `src` follows Form 4; `term` follows Form 6; `value` follows Form 7; additional properties forbidden; when `basis_quote` exists, requires `paraphrase`.
- Form 2: then Form 8 when [has `this record.paraphrase`].
- Form 3: then Form 9 when [has `this record.term` and if `this record.term` is present, it equals `"other"`]; else Form 10 unless [has `this record.term` and if `this record.term` is present, it equals `"other"`].
- Form 4: type "string"; minLength `1`; pattern `"\\S"`.
- Form 5: const true.
- Form 6: enum ["lifespan","mortality","function","disease","biomarker","physiological","molecular","behaviour","adverse_event","other"].
- Form 7: the logical value form selected by the using field.
- Form 8: required `basis_quote`.
- Form 9: required `note`.
- Form 10: not Form 9.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: evidence.lines.endpoint_kind`][r0b84bc23], [`added: added.predictions.endpoint_kind`][r54f0d370].

<a id="contract-d7eebf56e07dc638"></a>

## Type `wrapper-form:ac7bc778970f38be`

Meaning: Reusable added source-bound object. The using field supplies its logical value; source-member constraints remain those of this form.

Representation: Use Form 1.
- Form 1: type "object"; members `assessment`, `key`, `src`, `value`; required `src`, `value`; `assessment` follows Form 2; `key` follows Form 3; `src` follows Form 4; `value` follows Form 5; additional properties forbidden.
- Form 2: the [$defs/assessment](serialized-types.md#contract-e185a8e0c904a691) representation.
- Form 3: type "object"; members `id`, `scheme`; required `id`, `scheme`; `scheme` is one of `"doi"`, `"pmid"`, `"pmcid"`, `"registry"`, `"accession"`; allOf [Form 6, Form 7, Form 8, Form 9, Form 10]; `id` follows Form 4; `scheme` follows Form 11; additional properties forbidden.
- Form 4: type "string"; minLength `1`; pattern `"\\S"`.
- Form 5: the logical value form selected by the using field.
- Form 6: then Form 12 when [if `this record.scheme` is present, it equals `"doi"`].
- Form 7: then Form 13 when [if `this record.scheme` is present, it equals `"pmid"`].
- Form 8: then Form 14 when [if `this record.scheme` is present, it equals `"pmcid"`].
- Form 9: then Form 15 when [if `this record.scheme` is present, it equals `"registry"`].
- Form 10: then Form 15 when [if `this record.scheme` is present, it equals `"accession"`].
- Form 11: enum ["doi","pmid","pmcid","registry","accession"].
- Form 12: members `id`; `id` follows Form 16.
- Form 13: members `id`; `id` follows Form 17.
- Form 14: members `id`; `id` follows Form 18.
- Form 15: members `id`; `id` follows Form 19.
- Form 16: pattern `"^10\\.[0-9]{4,9}/\\S+(?![\\s\\S])"`.
- Form 17: pattern `"^[1-9][0-9]*(?![\\s\\S])"`.
- Form 18: pattern `"^PMC[1-9][0-9]*(?![\\s\\S])"`.
- Form 19: pattern `"^\\S+(?![\\s\\S])"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: evidence.lines.independence_group`][rf73fa9e2].

<a id="contract-7e18ad0315a5bda5"></a>

## Type `wrapper-form:6131b996f6ef47e4`

Meaning: Reusable added source-bound object. The using field supplies its logical value; source-member constraints remain those of this form.

Representation: Use Form 1.
- Form 1: type "object"; members `assessment`, `src`, `value`; required `assessment`, `src`, `value`; `assessment` follows Form 2; `src` follows Form 3; `value` follows Form 4; additional properties forbidden.
- Form 2: the [$defs/assessment](serialized-types.md#contract-e185a8e0c904a691) representation.
- Form 3: type "string"; minLength `1`; pattern `"\\S"`.
- Form 4: the logical value form selected by the using field.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: evidence.lines.indirectness`][r11110f67], [`added: evidence.lines.risk_of_bias`][rb309f8a1], [`added: added.predictions.discrimination`][r8450cbdf].

<a id="contract-58d36c9063368ff0"></a>

## Type `wrapper-form:dc79063ac4e6a340`

Meaning: Reusable added source-bound object. The using field supplies its logical value; source-member constraints remain those of this form.

Representation: Use Form 1.
- Form 1: type "object"; members `basis_quote`, `note`, `paraphrase`, `src`, `term`, `value`; required `src`, `value`; `paraphrase` equals `true`; `term` is one of `"diet"`, `"drinking_water"`, `"oral"`, `"intraperitoneal"`, `"subcutaneous"`, `"intravenous"`, `"intramuscular"`, `"topical"`, `"inhalation"`, `"in_culture_medium"`, `"environmental_release"`, `"genetic"`, `"not_stated"`, `"other"`; allOf [Form 2, Form 3]; `basis_quote` follows Form 4; `note` follows Form 4; `paraphrase` follows Form 5; `src` follows Form 4; `term` follows Form 6; `value` follows Form 7; additional properties forbidden; when `basis_quote` exists, requires `paraphrase`.
- Form 2: then Form 8 when [has `this record.paraphrase`].
- Form 3: then Form 9 when [has `this record.term` and if `this record.term` is present, it equals `"other"`]; else Form 10 unless [has `this record.term` and if `this record.term` is present, it equals `"other"`].
- Form 4: type "string"; minLength `1`; pattern `"\\S"`.
- Form 5: const true.
- Form 6: enum ["diet","drinking_water","oral","intraperitoneal","subcutaneous","intravenous","intramuscular","topical","inhalation","in_culture_medium","environmental_release","genetic","not_stated","other"].
- Form 7: the logical value form selected by the using field.
- Form 8: required `basis_quote`.
- Form 9: required `note`.
- Form 10: not Form 9.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: lines.intervention.route`][r93a7df0a], [`added: predictions.intervention.route`][rb9e76e7f].

<a id="contract-392d5d9cb115120d"></a>

## Type `wrapper-form:56bb6a3066681809`

Meaning: Reusable added source-bound object. The using field supplies its logical value; source-member constraints remain those of this form.

Representation: Use Form 1.
- Form 1: type "object"; members `basis_quote`, `paraphrase`, `src`, `value`; required `src`, `value`; `paraphrase` equals `true`; allOf [Form 2]; `basis_quote` follows Form 3; `paraphrase` follows Form 4; `src` follows Form 3; `value` follows Form 5; additional properties forbidden; when `basis_quote` exists, requires `paraphrase`; when `paraphrase` exists, requires `basis_quote`.
- Form 2: then Form 6 when [has `this record.paraphrase`].
- Form 3: type "string"; minLength `1`; pattern `"\\S"`.
- Form 4: const true.
- Form 5: the logical value form selected by the using field.
- Form 6: members `src`, `value`; `value` is one of `"positive"`, `"negative"`, `"unspecified"`; `src` follows Form 3; `value` follows Form 7.
- Form 7: enum ["positive","negative","unspecified"].

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: mechanism.steps.sign`][re5da7d1d].

<a id="contract-bb116f96ecad4920"></a>

## Type `wrapper-form:69ea43222dfeea62`

Meaning: Reusable added source-bound object. The using field supplies its logical value; source-member constraints remain those of this form.

Representation: Use Form 1.
- Form 1: type "object"; members `note`, `src`, `value`; required `src`, `value`; then Form 2 when [if `this record.value` is present, it has at least one item matching [equals `"other"`]]; else Form 3 unless [if `this record.value` is present, it has at least one item matching [equals `"other"`]]; `note` follows Form 4; `src` follows Form 4; `value` follows Form 5; additional properties forbidden.
- Form 2: required `note`.
- Form 3: not Form 2.
- Form 4: type "string"; minLength `1`; pattern `"\\S"`.
- Form 5: the logical value form selected by the using field.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.predictions.control_type`][re43736ee].

<a id="contract-ec778b7b3047c1c4"></a>

## Type `wrapper-form:001fdbf3be4c147e`

Meaning: Reusable added source-bound object. The using field supplies its logical value; source-member constraints remain those of this form.

Representation: Use Form 1.
- Form 1: type "object"; members `basis_quote`, `paraphrase`, `src`, `value`; required `src`, `value`; `paraphrase` equals `true`; allOf [Form 2]; `basis_quote` follows Form 3; `paraphrase` follows Form 4; `src` follows Form 5; `value` follows Form 6; additional properties forbidden; when `basis_quote` exists, requires `paraphrase`.
- Form 2: then Form 7 when [has `this record.paraphrase`].
- Form 3: type "string"; minLength `1`; pattern `"\\S"`.
- Form 4: const true.
- Form 5: anyOf [Form 3, Form 8].
- Form 6: the logical value form selected by the using field.
- Form 7: required `basis_quote`.
- Form 8: type "null".

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.provenance.origin_method`][rd82997b1].

<a id="contract-a0cf285ea7f32eb8"></a>

## Type `wrapper-form:47e711d67de6bd31`

Meaning: Reusable added source-bound object. The using field supplies its logical value; source-member constraints remain those of this form.

Representation: Use Form 1.
- Form 1: type "object"; members `basis_quote`, `paraphrase`, `src`, `value`; required `src`, `value`; `paraphrase` equals `true`; allOf [Form 2]; `basis_quote` follows Form 3; `paraphrase` follows Form 4; `src` follows Form 5; `value` follows Form 6; additional properties forbidden; when `basis_quote` exists, requires `paraphrase`; when `paraphrase` exists, requires `basis_quote`.
- Form 2: then Form 7 when [has `this record.paraphrase`].
- Form 3: type "string"; minLength `1`; pattern `"\\S"`.
- Form 4: const true.
- Form 5: anyOf [Form 3, Form 8].
- Form 6: the logical value form selected by the using field.
- Form 7: members `src`, `value`; `src` follows Form 3; `value` follows Form 9.
- Form 8: type "null".
- Form 9: type "string".

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.provenance.transformation`][r626594f9].

<a id="contract-7e165fe1ce1c4e12"></a>

## Type `wrapper-form:ce270c703814015c`

Meaning: Reusable author source-bound object. The using field supplies its logical value; source-member constraints remain those of this form.

Representation: Use Form 1.
- Form 1: type "object"; members `component_locators`, `locator`, `value`; required `locator`, `value`; `component_locators` follows Form 2; `locator` follows Form 3; `value` follows Form 4; additional properties forbidden.
- Form 2: type "object"; property_names Form 5; additional properties Form 3; minProperties `1`.
- Form 3: type "string"; minLength `1`; pattern `"\\S"`.
- Form 4: the logical value form selected by the using field.
- Form 5: type "string"; pattern `"^/(?:[^~/]|~[01])*(?:/(?:[^~/]|~[01])*)*(?![\\s\\S])"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`author: author.core.base_rate`][r784cd024], [`author: evidence.lines.replication`][rf52a2fd4], [`author: evidence.references.funding_coi`][r78eda25b], [`author: author.predictions.existing_data_tests`][re332662e], [`author: author.predictions.resolution`][rff7573e1], [`author: author.profile.human_testability`][r41a7b478].

<a id="contract-5663a3d864e58ea5"></a>

## Type `wrapper-form:96ac0c1dc61df172`

Meaning: Reusable author source-bound object. The using field supplies its logical value; source-member constraints remain those of this form.

Representation: Use Form 1.
- Form 1: type "object"; members `locator`, `src`, `value`; required `locator`, `value`; `locator` follows Form 2; `src` follows Form 3; `value` follows Form 4; additional properties forbidden.
- Form 2: type "string"; minLength `1`; pattern `"\\S"`.
- Form 3: type "string".
- Form 4: the logical value form selected by the using field.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`author: author.core.context`][r5e16e159], [`author: evidence.lines.items`][r723c5e5f], [`author: mechanism.steps.evidence_refs`][rb53bfa94], [`author: profile.combination.components`][r4f72dfdc], [`author: author.provenance.contributions`][r4bf1c75a], [`author: author.provenance.field_sources`][r754748b6], [`author: author.provenance.inspiration_refs`][rba6ae634], [`author: author.provenance.parent_refs`][r52b6009c].

<a id="contract-605266e7d5fb3dec"></a>

## Type `type:$defs/BudgetNullReason`

Meaning: Closed reason for a null budget total: runtime counter unavailable, partial observed scope, counter failure, unestablished origin when importing an existing record, or token inapplicability when no language model was used anywhere in the complete producing scope. The selected field and card conditions restrict the last reason; the reason does not establish counter truth.

Representation: Use Form 1.
- Form 1: type "string"; enum ["producer_runtime_does_not_expose","partial_count","counter_failed","count_origin_unestablished","not_applicable_no_language_model"].

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`budget.unknown_reasons.http_requests`][r6493689f], [`budget.unknown_reasons.input_tokens`][rb31fe366], [`budget.unknown_reasons.model_calls`][rc389e8b5], [`budget.unknown_reasons.output_tokens`][r9d9caf24].

<a id="contract-65fc8171f9ed0fd0"></a>

## Field `type:added:core.uncertainties[]:children/value`

Meaning: The selected core list form retains its existing record meaning. The child-only form requires its own source on every record and forbids a parent source or assessment; see [Child-sourced core lists](README.md#child-sourced-core-lists).

Representation: Use Form 1.
- Form 1: type "array"; items Form 2; minItems `1`.
- Form 2: type "object"; members `assessment_status`, `consequence`, `id`, `kind`, `question`, `resolution_test_ref`, `src`, `target_ref`; required `id`, `question`, `src`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/added:core.uncertainties[]:children](serialized-types.md#contract-792af9e0a1edfa8f).
- Using fields: [`added: added.core.uncertainties`][rce21d76a].

<a id="contract-1de8f1f5db130aec"></a>

## Field `type:added:core.uncertainties[]:children:value[]/id`

Meaning: The selected core list form retains its existing record meaning. The child-only form requires its own source on every record and forbids a parent source or assessment; see [Child-sourced core lists](README.md#child-sourced-core-lists).

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/added:core.uncertainties[]:children](serialized-types.md#contract-792af9e0a1edfa8f).
- Using fields: [`core.uncertainties.id`][r8296628e].

<a id="contract-bca24bc6675b958c"></a>

## Field `type:added:core.uncertainties[]:children:value[]/question`

Meaning: The selected core list form retains its existing record meaning. The child-only form requires its own source on every record and forbids a parent source or assessment; see [Child-sourced core lists](README.md#child-sourced-core-lists).

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/added:core.uncertainties[]:children](serialized-types.md#contract-792af9e0a1edfa8f).
- Using fields: [`core.uncertainties.question`][raf4ab4da].

<a id="contract-9683dc5ff1bc9f4d"></a>

## Field `type:added:core.uncertainties[]:children:value[]/src`

Meaning: The selected core list form retains its existing record meaning. The child-only form requires its own source on every record and forbids a parent source or assessment; see [Child-sourced core lists](README.md#child-sourced-core-lists).

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/added:core.uncertainties[]:children](serialized-types.md#contract-792af9e0a1edfa8f).
- Using fields: [`added: added.core.uncertainties`][rce21d76a].

<a id="contract-707d105627d19a8c"></a>

## Field `type:added:core.alternative_explanations[]:children/value`

Meaning: The selected core list form retains its existing record meaning. The child-only form requires its own source on every record and forbids a parent source or assessment; see [Child-sourced core lists](README.md#child-sourced-core-lists).

Representation: Use Form 1.
- Form 1: type "array"; items Form 2; minItems `1`.
- Form 2: type "object"; members `claim_or_ref`, `distinguishing_prediction_refs`, `id`, `shared_observation_refs`, `src`, `unresolved_reason`; required `claim_or_ref`, `src`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/added:core.alternative_explanations[]:children](serialized-types.md#contract-885ec0c94f441146).
- Using fields: [`added: added.core.alternative_explanations`][r4eb1a5db].

<a id="contract-6d55163f68daed7e"></a>

## Field `type:added:core.alternative_explanations[]:children:value[]/claim_or_ref`

Meaning: The selected core list form retains its existing record meaning. The child-only form requires its own source on every record and forbids a parent source or assessment; see [Child-sourced core lists](README.md#child-sourced-core-lists).

Representation: Use Form 1.
- Form 1: oneOf [Form 2, Form 3].
- Form 2: type "object"; members `kind`, `text`; required `kind`, `text`; `kind` equals `"literal"`; additional properties forbidden.
- Form 3: type "object"; members `kind`, `ref`; required `kind`, `ref`; `kind` equals `"reference"`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/added:core.alternative_explanations[]:children](serialized-types.md#contract-885ec0c94f441146).
- Using fields: [`core.alternative_explanations.claim_or_ref`][rbf924606].

<a id="contract-d01fd292c99ff62c"></a>

## Field `type:added:core.alternative_explanations[]:children:value[]/src`

Meaning: The selected core list form retains its existing record meaning. The child-only form requires its own source on every record and forbids a parent source or assessment; see [Child-sourced core lists](README.md#child-sourced-core-lists).

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/added:core.alternative_explanations[]:children](serialized-types.md#contract-885ec0c94f441146).
- Using fields: [`added: added.core.alternative_explanations`][r4eb1a5db].

<a id="contract-52c8ad971bb4162e"></a>

## Field `type:added:core.alternative_explanations[]:children:value[].claim_or_ref/kind`

Meaning: The selected core list form retains its existing record meaning. The child-only form requires its own source on every record and forbids a parent source or assessment; see [Child-sourced core lists](README.md#child-sourced-core-lists).

Representation: Use Form 1 or Form 2.
- Form 1: const "literal".
- Form 2: const "reference".

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/added:core.alternative_explanations[]:children](serialized-types.md#contract-885ec0c94f441146).
- Using fields: [`alternative_explanations.claim_or_ref.kind`][r4df70336].

<a id="contract-ae8f92e595e47adb"></a>

## Field `type:added:core.alternative_explanations[]:children:value[].claim_or_ref/text`

Meaning: The selected core list form retains its existing record meaning. The child-only form requires its own source on every record and forbids a parent source or assessment; see [Child-sourced core lists](README.md#child-sourced-core-lists).

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/added:core.alternative_explanations[]:children](serialized-types.md#contract-885ec0c94f441146).
- Using fields: [`alternative_explanations.claim_or_ref.text`][rd05da540].

<a id="contract-34af3eaa6e29aa9c"></a>

## Field `type:added:core.alternative_explanations[]:children:value[].claim_or_ref/ref`

Meaning: The selected core list form retains its existing record meaning. The child-only form requires its own source on every record and forbids a parent source or assessment; see [Child-sourced core lists](README.md#child-sourced-core-lists).

Representation: Use Form 1.
- Form 1: the [$defs/reference](serialized-types.md#contract-fcabd8185281480c) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/added:core.alternative_explanations[]:children](serialized-types.md#contract-885ec0c94f441146).
- Using fields: [`alternative_explanations.claim_or_ref.ref`][r2447f800].

<a id="contract-f4de5dc85cae9e9e"></a>

## Field `type:added:core.explains[]:children/value`

Meaning: The selected core list form retains its existing record meaning. The child-only form requires its own source on every record and forbids a parent source or assessment; see [Child-sourced core lists](README.md#child-sourced-core-lists).

Representation: Use Form 1.
- Form 1: type "array"; items Form 2; minItems `1`.
- Form 2: type "object"; members `atom_refs`, `id`, `mode`, `observation`, `observation_ref`, `prediction_refs`, `rival_ref`, `src`, `status`; required `id`, `mode`, `observation`, `src`, `status`; `mode` is one of `"direct"`, `"consequence"`; `status` is one of `"unexplained"`, `"contested"`, `"explained_by_rival"`, `"explained"`; anyOf [Form 3, Form 4]; then Form 5 when [if `this record.status` is present, it equals `"explained_by_rival"`]; else Form 6 unless [if `this record.status` is present, it equals `"explained_by_rival"`]; additional properties forbidden.
- Form 3: required `atom_refs`.
- Form 4: required `prediction_refs`.
- Form 5: required `rival_ref`.
- Form 6: not Form 5.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/added:core.explains[]:children](serialized-types.md#contract-1b2f65f7e69c552c).
- Using fields: [`added: added.core.explains`][r7ebfb159].

<a id="contract-5d32fe6629d6363e"></a>

## Field `type:added:core.explains[]:children:value[]/id`

Meaning: The selected core list form retains its existing record meaning. The child-only form requires its own source on every record and forbids a parent source or assessment; see [Child-sourced core lists](README.md#child-sourced-core-lists).

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/added:core.explains[]:children](serialized-types.md#contract-1b2f65f7e69c552c).
- Using fields: [`core.explains.id`][rf9e63d13].

<a id="contract-6005e9aadc0fc8d9"></a>

## Field `type:added:core.explains[]:children:value[]/observation`

Meaning: The selected core list form retains its existing record meaning. The child-only form requires its own source on every record and forbids a parent source or assessment; see [Child-sourced core lists](README.md#child-sourced-core-lists).

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/added:core.explains[]:children](serialized-types.md#contract-1b2f65f7e69c552c).
- Using fields: [`core.explains.observation`][rc02d206a].

<a id="contract-71c465754e8a7f15"></a>

## Field `type:added:core.explains[]:children:value[]/status`

Meaning: The selected core list form retains its existing record meaning. The child-only form requires its own source on every record and forbids a parent source or assessment; see [Child-sourced core lists](README.md#child-sourced-core-lists).

Representation: Use Form 1.
- Form 1: enum ["unexplained","contested","explained_by_rival","explained"].

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/added:core.explains[]:children](serialized-types.md#contract-1b2f65f7e69c552c).
- Using fields: [`core.explains.status`][ra17df375].

<a id="contract-a960e82f0fd4084b"></a>

## Field `type:added:core.explains[]:children:value[]/mode`

Meaning: The selected core list form retains its existing record meaning. The child-only form requires its own source on every record and forbids a parent source or assessment; see [Child-sourced core lists](README.md#child-sourced-core-lists).

Representation: Use Form 1.
- Form 1: enum ["direct","consequence"].

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/added:core.explains[]:children](serialized-types.md#contract-1b2f65f7e69c552c).
- Using fields: [`core.explains.mode`][re9dac243].

<a id="contract-019c94aecd9547cb"></a>

## Field `type:added:core.explains[]:children:value[]/src`

Meaning: The selected core list form retains its existing record meaning. The child-only form requires its own source on every record and forbids a parent source or assessment; see [Child-sourced core lists](README.md#child-sourced-core-lists).

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/added:core.explains[]:children](serialized-types.md#contract-1b2f65f7e69c552c).
- Using fields: [`added: added.core.explains`][r7ebfb159].

<a id="contract-d1a09dc23752903a"></a>

## Field `type:added:core.explains[]:children:value[]/atom_refs`

Meaning: The selected core list form retains its existing record meaning. The child-only form requires its own source on every record and forbids a parent source or assessment; see [Child-sourced core lists](README.md#child-sourced-core-lists).

Representation: Use Form 1.
- Form 1: type "array"; items Form 2; minItems `1`; uniqueItems `true`.
- Form 2: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/added:core.explains[]:children](serialized-types.md#contract-1b2f65f7e69c552c).
- Using fields: [`core.explains.atom_refs`][r50cfa1c4].

<a id="contract-c03288c7b6096712"></a>

## Field `type:added:core.explains[]:children:value[]/prediction_refs`

Meaning: The selected core list form retains its existing record meaning. The child-only form requires its own source on every record and forbids a parent source or assessment; see [Child-sourced core lists](README.md#child-sourced-core-lists).

Representation: Use Form 1.
- Form 1: type "array"; items Form 2; minItems `1`; uniqueItems `true`.
- Form 2: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/added:core.explains[]:children](serialized-types.md#contract-1b2f65f7e69c552c).
- Using fields: [`core.explains.prediction_refs`][rd4a5d8df].

<a id="contract-e0422aab6e83ddee"></a>

## Field `type:added:core.explains[]:children:value[]/rival_ref`

Meaning: The selected core list form retains its existing record meaning. The child-only form requires its own source on every record and forbids a parent source or assessment; see [Child-sourced core lists](README.md#child-sourced-core-lists).

Representation: Use Form 1.
- Form 1: the [$defs/reference](serialized-types.md#contract-fcabd8185281480c) representation.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/added:core.explains[]:children](serialized-types.md#contract-1b2f65f7e69c552c).
- Using fields: [`core.explains.rival_ref`][r5caf4c5c].

<a id="contract-087bac279d94c80a"></a>

## Field `type:added:core.opens[]:children/value`

Meaning: The selected core list form retains its existing record meaning. The child-only form requires its own source on every record and forbids a parent source or assessment; see [Child-sourced core lists](README.md#child-sourced-core-lists).

Representation: Use Form 1.
- Form 1: type "array"; items Form 2; minItems `1`.
- Form 2: type "object"; members `atom_refs`, `enabling_method`, `id`, `new_question`, `src`, `why_not_askable_today`; required `atom_refs`, `id`, `new_question`, `src`, `why_not_askable_today`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/added:core.opens[]:children](serialized-types.md#contract-ef4885b922dee994).
- Using fields: [`added: added.core.opens`][r81fba494].

<a id="contract-4614ed494fc39e0f"></a>

## Field `type:added:core.opens[]:children:value[]/id`

Meaning: The selected core list form retains its existing record meaning. The child-only form requires its own source on every record and forbids a parent source or assessment; see [Child-sourced core lists](README.md#child-sourced-core-lists).

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/added:core.opens[]:children](serialized-types.md#contract-ef4885b922dee994).
- Using fields: [`core.opens.id`][rf06dbd97].

<a id="contract-7c5c6bd8ef8085d6"></a>

## Field `type:added:core.opens[]:children:value[]/new_question`

Meaning: The selected core list form retains its existing record meaning. The child-only form requires its own source on every record and forbids a parent source or assessment; see [Child-sourced core lists](README.md#child-sourced-core-lists).

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/added:core.opens[]:children](serialized-types.md#contract-ef4885b922dee994).
- Using fields: [`core.opens.new_question`][r42b63854].

<a id="contract-5e3f56d2a69e26bc"></a>

## Field `type:added:core.opens[]:children:value[]/why_not_askable_today`

Meaning: The selected core list form retains its existing record meaning. The child-only form requires its own source on every record and forbids a parent source or assessment; see [Child-sourced core lists](README.md#child-sourced-core-lists).

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/added:core.opens[]:children](serialized-types.md#contract-ef4885b922dee994).
- Using fields: [`core.opens.why_not_askable_today`][rf5c7232d].

<a id="contract-19666f9fcd2f1b3e"></a>

## Field `type:added:core.opens[]:children:value[]/atom_refs`

Meaning: The selected core list form retains its existing record meaning. The child-only form requires its own source on every record and forbids a parent source or assessment; see [Child-sourced core lists](README.md#child-sourced-core-lists).

Representation: Use Form 1.
- Form 1: type "array"; items Form 2; minItems `1`; uniqueItems `true`.
- Form 2: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/added:core.opens[]:children](serialized-types.md#contract-ef4885b922dee994).
- Using fields: [`core.opens.atom_refs`][r7cc11262].

<a id="contract-f92b1b77602955b8"></a>

## Field `type:added:core.opens[]:children:value[]/src`

Meaning: The selected core list form retains its existing record meaning. The child-only form requires its own source on every record and forbids a parent source or assessment; see [Child-sourced core lists](README.md#child-sourced-core-lists).

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Member forms: [type:$defs/added:core.opens[]:children](serialized-types.md#contract-ef4885b922dee994).
- Using fields: [`added: added.core.opens`][r81fba494].

<a id="contract-792af9e0a1edfa8f"></a>

## Type `type:$defs/added:core.uncertainties[]:children`

Meaning: Child-only added uncertainties list: a nonempty value-only record array, every record with its own valid resolved source, without a parent passage claim or assessment. Requires the explicit known 1.4.2 release selector; see [Child-sourced core lists](README.md#child-sourced-core-lists).

Representation: Use Form 1.
- Form 1: type "object"; members `value`; required `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.core.uncertainties`][rce21d76a].

<a id="contract-885ec0c94f441146"></a>

## Type `type:$defs/added:core.alternative_explanations[]:children`

Meaning: Child-only added alternative_explanations list: a nonempty value-only record array, every record with its own valid resolved source, without a parent passage claim or assessment. Requires the explicit known 1.4.2 release selector; see [Child-sourced core lists](README.md#child-sourced-core-lists).

Representation: Use Form 1.
- Form 1: type "object"; members `value`; required `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.core.alternative_explanations`][r4eb1a5db].

<a id="contract-1b2f65f7e69c552c"></a>

## Type `type:$defs/added:core.explains[]:children`

Meaning: Child-only added explains list: a nonempty value-only record array, every record with its own valid resolved source, without a parent passage claim or assessment. Requires the explicit known 1.4.2 release selector; see [Child-sourced core lists](README.md#child-sourced-core-lists).

Representation: Use Form 1.
- Form 1: type "object"; members `value`; required `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.core.explains`][r7ebfb159].

<a id="contract-ef4885b922dee994"></a>

## Type `type:$defs/added:core.opens[]:children`

Meaning: Child-only added opens list: a nonempty value-only record array, every record with its own valid resolved source, without a parent passage claim or assessment. Requires the explicit known 1.4.2 release selector; see [Child-sourced core lists](README.md#child-sourced-core-lists).

Representation: Use Form 1.
- Form 1: type "object"; members `value`; required `value`; additional properties forbidden.

Applicability: Applies wherever this contract is selected; using fields state their applicability.
- Using fields: [`added: added.core.opens`][r81fba494].

## Link index

[r00704707]: serialized-uses.md#contract-00704707a32d9d04
[r00c4b79c]: serialized-uses.md#contract-00c4b79c5487e2b4
[r00d2da8d]: serialized-uses.md#contract-00d2da8dc5f5ffd5
[r020a59da]: serialized-uses.md#contract-020a59da3158faa3
[r02952cf0]: serialized-uses.md#contract-02952cf0f84312aa
[r030df871]: serialized-uses.md#contract-030df871f3efcf06
[r0389b98b]: serialized-uses.md#contract-0389b98bed4e8008
[r0392d92d]: serialized-uses.md#contract-0392d92da75da4f2
[r0426aa2c]: serialized-uses.md#contract-0426aa2c10ac513c
[r044f89e7]: serialized-uses.md#contract-044f89e707720a98
[r063ca88d]: serialized-uses.md#contract-063ca88d286f362c
[r06fb2411]: serialized-uses.md#contract-06fb24117c15af95
[r07491351]: serialized-uses.md#contract-074913518bdcb081
[r075ca6af]: serialized-uses.md#contract-075ca6af0a5b0206
[r083579f7]: serialized-uses.md#contract-083579f7caec5078
[r092d814a]: serialized-uses.md#contract-092d814a9d62b625
[r0993bc7b]: serialized-uses.md#contract-0993bc7be3793977
[r09c98238]: serialized-uses.md#contract-09c98238f4841220
[r0a395ef5]: serialized-uses.md#contract-0a395ef5885b89c4
[r0a8e72e3]: serialized-scientific-fields.md#contract-0a8e72e3e0485ae7
[r0b84bc23]: serialized-uses.md#contract-0b84bc23f7943761
[r0bcbf4cb]: serialized-uses.md#contract-0bcbf4cbde7aac78
[r0d73818c]: serialized-uses.md#contract-0d73818cbae3dcaf
[r0d8d5bc9]: serialized-uses.md#contract-0d8d5bc9e6722908
[r0db65648]: serialized-fields.md#contract-0db65648ef83cac0
[r0dc80d7e]: serialized-uses.md#contract-0dc80d7e1c723b8f
[r0fff25f4]: serialized-scientific-fields.md#contract-0fff25f40d4032de
[r1055a967]: serialized-uses.md#contract-1055a96767db5e80
[r11110f67]: serialized-uses.md#contract-11110f671d894036
[r119d3a62]: serialized-uses.md#contract-119d3a62af985894
[r11bc43a7]: serialized-uses.md#contract-11bc43a77d13f835
[r11dfdd24]: serialized-fields.md#contract-11dfdd24aa875532
[r11e8ee2e]: serialized-uses.md#contract-11e8ee2ee3470207
[r1297235f]: serialized-uses.md#contract-1297235fcf2a7bd6
[r130036cb]: serialized-uses.md#contract-130036cb79a185d5
[r1510ba37]: serialized-uses.md#contract-1510ba37544607a0
[r164b47e6]: serialized-uses.md#contract-164b47e6d2b24583
[r16b0ba33]: serialized-scientific-fields.md#contract-16b0ba33e17c39a4
[r16d3ff20]: serialized-uses.md#contract-16d3ff205482748f
[r17797ef6]: serialized-uses.md#contract-17797ef6b56dae59
[r17f69ee5]: serialized-uses.md#contract-17f69ee5ae02e818
[r188ca2c1]: serialized-uses.md#contract-188ca2c1aa8717c5
[r18c0c91f]: serialized-uses.md#contract-18c0c91f58aabc78
[r18febd1a]: serialized-uses.md#contract-18febd1a84fb545e
[r190c2f46]: serialized-uses.md#contract-190c2f46808e842e
[r19255e84]: serialized-uses.md#contract-19255e843717a1af
[r198e2efa]: serialized-uses.md#contract-198e2efa6c5ae22a
[r19f5128c]: serialized-uses.md#contract-19f5128c92364736
[r1a5af6f1]: serialized-uses.md#contract-1a5af6f117397461
[r1b3cb590]: serialized-uses.md#contract-1b3cb59087ca7244
[r1cfac646]: serialized-uses.md#contract-1cfac646b147370b
[r1d06a002]: serialized-uses.md#contract-1d06a002e289fa29
[r1d35ef5f]: serialized-uses.md#contract-1d35ef5f3c440037
[r1d4aaea1]: serialized-uses.md#contract-1d4aaea1ee09f898
[r1f52d6fb]: serialized-uses.md#contract-1f52d6fb8ff7f115
[r1f87d399]: serialized-fields.md#contract-1f87d399868b088c
[r1ff294f5]: serialized-fields.md#contract-1ff294f5abfb4409
[r2019a6e0]: serialized-uses.md#contract-2019a6e0a289a897
[r2041b7e6]: serialized-uses.md#contract-2041b7e6342adec6
[r2044d483]: serialized-uses.md#contract-2044d48328aff056
[r20f45f69]: serialized-uses.md#contract-20f45f6938183ddd
[r22402389]: serialized-uses.md#contract-22402389c65e70c8
[r227ae4fd]: serialized-uses.md#contract-227ae4fd7588ed97
[r22d3768c]: serialized-uses.md#contract-22d3768c15cd5d9d
[r236ff4af]: serialized-uses.md#contract-236ff4afe008a0bd
[r23b67d0c]: serialized-uses.md#contract-23b67d0cc5424d93
[r2447f800]: serialized-scientific-fields.md#contract-2447f800834f0603
[r25515d0f]: serialized-uses.md#contract-25515d0fdbdd0968
[r260bf677]: serialized-uses.md#contract-260bf67722d0b557
[r276f3ad8]: serialized-uses.md#contract-276f3ad86632ef30
[r2892ea3e]: serialized-uses.md#contract-2892ea3efc7e8ddf
[r2894bec7]: serialized-uses.md#contract-2894bec7f1de0627
[r28af85a9]: serialized-uses.md#contract-28af85a9eb0ca31e
[r28b7a1bc]: serialized-uses.md#contract-28b7a1bca2934bd1
[r2b3287f6]: serialized-uses.md#contract-2b3287f659f9d529
[r2b5e425b]: serialized-uses.md#contract-2b5e425b3cab1813
[r2b6ede26]: serialized-uses.md#contract-2b6ede26b30d84dc
[r2cc25524]: serialized-uses.md#contract-2cc255248ed762b9
[r2d497ae5]: serialized-uses.md#contract-2d497ae54f2b8d8d
[r2e603ce1]: serialized-uses.md#contract-2e603ce1f9e88148
[r2e62e4b5]: serialized-scientific-fields.md#contract-2e62e4b520b8c1ff
[r2f985989]: serialized-uses.md#contract-2f985989337357ae
[r3025d9ec]: serialized-uses.md#contract-3025d9ece2d60c8f
[r31543055]: serialized-uses.md#contract-3154305557eff410
[r322565b7]: serialized-uses.md#contract-322565b784ea5d8f
[r3240137a]: serialized-uses.md#contract-3240137a7b999eb0
[r32657d7e]: serialized-uses.md#contract-32657d7e58393060
[r34206ea9]: serialized-uses.md#contract-34206ea92d983483
[r34c952c4]: serialized-uses.md#contract-34c952c467ac4f8e
[r356656fb]: serialized-uses.md#contract-356656fb23663083
[r358f697e]: serialized-uses.md#contract-358f697ea685834e
[r3659ba26]: serialized-uses.md#contract-3659ba266f9a6a4c
[r36bad89b]: serialized-scientific-fields.md#contract-36bad89b42c0d94c
[r3710917d]: serialized-uses.md#contract-3710917d993155c9
[r38d2153b]: serialized-uses.md#contract-38d2153b4175d6a2
[r38d36298]: serialized-uses.md#contract-38d36298d1858d1e
[r393b06fb]: serialized-uses.md#contract-393b06fb518dc0f5
[r3a2ca2af]: serialized-uses.md#contract-3a2ca2af03ab1909
[r3b309c3e]: serialized-uses.md#contract-3b309c3e3754b21b
[r3b5e078a]: serialized-uses.md#contract-3b5e078ac72e4896
[r3d19b23d]: serialized-uses.md#contract-3d19b23d6a3f33c7
[r3fe5edd2]: serialized-uses.md#contract-3fe5edd2f5cb5061
[r403ab54c]: serialized-scientific-fields.md#contract-403ab54c744d36fc
[r405ba2d5]: serialized-uses.md#contract-405ba2d5fceee628
[r40b0dac4]: serialized-uses.md#contract-40b0dac45359958e
[r41a7b478]: serialized-uses.md#contract-41a7b478c1cf43cc
[r41bf32b7]: serialized-uses.md#contract-41bf32b7f3ebd255
[r4284eef5]: serialized-uses.md#contract-4284eef5501ccbe3
[r42ab80c5]: serialized-scientific-fields.md#contract-42ab80c5b940f54a
[r42abe999]: serialized-uses.md#contract-42abe9992805e1b2
[r42b63854]: serialized-scientific-fields.md#contract-42b63854adada601
[r434fabbb]: serialized-uses.md#contract-434fabbbafdbec4b
[r46e3a951]: serialized-uses.md#contract-46e3a951915ff4c6
[r46e3c7b3]: serialized-uses.md#contract-46e3c7b3f407e795
[r4759b59c]: serialized-uses.md#contract-4759b59c139ef40f
[r486b2c60]: serialized-uses.md#contract-486b2c60413f57f6
[r49add4c8]: serialized-uses.md#contract-49add4c872108e3b
[r4a2a843d]: serialized-uses.md#contract-4a2a843d95c6b601
[r4ac4a998]: serialized-uses.md#contract-4ac4a9985f244bde
[r4b146f81]: serialized-uses.md#contract-4b146f812310b1a6
[r4bf1c75a]: serialized-uses.md#contract-4bf1c75ac52e0dc4
[r4c6aa0ad]: serialized-uses.md#contract-4c6aa0adc05fad33
[r4c9368f8]: serialized-uses.md#contract-4c9368f8ec4a90c7
[r4cec09ab]: serialized-uses.md#contract-4cec09ab9da1cec0
[r4d161d65]: serialized-uses.md#contract-4d161d65489ffb3d
[r4d36ba21]: serialized-scientific-fields.md#contract-4d36ba21ea4d5361
[r4df70336]: serialized-scientific-fields.md#contract-4df703366186b923
[r4eb1a5db]: serialized-uses.md#contract-4eb1a5dbc9a8ee6c
[r4f43adde]: serialized-uses.md#contract-4f43adde52ac98f8
[r4f72dfdc]: serialized-uses.md#contract-4f72dfdc0f8023f2
[r4ff23520]: serialized-uses.md#contract-4ff2352077358103
[r502f7cf8]: serialized-uses.md#contract-502f7cf85fdb1f11
[r503758b6]: serialized-uses.md#contract-503758b6b9e8dc13
[r50cfa1c4]: serialized-scientific-fields.md#contract-50cfa1c45cc7be4a
[r50d5aed1]: serialized-uses.md#contract-50d5aed17a17c496
[r51b0135b]: serialized-uses.md#contract-51b0135baeb5c089
[r52b6009c]: serialized-uses.md#contract-52b6009ccdc6258e
[r53351de2]: serialized-uses.md#contract-53351de29d4aea95
[r53adeeab]: serialized-uses.md#contract-53adeeabc829f44f
[r5460c9ee]: serialized-uses.md#contract-5460c9eee9fa1ecc
[r54f0d370]: serialized-uses.md#contract-54f0d3708095cb95
[r551924ae]: serialized-uses.md#contract-551924ae28bd2b94
[r57182733]: serialized-uses.md#contract-57182733b46a8488
[r598744b1]: serialized-uses.md#contract-598744b1139caf93
[r59f3653e]: serialized-uses.md#contract-59f3653ed8167186
[r5a371021]: serialized-uses.md#contract-5a371021eedc3790
[r5aaa4385]: serialized-uses.md#contract-5aaa438531edde62
[r5aaffc96]: serialized-uses.md#contract-5aaffc96a1a12bc3
[r5af7acb2]: serialized-uses.md#contract-5af7acb28dc70613
[r5caf4c5c]: serialized-scientific-fields.md#contract-5caf4c5c6b1b832c
[r5e16e159]: serialized-uses.md#contract-5e16e1599385b4a6
[r5f3886d9]: serialized-uses.md#contract-5f3886d979d0f418
[r5f51b6e2]: serialized-uses.md#contract-5f51b6e2c29b3fd0
[r5fb43598]: serialized-uses.md#contract-5fb43598a39b95b6
[r60308c5a]: serialized-uses.md#contract-60308c5a708dec34
[r60814368]: serialized-uses.md#contract-608143685360cc23
[r60c47100]: serialized-uses.md#contract-60c47100e0bc9d7f
[r61d11019]: serialized-uses.md#contract-61d110192b4d4b6f
[r62092b9e]: serialized-uses.md#contract-62092b9e3dbcbab8
[r62650a8b]: serialized-uses.md#contract-62650a8ba6e13795
[r626594f9]: serialized-uses.md#contract-626594f918119eb9
[r630ddc93]: serialized-uses.md#contract-630ddc93951a7528
[r638f991d]: serialized-uses.md#contract-638f991daf97b5dd
[r640a84a3]: serialized-uses.md#contract-640a84a33df77a14
[r6493689f]: serialized-fields.md#contract-6493689fab32e86d
[r64acc83d]: serialized-uses.md#contract-64acc83d87a8d9c8
[r65144d26]: serialized-uses.md#contract-65144d2682072317
[r656a4e91]: serialized-uses.md#contract-656a4e91a31c633e
[r657bb978]: serialized-uses.md#contract-657bb978b2d81b82
[r6716f1ca]: serialized-uses.md#contract-6716f1ca2b22d610
[r67ae9b66]: serialized-uses.md#contract-67ae9b66a7f15678
[r67bc5046]: serialized-uses.md#contract-67bc5046d24a84e7
[r689ed239]: serialized-uses.md#contract-689ed239dd5d49d3
[r68f400cb]: serialized-uses.md#contract-68f400cb3d6ba215
[r69693979]: serialized-uses.md#contract-6969397918431b77
[r69dae2d0]: serialized-scientific-fields.md#contract-69dae2d0aabd0968
[r6ad26fad]: serialized-uses.md#contract-6ad26fad117ab1c7
[r6be193ff]: serialized-uses.md#contract-6be193ffb358c255
[r6c6a5998]: serialized-uses.md#contract-6c6a59985e028961
[r6c721a51]: serialized-uses.md#contract-6c721a51bad9a32d
[r6cc5a0bb]: serialized-scientific-fields.md#contract-6cc5a0bbfd193987
[r6d72ada3]: serialized-scientific-fields.md#contract-6d72ada3c8d867b8
[r6d7aba3e]: serialized-uses.md#contract-6d7aba3effc5e791
[r6df217f2]: serialized-uses.md#contract-6df217f22d7a2389
[r6f31bebe]: serialized-uses.md#contract-6f31bebed3e2ebf4
[r705e0ac1]: serialized-uses.md#contract-705e0ac137522b2a
[r723c5e5f]: serialized-uses.md#contract-723c5e5fd1d405a3
[r73027f60]: serialized-scientific-fields.md#contract-73027f60052a20c3
[r74d5828f]: serialized-uses.md#contract-74d5828facf98d00
[r754748b6]: serialized-uses.md#contract-754748b6412e35a9
[r755f0b43]: serialized-uses.md#contract-755f0b434437f260
[r757f9ce2]: serialized-uses.md#contract-757f9ce2d35134f5
[r758ef22f]: serialized-uses.md#contract-758ef22f38fdc12c
[r75a0aa19]: serialized-uses.md#contract-75a0aa19fc48945d
[r770f2637]: serialized-uses.md#contract-770f2637b349b13c
[r772f7a6f]: serialized-uses.md#contract-772f7a6fa2ff9a1a
[r776aaf57]: serialized-uses.md#contract-776aaf57c0cd5aad
[r7795c9a9]: serialized-uses.md#contract-7795c9a9eb0005b5
[r77cbd77c]: serialized-uses.md#contract-77cbd77c4b85f34c
[r77dc3b21]: serialized-uses.md#contract-77dc3b21d728ede7
[r7831cd2e]: serialized-uses.md#contract-7831cd2ea4eab464
[r784cd024]: serialized-uses.md#contract-784cd024d05bcf33
[r7866a7ea]: serialized-uses.md#contract-7866a7ea5bd5c470
[r78905205]: serialized-uses.md#contract-78905205b0477f85
[r78eda25b]: serialized-uses.md#contract-78eda25b445d4ca7
[r797ce0a7]: serialized-uses.md#contract-797ce0a70b5a0ff4
[r7bbc68d0]: serialized-uses.md#contract-7bbc68d023fc6a37
[r7c1796d5]: serialized-uses.md#contract-7c1796d5945a4058
[r7cc11262]: serialized-scientific-fields.md#contract-7cc1126298940be6
[r7d17c823]: serialized-uses.md#contract-7d17c823a6a57af0
[r7e103fd0]: serialized-uses.md#contract-7e103fd053de734d
[r7e82f561]: serialized-scientific-fields.md#contract-7e82f561954e5373
[r7ebfb159]: serialized-uses.md#contract-7ebfb159b4a13a18
[r7f13dabf]: serialized-uses.md#contract-7f13dabf020f5403
[r7f9b8f4b]: serialized-uses.md#contract-7f9b8f4b97675738
[r8083ea50]: serialized-uses.md#contract-8083ea50a1ce37fd
[r80e22b0a]: serialized-uses.md#contract-80e22b0a049e3338
[r811a1548]: serialized-uses.md#contract-811a1548549b8e43
[r817d70ce]: serialized-uses.md#contract-817d70cebbeff55a
[r81fba494]: serialized-uses.md#contract-81fba494c677efad
[r8296628e]: serialized-scientific-fields.md#contract-8296628ecceba309
[r83900c62]: serialized-uses.md#contract-83900c625e66024b
[r83bbb45e]: serialized-uses.md#contract-83bbb45e83cc3cf4
[r844f45e8]: serialized-uses.md#contract-844f45e81d9a23c0
[r8450cbdf]: serialized-uses.md#contract-8450cbdfb028f1a3
[r855b1905]: serialized-uses.md#contract-855b190572016c9b
[r85c9bf1f]: serialized-uses.md#contract-85c9bf1f904e1606
[r85df8bbd]: serialized-uses.md#contract-85df8bbd0fea0c92
[r8693417e]: serialized-uses.md#contract-8693417e94decf0f
[r87f06b61]: serialized-uses.md#contract-87f06b612cc531a2
[r8876245e]: serialized-uses.md#contract-8876245e3ea3ed6b
[r8887ee5b]: serialized-uses.md#contract-8887ee5b160433cf
[r88ae8309]: serialized-uses.md#contract-88ae8309951250f0
[r891ef2f0]: serialized-uses.md#contract-891ef2f0e32e7d07
[r894a8c1e]: serialized-uses.md#contract-894a8c1efa18d58e
[r8b78311c]: serialized-uses.md#contract-8b78311c92fcad81
[r8bef46a6]: serialized-uses.md#contract-8bef46a6a143a85b
[r8c48dd7b]: serialized-scientific-fields.md#contract-8c48dd7ba08f2e97
[r8d11ee42]: serialized-uses.md#contract-8d11ee42825ae886
[r8d1da969]: serialized-scientific-fields.md#contract-8d1da9696e133bac
[r8ea42e6a]: serialized-uses.md#contract-8ea42e6a1cb19a2b
[r904ce700]: serialized-uses.md#contract-904ce70090f100a9
[r9060a7aa]: serialized-uses.md#contract-9060a7aa811fc7d1
[r91c05585]: serialized-uses.md#contract-91c05585ca171a9b
[r929751d5]: serialized-uses.md#contract-929751d5f74a104c
[r92d66c68]: serialized-uses.md#contract-92d66c6872199201
[r9302ccef]: serialized-uses.md#contract-9302ccefc8e5f8f4
[r93122657]: serialized-uses.md#contract-93122657a5248353
[r93a7df0a]: serialized-uses.md#contract-93a7df0ae73b5ccf
[r93ffd5e2]: serialized-scientific-fields.md#contract-93ffd5e25f8aeb91
[r954e49e1]: serialized-uses.md#contract-954e49e1bfc88caf
[r95742a05]: serialized-uses.md#contract-95742a05efd61404
[r95e28fb4]: serialized-uses.md#contract-95e28fb40f54967b
[r95fa86ec]: serialized-uses.md#contract-95fa86ec89d55ece
[r960167d0]: serialized-uses.md#contract-960167d00959f28e
[r96933f80]: serialized-uses.md#contract-96933f805f4456b9
[r97ae8784]: serialized-uses.md#contract-97ae87843adba409
[r97e8ee3a]: serialized-uses.md#contract-97e8ee3a64423916
[r98bb9e81]: serialized-uses.md#contract-98bb9e818b6de1ee
[r9a3069aa]: serialized-uses.md#contract-9a3069aa3b1c954f
[r9a4a86b0]: serialized-uses.md#contract-9a4a86b0d108db76
[r9a5dc3ce]: serialized-uses.md#contract-9a5dc3ce7e2ee24a
[r9b35da42]: serialized-uses.md#contract-9b35da425867a64c
[r9b53bbc9]: serialized-uses.md#contract-9b53bbc92435db9e
[r9b91d427]: serialized-uses.md#contract-9b91d427c83b9e1d
[r9ce94641]: serialized-uses.md#contract-9ce94641dcd3ac5d
[r9d364ab5]: serialized-uses.md#contract-9d364ab51ca6b4cf
[r9d9caf24]: serialized-fields.md#contract-9d9caf247754c52e
[r9e4ebd94]: serialized-uses.md#contract-9e4ebd94c389cf0a
[r9f885021]: serialized-uses.md#contract-9f885021008d4b66
[ra0bb1325]: serialized-uses.md#contract-a0bb13256961584d
[ra0bb9343]: serialized-uses.md#contract-a0bb934331076b3b
[ra0fe4ad6]: serialized-scientific-fields.md#contract-a0fe4ad63a4aefc9
[ra1367499]: serialized-fields.md#contract-a1367499bded2510
[ra163528f]: serialized-uses.md#contract-a163528f51583eef
[ra17df375]: serialized-scientific-fields.md#contract-a17df3751ac21f4b
[ra193e83f]: serialized-uses.md#contract-a193e83fea4d9476
[ra21b760c]: serialized-uses.md#contract-a21b760c00c5697b
[ra3973029]: serialized-uses.md#contract-a39730299ea0dd4f
[ra3f19edf]: serialized-uses.md#contract-a3f19edf91f3a494
[ra479aeaf]: serialized-scientific-fields.md#contract-a479aeafe8e94b85
[ra4831d55]: serialized-scientific-fields.md#contract-a4831d556fd12c52
[ra54292dc]: serialized-scientific-fields.md#contract-a54292dc64152a93
[ra55d0f3d]: serialized-uses.md#contract-a55d0f3d8139490d
[ra663a581]: serialized-uses.md#contract-a663a5812b575267
[ra75c6ab2]: serialized-uses.md#contract-a75c6ab2df7af4f1
[ra75fcfce]: serialized-uses.md#contract-a75fcfcea43a3ac5
[ra9042046]: serialized-uses.md#contract-a904204682425fb4
[ra9353767]: serialized-uses.md#contract-a9353767ce4f0d00
[ra9474fba]: serialized-uses.md#contract-a9474fbad4797c97
[raadb1377]: serialized-uses.md#contract-aadb1377b69cc686
[rab45268b]: serialized-uses.md#contract-ab45268bd9ebf76a
[rac25214c]: serialized-uses.md#contract-ac25214ce3fbe7c3
[racb935b4]: serialized-uses.md#contract-acb935b4bf32fd47
[rad2969d0]: serialized-uses.md#contract-ad2969d04260d2a8
[rad856826]: serialized-uses.md#contract-ad856826560d3355
[rae2f16b8]: serialized-uses.md#contract-ae2f16b81db95db7
[rae5a8ebd]: serialized-uses.md#contract-ae5a8ebd93f423c5
[raea12432]: serialized-uses.md#contract-aea12432eadb02bf
[raf4ab4da]: serialized-scientific-fields.md#contract-af4ab4da3d626fa0
[rafcf02ec]: serialized-uses.md#contract-afcf02ec698bec74
[rb0949681]: serialized-uses.md#contract-b094968162ed1450
[rb0a83226]: serialized-uses.md#contract-b0a83226c075a297
[rb0abbf72]: serialized-uses.md#contract-b0abbf72f782133a
[rb309f8a1]: serialized-uses.md#contract-b309f8a16eb0ec82
[rb31fe366]: serialized-fields.md#contract-b31fe3661ae1961b
[rb375d9a3]: serialized-uses.md#contract-b375d9a33969051b
[rb3e3cec0]: serialized-uses.md#contract-b3e3cec05171b6cd
[rb42288d2]: serialized-uses.md#contract-b42288d25672fd85
[rb47ca6f9]: serialized-uses.md#contract-b47ca6f91f501661
[rb4d5c87f]: serialized-uses.md#contract-b4d5c87f4472d15e
[rb4eaefb9]: serialized-uses.md#contract-b4eaefb907ae8467
[rb53bfa94]: serialized-uses.md#contract-b53bfa94541ba490
[rb54d9ae4]: serialized-uses.md#contract-b54d9ae4d1019e46
[rb7090d21]: serialized-uses.md#contract-b7090d2148205d62
[rb7737977]: serialized-uses.md#contract-b7737977fddba907
[rb78c7a21]: serialized-uses.md#contract-b78c7a2101dca1d5
[rb88e3ba9]: serialized-uses.md#contract-b88e3ba938d78de2
[rb9e76e7f]: serialized-uses.md#contract-b9e76e7f2d8431d3
[rba6ae634]: serialized-uses.md#contract-ba6ae6345ddb514f
[rbab4aaf1]: serialized-uses.md#contract-bab4aaf179cf4d0e
[rbc528cdc]: serialized-uses.md#contract-bc528cdce1c1c999
[rbd7256e4]: serialized-uses.md#contract-bd7256e46f3f68b3
[rbe3b125f]: serialized-uses.md#contract-be3b125fddf57255
[rbe906830]: serialized-uses.md#contract-be906830f54043a7
[rbf403e3b]: serialized-uses.md#contract-bf403e3b87cbb548
[rbf924606]: serialized-scientific-fields.md#contract-bf9246063608c431
[rc02d206a]: serialized-scientific-fields.md#contract-c02d206a9c33f0f4
[rc0670a59]: serialized-uses.md#contract-c0670a597cb62a92
[rc16d44b8]: serialized-uses.md#contract-c16d44b8e5ab636b
[rc2db5ad3]: serialized-uses.md#contract-c2db5ad3165c6bfb
[rc30a4144]: serialized-uses.md#contract-c30a41443286adc7
[rc389e8b5]: serialized-fields.md#contract-c389e8b5e14e2c5d
[rc41f5158]: serialized-uses.md#contract-c41f5158a1ac1fae
[rc48a29c5]: serialized-uses.md#contract-c48a29c50dfd77c5
[rc5018ecf]: serialized-uses.md#contract-c5018ecf54d4c9c7
[rc50fffc5]: serialized-uses.md#contract-c50fffc5d427a099
[rc51d7008]: serialized-uses.md#contract-c51d70080cb04c3d
[rc9842110]: serialized-fields.md#contract-c98421106b027f44
[rca8ca69c]: serialized-uses.md#contract-ca8ca69c9164b2d1
[rcaaa6a5a]: serialized-uses.md#contract-caaa6a5ab1abd7e1
[rcb879aca]: serialized-uses.md#contract-cb879aca500d8c89
[rcbb9552b]: serialized-uses.md#contract-cbb9552bc88c702b
[rcceabc31]: serialized-uses.md#contract-cceabc31c32751b8
[rce21d76a]: serialized-uses.md#contract-ce21d76abb5dc181
[rcf93377c]: serialized-scientific-fields.md#contract-cf93377cdf8957cc
[rd02e1cf4]: serialized-uses.md#contract-d02e1cf4cc4f8743
[rd05da540]: serialized-scientific-fields.md#contract-d05da5402e65ef0b
[rd183da1e]: serialized-uses.md#contract-d183da1ef313ec04
[rd426ca4a]: serialized-uses.md#contract-d426ca4a85af70ab
[rd4a5d8df]: serialized-scientific-fields.md#contract-d4a5d8df21ec07f6
[rd664e4ce]: serialized-uses.md#contract-d664e4ce47657ae4
[rd6effd0c]: serialized-uses.md#contract-d6effd0cd2f20b96
[rd72c2226]: serialized-uses.md#contract-d72c2226c05e2558
[rd742dbcc]: serialized-uses.md#contract-d742dbcc688ec04f
[rd82997b1]: serialized-uses.md#contract-d82997b1dcd333ef
[rda57f633]: serialized-uses.md#contract-da57f633d313e8a6
[rdb4c3c92]: serialized-uses.md#contract-db4c3c92cb858869
[rdb5a308d]: serialized-uses.md#contract-db5a308de316d30a
[rdb62998a]: serialized-scientific-fields.md#contract-db62998a7992e8d6
[rdba7d898]: serialized-uses.md#contract-dba7d89814764365
[rdbbfb242]: serialized-uses.md#contract-dbbfb2420de77fd5
[rdbe88121]: serialized-uses.md#contract-dbe88121e574840d
[rdda09d9c]: serialized-uses.md#contract-dda09d9c7f10110a
[rddf39d9c]: serialized-scientific-fields.md#contract-ddf39d9ce80e5ab5
[rde215dd5]: serialized-uses.md#contract-de215dd5bb067a87
[rdeea4577]: serialized-uses.md#contract-deea45779f7b5ea9
[re12de5a4]: serialized-uses.md#contract-e12de5a4073d8013
[re332662e]: serialized-uses.md#contract-e332662e741a9a83
[re36266c2]: serialized-uses.md#contract-e36266c2054c7d71
[re37a6964]: serialized-uses.md#contract-e37a69646dab83b7
[re38efd33]: serialized-uses.md#contract-e38efd3376fb8678
[re3eafc1d]: serialized-fields.md#contract-e3eafc1ddd96d269
[re43736ee]: serialized-uses.md#contract-e43736eefa2cbd2c
[re4c07c53]: serialized-uses.md#contract-e4c07c53b2cc00b4
[re4d74a04]: serialized-uses.md#contract-e4d74a04ecb8695c
[re52f0934]: serialized-uses.md#contract-e52f0934f1ade67b
[re5da7d1d]: serialized-uses.md#contract-e5da7d1d9b5233b1
[re6eb6225]: serialized-uses.md#contract-e6eb62253d6bced4
[re70b2f3d]: serialized-uses.md#contract-e70b2f3d82c5d1f7
[re745f683]: serialized-uses.md#contract-e745f683a1cd56b9
[re8d4e327]: serialized-uses.md#contract-e8d4e327339c67be
[re915d380]: serialized-uses.md#contract-e915d380ccf093b5
[re9b46a83]: serialized-uses.md#contract-e9b46a8315a6fa55
[re9dac243]: serialized-scientific-fields.md#contract-e9dac24311b3ef54
[rea6f96b6]: serialized-uses.md#contract-ea6f96b62a10fce0
[reb60823a]: serialized-uses.md#contract-eb60823a785603c0
[rebef7f3d]: serialized-uses.md#contract-ebef7f3d0ce11b44
[red2ad0e7]: serialized-uses.md#contract-ed2ad0e70a570ae9
[redf752f5]: serialized-uses.md#contract-edf752f5566e2a5d
[ree3ba5ec]: serialized-uses.md#contract-ee3ba5ec44190c63
[ree9f2378]: serialized-scientific-fields.md#contract-ee9f2378599c75a0
[ref928399]: serialized-uses.md#contract-ef928399db410f53
[refac0341]: serialized-uses.md#contract-efac0341881ccd28
[rf06dbd97]: serialized-scientific-fields.md#contract-f06dbd973acd368a
[rf0ab970d]: serialized-uses.md#contract-f0ab970d7914bf17
[rf0f7f91a]: serialized-uses.md#contract-f0f7f91abfaa2eaa
[rf1e132f2]: serialized-uses.md#contract-f1e132f2bc911ecd
[rf2068261]: serialized-uses.md#contract-f206826116622342
[rf2fada1b]: serialized-uses.md#contract-f2fada1bce076ed1
[rf32302c6]: serialized-uses.md#contract-f32302c61af8e34e
[rf392840b]: serialized-scientific-fields.md#contract-f392840b3c8f15e1
[rf3a2c1c3]: serialized-uses.md#contract-f3a2c1c31b66e4f2
[rf4c2f8a0]: serialized-uses.md#contract-f4c2f8a0b2924fba
[rf52a2fd4]: serialized-uses.md#contract-f52a2fd4d94aabcc
[rf5c7232d]: serialized-scientific-fields.md#contract-f5c7232d27dc9f33
[rf67b203c]: serialized-uses.md#contract-f67b203c8426539a
[rf73fa9e2]: serialized-uses.md#contract-f73fa9e2cf16371a
[rf9e63d13]: serialized-scientific-fields.md#contract-f9e63d13c448b304
[rfa749201]: serialized-uses.md#contract-fa749201239ed641
[rfb3cd935]: serialized-scientific-fields.md#contract-fb3cd935a98ad4c5
[rfd548984]: serialized-scientific-fields.md#contract-fd54898404e3fe2d
[rfd5d1f7a]: serialized-uses.md#contract-fd5d1f7a3ba7a27f
[rfe491adb]: serialized-uses.md#contract-fe491adbbbc79397
[rfe93497e]: serialized-uses.md#contract-fe93497e53b201c3
[rfe9875aa]: serialized-uses.md#contract-fe9875aa04f55d90
[rfebcacea]: serialized-uses.md#contract-febcacea90a7b657
[rff7573e1]: serialized-uses.md#contract-ff7573e117452b56
[rfff80fc2]: serialized-uses.md#contract-fff80fc2c584e082
