# Concrete source-bound using fields

Use the [reading rules](serialized-fields.md#reading-the-contracts) and [JSON index](serialized-field-contracts.json).

<a id="contract-551924ae28bd2b94"></a>

## Field `use:added.layers.appendix.experiment_plan`

Meaning: The added [appendix.experiment_plan](fields.md#appendixexperiment_plan) field.

Representation: use [source object](serialized-types.md#contract-99e41c30d946f032) with value [Logical:TextOrArtifact](serialized-types.md#contract-1dd04ce622a66c35) form.

Applicability: For `added.layers.appendix.experiment_plan`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `appendix` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-6c721a51bad9a32d"></a>

## Field `use:added.layers.appendix.limitations`

Meaning: The added [appendix.limitations](fields.md#appendixlimitations) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:TextAndAttribution](serialized-types.md#contract-c9b7ddb008296d7a) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.appendix.limitations.paraphrase`].

Applicability: For `added.layers.appendix.limitations`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `appendix` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-cbb9552bc88c702b"></a>

## Field `use:added.layers.appendix.rationale`

Meaning: The added [appendix.rationale](fields.md#appendixrationale) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.appendix.rationale`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `appendix` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-2892ea3efc7e8ddf"></a>

## Field `use:added.layers.appendix.source_extensions`

Meaning: The added [appendix.source_extensions](fields.md#appendixsource_extensions) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: type "string".
- Form 3: the [$defs/Logical:SourceExtension](serialized-types.md#contract-86567fd1dde7ba35) representation.
- Form 4: type "array"; items Form 3; minItems `1`.
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.appendix.source_extensions.paraphrase`].

Applicability: For `added.layers.appendix.source_extensions`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `appendix` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-4eb1a5dbc9a8ee6c"></a>

## Field `use:added.layers.core.alternative_explanations`

Meaning: The added [core.alternative_explanations](fields.md) field.

Representation: Use Form 1 or Form 2 or Form 3 or Form 4 or Form 5 or Form 6.
- Form 1: oneOf [Form 3, Form 7].
- Form 2: type "array"; items Form 8; minItems `1`.
- Form 3: the [$defs/added:core.alternative_explanations[]](serialized-types.md#contract-a74f0228af839550) representation.
- Form 4: members `value`; `value` follows Form 5.
- Form 5: items Form 9.
- Form 6: type "array"; items Form 10; minItems `1`.
- Form 7: the [$defs/added:core.alternative_explanations[]:children](serialized-types.md#contract-885ec0c94f441146) representation.
- Form 8: type "object"; members `claim_or_ref`, `distinguishing_prediction_refs`, `id`, `shared_observation_refs`, `src`, `unresolved_reason`; required `claim_or_ref`; additional properties forbidden.
- Form 9: not Form 11.
- Form 10: type "object"; members `claim_or_ref`, `distinguishing_prediction_refs`, `id`, `shared_observation_refs`, `src`, `unresolved_reason`; required `claim_or_ref`, `src`; additional properties forbidden.
- Form 11: anyOf [Form 12, Form 13].
- Form 12: required `src`.
- Form 13: required `id`.
- field follows Form 1.
- use [source object](serialized-types.md#contract-f0cc6fb5733b2627) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`].
- field follows Form 3 in 1.0, 1.1, 1.2, 1.3, 1.4 when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`].
- field follows Form 4 in 1.0 when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].
- use [source object](serialized-types.md#contract-f0cc6fb5733b2627) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in oneOf option 1 at `added.layers.core.alternative_explanations`, which matches the referenced form `#/$defs/added%3Acore.alternative_explanations%5B%5D`.
- value follows Form 5 in 1.0 when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].
- value follows Form 6 in 1.0, 1.1, 1.2, 1.3, 1.4 in oneOf option 2 at `added.layers.core.alternative_explanations`, which matches the referenced form `#/$defs/added%3Acore.alternative_explanations%5B%5D%3Achildren`.

Applicability: For `added.layers.core.alternative_explanations`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-8887ee5b160433cf"></a>

## Field `use:added.layers.core.assumptions[].assessment`

Meaning: The added [core.assumptions[].assessment](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:Assessment](serialized-types.md#contract-30f44253cd772007) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.core.assumptions[].assessment.paraphrase`].

Applicability: For `added.layers.core.assumptions[].assessment`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `assumptions` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-608143685360cc23"></a>

## Field `use:added.layers.core.assumptions[].fundamental`

Meaning: The added [core.assumptions[].fundamental](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:Boolean](serialized-types.md#contract-9bd085a265798485) representation.
- Form 3: type "object"; members `src`, `value`; required `src`, `value`; `src` follows Form 5; `value` follows Form 2; additional properties forbidden.
- Form 4: allOf [Form 2, Form 6].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: type ["string","number","boolean","null"].
- field follows Form 1.
- use [source object](serialized-types.md#contract-99e41c30d946f032) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `added.layers.core.assumptions[].fundamental`, which has `added.layers.core.assumptions[].fundamental.value`, `added.layers.core.assumptions[].fundamental.src` and has JSON type `"object"`.

Applicability: For `added.layers.core.assumptions[].fundamental`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `assumptions` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-b3e3cec05171b6cd"></a>

## Field `use:added.layers.core.assumptions[].id`

Meaning: The added [core.assumptions[].id](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:Identifier](serialized-types.md#contract-106be66d5d6d16f9) representation.
- Form 3: type "object"; members `src`, `value`; required `src`, `value`; `src` follows Form 5; `value` follows Form 2; additional properties forbidden.
- Form 4: allOf [Form 2, Form 6].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: type ["string","number","boolean","null"].
- field follows Form 1.
- use [source object](serialized-types.md#contract-99e41c30d946f032) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `added.layers.core.assumptions[].id`, which has `added.layers.core.assumptions[].id.value`, `added.layers.core.assumptions[].id.src` and has JSON type `"object"`.

Applicability: For `added.layers.core.assumptions[].id`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `assumptions` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-4b146f812310b1a6"></a>

## Field `use:added.layers.core.assumptions[].text`

Meaning: The added [core.assumptions[].text](fields.md) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.core.assumptions[].text`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `assumptions` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-5f51b6e2c29b3fd0"></a>

## Field `use:added.layers.core.atoms[].context_override`

Meaning: The added [core.atoms[].context_override](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: type "string".
- Form 3: the [$defs/Logical:Qualifier](serialized-types.md#contract-b1ee3d91a1a2aa16) representation.
- Form 4: type "array"; items Form 3; minItems `1`.
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.core.atoms[].context_override.paraphrase`].

Applicability: For `added.layers.core.atoms[].context_override`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `atoms` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-772f7a6fa2ff9a1a"></a>

## Field `use:added.layers.core.atoms[].contradicts`

Meaning: The added [core.atoms[].contradicts](fields.md) field.

Representation: Use Form 1.
- Form 1: type "array"; items Form 2; minItems `1`; uniqueItems `true`.
- Form 2: type "string"; minLength `1`; pattern `"\\S"`.
- use [source object](serialized-types.md#contract-99e41c30d946f032) with value Form 1.

Applicability: For `added.layers.core.atoms[].contradicts`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `atoms` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, at `added.layers.core.atoms[]`, refuse [matches at least one of [has `added.layers.core.atoms[].requires`; has `added.layers.core.atoms[].contradicts`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-a663a5812b575267"></a>

## Field `use:added.layers.core.atoms[].id`

Meaning: The added [core.atoms[].id](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:Identifier](serialized-types.md#contract-106be66d5d6d16f9) representation.
- Form 3: type "object"; members `src`, `value`; required `src`, `value`; `src` follows Form 5; `value` follows Form 2; additional properties forbidden.
- Form 4: allOf [Form 2, Form 6].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: type ["string","number","boolean","null"].
- field follows Form 1.
- use [source object](serialized-types.md#contract-99e41c30d946f032) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `added.layers.core.atoms[].id`, which has `added.layers.core.atoms[].id.value`, `added.layers.core.atoms[].id.src` and has JSON type `"object"`.

Applicability: For `added.layers.core.atoms[].id`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `atoms` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-febcacea90a7b657"></a>

## Field `use:added.layers.core.atoms[].operator`

Meaning: The added [core.atoms[].operator](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 2].
- Form 2: enum ["AND","OR","XOR"].
- Form 3: type "object"; members `basis_quote`, `paraphrase`, `src`, `value`; required `src`, `value`; `paraphrase` equals `true`; `value` is one of `"AND"`, `"OR"`, `"XOR"`; allOf [Form 4]; `basis_quote` follows Form 5; `paraphrase` follows Form 6; `src` follows Form 5; `value` follows Form 2; additional properties forbidden; when `basis_quote` exists, requires `paraphrase`; when `paraphrase` exists, requires `basis_quote`.
- Form 4: then Form 7 when [has `this record.paraphrase`].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: const true.
- Form 7: members `src`, `value`; `value` is one of `"AND"`, `"OR"`, `"XOR"`; `src` follows Form 5; `value` follows Form 2.
- field follows Form 1.
- use [source object](serialized-types.md#contract-d8757858224fb90f) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `added.layers.core.atoms[].operator`, which has `added.layers.core.atoms[].operator.value`, `added.layers.core.atoms[].operator.src` and has JSON type `"object"` and selects `added.layers.core.atoms[].operator.paraphrase` that equals `true` and selects `added.layers.core.atoms[].operator.value` that is one of `"AND"`, `"OR"`, `"XOR"`.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.core.atoms[].operator.paraphrase`]; in anyOf option 1 at `added.layers.core.atoms[].operator`, which has `added.layers.core.atoms[].operator.value`, `added.layers.core.atoms[].operator.src` and has JSON type `"object"` and selects `added.layers.core.atoms[].operator.paraphrase` that equals `true` and selects `added.layers.core.atoms[].operator.value` that is one of `"AND"`, `"OR"`, `"XOR"`.

Applicability: For `added.layers.core.atoms[].operator`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `atoms` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-f4c2f8a0b2924fba"></a>

## Field `use:added.layers.core.atoms[].parent_ref`

Meaning: The added [core.atoms[].parent_ref](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:Reference](serialized-types.md#contract-2fdc5f73fbc53d22) representation.
- Form 3: type "object"; members `src`, `value`; required `src`, `value`; `src` follows Form 5; `value` follows Form 2; additional properties forbidden.
- Form 4: allOf [Form 6, Form 7].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: anyOf [Form 2, Form 8].
- Form 7: type ["string","number","boolean","null"].
- Form 8: type "null".
- field follows Form 1.
- use [source object](serialized-types.md#contract-99e41c30d946f032) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `added.layers.core.atoms[].parent_ref`, which has `added.layers.core.atoms[].parent_ref.value`, `added.layers.core.atoms[].parent_ref.src` and has JSON type `"object"`.

Applicability: For `added.layers.core.atoms[].parent_ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `atoms` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-276f3ad86632ef30"></a>

## Field `use:added.layers.core.atoms[].requires`

Meaning: The added [core.atoms[].requires](fields.md) field.

Representation: Use Form 1.
- Form 1: type "array"; items Form 2; minItems `1`; uniqueItems `true`.
- Form 2: type "string"; minLength `1`; pattern `"\\S"`.
- use [source object](serialized-types.md#contract-99e41c30d946f032) with value Form 1.

Applicability: For `added.layers.core.atoms[].requires`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `atoms` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, at `added.layers.core.atoms[]`, refuse [matches at least one of [has `added.layers.core.atoms[].requires`; has `added.layers.core.atoms[].contradicts`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-83900c625e66024b"></a>

## Field `use:added.layers.core.atoms[].scope`

Meaning: The added [core.atoms[].scope](fields.md) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.core.atoms[].scope`:
- Formats: `1.2–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `atoms` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, `1.1`, at `added.layers.core.atoms[]`, refuse [has `added.layers.core.atoms[].scope`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`].

<a id="contract-ac25214ce3fbe7c3"></a>

## Field `use:added.layers.core.atoms[].statement`

Meaning: The added [core.atoms[].statement](fields.md) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.core.atoms[].statement`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `atoms` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-b0abbf72f782133a"></a>

## Field `use:added.layers.core.atoms[].triple`

Meaning: The added [core.atoms[].triple](fields.md) field.

Representation: Use Form 1 or Form 2 or Form 3.
- Form 1: type "object"; members `object`, `qualifiers`, `relation`, `subject`; required `object`, `relation`, `subject`; `object` follows Form 4; `qualifiers` follows Form 5; `relation` follows Form 6; `subject` follows Form 4; additional properties forbidden.
- Form 2: members `value`; `value` follows Form 3.
- Form 3: members `qualifiers`, `relation`; `qualifiers` follows Form 7; `relation` follows Form 8.
- Form 4: oneOf [Form 9, Form 10].
- Form 5: type "array"; items Form 11; minItems `1`.
- Form 6: type "object"; members `id`, `label`; required `id`, `label`; `id` follows Form 12; `label` follows Form 13; additional properties forbidden.
- Form 7: items Form 14.
- Form 8: members `id`; `id` is one of `"RO:0002211"`, `"RO:0002213"`, `"RO:0002212"`, `"RO:0002411"`, `"RO:0003304"`, `"RO:0002610"`, `"biolink:affects"`; `id` follows Form 15.
- Form 9: type "object"; members `id`, `label`; required `id`, `label`; `id` follows Form 16; `label` follows Form 13; additional properties forbidden.
- Form 10: type "object"; members `entity_ref`; required `entity_ref`; `entity_ref` follows Form 13; additional properties forbidden.
- Form 11: type "object"; members `type`, `value`; required `type`, `value`; additional properties forbidden.
- Form 12: type "string"; pattern `"^(?:RO:[0-9]{7}|biolink:[a-z][a-z0-9_]*)(?![\\s\\S])"`.
- Form 13: type "string"; minLength `1`; pattern `"\\S"`.
- Form 14: members `type`; `type` is one of `"biolink:object_aspect_qualifier"`, `"biolink:object_direction_qualifier"`.
- Form 15: enum ["RO:0002211","RO:0002213","RO:0002212","RO:0002411","RO:0003304","RO:0002610","biolink:affects"].
- Form 16: type "string"; pattern `"^[A-Za-z][A-Za-z0-9._-]*:[^\\s:][^\\s]*(?![\\s\\S])"`.
- use [source object](serialized-types.md#contract-99e41c30d946f032) with value Form 1.
- field follows Form 2 in 1.2, 1.3, 1.4 when [has `standard_version` and if `standard_version` is present, it is one of `"1.2"`, `"1.3"`, `"1.4"`].
- value follows Form 3 in 1.2, 1.3, 1.4 when [has `standard_version` and if `standard_version` is present, it is one of `"1.2"`, `"1.3"`, `"1.4"`].

Applicability: For `added.layers.core.atoms[].triple`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `atoms` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, at `added.layers.core.atoms[]`, refuse [has `added.layers.core.atoms[].triple`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-0993bc7be3793977"></a>

## Field `use:added.layers.core.base_rate`

Meaning: The added [core.base_rate](fields.md#corebase_rate) field.

Representation: Use Form 1 or Form 2.
- Form 1: type "object"; members `as_of`, `denominator`, `rate`, `reference_class`, `source`; required `as_of`, `denominator`, `rate`, `reference_class`, `source`; `as_of` follows Form 3; `denominator` follows Form 4; `rate` follows Form 5; `reference_class` follows Form 6; `source` follows Form 7; additional properties forbidden.
- Form 2: the [$defs/extended:added:core.base_rate](serialized-types.md#contract-d5e5012ac1307fb8) representation.
- Form 3: oneOf [Form 8, Form 9].
- Form 4: type "integer"; minimum `1`.
- Form 5: type "number"; maximum `1`; minimum `0`.
- Form 6: type "string"; minLength `1`; pattern `"\\S"`.
- Form 7: the [$defs/extended:reference](serialized-types.md#contract-2334c7b022574eac) representation.
- Form 8: type "string"; format `"date"`; pattern `"^\\d{4}-\\d{2}-\\d{2}(?![\\s\\S])"`.
- Form 9: type "string"; format `"date-time"`; pattern `"^\\d{4}-\\d{2}-\\d{2}[Tt]"`.
- use [source object](serialized-types.md#contract-fbd1f31b11b877af) with value Form 1.
- field follows Form 2.

Applicability: For `added.layers.core.base_rate`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-cceabc31c32751b8"></a>

## Field `use:added.layers.core.context[]`

Meaning: The added [core.context[]](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:Qualifier](serialized-types.md#contract-b1ee3d91a1a2aa16) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.core.context[].paraphrase`].

Applicability: For `added.layers.core.context[]`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `context` is optional.
- Requiredness: `context[]` is each supplied array item; cardinality follows its array representation.
- Prohibitions: None additional at this path.

<a id="contract-7ebfb159b4a13a18"></a>

## Field `use:added.layers.core.explains`

Meaning: The added [core.explains](fields.md) field.

Representation: Use Form 1 or Form 2 or Form 3 or Form 4 or Form 5 or Form 6.
- Form 1: oneOf [Form 3, Form 7].
- Form 2: type "array"; items Form 8; minItems `1`.
- Form 3: the [$defs/added:core.explains[]](serialized-types.md#contract-b101f15c66c4c26f) representation.
- Form 4: members `value`; `value` follows Form 5.
- Form 5: items Form 9.
- Form 6: type "array"; items Form 10; minItems `1`.
- Form 7: the [$defs/added:core.explains[]:children](serialized-types.md#contract-1b2f65f7e69c552c) representation.
- Form 8: type "object"; members `atom_refs`, `id`, `mode`, `observation`, `observation_ref`, `prediction_refs`, `rival_ref`, `src`, `status`; required `id`, `mode`, `observation`, `status`; `mode` is one of `"direct"`, `"consequence"`; `status` is one of `"unexplained"`, `"contested"`, `"explained_by_rival"`, `"explained"`; anyOf [Form 11, Form 12]; then Form 13 when [if `this record.status` is present, it equals `"explained_by_rival"`]; else Form 14 unless [if `this record.status` is present, it equals `"explained_by_rival"`]; additional properties forbidden.
- Form 9: not Form 15.
- Form 10: type "object"; members `atom_refs`, `id`, `mode`, `observation`, `observation_ref`, `prediction_refs`, `rival_ref`, `src`, `status`; required `id`, `mode`, `observation`, `src`, `status`; `mode` is one of `"direct"`, `"consequence"`; `status` is one of `"unexplained"`, `"contested"`, `"explained_by_rival"`, `"explained"`; anyOf [Form 11, Form 12]; then Form 13 when [if `this record.status` is present, it equals `"explained_by_rival"`]; else Form 14 unless [if `this record.status` is present, it equals `"explained_by_rival"`]; additional properties forbidden.
- Form 11: required `atom_refs`.
- Form 12: required `prediction_refs`.
- Form 13: required `rival_ref`.
- Form 14: not Form 13.
- Form 15: anyOf [Form 16].
- Form 16: required `src`.
- field follows Form 1.
- use [source object](serialized-types.md#contract-f0cc6fb5733b2627) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`].
- field follows Form 3 in 1.0, 1.1, 1.2, 1.3, 1.4 when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`].
- field follows Form 4 in 1.0 when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].
- use [source object](serialized-types.md#contract-f0cc6fb5733b2627) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in oneOf option 1 at `added.layers.core.explains`, which matches the referenced form `#/$defs/added%3Acore.explains%5B%5D`.
- value follows Form 5 in 1.0 when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].
- value follows Form 6 in 1.0, 1.1, 1.2, 1.3, 1.4 in oneOf option 2 at `added.layers.core.explains`, which matches the referenced form `#/$defs/added%3Acore.explains%5B%5D%3Achildren`.

Applicability: For `added.layers.core.explains`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-a904204682425fb4"></a>

## Field `use:added.layers.core.explanandum`

Meaning: The added [core.explanandum](fields.md#coreexplanandum) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.core.explanandum`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-78905205b0477f85"></a>

## Field `use:added.layers.core.falsification_condition`

Meaning: The added [core.falsification_condition](fields.md#corefalsification_condition) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.core.falsification_condition`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-894a8c1efa18d58e"></a>

## Field `use:added.layers.core.first_proposed`

Meaning: The added [core.first_proposed](fields.md#corefirst_proposed) field.

Representation: Use Form 1 or Form 2.
- Form 1: type "object"; members `basis`, `date`, `note`, `precision`, `search_scope_ref`, `source_ref`; required `basis`, `date`, `precision`, `source_ref`; `basis` is one of `"author_statement"`, `"bounded_search"`; `precision` is one of `"year"`, `"month"`, `"day"`; allOf [Form 3, Form 4, Form 5, Form 6]; `basis` follows Form 7; `date` follows Form 8; `note` follows Form 9; `precision` follows Form 10; `search_scope_ref` follows Form 11; `source_ref` follows Form 12; additional properties forbidden.
- Form 2: the [$defs/added:core.first_proposed](serialized-types.md#contract-94eddaa1c06d9be1) representation.
- Form 3: then Form 13 when [if `this record.precision` is present, it equals `"year"`].
- Form 4: then Form 14 when [if `this record.precision` is present, it equals `"month"`].
- Form 5: then Form 15 when [if `this record.precision` is present, it equals `"day"`].
- Form 6: then Form 16 when [if `this record.basis` is present, it equals `"bounded_search"`].
- Form 7: enum ["author_statement","bounded_search"].
- Form 8: type "string"; pattern `"^[0-9]{4}(?:-(?:0[1-9]|1[0-2])(?:-(?:0[1-9]|[12][0-9]|3[01]))?)?(?![\\s\\S])"`.
- Form 9: type "string"; minLength `1`; pattern `"\\S"`.
- Form 10: enum ["year","month","day"].
- Form 11: the [$defs/artifact_ref](serialized-types.md#contract-fcb6148ec97a0857) representation.
- Form 12: the [$defs/reference](serialized-types.md#contract-fcabd8185281480c) representation.
- Form 13: members `date`; `date` follows Form 17.
- Form 14: members `date`; `date` follows Form 18.
- Form 15: members `date`; `date` follows Form 19.
- Form 16: required `search_scope_ref`.
- Form 17: pattern `"^[0-9]{4}(?![\\s\\S])"`.
- Form 18: pattern `"^[0-9]{4}-[0-9]{2}(?![\\s\\S])"`.
- Form 19: pattern `"^[0-9]{4}-[0-9]{2}-[0-9]{2}(?![\\s\\S])"`.
- use [source object](serialized-types.md#contract-f0cc6fb5733b2627) with value Form 1.
- field follows Form 2.

Applicability: For `added.layers.core.first_proposed`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-8876245e3ea3ed6b"></a>

## Field `use:added.layers.core.kind`

Meaning: The added [core.kind](fields.md#corekind) field.

Representation: Use Form 1.
- Form 1: enum ["mechanism","association","intervention_effect","prediction"].
- use [source object](serialized-types.md#contract-424a7779ab7a6745) with value Form 1.

Applicability: For `added.layers.core.kind`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-57182733b46a8488"></a>

## Field `use:added.layers.core.names[]`

Meaning: The added [core.names[]](fields.md) field.

Representation: use [source object](serialized-types.md#contract-99e41c30d946f032) with value [Logical:Text](serialized-types.md#contract-c78b699a312e5abe) form.

Applicability: For `added.layers.core.names[]`:
- Formats: `1.3`, `1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `names` is optional.
- Requiredness: `names[]` is each supplied array item; cardinality follows its array representation.
- Prohibitions: In formats `1.0–1.2`, at `added.layers.core`, refuse [has `added.layers.core.names`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`, `"1.2"`].

<a id="contract-19f5128c92364736"></a>

## Field `use:added.layers.core.novelty_assessment`

Meaning: The added [core.novelty_assessment](fields.md#corenovelty_assessment) field.

Representation: Use Form 1 or Form 2 or Form 3 or Form 4 or Form 5.
- Form 1: type "object"; members `as_of`, `new_content`, `prior_claim_refs`, `review_ref`, `search_scope_ref`, `shared_content`, `status`; required `status`; `status` is one of `"claimed"`, `"bounded_search"`, `"expert_review"`, `"known_result"`; allOf [Form 6, Form 7, Form 8]; `as_of` follows Form 9; `new_content` follows Form 10; `prior_claim_refs` follows Form 11; `review_ref` follows Form 12; `search_scope_ref` follows Form 12; `shared_content` follows Form 10; `status` follows Form 13; additional properties forbidden.
- Form 2: allOf [Form 14, Form 15].
- Form 3: members `value`; `value` follows Form 5.
- Form 4: members `status`; `status` follows Form 16.
- Form 5: members `status`; `status` follows Form 17.
- Form 6: then Form 18 when [has `this record.status` and if `this record.status` is present, it equals `"bounded_search"`].
- Form 7: then Form 19 when [has `this record.status` and if `this record.status` is present, it equals `"expert_review"`].
- Form 8: then Form 20 when [has `this record.status` and if `this record.status` is present, it equals `"known_result"`]; else Form 21 unless [has `this record.status` and if `this record.status` is present, it equals `"known_result"`].
- Form 9: type "string"; format `"date-time"`.
- Form 10: type "string"; minLength `1`; pattern `"\\S"`.
- Form 11: type "array"; items Form 22; minItems `0`.
- Form 12: the [$defs/artifact_ref](serialized-types.md#contract-fcb6148ec97a0857) representation.
- Form 13: enum ["claimed","bounded_search","expert_review","known_result"].
- Form 14: the [$defs/added:core.novelty_assessment](serialized-types.md#contract-bc5b80ea6121b487) representation.
- Form 15: members `value`; `value` follows Form 4.
- Form 16: not Form 23.
- Form 17: not Form 24.
- Form 18: required `as_of`, `search_scope_ref`.
- Form 19: required `review_ref`.
- Form 20: members `prior_claim_refs`; required `as_of`, `prior_claim_refs`, `search_scope_ref`; not Form 21; `prior_claim_refs` follows Form 25.
- Form 21: required `new_content`.
- Form 22: the [$defs/reference](serialized-types.md#contract-fcabd8185281480c) representation.
- Form 23: const "claimed".
- Form 24: const "known_result".
- Form 25: minItems `1`.
- use [source object](serialized-types.md#contract-f0cc6fb5733b2627) with value Form 1.
- field follows Form 2.
- field follows Form 3 in 1.0 when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].
- value follows Form 4.
- value follows Form 5 in 1.0 when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

Applicability: For `added.layers.core.novelty_assessment`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-81fba494c677efad"></a>

## Field `use:added.layers.core.opens`

Meaning: The added [core.opens](fields.md) field.

Representation: Use Form 1 or Form 2 or Form 3 or Form 4 or Form 5 or Form 6.
- Form 1: oneOf [Form 3, Form 7].
- Form 2: type "array"; items Form 8; minItems `1`.
- Form 3: the [$defs/added:core.opens[]](serialized-types.md#contract-997116e471edfeea) representation.
- Form 4: members `value`; `value` follows Form 5.
- Form 5: items Form 9.
- Form 6: type "array"; items Form 10; minItems `1`.
- Form 7: the [$defs/added:core.opens[]:children](serialized-types.md#contract-ef4885b922dee994) representation.
- Form 8: type "object"; members `atom_refs`, `enabling_method`, `id`, `new_question`, `src`, `why_not_askable_today`; required `atom_refs`, `id`, `new_question`, `why_not_askable_today`; additional properties forbidden.
- Form 9: not Form 11.
- Form 10: type "object"; members `atom_refs`, `enabling_method`, `id`, `new_question`, `src`, `why_not_askable_today`; required `atom_refs`, `id`, `new_question`, `src`, `why_not_askable_today`; additional properties forbidden.
- Form 11: anyOf [Form 12].
- Form 12: required `src`.
- field follows Form 1.
- use [source object](serialized-types.md#contract-f0cc6fb5733b2627) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`].
- field follows Form 3 in 1.0, 1.1, 1.2, 1.3, 1.4 when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`].
- field follows Form 4 in 1.0 when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].
- use [source object](serialized-types.md#contract-f0cc6fb5733b2627) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in oneOf option 1 at `added.layers.core.opens`, which matches the referenced form `#/$defs/added%3Acore.opens%5B%5D`.
- value follows Form 5 in 1.0 when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].
- value follows Form 6 in 1.0, 1.1, 1.2, 1.3, 1.4 in oneOf option 2 at `added.layers.core.opens`, which matches the referenced form `#/$defs/added%3Acore.opens%5B%5D%3Achildren`.

Applicability: For `added.layers.core.opens`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-4a2a843d95c6b601"></a>

## Field `use:added.layers.core.potential_benefit`

Meaning: The added [core.potential_benefit](fields.md#corepotential_benefit) field.

Representation: Use Form 1 or Form 2.
- Form 1: type "object"; members `beneficiaries_or_system`, `causal_bridge`, `constraints`, `horizon`, `magnitude`, `outcome`, `target_refs`; required `outcome`; `beneficiaries_or_system` follows Form 3; `causal_bridge` follows Form 3; `constraints` follows Form 4; `horizon` follows Form 3; `magnitude` follows Form 3; `outcome` follows Form 3; `target_refs` follows Form 5; additional properties forbidden.
- Form 2: the [$defs/added:core.potential_benefit](serialized-types.md#contract-3686b254d270680e) representation.
- Form 3: type "string"; minLength `1`; pattern `"\\S"`.
- Form 4: type "array"; items Form 3; minItems `0`.
- Form 5: type "array"; items Form 6; minItems `0`.
- Form 6: the [$defs/reference](serialized-types.md#contract-fcabd8185281480c) representation.
- use [source object](serialized-types.md#contract-f0cc6fb5733b2627) with value Form 1.
- field follows Form 2.

Applicability: For `added.layers.core.potential_benefit`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-6d7aba3effc5e791"></a>

## Field `use:added.layers.core.reinterprets`

Meaning: The added [core.reinterprets](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: type "array"; items Form 3; minItems `1`.
- Form 2: the [$defs/added:core.reinterprets[]](serialized-types.md#contract-aa548ffb2ac96596) representation.
- Form 3: type "object"; members `atom_refs`, `current_interpretation`, `finding`, `finding_ref`, `id`, `proposed_interpretation`; required `atom_refs`, `current_interpretation`, `finding`, `id`, `proposed_interpretation`; additional properties forbidden.
- use [source object](serialized-types.md#contract-f0cc6fb5733b2627) with value Form 1.
- field follows Form 2.

Applicability: For `added.layers.core.reinterprets`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-20f45f6938183ddd"></a>

## Field `use:added.layers.core.scope`

Meaning: The added [core.scope](fields.md#corescope) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.core.scope`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-c48a29c50dfd77c5"></a>

## Field `use:added.layers.core.statement`

Meaning: The added [core.statement](fields.md#corestatement) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.core.statement`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-9a3069aa3b1c954f"></a>

## Field `use:added.layers.core.testability`

Meaning: The added [core.testability](fields.md#coretestability) field.

Representation: Use Form 1 or Form 2.
- Form 1: type "object"; members `cheapest_test`, `in_practice`, `in_principle`, `justification`; required `in_principle`, `justification`; `in_practice` is one of `"feasible_now"`, `"needs_new_method"`, `"not_feasible"`, `"unclear"`; `in_principle` is one of `"testable"`, `"not_testable"`, `"unclear"`; `cheapest_test` follows Form 3; `in_practice` follows Form 4; `in_principle` follows Form 5; `justification` follows Form 6; additional properties forbidden.
- Form 2: the [$defs/added:core.testability](serialized-types.md#contract-ce7a5d27a3f2e069) representation.
- Form 3: oneOf [Form 7, Form 8].
- Form 4: enum ["feasible_now","needs_new_method","not_feasible","unclear"].
- Form 5: enum ["testable","not_testable","unclear"].
- Form 6: type "string"; minLength `1`; pattern `"\\S"`.
- Form 7: type "object"; members `kind`, `text`; required `kind`, `text`; `kind` equals `"literal"`; `kind` follows Form 9; `text` follows Form 6; additional properties forbidden.
- Form 8: type "object"; members `kind`, `ref`; required `kind`, `ref`; `kind` equals `"reference"`; `kind` follows Form 10; `ref` follows Form 11; additional properties forbidden.
- Form 9: const "literal".
- Form 10: const "reference".
- Form 11: the [$defs/reference](serialized-types.md#contract-fcabd8185281480c) representation.
- use [source object](serialized-types.md#contract-f0cc6fb5733b2627) with value Form 1.
- field follows Form 2.

Applicability: For `added.layers.core.testability`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-ce21d76abb5dc181"></a>

## Field `use:added.layers.core.uncertainties`

Meaning: The added [core.uncertainties](fields.md) field.

Representation: Use Form 1 or Form 2 or Form 3 or Form 4 or Form 5 or Form 6.
- Form 1: oneOf [Form 3, Form 7].
- Form 2: type "array"; items Form 8; minItems `1`.
- Form 3: the [$defs/added:core.uncertainties[]](serialized-types.md#contract-ebecbcdb25591864) representation.
- Form 4: members `value`; `value` follows Form 5.
- Form 5: items Form 9.
- Form 6: type "array"; items Form 10; minItems `1`.
- Form 7: the [$defs/added:core.uncertainties[]:children](serialized-types.md#contract-792af9e0a1edfa8f) representation.
- Form 8: type "object"; members `assessment_status`, `consequence`, `id`, `kind`, `question`, `resolution_test_ref`, `src`, `target_ref`; required `id`, `question`; additional properties forbidden.
- Form 9: not Form 11.
- Form 10: type "object"; members `assessment_status`, `consequence`, `id`, `kind`, `question`, `resolution_test_ref`, `src`, `target_ref`; required `id`, `question`, `src`; additional properties forbidden.
- Form 11: anyOf [Form 12].
- Form 12: required `src`.
- field follows Form 1.
- use [source object](serialized-types.md#contract-f0cc6fb5733b2627) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`].
- field follows Form 3 in 1.0, 1.1, 1.2, 1.3, 1.4 when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`].
- field follows Form 4 in 1.0 when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].
- use [source object](serialized-types.md#contract-f0cc6fb5733b2627) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in oneOf option 1 at `added.layers.core.uncertainties`, which matches the referenced form `#/$defs/added%3Acore.uncertainties%5B%5D`.
- value follows Form 5 in 1.0 when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].
- value follows Form 6 in 1.0, 1.1, 1.2, 1.3, 1.4 in oneOf option 2 at `added.layers.core.uncertainties`, which matches the referenced form `#/$defs/added%3Acore.uncertainties%5B%5D%3Achildren`.

Applicability: For `added.layers.core.uncertainties`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-598744b1139caf93"></a>

## Field `use:added.layers.evidence.lines[].agent_type`

Meaning: The added [evidence.lines[].agent_type](fields.md) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.evidence.lines[].agent_type`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition.

<a id="contract-67ae9b66a7f15678"></a>

## Field `use:added.layers.evidence.lines[].argument_kind`

Meaning: The added [evidence.lines[].argument_kind](fields.md) field.

Representation: Use Form 1.
- Form 1: enum ["empirical","simulation","derivation"].
- use [source object](serialized-types.md#contract-f0cc6fb5733b2627) with value Form 1.

Applicability: For `added.layers.evidence.lines[].argument_kind`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition.

<a id="contract-d6effd0cd2f20b96"></a>

## Field `use:added.layers.evidence.lines[].confidence_interval`

Meaning: The added [evidence.lines[].confidence_interval](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:IntervalAndSource](serialized-types.md#contract-7eda7918ed2b5b70) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.evidence.lines[].confidence_interval.paraphrase`].

Applicability: For `added.layers.evidence.lines[].confidence_interval`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition.

<a id="contract-d183da1ef313ec04"></a>

## Field `use:added.layers.evidence.lines[].data_availability`

Meaning: The added [evidence.lines[].data_availability](fields.md) field.

Representation: Use Form 1.
- Form 1: type "object"; members `availability`, `restriction`, `route`; required `availability`; `availability` is one of `"public"`, `"on_request"`, `"not_available"`; then Form 2 when [if `this record.availability` is present, it equals `"on_request"`]; `availability` follows Form 3; `restriction` follows Form 4; `route` follows Form 4; additional properties forbidden.
- Form 2: required `route`.
- Form 3: enum ["public","on_request","not_available"].
- Form 4: type "string"; minLength `1`; pattern `"\\S"`.
- use [source object](serialized-types.md#contract-99e41c30d946f032) with value Form 1.

Applicability: For `added.layers.evidence.lines[].data_availability`:
- Formats: `1.2–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, `1.1`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].data_availability`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`].

<a id="contract-ebef7f3d0ce11b44"></a>

## Field `use:added.layers.evidence.lines[].direction`

Meaning: The added [evidence.lines[].direction](fields.md) field.

Representation: Use Form 1 or Form 2 or Form 3.
- Form 1: anyOf [Form 4, Form 5].
- Form 2: the [$defs/Logical:Term](serialized-types.md#contract-c16dd742a8e70155) representation.
- Form 3: type "string".
- Form 4: type "object"; members `basis_quote`, `paraphrase`, `src`, `value`; required `src`, `value`; `paraphrase` equals `true`; allOf [Form 6]; `basis_quote` follows Form 7; `paraphrase` follows Form 8; `src` follows Form 7; `value` follows Form 2; additional properties forbidden; when `basis_quote` exists, requires `paraphrase`; when `paraphrase` exists, requires `basis_quote`.
- Form 5: allOf [Form 2, Form 9].
- Form 6: then Form 10 when [has `this record.paraphrase`].
- Form 7: type "string"; minLength `1`; pattern `"\\S"`.
- Form 8: const true.
- Form 9: type ["string","number","boolean","null"].
- Form 10: members `src`, `value`; `src` follows Form 7; `value` follows Form 3.
- field follows Form 1.
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `added.layers.evidence.lines[].direction`, which has `added.layers.evidence.lines[].direction.value`, `added.layers.evidence.lines[].direction.src` and has JSON type `"object"` and selects `added.layers.evidence.lines[].direction.paraphrase` that equals `true`.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 3 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.evidence.lines[].direction.paraphrase`]; in anyOf option 1 at `added.layers.evidence.lines[].direction`, which has `added.layers.evidence.lines[].direction.value`, `added.layers.evidence.lines[].direction.src` and has JSON type `"object"` and selects `added.layers.evidence.lines[].direction.paraphrase` that equals `true`.

Applicability: For `added.layers.evidence.lines[].direction`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition.

<a id="contract-0b84bc23f7943761"></a>

## Field `use:added.layers.evidence.lines[].endpoint_kind`

Meaning: The added [evidence.lines[].endpoint_kind](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.
- Form 2: required `term`.
- use [source object](serialized-types.md#contract-cba67b857b196338) with value Form 1.
- field follows Form 2 in 1.1, 1.2, 1.3, 1.4 when [has `standard_version` and if `standard_version` is present, it is one of `"1.1"`, `"1.2"`, `"1.3"`, `"1.4"`].

Applicability: For `added.layers.evidence.lines[].endpoint_kind`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [matches at least one of [has `added.layers.evidence.lines[].endpoint_kind`; has `added.layers.evidence.lines[].human_proximity`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`]; In formats `1.0–1.4`, at `added.layers.evidence.lines[].endpoint_kind`, refuse [has `added.layers.evidence.lines[].endpoint_kind.note`] when it is false that [has `added.layers.evidence.lines[].endpoint_kind.term` and if `added.layers.evidence.lines[].endpoint_kind.term` is present, it equals `"other"`].

<a id="contract-dba7d89814764365"></a>

## Field `use:added.layers.evidence.lines[].evidence_type`

Meaning: The added [evidence.lines[].evidence_type](fields.md) field.

Representation: Use Form 1 or Form 2 or Form 3.
- Form 1: anyOf [Form 4, Form 5].
- Form 2: the [$defs/Logical:Term](serialized-types.md#contract-c16dd742a8e70155) representation.
- Form 3: type "string".
- Form 4: type "object"; members `basis_quote`, `paraphrase`, `src`, `value`; required `src`, `value`; `paraphrase` equals `true`; allOf [Form 6]; `basis_quote` follows Form 7; `paraphrase` follows Form 8; `src` follows Form 7; `value` follows Form 2; additional properties forbidden; when `basis_quote` exists, requires `paraphrase`; when `paraphrase` exists, requires `basis_quote`.
- Form 5: allOf [Form 2, Form 9].
- Form 6: then Form 10 when [has `this record.paraphrase`].
- Form 7: type "string"; minLength `1`; pattern `"\\S"`.
- Form 8: const true.
- Form 9: type ["string","number","boolean","null"].
- Form 10: members `src`, `value`; `src` follows Form 7; `value` follows Form 3.
- field follows Form 1.
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `added.layers.evidence.lines[].evidence_type`, which has `added.layers.evidence.lines[].evidence_type.value`, `added.layers.evidence.lines[].evidence_type.src` and has JSON type `"object"` and selects `added.layers.evidence.lines[].evidence_type.paraphrase` that equals `true`.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 3 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.evidence.lines[].evidence_type.paraphrase`]; in anyOf option 1 at `added.layers.evidence.lines[].evidence_type`, which has `added.layers.evidence.lines[].evidence_type.value`, `added.layers.evidence.lines[].evidence_type.src` and has JSON type `"object"` and selects `added.layers.evidence.lines[].evidence_type.paraphrase` that equals `true`.

Applicability: For `added.layers.evidence.lines[].evidence_type`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition.

<a id="contract-a9474fbad4797c97"></a>

## Field `use:added.layers.evidence.lines[].human_proximity`

Meaning: The added [evidence.lines[].human_proximity](fields.md) field.

Representation: Use Form 1.
- Form 1: enum ["in_vitro","ex_vivo","invertebrate","non_mammal_vertebrate","mammal","human_marker","human_clinical"].
- use [source object](serialized-types.md#contract-99e41c30d946f032) with value Form 1.

Applicability: For `added.layers.evidence.lines[].human_proximity`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [matches at least one of [has `added.layers.evidence.lines[].endpoint_kind`; has `added.layers.evidence.lines[].human_proximity`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-c51d70080cb04c3d"></a>

## Field `use:added.layers.evidence.lines[].hypothesis_flag`

Meaning: The added [evidence.lines[].hypothesis_flag](fields.md) field.

Representation: use [source object](serialized-types.md#contract-99e41c30d946f032) with value [Logical:Boolean](serialized-types.md#contract-9bd085a265798485) form.

Applicability: For `added.layers.evidence.lines[].hypothesis_flag`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition.

<a id="contract-c41f5158a1ac1fae"></a>

## Field `use:added.layers.evidence.lines[].id`

Meaning: The added [evidence.lines[].id](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:Identifier](serialized-types.md#contract-106be66d5d6d16f9) representation.
- Form 3: type "object"; members `src`, `value`; required `src`, `value`; `src` follows Form 5; `value` follows Form 2; additional properties forbidden.
- Form 4: allOf [Form 2, Form 6].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: type ["string","number","boolean","null"].
- field follows Form 1.
- use [source object](serialized-types.md#contract-99e41c30d946f032) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `added.layers.evidence.lines[].id`, which has `added.layers.evidence.lines[].id.value`, `added.layers.evidence.lines[].id.src` and has JSON type `"object"`.

Applicability: For `added.layers.evidence.lines[].id`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition.

<a id="contract-f73fa9e2cf16371a"></a>

## Field `use:added.layers.evidence.lines[].independence_group`

Meaning: The added [evidence.lines[].independence_group](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.
- Form 2: not Form 3.
- Form 3: required `key`.
- use [source object](serialized-types.md#contract-d7eebf56e07dc638) with value Form 1.
- field follows Form 2 in 1.0 when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

Applicability: For `added.layers.evidence.lines[].independence_group`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[].independence_group`, refuse [has `added.layers.evidence.lines[].independence_group.key`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-11110f671d894036"></a>

## Field `use:added.layers.evidence.lines[].indirectness`

Meaning: The added [evidence.lines[].indirectness](fields.md) field.

Representation: Use Form 1.
- Form 1: type "object"; members `comparison`, `endpoint`, `intervention`, `system`; required `comparison`, `endpoint`, `intervention`, `system`; `comparison` is one of `"none"`, `"some"`, `"serious"`, `"not_applicable"`; `endpoint` is one of `"none"`, `"some"`, `"serious"`, `"not_applicable"`; `intervention` is one of `"none"`, `"some"`, `"serious"`, `"not_applicable"`; `system` is one of `"none"`, `"some"`, `"serious"`, `"not_applicable"`; `comparison` follows Form 2; `endpoint` follows Form 2; `intervention` follows Form 2; `system` follows Form 2; additional properties forbidden.
- Form 2: enum ["none","some","serious","not_applicable"].
- use [source object](serialized-types.md#contract-7e18ad0315a5bda5) with value Form 1.

Applicability: For `added.layers.evidence.lines[].indirectness`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition.

<a id="contract-904ce70090f100a9"></a>

## Field `use:added.layers.evidence.lines[].intervention.agent`

Meaning: The added [evidence.lines[].intervention.agent](fields.md) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.evidence.lines[].intervention.agent`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [matches at least one of [has `added.layers.evidence.lines[].system`; has `added.layers.evidence.lines[].intervention`; has `added.layers.evidence.lines[].sample_size`; has `added.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-7f9b8f4b97675738"></a>

## Field `use:added.layers.evidence.lines[].intervention.dose`

Meaning: The added [evidence.lines[].intervention.dose](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:Quantity](serialized-types.md#contract-1455031b13a5c917) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.evidence.lines[].intervention.dose.paraphrase`].

Applicability: For `added.layers.evidence.lines[].intervention.dose`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [matches at least one of [has `added.layers.evidence.lines[].system`; has `added.layers.evidence.lines[].intervention`; has `added.layers.evidence.lines[].sample_size`; has `added.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-b375d9a33969051b"></a>

## Field `use:added.layers.evidence.lines[].intervention.duration`

Meaning: The added [evidence.lines[].intervention.duration](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:QuantityOrInterval](serialized-types.md#contract-8c318e09adcd03dc) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.evidence.lines[].intervention.duration.paraphrase`].

Applicability: For `added.layers.evidence.lines[].intervention.duration`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [matches at least one of [has `added.layers.evidence.lines[].system`; has `added.layers.evidence.lines[].intervention`; has `added.layers.evidence.lines[].sample_size`; has `added.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-50d5aed17a17c496"></a>

## Field `use:added.layers.evidence.lines[].intervention.formulation`

Meaning: The added [evidence.lines[].intervention.formulation](fields.md) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.evidence.lines[].intervention.formulation`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [matches at least one of [has `added.layers.evidence.lines[].system`; has `added.layers.evidence.lines[].intervention`; has `added.layers.evidence.lines[].sample_size`; has `added.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-758ef22f38fdc12c"></a>

## Field `use:added.layers.evidence.lines[].intervention.intake`

Meaning: The added [evidence.lines[].intervention.intake](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:QuantityAndSource](serialized-types.md#contract-c861c8a59e3f1630) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.evidence.lines[].intervention.intake.paraphrase`].

Applicability: For `added.layers.evidence.lines[].intervention.intake`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [matches at least one of [has `added.layers.evidence.lines[].system`; has `added.layers.evidence.lines[].intervention`; has `added.layers.evidence.lines[].sample_size`; has `added.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-f2fada1bce076ed1"></a>

## Field `use:added.layers.evidence.lines[].intervention.measured_concentration`

Meaning: The added [evidence.lines[].intervention.measured_concentration](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:QuantityAndSource](serialized-types.md#contract-c861c8a59e3f1630) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.evidence.lines[].intervention.measured_concentration.paraphrase`].

Applicability: For `added.layers.evidence.lines[].intervention.measured_concentration`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [matches at least one of [has `added.layers.evidence.lines[].system`; has `added.layers.evidence.lines[].intervention`; has `added.layers.evidence.lines[].sample_size`; has `added.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-502f7cf85fdb1f11"></a>

## Field `use:added.layers.evidence.lines[].intervention.nominal_concentration`

Meaning: The added [evidence.lines[].intervention.nominal_concentration](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:Quantity](serialized-types.md#contract-1455031b13a5c917) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.evidence.lines[].intervention.nominal_concentration.paraphrase`].

Applicability: For `added.layers.evidence.lines[].intervention.nominal_concentration`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [matches at least one of [has `added.layers.evidence.lines[].system`; has `added.layers.evidence.lines[].intervention`; has `added.layers.evidence.lines[].sample_size`; has `added.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-f0ab970d7914bf17"></a>

## Field `use:added.layers.evidence.lines[].intervention.regimen`

Meaning: The added [evidence.lines[].intervention.regimen](fields.md) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.evidence.lines[].intervention.regimen`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [matches at least one of [has `added.layers.evidence.lines[].system`; has `added.layers.evidence.lines[].intervention`; has `added.layers.evidence.lines[].sample_size`; has `added.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-93a7df0ae73b5ccf"></a>

## Field `use:added.layers.evidence.lines[].intervention.route`

Meaning: The added [evidence.lines[].intervention.route](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.
- Form 2: required `term`.
- use [source object](serialized-types.md#contract-58d36c9063368ff0) with value Form 1.
- field follows Form 2 in 1.1, 1.2, 1.3, 1.4 when [has `standard_version` and if `standard_version` is present, it is one of `"1.1"`, `"1.2"`, `"1.3"`, `"1.4"`].

Applicability: For `added.layers.evidence.lines[].intervention.route`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [matches at least one of [has `added.layers.evidence.lines[].system`; has `added.layers.evidence.lines[].intervention`; has `added.layers.evidence.lines[].sample_size`; has `added.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`]; In formats `1.0–1.4`, at `added.layers.evidence.lines[].intervention.route`, refuse [has `added.layers.evidence.lines[].intervention.route.note`] when it is false that [has `added.layers.evidence.lines[].intervention.route.term` and if `added.layers.evidence.lines[].intervention.route.term` is present, it equals `"other"`].

<a id="contract-a3f19edf91f3a494"></a>

## Field `use:added.layers.evidence.lines[].intervention.systemic_exposure`

Meaning: The added [evidence.lines[].intervention.systemic_exposure](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:QuantityAndSource](serialized-types.md#contract-c861c8a59e3f1630) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.evidence.lines[].intervention.systemic_exposure.paraphrase`].

Applicability: For `added.layers.evidence.lines[].intervention.systemic_exposure`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [matches at least one of [has `added.layers.evidence.lines[].system`; has `added.layers.evidence.lines[].intervention`; has `added.layers.evidence.lines[].sample_size`; has `added.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-e8d4e327339c67be"></a>

## Field `use:added.layers.evidence.lines[].items[]`

Meaning: The added [evidence.lines[].items[]](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:EvidenceItem](serialized-types.md#contract-c472a949d87e5b15) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.evidence.lines[].items[].paraphrase`].

Applicability: For `added.layers.evidence.lines[].items[]`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `items` is optional.
- Requiredness: `items[]` is each supplied array item; cardinality follows its array representation.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition.

<a id="contract-caaa6a5ab1abd7e1"></a>

## Field `use:added.layers.evidence.lines[].knowledge_level`

Meaning: The added [evidence.lines[].knowledge_level](fields.md) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.evidence.lines[].knowledge_level`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition.

<a id="contract-98bb9e818b6de1ee"></a>

## Field `use:added.layers.evidence.lines[].multi_site_program`

Meaning: The added [evidence.lines[].multi_site_program](fields.md) field.

Representation: Use Form 1.
- Form 1: type "object"; members `program`, `sites`; required `program`, `sites`; `program` follows Form 2; `sites` follows Form 3; additional properties forbidden.
- Form 2: type "string"; minLength `1`; pattern `"\\S"`.
- Form 3: type "integer"; minimum `2`.
- use [source object](serialized-types.md#contract-99e41c30d946f032) with value Form 1.

Applicability: For `added.layers.evidence.lines[].multi_site_program`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [matches at least one of [has `added.layers.evidence.lines[].system`; has `added.layers.evidence.lines[].intervention`; has `added.layers.evidence.lines[].sample_size`; has `added.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-bc528cdce1c1c999"></a>

## Field `use:added.layers.evidence.lines[].negated_flag`

Meaning: The added [evidence.lines[].negated_flag](fields.md) field.

Representation: use [source object](serialized-types.md#contract-99e41c30d946f032) with value [Logical:Boolean](serialized-types.md#contract-9bd085a265798485) form.

Applicability: For `added.layers.evidence.lines[].negated_flag`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition.

<a id="contract-227ae4fd7588ed97"></a>

## Field `use:added.layers.evidence.lines[].quote`

Meaning: The added [evidence.lines[].quote](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:SourceQuotation](serialized-types.md#contract-3fa37acd2f528212) representation.
- Form 3: type "object"; members `src`, `value`; required `src`, `value`; `src` follows Form 5; `value` follows Form 2; additional properties forbidden.
- Form 4: allOf [Form 2, Form 6].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: type ["string","number","boolean","null"].
- field follows Form 1.
- use [source object](serialized-types.md#contract-99e41c30d946f032) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `added.layers.evidence.lines[].quote`, which has `added.layers.evidence.lines[].quote.value`, `added.layers.evidence.lines[].quote.src` and has JSON type `"object"`.

Applicability: For `added.layers.evidence.lines[].quote`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition.

<a id="contract-d742dbcc688ec04f"></a>

## Field `use:added.layers.evidence.lines[].quote_withheld`

Meaning: The added [evidence.lines[].quote_withheld](fields.md) field.

Representation: Use Form 1.
- Form 1: type "object"; members `abstract_quote`, `locator`, `paraphrase`, `reason`, `record_ref`; required `abstract_quote`, `locator`, `paraphrase`, `reason`, `record_ref`; `reason` is one of `"licence_unknown"`, `"nc_nd"`, `"no_open_text"`; `abstract_quote` follows Form 2; `locator` follows Form 2; `paraphrase` follows Form 2; `reason` follows Form 3; `record_ref` follows Form 4; additional properties forbidden.
- Form 2: type "string"; minLength `1`; pattern `"\\S"`.
- Form 3: enum ["licence_unknown","nc_nd","no_open_text"].
- Form 4: type "object"; members `id`, `scheme`; required `id`, `scheme`; `scheme` is one of `"doi"`, `"pmid"`; allOf [Form 5, Form 6]; `id` follows Form 2; `scheme` follows Form 7; additional properties forbidden.
- Form 5: then Form 8 when [if `this record.scheme` is present, it equals `"doi"`].
- Form 6: then Form 9 when [if `this record.scheme` is present, it equals `"pmid"`].
- Form 7: enum ["doi","pmid"].
- Form 8: members `id`; `id` follows Form 10.
- Form 9: members `id`; `id` follows Form 11.
- Form 10: pattern `"^10\\.[0-9]{4,9}/\\S+(?![\\s\\S])"`.
- Form 11: pattern `"^[1-9][0-9]*(?![\\s\\S])"`.
- use [source object](serialized-types.md#contract-99e41c30d946f032) with value Form 1.

Applicability: For `added.layers.evidence.lines[].quote_withheld`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote_withheld`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-cb879aca500d8c89"></a>

## Field `use:added.layers.evidence.lines[].replication`

Meaning: The added [evidence.lines[].replication](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: type "object"; members `failed`, `independent`, `status`; required `status`; `status` is one of `"replicated"`, `"partially"`, `"not_replicated"`, `"not_attempted"`, `"unknown"`; allOf [Form 3, Form 4]; `failed` follows Form 5; `independent` follows Form 5; `status` follows Form 6; additional properties forbidden.
- Form 2: the [$defs/extended:added:evidence.lines[].replication](serialized-types.md#contract-1baadd67b6fb1667) representation.
- Form 3: then Form 7 when [has `this record.status` and if `this record.status` is present, it is one of `"replicated"`, `"partially"`].
- Form 4: then Form 8 when [has `this record.status` and if `this record.status` is present, it equals `"not_replicated"`].
- Form 5: type "array"; items Form 9; minItems `0`.
- Form 6: enum ["replicated","partially","not_replicated","not_attempted","unknown"].
- Form 7: members `independent`; required `independent`; `independent` follows Form 10.
- Form 8: members `failed`; required `failed`; `failed` follows Form 10.
- Form 9: the [$defs/extended:reference](serialized-types.md#contract-2334c7b022574eac) representation.
- Form 10: minItems `1`.
- use [source object](serialized-types.md#contract-fbd1f31b11b877af) with value Form 1.
- field follows Form 2.

Applicability: For `added.layers.evidence.lines[].replication`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition.

<a id="contract-95e28fb40f54967b"></a>

## Field `use:added.layers.evidence.lines[].result_estimate`

Meaning: The added [evidence.lines[].result_estimate](fields.md) field.

Representation: Use Form 1 or Form 2 or Form 3 or Form 4 or Form 5 or Form 6.
- Form 1: anyOf [Form 7, Form 8].
- Form 2: members `value`; `value` follows Form 5.
- Form 3: type "object"; members `value`; `value` follows Form 6.
- Form 4: anyOf [Form 9, Form 10].
- Form 5: type "string".
- Form 6: type "object".
- Form 7: type "object"; members `basis_quote`, `paraphrase`, `src`, `value`; required `src`, `value`; `paraphrase` equals `true`; allOf [Form 11]; `basis_quote` follows Form 12; `paraphrase` follows Form 13; `src` follows Form 12; `value` follows Form 4; additional properties forbidden; when `basis_quote` exists, requires `paraphrase`; when `paraphrase` exists, requires `basis_quote`.
- Form 8: allOf [Form 9, Form 14].
- Form 9: the [$defs/Logical:QuantityAndSource](serialized-types.md#contract-c861c8a59e3f1630) representation.
- Form 10: type "object"; members `contrast`, `measure`, `reported`, `scale`; required `contrast`, `measure`, `reported`, `scale`; `contrast` follows Form 12; `measure` follows Form 12; `reported` follows Form 12; `scale` follows Form 12; additional properties forbidden.
- Form 11: then Form 15 when [has `this record.paraphrase`].
- Form 12: type "string"; minLength `1`; pattern `"\\S"`.
- Form 13: const true.
- Form 14: type ["string","number","boolean","null"].
- Form 15: members `src`, `value`; `src` follows Form 12; `value` follows Form 5.
- field follows Form 1.
- field follows Form 2 in 1.0 when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].
- field follows Form 3 in 1.1, 1.2, 1.3, 1.4 when [has `standard_version` and if `standard_version` is present, it is one of `"1.1"`, `"1.2"`, `"1.3"`, `"1.4"`].
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 4 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `added.layers.evidence.lines[].result_estimate`, which has `added.layers.evidence.lines[].result_estimate.value`, `added.layers.evidence.lines[].result_estimate.src` and has JSON type `"object"` and selects `added.layers.evidence.lines[].result_estimate.paraphrase` that equals `true`.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 5 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.evidence.lines[].result_estimate.paraphrase`]; in anyOf option 1 at `added.layers.evidence.lines[].result_estimate`, which has `added.layers.evidence.lines[].result_estimate.value`, `added.layers.evidence.lines[].result_estimate.src` and has JSON type `"object"` and selects `added.layers.evidence.lines[].result_estimate.paraphrase` that equals `true`.
- value follows Form 5 in 1.0 when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].
- value follows Form 6 in 1.1, 1.2, 1.3, 1.4 when [has `standard_version` and if `standard_version` is present, it is one of `"1.1"`, `"1.2"`, `"1.3"`, `"1.4"`].

Applicability: For `added.layers.evidence.lines[].result_estimate`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition.

<a id="contract-6ad26fad117ab1c7"></a>

## Field `use:added.layers.evidence.lines[].retraction_status`

Meaning: The added [evidence.lines[].retraction_status](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:SourceBoundRecord](serialized-types.md#contract-c246a8f0984cca3a) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.evidence.lines[].retraction_status.paraphrase`].

Applicability: For `added.layers.evidence.lines[].retraction_status`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition.

<a id="contract-b309f8a16eb0ec82"></a>

## Field `use:added.layers.evidence.lines[].risk_of_bias`

Meaning: The added [evidence.lines[].risk_of_bias](fields.md) field.

Representation: Use Form 1.
- Form 1: type "object"; members `level`, `note`, `tool_ref`; required `level`; `level` is one of `"low"`, `"some"`, `"high"`, `"not_assessed"`; `level` follows Form 2; `note` follows Form 3; `tool_ref` follows Form 4; additional properties forbidden.
- Form 2: enum ["low","some","high","not_assessed"].
- Form 3: type "string"; minLength `1`; pattern `"\\S"`.
- Form 4: the [$defs/reference](serialized-types.md#contract-fcabd8185281480c) representation.
- use [source object](serialized-types.md#contract-7e18ad0315a5bda5) with value Form 1.

Applicability: For `added.layers.evidence.lines[].risk_of_bias`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition.

<a id="contract-2b3287f659f9d529"></a>

## Field `use:added.layers.evidence.lines[].sample`

Meaning: The added [evidence.lines[].sample](fields.md) field.

Representation: Use Form 1.
- Form 1: type "object"; members `analysis`, `outcome`, `population`, `subgroup`; required `analysis`, `outcome`, `population`; `analysis` is one of `"pre_specified"`, `"post_hoc"`, `"not_stated"`; `outcome` is one of `"primary"`, `"secondary"`, `"not_stated"`; `population` is one of `"whole_sample"`, `"subgroup"`; then Form 2 when [if `this record.population` is present, it equals `"subgroup"`]; else Form 3 unless [if `this record.population` is present, it equals `"subgroup"`]; `analysis` follows Form 4; `outcome` follows Form 5; `population` follows Form 6; `subgroup` follows Form 7; additional properties forbidden.
- Form 2: required `subgroup`.
- Form 3: not Form 2.
- Form 4: enum ["pre_specified","post_hoc","not_stated"].
- Form 5: enum ["primary","secondary","not_stated"].
- Form 6: enum ["whole_sample","subgroup"].
- Form 7: type "string"; minLength `1`; pattern `"\\S"`.
- use [source object](serialized-types.md#contract-99e41c30d946f032) with value Form 1.

Applicability: For `added.layers.evidence.lines[].sample`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].sample`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-28b7a1bca2934bd1"></a>

## Field `use:added.layers.evidence.lines[].sample_size`

Meaning: The added [evidence.lines[].sample_size](fields.md) field.

Representation: Use Form 1.
- Form 1: type "integer"; minimum `1`.
- use [source object](serialized-types.md#contract-99e41c30d946f032) with value Form 1.

Applicability: For `added.layers.evidence.lines[].sample_size`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [matches at least one of [has `added.layers.evidence.lines[].system`; has `added.layers.evidence.lines[].intervention`; has `added.layers.evidence.lines[].sample_size`; has `added.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-53351de29d4aea95"></a>

## Field `use:added.layers.evidence.lines[].statistical_procedure`

Meaning: The added [evidence.lines[].statistical_procedure](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:TextAndSource](serialized-types.md#contract-133d5141fa289a09) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.evidence.lines[].statistical_procedure.paraphrase`].

Applicability: For `added.layers.evidence.lines[].statistical_procedure`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition.

<a id="contract-9a4a86b0d108db76"></a>

## Field `use:added.layers.evidence.lines[].strength`

Meaning: The added [evidence.lines[].strength](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:Assessment](serialized-types.md#contract-30f44253cd772007) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.evidence.lines[].strength.paraphrase`].

Applicability: For `added.layers.evidence.lines[].strength`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition.

<a id="contract-0a395ef5885b89c4"></a>

## Field `use:added.layers.evidence.lines[].study_system`

Meaning: The added [evidence.lines[].study_system](fields.md) field.

Representation: Use Form 1 or Form 2 or Form 3.
- Form 1: anyOf [Form 4, Form 5].
- Form 2: the [$defs/Logical:TextOrRecord](serialized-types.md#contract-ff59728e89881512) representation.
- Form 3: type "string".
- Form 4: type "object"; members `basis_quote`, `paraphrase`, `src`, `value`; required `src`, `value`; `paraphrase` equals `true`; allOf [Form 6]; `basis_quote` follows Form 7; `paraphrase` follows Form 8; `src` follows Form 7; `value` follows Form 2; additional properties forbidden; when `basis_quote` exists, requires `paraphrase`; when `paraphrase` exists, requires `basis_quote`.
- Form 5: allOf [Form 2, Form 9].
- Form 6: then Form 10 when [has `this record.paraphrase`].
- Form 7: type "string"; minLength `1`; pattern `"\\S"`.
- Form 8: const true.
- Form 9: type ["string","number","boolean","null"].
- Form 10: members `src`, `value`; `src` follows Form 7; `value` follows Form 3.
- field follows Form 1.
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `added.layers.evidence.lines[].study_system`, which has `added.layers.evidence.lines[].study_system.value`, `added.layers.evidence.lines[].study_system.src` and has JSON type `"object"` and selects `added.layers.evidence.lines[].study_system.paraphrase` that equals `true`.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 3 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.evidence.lines[].study_system.paraphrase`]; in anyOf option 1 at `added.layers.evidence.lines[].study_system`, which has `added.layers.evidence.lines[].study_system.value`, `added.layers.evidence.lines[].study_system.src` and has JSON type `"object"` and selects `added.layers.evidence.lines[].study_system.paraphrase` that equals `true`.

Applicability: For `added.layers.evidence.lines[].study_system`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition.

<a id="contract-9d364ab51ca6b4cf"></a>

## Field `use:added.layers.evidence.lines[].study_type`

Meaning: The added [evidence.lines[].study_type](fields.md) field.

Representation: Use Form 1 or Form 2 or Form 3.
- Form 1: anyOf [Form 4, Form 5].
- Form 2: the [$defs/Logical:Term](serialized-types.md#contract-c16dd742a8e70155) representation.
- Form 3: type "string".
- Form 4: type "object"; members `basis_quote`, `paraphrase`, `src`, `value`; required `src`, `value`; `paraphrase` equals `true`; allOf [Form 6]; `basis_quote` follows Form 7; `paraphrase` follows Form 8; `src` follows Form 7; `value` follows Form 2; additional properties forbidden; when `basis_quote` exists, requires `paraphrase`; when `paraphrase` exists, requires `basis_quote`.
- Form 5: allOf [Form 2, Form 9].
- Form 6: then Form 10 when [has `this record.paraphrase`].
- Form 7: type "string"; minLength `1`; pattern `"\\S"`.
- Form 8: const true.
- Form 9: type ["string","number","boolean","null"].
- Form 10: members `src`, `value`; `src` follows Form 7; `value` follows Form 3.
- field follows Form 1.
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `added.layers.evidence.lines[].study_type`, which has `added.layers.evidence.lines[].study_type.value`, `added.layers.evidence.lines[].study_type.src` and has JSON type `"object"` and selects `added.layers.evidence.lines[].study_type.paraphrase` that equals `true`.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 3 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.evidence.lines[].study_type.paraphrase`]; in anyOf option 1 at `added.layers.evidence.lines[].study_type`, which has `added.layers.evidence.lines[].study_type.value`, `added.layers.evidence.lines[].study_type.src` and has JSON type `"object"` and selects `added.layers.evidence.lines[].study_type.paraphrase` that equals `true`.

Applicability: For `added.layers.evidence.lines[].study_type`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition.

<a id="contract-59f3653ed8167186"></a>

## Field `use:added.layers.evidence.lines[].system.age_at_start`

Meaning: The added [evidence.lines[].system.age_at_start](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:QuantityOrInterval](serialized-types.md#contract-8c318e09adcd03dc) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.evidence.lines[].system.age_at_start.paraphrase`].

Applicability: For `added.layers.evidence.lines[].system.age_at_start`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [matches at least one of [has `added.layers.evidence.lines[].system`; has `added.layers.evidence.lines[].intervention`; has `added.layers.evidence.lines[].sample_size`; has `added.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-b42288d25672fd85"></a>

## Field `use:added.layers.evidence.lines[].system.assessment_age`

Meaning: The added [evidence.lines[].system.assessment_age](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:QuantityOrInterval](serialized-types.md#contract-8c318e09adcd03dc) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.evidence.lines[].system.assessment_age.paraphrase`].

Applicability: For `added.layers.evidence.lines[].system.assessment_age`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [matches at least one of [has `added.layers.evidence.lines[].system`; has `added.layers.evidence.lines[].intervention`; has `added.layers.evidence.lines[].sample_size`; has `added.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-063ca88d286f362c"></a>

## Field `use:added.layers.evidence.lines[].system.environment`

Meaning: The added [evidence.lines[].system.environment](fields.md) field.

Representation: use [source object](serialized-types.md#contract-059e742506e23fe2) with a nonblank JSON string value.

Applicability: For `added.layers.evidence.lines[].system.environment`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [matches at least one of [has `added.layers.evidence.lines[].system`; has `added.layers.evidence.lines[].intervention`; has `added.layers.evidence.lines[].sample_size`; has `added.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-49add4c872108e3b"></a>

## Field `use:added.layers.evidence.lines[].system.kind`

Meaning: The added [evidence.lines[].system.kind](fields.md) field.

Representation: Use Form 1.
- Form 1: enum ["cell","tissue","organism","population","community","ecosystem","clade","in_silico","other"].
- use [source object](serialized-types.md#contract-059e742506e23fe2) with value Form 1.

Applicability: For `added.layers.evidence.lines[].system.kind`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [matches at least one of [has `added.layers.evidence.lines[].system`; has `added.layers.evidence.lines[].intervention`; has `added.layers.evidence.lines[].sample_size`; has `added.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-65144d2682072317"></a>

## Field `use:added.layers.evidence.lines[].system.sex`

Meaning: The added [evidence.lines[].system.sex](fields.md) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.evidence.lines[].system.sex`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [matches at least one of [has `added.layers.evidence.lines[].system`; has `added.layers.evidence.lines[].intervention`; has `added.layers.evidence.lines[].sample_size`; has `added.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-acb935b4bf32fd47"></a>

## Field `use:added.layers.evidence.lines[].system.site`

Meaning: The added [evidence.lines[].system.site](fields.md) field.

Representation: use [source object](serialized-types.md#contract-99e41c30d946f032) with value [Logical:TextOrReference](serialized-types.md#contract-c0a8fd82dd2b1209) form.

Applicability: For `added.layers.evidence.lines[].system.site`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [matches at least one of [has `added.layers.evidence.lines[].system`; has `added.layers.evidence.lines[].intervention`; has `added.layers.evidence.lines[].sample_size`; has `added.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-db4c3c92cb858869"></a>

## Field `use:added.layers.evidence.lines[].system.spatial_scale`

Meaning: The added [evidence.lines[].system.spatial_scale](fields.md) field.

Representation: use [source object](serialized-types.md#contract-059e742506e23fe2) with a nonblank JSON string value.

Applicability: For `added.layers.evidence.lines[].system.spatial_scale`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [matches at least one of [has `added.layers.evidence.lines[].system`; has `added.layers.evidence.lines[].intervention`; has `added.layers.evidence.lines[].sample_size`; has `added.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-eb60823a785603c0"></a>

## Field `use:added.layers.evidence.lines[].system.strain_or_line`

Meaning: The added [evidence.lines[].system.strain_or_line](fields.md) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.evidence.lines[].system.strain_or_line`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [matches at least one of [has `added.layers.evidence.lines[].system`; has `added.layers.evidence.lines[].intervention`; has `added.layers.evidence.lines[].sample_size`; has `added.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-88ae8309951250f0"></a>

## Field `use:added.layers.evidence.lines[].system.taxon`

Meaning: The added [evidence.lines[].system.taxon](fields.md) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.evidence.lines[].system.taxon`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [matches at least one of [has `added.layers.evidence.lines[].system`; has `added.layers.evidence.lines[].intervention`; has `added.layers.evidence.lines[].sample_size`; has `added.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-c30a41443286adc7"></a>

## Field `use:added.layers.evidence.lines[].system.taxon_id`

Meaning: The added [evidence.lines[].system.taxon_id](fields.md) field.

Representation: Use Form 1.
- Form 1: type "string"; pattern `"^NCBITaxon:[1-9][0-9]*(?![\\s\\S])"`.
- use [source object](serialized-types.md#contract-99e41c30d946f032) with value Form 1.

Applicability: For `added.layers.evidence.lines[].system.taxon_id`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [matches at least one of [has `added.layers.evidence.lines[].system`; has `added.layers.evidence.lines[].intervention`; has `added.layers.evidence.lines[].sample_size`; has `added.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-11e8ee2ee3470207"></a>

## Field `use:added.layers.evidence.lines[].system.temporal_scale`

Meaning: The added [evidence.lines[].system.temporal_scale](fields.md) field.

Representation: use [source object](serialized-types.md#contract-059e742506e23fe2) with a nonblank JSON string value.

Applicability: For `added.layers.evidence.lines[].system.temporal_scale`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [matches at least one of [has `added.layers.evidence.lines[].system`; has `added.layers.evidence.lines[].intervention`; has `added.layers.evidence.lines[].sample_size`; has `added.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-b7090d2148205d62"></a>

## Field `use:added.layers.evidence.lines[].target_ref`

Meaning: The added [evidence.lines[].target_ref](fields.md) field.

Representation: Use Form 1 or Form 2 or Form 3.
- Form 1: anyOf [Form 4, Form 5].
- Form 2: not Form 6.
- Form 3: the [$defs/Logical:Reference](serialized-types.md#contract-2fdc5f73fbc53d22) representation.
- Form 4: type "object"; members `src`, `value`; required `src`, `value`; `src` follows Form 7; `value` follows Form 3; additional properties forbidden.
- Form 5: allOf [Form 3, Form 8].
- Form 6: type "object"; required `src`.
- Form 7: type "string"; minLength `1`; pattern `"\\S"`.
- Form 8: type ["string","number","boolean","null"].
- field follows Form 1.
- field follows Form 2 in 1.2, 1.3, 1.4 when [has `standard_version` and if `standard_version` is present, it is one of `"1.2"`, `"1.3"`, `"1.4"`].
- use [source object](serialized-types.md#contract-99e41c30d946f032) with value Form 3 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `added.layers.evidence.lines[].target_ref`, which has `added.layers.evidence.lines[].target_ref.value`, `added.layers.evidence.lines[].target_ref.src` and has JSON type `"object"`.

Applicability: For `added.layers.evidence.lines[].target_ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.2–1.4`, at `added.layers.evidence.lines[].target_ref`, refuse [has `added.layers.evidence.lines[].target_ref.src` and has JSON type `"object"`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.2"`, `"1.3"`, `"1.4"`].

<a id="contract-9e4ebd94c389cf0a"></a>

## Field `use:added.layers.evidence.references[].access_context`

Meaning: The added [evidence.references[].access_context](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: type "object"; members `alternate_source_refs`, `inspected_locator_range`, `limitation`, `retrieval_record_ref`, `retrieval_status`, `source_ref`, `text_scope`, `truncated`; required `inspected_locator_range`, `retrieval_record_ref`, `retrieval_status`, `source_ref`, `text_scope`, `truncated`; `retrieval_status` is one of `"retrieved"`, `"failed"`, `"excluded"`, `"unknown"`; `text_scope` is one of `"abstract"`, `"full_text"`, `"supplement"`, `"metadata"`, `"unknown"`; `alternate_source_refs` follows Form 3; `inspected_locator_range` follows Form 4; `limitation` follows Form 5; `retrieval_record_ref` follows Form 6; `retrieval_status` follows Form 7; `source_ref` follows Form 8; `text_scope` follows Form 9; `truncated` follows Form 10; additional properties forbidden.
- Form 2: the [$defs/added:evidence.references[].access_context](serialized-types.md#contract-91e4cfb471effc5e) representation.
- Form 3: type "array"; items Form 11; minItems `0`.
- Form 4: oneOf [Form 12, Form 13].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: the [$defs/artifact_ref](serialized-types.md#contract-fcb6148ec97a0857) representation.
- Form 7: enum ["retrieved","failed","excluded","unknown"].
- Form 8: oneOf [Form 6, Form 14].
- Form 9: enum ["abstract","full_text","supplement","metadata","unknown"].
- Form 10: type ["boolean","null"].
- Form 11: the [$defs/reference](serialized-types.md#contract-fcabd8185281480c) representation.
- Form 12: type "array"; items Form 15; minItems `1`.
- Form 13: type "null".
- Form 14: type "object"; members `kind`, `label`, `reason`; required `kind`, `label`, `reason`; `kind` equals `"unavailable"`; `kind` follows Form 16; `label` follows Form 5; `reason` follows Form 5; additional properties forbidden.
- Form 15: type "object"; members `end`, `start`, `unit`; required `end`, `start`, `unit`; `unit` is one of `"byte"`, `"unicode_codepoint"`; additional properties forbidden.
- Form 16: const "unavailable".
- use [source object](serialized-types.md#contract-99e41c30d946f032) with value Form 1.
- field follows Form 2.

Applicability: For `added.layers.evidence.references[].access_context`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `references` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-62650a8ba6e13795"></a>

## Field `use:added.layers.evidence.references[].citation_relation`

Meaning: The added [evidence.references[].citation_relation](fields.md) field.

Representation: Use Form 1 or Form 2 or Form 3.
- Form 1: anyOf [Form 4, Form 5].
- Form 2: the [$defs/Logical:Term](serialized-types.md#contract-c16dd742a8e70155) representation.
- Form 3: type "string".
- Form 4: type "object"; members `basis_quote`, `paraphrase`, `src`, `value`; required `src`, `value`; `paraphrase` equals `true`; allOf [Form 6]; `basis_quote` follows Form 7; `paraphrase` follows Form 8; `src` follows Form 7; `value` follows Form 2; additional properties forbidden; when `basis_quote` exists, requires `paraphrase`; when `paraphrase` exists, requires `basis_quote`.
- Form 5: allOf [Form 2, Form 9].
- Form 6: then Form 10 when [has `this record.paraphrase`].
- Form 7: type "string"; minLength `1`; pattern `"\\S"`.
- Form 8: const true.
- Form 9: type ["string","number","boolean","null"].
- Form 10: members `src`, `value`; `src` follows Form 7; `value` follows Form 3.
- field follows Form 1.
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `added.layers.evidence.references[].citation_relation`, which has `added.layers.evidence.references[].citation_relation.value`, `added.layers.evidence.references[].citation_relation.src` and has JSON type `"object"` and selects `added.layers.evidence.references[].citation_relation.paraphrase` that equals `true`.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 3 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.evidence.references[].citation_relation.paraphrase`]; in anyOf option 1 at `added.layers.evidence.references[].citation_relation`, which has `added.layers.evidence.references[].citation_relation.value`, `added.layers.evidence.references[].citation_relation.src` and has JSON type `"object"` and selects `added.layers.evidence.references[].citation_relation.paraphrase` that equals `true`.

Applicability: For `added.layers.evidence.references[].citation_relation`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `references` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-020a59da3158faa3"></a>

## Field `use:added.layers.evidence.references[].funding_coi`

Meaning: The added [evidence.references[].funding_coi](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: type "object"; members `coi_declared`, `funders`; required ; `coi_declared` follows Form 3; `funders` follows Form 4; additional properties forbidden; minProperties `1`.
- Form 2: the [$defs/extended:added:evidence.references[].funding_coi](serialized-types.md#contract-4bc4594517e8a41b) representation.
- Form 3: oneOf [Form 5, Form 6].
- Form 4: type "array"; items Form 7; minItems `0`.
- Form 5: type "object"; members `kind`, `text`; required `kind`, `text`; `kind` equals `"text"`; `kind` follows Form 8; `text` follows Form 7; additional properties forbidden.
- Form 6: type "object"; members `kind`; required `kind`; `kind` is one of `"none_declared"`, `"not_reported"`; `kind` follows Form 9; additional properties forbidden.
- Form 7: type "string"; minLength `1`; pattern `"\\S"`.
- Form 8: const "text".
- Form 9: enum ["none_declared","not_reported"].
- use [source object](serialized-types.md#contract-fbd1f31b11b877af) with value Form 1.
- field follows Form 2.

Applicability: For `added.layers.evidence.references[].funding_coi`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `references` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-2e603ce1f9e88148"></a>

## Field `use:added.layers.evidence.references[].identifier`

Meaning: The added [evidence.references[].identifier](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:IdentifierOrLocator](serialized-types.md#contract-7702a5e5964f5c48) representation.
- Form 3: type "object"; members `src`, `value`; required `src`, `value`; `src` follows Form 5; `value` follows Form 2; additional properties forbidden.
- Form 4: allOf [Form 2, Form 6].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: type ["string","number","boolean","null"].
- field follows Form 1.
- use [source object](serialized-types.md#contract-99e41c30d946f032) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `added.layers.evidence.references[].identifier`, which has `added.layers.evidence.references[].identifier.value`, `added.layers.evidence.references[].identifier.src` and has JSON type `"object"`.

Applicability: For `added.layers.evidence.references[].identifier`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `references` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-393b06fb518dc0f5"></a>

## Field `use:added.layers.evidence.selection_record`

Meaning: The added [evidence.selection_record](fields.md#evidenceselection_record) field.

Representation: Use Form 1.
- Form 1: type "object"; members `excluded`, `identified`, `included`, `query_ids`, `screened`; required `identified`, `included`, `query_ids`, `screened`; `excluded` follows Form 2; `identified` follows Form 3; `included` follows Form 3; `query_ids` follows Form 4; `screened` follows Form 3; additional properties forbidden.
- Form 2: type "array"; items Form 5; minItems `1`.
- Form 3: type "integer"; minimum `0`.
- Form 4: type "array"; items Form 6; minItems `1`; uniqueItems `true`.
- Form 5: type "object"; members `count`, `reason`; required `count`, `reason`; additional properties forbidden.
- Form 6: type "string"; minLength `1`; pattern `"\\S"`.
- use [source object](serialized-types.md#contract-f0cc6fb5733b2627) with value Form 1.

Applicability: For `added.layers.evidence.selection_record`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-503758b6b9e8dc13"></a>

## Field `use:added.layers.mechanism.black_box`

Meaning: The added [mechanism.black_box](fields.md#mechanismblack_box) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:Boolean](serialized-types.md#contract-9bd085a265798485) representation.
- Form 3: type "object"; members `src`, `value`; required `src`, `value`; `src` follows Form 5; `value` follows Form 2; additional properties forbidden.
- Form 4: allOf [Form 2, Form 6].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: type ["string","number","boolean","null"].
- field follows Form 1.
- use [source object](serialized-types.md#contract-99e41c30d946f032) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `added.layers.mechanism.black_box`, which has `added.layers.mechanism.black_box.value`, `added.layers.mechanism.black_box.src` and has JSON type `"object"`.

Applicability: For `added.layers.mechanism.black_box`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `mechanism` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-d664e4ce47657ae4"></a>

## Field `use:added.layers.mechanism.entities[].id`

Meaning: The added [mechanism.entities[].id](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:Identifier](serialized-types.md#contract-106be66d5d6d16f9) representation.
- Form 3: type "object"; members `src`, `value`; required `src`, `value`; `src` follows Form 5; `value` follows Form 2; additional properties forbidden.
- Form 4: allOf [Form 2, Form 6].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: type ["string","number","boolean","null"].
- field follows Form 1.
- use [source object](serialized-types.md#contract-99e41c30d946f032) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `added.layers.mechanism.entities[].id`, which has `added.layers.mechanism.entities[].id.value`, `added.layers.mechanism.entities[].id.src` and has JSON type `"object"`.

Applicability: For `added.layers.mechanism.entities[].id`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `mechanism` is required → `entities` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-a21b760c00c5697b"></a>

## Field `use:added.layers.mechanism.entities[].label`

Meaning: The added [mechanism.entities[].label](fields.md) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.mechanism.entities[].label`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `mechanism` is required → `entities` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-e12de5a4073d8013"></a>

## Field `use:added.layers.mechanism.molecular_targets`

Meaning: The added [mechanism.molecular_targets](fields.md) field.

Representation: Use Form 1.
- Form 1: type "array"; items Form 2; minItems `1`.
- Form 2: type "object"; members `entity_ref`, `id`, `id_scheme`, `label`, `role`; required `id`, `id_scheme`, `label`, `role`; `id_scheme` is one of `"UniProt"`, `"HGNC"`, `"ChEMBL target"`, `"GO"`, `"Reactome"`; `role` is one of `"primary"`, `"downstream"`, `"off_target"`, `"biomarker"`; additional properties forbidden.
- use [source object](serialized-types.md#contract-99e41c30d946f032) with value Form 1.

Applicability: For `added.layers.mechanism.molecular_targets`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `mechanism` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-e52f0934f1ade67b"></a>

## Field `use:added.layers.mechanism.steps[].context`

Meaning: The added [mechanism.steps[].context](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: type "string".
- Form 3: the [$defs/Logical:Qualifier](serialized-types.md#contract-b1ee3d91a1a2aa16) representation.
- Form 4: type "array"; items Form 3; minItems `1`.
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.mechanism.steps[].context.paraphrase`].

Applicability: For `added.layers.mechanism.steps[].context`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `mechanism` is required → `steps` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-119d3a62af985894"></a>

## Field `use:added.layers.mechanism.steps[].evidence_refs[]`

Meaning: The added [mechanism.steps[].evidence_refs[]](fields.md) field.

Representation: use [source object](serialized-types.md#contract-99e41c30d946f032) with value [Logical:Reference](serialized-types.md#contract-2fdc5f73fbc53d22) form.

Applicability: For `added.layers.mechanism.steps[].evidence_refs[]`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `mechanism` is required → `steps` is optional → `[]` (each supplied array item) → `evidence_refs` is optional.
- Requiredness: `evidence_refs[]` is each supplied array item; cardinality follows its array representation.
- Prohibitions: None additional at this path.

<a id="contract-bab4aaf179cf4d0e"></a>

## Field `use:added.layers.mechanism.steps[].evidence_type`

Meaning: The added [mechanism.steps[].evidence_type](fields.md) field.

Representation: Use Form 1 or Form 2 or Form 3.
- Form 1: anyOf [Form 4, Form 5].
- Form 2: the [$defs/Logical:Term](serialized-types.md#contract-c16dd742a8e70155) representation.
- Form 3: type "string".
- Form 4: type "object"; members `basis_quote`, `paraphrase`, `src`, `value`; required `src`, `value`; `paraphrase` equals `true`; allOf [Form 6]; `basis_quote` follows Form 7; `paraphrase` follows Form 8; `src` follows Form 7; `value` follows Form 2; additional properties forbidden; when `basis_quote` exists, requires `paraphrase`; when `paraphrase` exists, requires `basis_quote`.
- Form 5: allOf [Form 2, Form 9].
- Form 6: then Form 10 when [has `this record.paraphrase`].
- Form 7: type "string"; minLength `1`; pattern `"\\S"`.
- Form 8: const true.
- Form 9: type ["string","number","boolean","null"].
- Form 10: members `src`, `value`; `src` follows Form 7; `value` follows Form 3.
- field follows Form 1.
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `added.layers.mechanism.steps[].evidence_type`, which has `added.layers.mechanism.steps[].evidence_type.value`, `added.layers.mechanism.steps[].evidence_type.src` and has JSON type `"object"` and selects `added.layers.mechanism.steps[].evidence_type.paraphrase` that equals `true`.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 3 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.mechanism.steps[].evidence_type.paraphrase`]; in anyOf option 1 at `added.layers.mechanism.steps[].evidence_type`, which has `added.layers.mechanism.steps[].evidence_type.value`, `added.layers.mechanism.steps[].evidence_type.src` and has JSON type `"object"` and selects `added.layers.mechanism.steps[].evidence_type.paraphrase` that equals `true`.

Applicability: For `added.layers.mechanism.steps[].evidence_type`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `mechanism` is required → `steps` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-aea12432eadb02bf"></a>

## Field `use:added.layers.mechanism.steps[].id`

Meaning: The added [mechanism.steps[].id](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:Identifier](serialized-types.md#contract-106be66d5d6d16f9) representation.
- Form 3: type "object"; members `src`, `value`; required `src`, `value`; `src` follows Form 5; `value` follows Form 2; additional properties forbidden.
- Form 4: allOf [Form 2, Form 6].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: type ["string","number","boolean","null"].
- field follows Form 1.
- use [source object](serialized-types.md#contract-99e41c30d946f032) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `added.layers.mechanism.steps[].id`, which has `added.layers.mechanism.steps[].id.value`, `added.layers.mechanism.steps[].id.src` and has JSON type `"object"`.

Applicability: For `added.layers.mechanism.steps[].id`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `mechanism` is required → `steps` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-25515d0fdbdd0968"></a>

## Field `use:added.layers.mechanism.steps[].object_ref`

Meaning: The added [mechanism.steps[].object_ref](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:Reference](serialized-types.md#contract-2fdc5f73fbc53d22) representation.
- Form 3: type "object"; members `src`, `value`; required `src`, `value`; `src` follows Form 5; `value` follows Form 2; additional properties forbidden.
- Form 4: allOf [Form 2, Form 6].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: type ["string","number","boolean","null"].
- field follows Form 1.
- use [source object](serialized-types.md#contract-99e41c30d946f032) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `added.layers.mechanism.steps[].object_ref`, which has `added.layers.mechanism.steps[].object_ref.value`, `added.layers.mechanism.steps[].object_ref.src` and has JSON type `"object"`.

Applicability: For `added.layers.mechanism.steps[].object_ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `mechanism` is required → `steps` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-e70b2f3d82c5d1f7"></a>

## Field `use:added.layers.mechanism.steps[].relation`

Meaning: The added [mechanism.steps[].relation](fields.md) field.

Representation: Use Form 1 or Form 2 or Form 3.
- Form 1: anyOf [Form 4, Form 5].
- Form 2: the [$defs/Logical:Term](serialized-types.md#contract-c16dd742a8e70155) representation.
- Form 3: type "string".
- Form 4: type "object"; members `basis_quote`, `paraphrase`, `src`, `value`; required `src`, `value`; `paraphrase` equals `true`; allOf [Form 6]; `basis_quote` follows Form 7; `paraphrase` follows Form 8; `src` follows Form 7; `value` follows Form 2; additional properties forbidden; when `basis_quote` exists, requires `paraphrase`; when `paraphrase` exists, requires `basis_quote`.
- Form 5: allOf [Form 2, Form 9].
- Form 6: then Form 10 when [has `this record.paraphrase`].
- Form 7: type "string"; minLength `1`; pattern `"\\S"`.
- Form 8: const true.
- Form 9: type ["string","number","boolean","null"].
- Form 10: members `src`, `value`; `src` follows Form 7; `value` follows Form 3.
- field follows Form 1.
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `added.layers.mechanism.steps[].relation`, which has `added.layers.mechanism.steps[].relation.value`, `added.layers.mechanism.steps[].relation.src` and has JSON type `"object"` and selects `added.layers.mechanism.steps[].relation.paraphrase` that equals `true`.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 3 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.mechanism.steps[].relation.paraphrase`]; in anyOf option 1 at `added.layers.mechanism.steps[].relation`, which has `added.layers.mechanism.steps[].relation.value`, `added.layers.mechanism.steps[].relation.src` and has JSON type `"object"` and selects `added.layers.mechanism.steps[].relation.paraphrase` that equals `true`.

Applicability: For `added.layers.mechanism.steps[].relation`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `mechanism` is required → `steps` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-e5da7d1d9b5233b1"></a>

## Field `use:added.layers.mechanism.steps[].sign`

Meaning: The added [mechanism.steps[].sign](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 2].
- Form 2: enum ["positive","negative","unspecified"].
- Form 3: type "object"; members `basis_quote`, `paraphrase`, `src`, `value`; required `src`, `value`; `paraphrase` equals `true`; `value` is one of `"positive"`, `"negative"`, `"unspecified"`; allOf [Form 4]; `basis_quote` follows Form 5; `paraphrase` follows Form 6; `src` follows Form 5; `value` follows Form 2; additional properties forbidden; when `basis_quote` exists, requires `paraphrase`; when `paraphrase` exists, requires `basis_quote`.
- Form 4: then Form 7 when [has `this record.paraphrase`].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: const true.
- Form 7: members `src`, `value`; `value` is one of `"positive"`, `"negative"`, `"unspecified"`; `src` follows Form 5; `value` follows Form 2.
- field follows Form 1.
- use [source object](serialized-types.md#contract-392d5d9cb115120d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `added.layers.mechanism.steps[].sign`, which has `added.layers.mechanism.steps[].sign.value`, `added.layers.mechanism.steps[].sign.src` and has JSON type `"object"` and selects `added.layers.mechanism.steps[].sign.paraphrase` that equals `true` and selects `added.layers.mechanism.steps[].sign.value` that is one of `"positive"`, `"negative"`, `"unspecified"`.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.mechanism.steps[].sign.paraphrase`]; in anyOf option 1 at `added.layers.mechanism.steps[].sign`, which has `added.layers.mechanism.steps[].sign.value`, `added.layers.mechanism.steps[].sign.src` and has JSON type `"object"` and selects `added.layers.mechanism.steps[].sign.paraphrase` that equals `true` and selects `added.layers.mechanism.steps[].sign.value` that is one of `"positive"`, `"negative"`, `"unspecified"`.

Applicability: For `added.layers.mechanism.steps[].sign`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `mechanism` is required → `steps` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-b47ca6f91f501661"></a>

## Field `use:added.layers.mechanism.steps[].subject_ref`

Meaning: The added [mechanism.steps[].subject_ref](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:Reference](serialized-types.md#contract-2fdc5f73fbc53d22) representation.
- Form 3: type "object"; members `src`, `value`; required `src`, `value`; `src` follows Form 5; `value` follows Form 2; additional properties forbidden.
- Form 4: allOf [Form 2, Form 6].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: type ["string","number","boolean","null"].
- field follows Form 1.
- use [source object](serialized-types.md#contract-99e41c30d946f032) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `added.layers.mechanism.steps[].subject_ref`, which has `added.layers.mechanism.steps[].subject_ref.value`, `added.layers.mechanism.steps[].subject_ref.src` and has JSON type `"object"`.

Applicability: For `added.layers.mechanism.steps[].subject_ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `mechanism` is required → `steps` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-b88e3ba938d78de2"></a>

## Field `use:added.layers.mechanism.summary`

Meaning: The added [mechanism.summary](fields.md#mechanismsummary) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.mechanism.summary`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `mechanism` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-80e22b0a049e3338"></a>

## Field `use:added.layers.predictions[].age_window`

Meaning: The added [predictions[].age_window](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:Interval](serialized-types.md#contract-d2fc3ac7bf041eb9) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.predictions[].age_window.paraphrase`].

Applicability: For `added.layers.predictions[].age_window`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-64acc83d87a8d9c8"></a>

## Field `use:added.layers.predictions[].also_expected_under`

Meaning: The added [predictions[].also_expected_under](fields.md) field.

Representation: Use Form 1.
- Form 1: type "array"; items Form 2; minItems `1`.
- Form 2: oneOf [Form 3, Form 4].
- Form 3: type "object"; members `kind`, `ref`; required `kind`, `ref`; `kind` equals `"alternative"`; additional properties forbidden.
- Form 4: type "object"; members `kind`, `value`; required `kind`, `value`; `kind` equals `"vocabulary"`; `value` equals `"unspecified_other_mechanism"`; additional properties forbidden.
- use [source object](serialized-types.md#contract-059e742506e23fe2) with value Form 1.

Applicability: For `added.layers.predictions[].also_expected_under`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-e38efd3376fb8678"></a>

## Field `use:added.layers.predictions[].comparator`

Meaning: The added [predictions[].comparator](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:TextOrRecord](serialized-types.md#contract-ff59728e89881512) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.predictions[].comparator.paraphrase`].

Applicability: For `added.layers.predictions[].comparator`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-6df217f22d7a2389"></a>

## Field `use:added.layers.predictions[].control_quality`

Meaning: The added [predictions[].control_quality](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:Assessment](serialized-types.md#contract-30f44253cd772007) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.predictions[].control_quality.paraphrase`].

Applicability: For `added.layers.predictions[].control_quality`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-f3a2c1c31b66e4f2"></a>

## Field `use:added.layers.predictions[].control_reference`

Meaning: The added [predictions[].control_reference](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:SourceBoundRecord](serialized-types.md#contract-c246a8f0984cca3a) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.predictions[].control_reference.paraphrase`].

Applicability: For `added.layers.predictions[].control_reference`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-e43736eefa2cbd2c"></a>

## Field `use:added.layers.predictions[].control_type`

Meaning: The added [predictions[].control_type](fields.md) field.

Representation: Use Form 1.
- Form 1: type "array"; anyOf [Form 2, Form 3]; items Form 4; minItems `1`; uniqueItems `true`.
- Form 2: maxItems `1`.
- Form 3: not Form 5.
- Form 4: enum ["placebo","vehicle","untreated","wild_type","active_comparator","baseline","historical","none","not_stated","other"].
- Form 5: contains Form 6.
- Form 6: enum ["none","not_stated"].
- use [source object](serialized-types.md#contract-bb116f96ecad4920) with value Form 1.

Applicability: For `added.layers.predictions[].control_type`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, at `added.layers.predictions[]`, refuse [has `added.layers.predictions[].control_type`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`]; In formats `1.0–1.4`, at `added.layers.predictions[].control_type`, refuse [has `added.layers.predictions[].control_type.note`] when it is false that [if `added.layers.predictions[].control_type.value` is present, it has at least one item matching [equals `"other"`]].

<a id="contract-434fabbbafdbec4b"></a>

## Field `use:added.layers.predictions[].derives_from_atom_refs`

Meaning: The added [predictions[].derives_from_atom_refs](fields.md) field.

Representation: Use Form 1.
- Form 1: type "array"; items Form 2; minItems `1`; uniqueItems `true`.
- Form 2: type "string"; minLength `1`; pattern `"\\S"`.
- use [source object](serialized-types.md#contract-059e742506e23fe2) with value Form 1.

Applicability: For `added.layers.predictions[].derives_from_atom_refs`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-87f06b612cc531a2"></a>

## Field `use:added.layers.predictions[].direction`

Meaning: The added [predictions[].direction](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:Term](serialized-types.md#contract-c16dd742a8e70155) representation.
- Form 3: type "object"; members `basis_quote`, `paraphrase`, `src`, `value`; required `src`, `value`; `paraphrase` equals `true`; `basis_quote` follows Form 5; `paraphrase` follows Form 6; `src` follows Form 5; `value` follows Form 2; additional properties forbidden; when `basis_quote` exists, requires `paraphrase`; when `paraphrase` exists, requires `basis_quote`.
- Form 4: allOf [Form 2, Form 7].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: const true.
- Form 7: type ["string","number","boolean","null"].
- field follows Form 1.
- use [source object](serialized-types.md#contract-059e742506e23fe2) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `added.layers.predictions[].direction`, which has `added.layers.predictions[].direction.value`, `added.layers.predictions[].direction.src` and has JSON type `"object"` and selects `added.layers.predictions[].direction.paraphrase` that equals `true`.

Applicability: For `added.layers.predictions[].direction`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-8450cbdfb028f1a3"></a>

## Field `use:added.layers.predictions[].discrimination`

Meaning: The added [predictions[].discrimination](fields.md) field.

Representation: Use Form 1.
- Form 1: enum ["none","weak","strong"].
- use [source object](serialized-types.md#contract-7e18ad0315a5bda5) with value Form 1.

Applicability: For `added.layers.predictions[].discrimination`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-0426aa2c10ac513c"></a>

## Field `use:added.layers.predictions[].effect_modifiers[]`

Meaning: The added [predictions[].effect_modifiers[]](fields.md) field.

Representation: Use Form 1.
- Form 1: type "object"; members `basis_quote`, `direction`, `factor`, `prespecified`; required `basis_quote`, `direction`, `factor`, `prespecified`; `prespecified` equals `true`; `basis_quote` follows Form 2; `direction` follows Form 2; `factor` follows Form 2; `prespecified` follows Form 3; additional properties forbidden.
- Form 2: type "string"; minLength `1`.
- Form 3: const true.
- use [source object](serialized-types.md#contract-99e41c30d946f032) with value Form 1.

Applicability: For `added.layers.predictions[].effect_modifiers[]`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `effect_modifiers` is optional.
- Requiredness: `effect_modifiers[]` is each supplied array item; cardinality follows its array representation.
- Prohibitions: None additional at this path.

<a id="contract-b54d9ae4d1019e46"></a>

## Field `use:added.layers.predictions[].endpoint`

Meaning: The added [predictions[].endpoint](fields.md) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.predictions[].endpoint`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-54f0d3708095cb95"></a>

## Field `use:added.layers.predictions[].endpoint_kind`

Meaning: The added [predictions[].endpoint_kind](fields.md) field.

Representation: Use Form 1 or Form 2 or Form 3.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.
- Form 2: not Form 4.
- Form 3: required `term`.
- Form 4: anyOf [Form 3, Form 5].
- Form 5: required `note`.
- use [source object](serialized-types.md#contract-cba67b857b196338) with value Form 1.
- field follows Form 2 in 1.0 when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].
- field follows Form 3 in 1.1, 1.2, 1.3, 1.4 when [has `standard_version` and if `standard_version` is present, it is one of `"1.1"`, `"1.2"`, `"1.3"`, `"1.4"`].

Applicability: For `added.layers.predictions[].endpoint_kind`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, at `added.layers.predictions[].endpoint_kind`, refuse [matches at least one of [has `added.layers.predictions[].endpoint_kind.term`; has `added.layers.predictions[].endpoint_kind.note`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`]; In formats `1.0–1.4`, at `added.layers.predictions[].endpoint_kind`, refuse [has `added.layers.predictions[].endpoint_kind.note`] when it is false that [has `added.layers.predictions[].endpoint_kind.term` and if `added.layers.predictions[].endpoint_kind.term` is present, it equals `"other"`].

<a id="contract-b094968162ed1450"></a>

## Field `use:added.layers.predictions[].endpoint_orientation`

Meaning: The added [predictions[].endpoint_orientation](fields.md) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.predictions[].endpoint_orientation`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-c16d44b8e5ab636b"></a>

## Field `use:added.layers.predictions[].epistemic_status`

Meaning: The added [predictions[].epistemic_status](fields.md) field.

Representation: Use Form 1.
- Form 1: enum ["novel","retrodicted","accommodated"].
- use [source object](serialized-types.md#contract-059e742506e23fe2) with value Form 1.

Applicability: For `added.layers.predictions[].epistemic_status`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-74d5828facf98d00"></a>

## Field `use:added.layers.predictions[].equivalence_bounds`

Meaning: The added [predictions[].equivalence_bounds](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:IntervalAndRule](serialized-types.md#contract-f695b07f7893edc5) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.predictions[].equivalence_bounds.paraphrase`].

Applicability: For `added.layers.predictions[].equivalence_bounds`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-2d497ae54f2b8d8d"></a>

## Field `use:added.layers.predictions[].existing_data_tests`

Meaning: The added [predictions[].existing_data_tests](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: type "array"; items Form 3; minItems `1`.
- Form 2: the [$defs/extended:added:predictions[].existing_data_tests[]](serialized-types.md#contract-743502fb04b3b103) representation.
- Form 3: type "object"; members `access`, `dataset`, `est_cost`, `est_duration`, `estimate_basis`, `estimate_scope`, `what_it_can_show`; required `dataset`, `what_it_can_show`; `access` is one of `"open"`, `"controlled"`, `"commercial"`; allOf [Form 4]; additional properties forbidden.
- Form 4: then Form 5 when [matches at least one of [has `this record.est_duration`; has `this record.est_cost`]].
- Form 5: required `estimate_basis`, `estimate_scope`.
- use [source object](serialized-types.md#contract-fbd1f31b11b877af) with value Form 1.
- field follows Form 2.

Applicability: For `added.layers.predictions[].existing_data_tests`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-42abe9992805e1b2"></a>

## Field `use:added.layers.predictions[].experimental_unit`

Meaning: The added [predictions[].experimental_unit](fields.md) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.predictions[].experimental_unit`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-1a5af6f117397461"></a>

## Field `use:added.layers.predictions[].form`

Meaning: The added [predictions[].form](fields.md) field.

Representation: Use Form 1.
- Form 1: enum ["directional_contrast","presence_absence","parameter_value","functional_form","pattern","distribution","phylogenetic_comparative","historical_counterfactual"].
- use [source object](serialized-types.md#contract-059e742506e23fe2) with value Form 1.

Applicability: For `added.layers.predictions[].form`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-797ce0a70b5a0ff4"></a>

## Field `use:added.layers.predictions[].horizon`

Meaning: The added [predictions[].horizon](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:QuantityOrInterval](serialized-types.md#contract-8c318e09adcd03dc) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.predictions[].horizon.paraphrase`].

Applicability: For `added.layers.predictions[].horizon`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-de215dd5bb067a87"></a>

## Field `use:added.layers.predictions[].intercurrent_events[].event`

Meaning: The added [predictions[].intercurrent_events[].event](fields.md) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.predictions[].intercurrent_events[].event`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intercurrent_events` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.predictions[]`, refuse [matches at least one of [has `added.layers.predictions[].intercurrent_events`; has `added.layers.predictions[].intervention`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]].

<a id="contract-62092b9e3dbcbab8"></a>

## Field `use:added.layers.predictions[].intercurrent_events[].justification`

Meaning: The added [predictions[].intercurrent_events[].justification](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:TextAndSource](serialized-types.md#contract-133d5141fa289a09) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.predictions[].intercurrent_events[].justification.paraphrase`].

Applicability: For `added.layers.predictions[].intercurrent_events[].justification`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intercurrent_events` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.predictions[]`, refuse [matches at least one of [has `added.layers.predictions[].intercurrent_events`; has `added.layers.predictions[].intervention`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]].

<a id="contract-630ddc93951a7528"></a>

## Field `use:added.layers.predictions[].intercurrent_events[].strategy`

Meaning: The added [predictions[].intercurrent_events[].strategy](fields.md) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.predictions[].intercurrent_events[].strategy`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intercurrent_events` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.predictions[]`, refuse [matches at least one of [has `added.layers.predictions[].intercurrent_events`; has `added.layers.predictions[].intervention`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]].

<a id="contract-7866a7ea5bd5c470"></a>

## Field `use:added.layers.predictions[].intermediate_tests[].h0`

Meaning: The added [predictions[].intermediate_tests[].h0](fields.md) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.predictions[].intermediate_tests[].h0`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intermediate_tests` is optional → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-5a371021eedc3790"></a>

## Field `use:added.layers.predictions[].intermediate_tests[].h1`

Meaning: The added [predictions[].intermediate_tests[].h1](fields.md) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.predictions[].intermediate_tests[].h1`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intermediate_tests` is optional → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-8d11ee42825ae886"></a>

## Field `use:added.layers.predictions[].intermediate_tests[].observable`

Meaning: The added [predictions[].intermediate_tests[].observable](fields.md) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.predictions[].intermediate_tests[].observable`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intermediate_tests` is optional → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-00704707a32d9d04"></a>

## Field `use:added.layers.predictions[].intermediate_tests[].status`

Meaning: The added [predictions[].intermediate_tests[].status](fields.md) field.

Representation: Use Form 1.
- Form 1: enum ["planned","registered","ongoing","completed","stopped","unknown"].
- use [source object](serialized-types.md#contract-99e41c30d946f032) with value Form 1.

Applicability: For `added.layers.predictions[].intermediate_tests[].status`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intermediate_tests` is optional → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-38d2153b4175d6a2"></a>

## Field `use:added.layers.predictions[].intermediate_tests[].test`

Meaning: The added [predictions[].intermediate_tests[].test](fields.md) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.predictions[].intermediate_tests[].test`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intermediate_tests` is optional → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-1b3cb59087ca7244"></a>

## Field `use:added.layers.predictions[].intermediate_tests[].validity_justification`

Meaning: The added [predictions[].intermediate_tests[].validity_justification](fields.md) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.predictions[].intermediate_tests[].validity_justification`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intermediate_tests` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-5f3886d979d0f418"></a>

## Field `use:added.layers.predictions[].intervention.agent`

Meaning: The added [predictions[].intervention.agent](fields.md) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.predictions[].intervention.agent`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.predictions[]`, refuse [matches at least one of [has `added.layers.predictions[].intercurrent_events`; has `added.layers.predictions[].intervention`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]].

<a id="contract-dbe88121e574840d"></a>

## Field `use:added.layers.predictions[].intervention.dose`

Meaning: The added [predictions[].intervention.dose](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:Quantity](serialized-types.md#contract-1455031b13a5c917) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.predictions[].intervention.dose.paraphrase`].

Applicability: For `added.layers.predictions[].intervention.dose`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.predictions[]`, refuse [matches at least one of [has `added.layers.predictions[].intercurrent_events`; has `added.layers.predictions[].intervention`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]].

<a id="contract-23b67d0cc5424d93"></a>

## Field `use:added.layers.predictions[].intervention.duration`

Meaning: The added [predictions[].intervention.duration](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:QuantityOrInterval](serialized-types.md#contract-8c318e09adcd03dc) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.predictions[].intervention.duration.paraphrase`].

Applicability: For `added.layers.predictions[].intervention.duration`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.predictions[]`, refuse [matches at least one of [has `added.layers.predictions[].intercurrent_events`; has `added.layers.predictions[].intervention`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]].

<a id="contract-358f697ea685834e"></a>

## Field `use:added.layers.predictions[].intervention.formulation`

Meaning: The added [predictions[].intervention.formulation](fields.md) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.predictions[].intervention.formulation`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.predictions[]`, refuse [matches at least one of [has `added.layers.predictions[].intercurrent_events`; has `added.layers.predictions[].intervention`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]].

<a id="contract-6716f1ca2b22d610"></a>

## Field `use:added.layers.predictions[].intervention.intake`

Meaning: The added [predictions[].intervention.intake](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:QuantityAndSource](serialized-types.md#contract-c861c8a59e3f1630) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.predictions[].intervention.intake.paraphrase`].

Applicability: For `added.layers.predictions[].intervention.intake`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.predictions[]`, refuse [matches at least one of [has `added.layers.predictions[].intercurrent_events`; has `added.layers.predictions[].intervention`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]].

<a id="contract-34c952c467ac4f8e"></a>

## Field `use:added.layers.predictions[].intervention.measured_concentration`

Meaning: The added [predictions[].intervention.measured_concentration](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:QuantityAndSource](serialized-types.md#contract-c861c8a59e3f1630) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.predictions[].intervention.measured_concentration.paraphrase`].

Applicability: For `added.layers.predictions[].intervention.measured_concentration`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.predictions[]`, refuse [matches at least one of [has `added.layers.predictions[].intercurrent_events`; has `added.layers.predictions[].intervention`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]].

<a id="contract-96933f805f4456b9"></a>

## Field `use:added.layers.predictions[].intervention.nominal_concentration`

Meaning: The added [predictions[].intervention.nominal_concentration](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:Quantity](serialized-types.md#contract-1455031b13a5c917) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.predictions[].intervention.nominal_concentration.paraphrase`].

Applicability: For `added.layers.predictions[].intervention.nominal_concentration`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.predictions[]`, refuse [matches at least one of [has `added.layers.predictions[].intercurrent_events`; has `added.layers.predictions[].intervention`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]].

<a id="contract-68f400cb3d6ba215"></a>

## Field `use:added.layers.predictions[].intervention.regimen`

Meaning: The added [predictions[].intervention.regimen](fields.md) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.predictions[].intervention.regimen`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.predictions[]`, refuse [matches at least one of [has `added.layers.predictions[].intercurrent_events`; has `added.layers.predictions[].intervention`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]].

<a id="contract-b9e76e7f2d8431d3"></a>

## Field `use:added.layers.predictions[].intervention.route`

Meaning: The added [predictions[].intervention.route](fields.md) field.

Representation: Use Form 1 or Form 2 or Form 3.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.
- Form 2: not Form 4.
- Form 3: required `term`.
- Form 4: anyOf [Form 3, Form 5].
- Form 5: required `note`.
- use [source object](serialized-types.md#contract-58d36c9063368ff0) with value Form 1.
- field follows Form 2 in 1.0 when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].
- field follows Form 3 in 1.1, 1.2, 1.3, 1.4 when [has `standard_version` and if `standard_version` is present, it is one of `"1.1"`, `"1.2"`, `"1.3"`, `"1.4"`].

Applicability: For `added.layers.predictions[].intervention.route`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.predictions[]`, refuse [matches at least one of [has `added.layers.predictions[].intercurrent_events`; has `added.layers.predictions[].intervention`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]]; In formats `1.0`, at `added.layers.predictions[].intervention.route`, refuse [matches at least one of [has `added.layers.predictions[].intervention.route.term`; has `added.layers.predictions[].intervention.route.note`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`]; In formats `1.0–1.4`, at `added.layers.predictions[].intervention.route`, refuse [has `added.layers.predictions[].intervention.route.note`] when it is false that [has `added.layers.predictions[].intervention.route.term` and if `added.layers.predictions[].intervention.route.term` is present, it equals `"other"`].

<a id="contract-8693417e94decf0f"></a>

## Field `use:added.layers.predictions[].intervention.systemic_exposure`

Meaning: The added [predictions[].intervention.systemic_exposure](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:QuantityAndSource](serialized-types.md#contract-c861c8a59e3f1630) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.predictions[].intervention.systemic_exposure.paraphrase`].

Applicability: For `added.layers.predictions[].intervention.systemic_exposure`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.predictions[]`, refuse [matches at least one of [has `added.layers.predictions[].intercurrent_events`; has `added.layers.predictions[].intervention`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]].

<a id="contract-61d110192b4d4b6f"></a>

## Field `use:added.layers.predictions[].missing_data_plan`

Meaning: The added [predictions[].missing_data_plan](fields.md) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.predictions[].missing_data_plan`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-198e2efa6c5ae22a"></a>

## Field `use:added.layers.predictions[].population`

Meaning: The added [predictions[].population](fields.md) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.predictions[].population`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-640a84a33df77a14"></a>

## Field `use:added.layers.predictions[].predictive_uncertainty`

Meaning: The added [predictions[].predictive_uncertainty](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:DistributionOrAssessment](serialized-types.md#contract-427abdfd1bed5c11) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.predictions[].predictive_uncertainty.paraphrase`].

Applicability: For `added.layers.predictions[].predictive_uncertainty`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-16d3ff205482748f"></a>

## Field `use:added.layers.predictions[].relational_prediction`

Meaning: The added [predictions[].relational_prediction](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:RelationRecord](serialized-types.md#contract-21978b3bb9613cde) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.predictions[].relational_prediction.paraphrase`].

Applicability: For `added.layers.predictions[].relational_prediction`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-fe9875aa04f55d90"></a>

## Field `use:added.layers.predictions[].resolution`

Meaning: The added [predictions[].resolution](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: type "object"; members `check_where`, `criterion`, `outcome`, `outcome_candidates`, `resolves_by`; required `outcome`; anyOf [Form 3, Form 4, Form 5, Form 6]; `check_where` follows Form 7; `criterion` follows Form 8; `outcome` follows Form 9; `outcome_candidates` follows Form 10; `resolves_by` follows Form 11; additional properties forbidden.
- Form 2: the [$defs/extended:added:predictions[].resolution](serialized-types.md#contract-d1afa63489dd757c) representation.
- Form 3: required `criterion`.
- Form 4: required `resolves_by`.
- Form 5: required `check_where`.
- Form 6: members `outcome`, `outcome_candidates`; required `outcome`, `outcome_candidates`; `outcome` follows Form 12; `outcome_candidates` follows Form 13.
- Form 7: the [$defs/extended:reference](serialized-types.md#contract-2334c7b022574eac) representation.
- Form 8: type "string"; minLength `1`; pattern `"\\S"`.
- Form 9: oneOf [Form 14, Form 15].
- Form 10: type "array"; items Form 16.
- Form 11: oneOf [Form 17, Form 18, Form 19].
- Form 12: members `status`; required `status`; `status` equals `"pending"`; `status` follows Form 20.
- Form 13: type "array"; minItems `1`.
- Form 14: type "object"; members `status`; required `status`; `status` equals `"pending"`; `status` follows Form 20; additional properties forbidden.
- Form 15: type "object"; members `evidence_ref`, `recorded_at`, `recorded_by`, `status`; required `evidence_ref`, `recorded_at`, `recorded_by`, `status`; `status` is one of `"confirmed"`, `"refuted"`, `"ambiguous"`, `"withdrawn"`; `evidence_ref` follows Form 21; `recorded_at` follows Form 22; `recorded_by` follows Form 8; `status` follows Form 23; additional properties forbidden.
- Form 16: type "object"; members `basis`, `evidence_ref`, `found_at`, `status`; required `basis`, `evidence_ref`, `found_at`, `status`; `status` is one of `"confirmed"`, `"refuted"`, `"ambiguous"`; additional properties forbidden.
- Form 17: type "object"; members `kind`, `value`; required `kind`, `value`; `kind` equals `"date"`; `kind` follows Form 24; `value` follows Form 25; additional properties forbidden.
- Form 18: type "object"; members `kind`, `value`; required `kind`, `value`; `kind` equals `"timestamp"`; `kind` follows Form 26; `value` follows Form 22; additional properties forbidden.
- Form 19: type "object"; members `description`, `event_ref`, `kind`; required `description`, `kind`; `kind` equals `"event"`; `description` follows Form 8; `event_ref` follows Form 7; `kind` follows Form 27; additional properties forbidden.
- Form 20: const "pending".
- Form 21: the [$defs/extended:artifact_ref](serialized-types.md#contract-aa64da26119903a1) representation.
- Form 22: type "string"; format `"date-time"`.
- Form 23: enum ["confirmed","refuted","ambiguous","withdrawn"].
- Form 24: const "date".
- Form 25: type "string"; format `"date"`.
- Form 26: const "timestamp".
- Form 27: const "event".
- use [source object](serialized-types.md#contract-fbd1f31b11b877af) with value Form 1.
- field follows Form 2.

Applicability: For `added.layers.predictions[].resolution`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-40b0dac45359958e"></a>

## Field `use:added.layers.predictions[].role`

Meaning: The added [predictions[].role](fields.md) field.

Representation: Use Form 1.
- Form 1: enum ["primary","secondary"].
- use [source object](serialized-types.md#contract-99e41c30d946f032) with value Form 1.

Applicability: For `added.layers.predictions[].role`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-322565b784ea5d8f"></a>

## Field `use:added.layers.predictions[].summary_measure.contrast`

Meaning: The added [predictions[].summary_measure.contrast](fields.md) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.predictions[].summary_measure.contrast`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `summary_measure` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-0389b98bed4e8008"></a>

## Field `use:added.layers.predictions[].summary_measure.scale`

Meaning: The added [predictions[].summary_measure.scale](fields.md) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.predictions[].summary_measure.scale`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `summary_measure` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-4ac4a9985f244bde"></a>

## Field `use:added.layers.predictions[].system.age_at_start`

Meaning: The added [predictions[].system.age_at_start](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:QuantityOrInterval](serialized-types.md#contract-8c318e09adcd03dc) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.predictions[].system.age_at_start.paraphrase`].

Applicability: For `added.layers.predictions[].system.age_at_start`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-be3b125fddf57255"></a>

## Field `use:added.layers.predictions[].system.assessment_age`

Meaning: The added [predictions[].system.assessment_age](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:QuantityOrInterval](serialized-types.md#contract-8c318e09adcd03dc) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.predictions[].system.assessment_age.paraphrase`].

Applicability: For `added.layers.predictions[].system.assessment_age`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-0d8d5bc9e6722908"></a>

## Field `use:added.layers.predictions[].system.environment`

Meaning: The added [predictions[].system.environment](fields.md) field.

Representation: use [source object](serialized-types.md#contract-059e742506e23fe2) with a nonblank JSON string value.

Applicability: For `added.layers.predictions[].system.environment`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-817d70cebbeff55a"></a>

## Field `use:added.layers.predictions[].system.kind`

Meaning: The added [predictions[].system.kind](fields.md) field.

Representation: Use Form 1.
- Form 1: enum ["cell","tissue","organism","population","community","ecosystem","clade","in_silico","other"].
- use [source object](serialized-types.md#contract-059e742506e23fe2) with value Form 1.

Applicability: For `added.layers.predictions[].system.kind`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-97e8ee3a64423916"></a>

## Field `use:added.layers.predictions[].system.sex`

Meaning: The added [predictions[].system.sex](fields.md) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.predictions[].system.sex`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-3b5e078ac72e4896"></a>

## Field `use:added.layers.predictions[].system.site`

Meaning: The added [predictions[].system.site](fields.md) field.

Representation: use [source object](serialized-types.md#contract-99e41c30d946f032) with value [Logical:TextOrReference](serialized-types.md#contract-c0a8fd82dd2b1209) form.

Applicability: For `added.layers.predictions[].system.site`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-2894bec7f1de0627"></a>

## Field `use:added.layers.predictions[].system.spatial_scale`

Meaning: The added [predictions[].system.spatial_scale](fields.md) field.

Representation: use [source object](serialized-types.md#contract-059e742506e23fe2) with a nonblank JSON string value.

Applicability: For `added.layers.predictions[].system.spatial_scale`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-be906830f54043a7"></a>

## Field `use:added.layers.predictions[].system.strain_or_line`

Meaning: The added [predictions[].system.strain_or_line](fields.md) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.predictions[].system.strain_or_line`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-c2db5ad3165c6bfb"></a>

## Field `use:added.layers.predictions[].system.taxon`

Meaning: The added [predictions[].system.taxon](fields.md) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.predictions[].system.taxon`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-e6eb62253d6bced4"></a>

## Field `use:added.layers.predictions[].system.taxon_id`

Meaning: The added [predictions[].system.taxon_id](fields.md) field.

Representation: Use Form 1.
- Form 1: type "string"; pattern `"^NCBITaxon:[1-9][0-9]*(?![\\s\\S])"`.
- use [source object](serialized-types.md#contract-99e41c30d946f032) with value Form 1.

Applicability: For `added.layers.predictions[].system.taxon_id`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, at `added.layers.predictions[].system`, refuse [has `added.layers.predictions[].system.taxon_id`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-deea45779f7b5ea9"></a>

## Field `use:added.layers.predictions[].system.temporal_scale`

Meaning: The added [predictions[].system.temporal_scale](fields.md) field.

Representation: use [source object](serialized-types.md#contract-059e742506e23fe2) with a nonblank JSON string value.

Applicability: For `added.layers.predictions[].system.temporal_scale`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-130036cb79a185d5"></a>

## Field `use:added.layers.predictions[].test_cost`

Meaning: The added [predictions[].test_cost](fields.md) field.

Representation: Use Form 1.
- Form 1: type "object"; members `basis`, `confidence`, `duration`, `money_range`, `resources`; required `basis`, `confidence`; `confidence` is one of `"low"`, `"medium"`, `"high"`; `basis` follows Form 2; `confidence` follows Form 3; `duration` follows Form 4; `money_range` follows Form 5; `resources` follows Form 6; additional properties forbidden.
- Form 2: type "string"; minLength `1`; pattern `"\\S"`.
- Form 3: enum ["low","medium","high"].
- Form 4: type "object"; members `unit`, `value`; required `unit`, `value`; `unit` follows Form 2; `value` follows Form 7; additional properties forbidden.
- Form 5: type "object"; members `currency`, `high`, `low`, `year`; required `currency`, `high`, `low`, `year`; `currency` follows Form 8; `high` follows Form 9; `low` follows Form 9; `year` follows Form 10; additional properties forbidden.
- Form 6: type "array"; items Form 2; minItems `1`.
- Form 7: type "number"; exclusiveMinimum `0`.
- Form 8: type "string"; pattern `"^[A-Z]{3}(?![\\s\\S])"`.
- Form 9: type "number"; minimum `0`.
- Form 10: type "integer"; minimum `1`.
- use [source object](serialized-types.md#contract-99e41c30d946f032) with value Form 1.

Applicability: For `added.layers.predictions[].test_cost`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-e4c07c53b2cc00b4"></a>

## Field `use:added.layers.predictions[].test_plan_ref`

Meaning: The added [predictions[].test_plan_ref](fields.md) field.

Representation: use [source object](serialized-types.md#contract-99e41c30d946f032) with value [Logical:Reference](serialized-types.md#contract-2fdc5f73fbc53d22) form.

Applicability: For `added.layers.predictions[].test_plan_ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-6c6a59985e028961"></a>

## Field `use:added.layers.predictions[].threshold`

Meaning: The added [predictions[].threshold](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:QuantityOrRule](serialized-types.md#contract-55cadf2295c068b1) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.predictions[].threshold.paraphrase`].

Applicability: For `added.layers.predictions[].threshold`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-074913518bdcb081"></a>

## Field `use:added.layers.profile.aging_hallmarks`

Meaning: The added [profile.aging_hallmarks](fields.md) field.

Representation: Use Form 1.
- Form 1: type "array"; items Form 2; minItems `1`; uniqueItems `true`.
- Form 2: type "object"; members `atom_refs`, `hallmark`; required `atom_refs`, `hallmark`; `hallmark` is one of `"genomic_instability"`, `"telomere_attrition"`, `"epigenetic_alterations"`, `"loss_of_proteostasis"`, `"disabled_macroautophagy"`, `"deregulated_nutrient_sensing"`, `"mitochondrial_dysfunction"`, `"cellular_senescence"`, `"stem_cell_exhaustion"`, `"altered_intercellular_communication"`, `"chronic_inflammation"`, `"dysbiosis"`; additional properties forbidden.
- use [source object](serialized-types.md#contract-99e41c30d946f032) with value Form 1.

Applicability: For `added.layers.profile.aging_hallmarks`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `profile` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.profile`, refuse [has `added.layers.profile.aging_hallmarks`] when it is false that [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"ohf:aging@1"`; has JSON type `"array"` and has at least one item matching [equals `"ohf:aging@1"`]]]; In formats `1.0`, at `added.layers.profile`, refuse [has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it equals `"ohf:aging@1"`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-5aaffc96a1a12bc3"></a>

## Field `use:added.layers.profile.biomarker.role`

Meaning: The added [profile.biomarker.role](fields.md#profilebiomarkerrole) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.profile.biomarker.role`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `profile` is required → `biomarker` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, at `added.layers.profile`, refuse [has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it equals `"ohf:aging@1"`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-efac0341881ccd28"></a>

## Field `use:added.layers.profile.biomarker.validation`

Meaning: The added [profile.biomarker.validation](fields.md#profilebiomarkervalidation) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:EvidenceAssessment](serialized-types.md#contract-e12951d7204531dd) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.profile.biomarker.validation.paraphrase`].

Applicability: For `added.layers.profile.biomarker.validation`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `profile` is required → `biomarker` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, at `added.layers.profile`, refuse [has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it equals `"ohf:aging@1"`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-95742a05efd61404"></a>

## Field `use:added.layers.profile.combination.components[]`

Meaning: The added [profile.combination.components[]](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:Intervention](serialized-types.md#contract-78c5049a3bf73ed8) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.profile.combination.components[].paraphrase`].

Applicability: For `added.layers.profile.combination.components[]`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `profile` is required → `combination` is optional → `components` is optional.
- Requiredness: `components[]` is each supplied array item; cardinality follows its array representation.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.profile`, refuse [matches at least one of [has `added.layers.profile.combination`; has `added.layers.profile.dose_response`; has `added.layers.profile.harm`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]]; In formats `1.0`, at `added.layers.profile`, refuse [has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it equals `"ohf:aging@1"`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-95fa86ec89d55ece"></a>

## Field `use:added.layers.profile.combination.effect`

Meaning: The added [profile.combination.effect](fields.md#profilecombinationeffect) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:Assessment](serialized-types.md#contract-30f44253cd772007) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.profile.combination.effect.paraphrase`].

Applicability: For `added.layers.profile.combination.effect`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `profile` is required → `combination` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.profile`, refuse [matches at least one of [has `added.layers.profile.combination`; has `added.layers.profile.dose_response`; has `added.layers.profile.harm`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]]; In formats `1.0`, at `added.layers.profile`, refuse [has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it equals `"ohf:aging@1"`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-757f9ce2d35134f5"></a>

## Field `use:added.layers.profile.combination.reference_model`

Meaning: The added [profile.combination.reference_model](fields.md#profilecombinationreference_model) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.profile.combination.reference_model`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `profile` is required → `combination` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.profile`, refuse [matches at least one of [has `added.layers.profile.combination`; has `added.layers.profile.dose_response`; has `added.layers.profile.harm`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]]; In formats `1.0`, at `added.layers.profile`, refuse [has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it equals `"ohf:aging@1"`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-a0bb934331076b3b"></a>

## Field `use:added.layers.profile.dose_response.endpoint_ref`

Meaning: The added [profile.dose_response.endpoint_ref](fields.md#profiledose_responseendpoint_ref) field.

Representation: use [source object](serialized-types.md#contract-99e41c30d946f032) with value [Logical:Reference](serialized-types.md#contract-2fdc5f73fbc53d22) form.

Applicability: For `added.layers.profile.dose_response.endpoint_ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `profile` is required → `dose_response` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.profile`, refuse [matches at least one of [has `added.layers.profile.combination`; has `added.layers.profile.dose_response`; has `added.layers.profile.harm`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]]; In formats `1.0`, at `added.layers.profile`, refuse [has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it equals `"ohf:aging@1"`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-4cec09ab9da1cec0"></a>

## Field `use:added.layers.profile.dose_response.range`

Meaning: The added [profile.dose_response.range](fields.md#profiledose_responserange) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:QuantityInterval](serialized-types.md#contract-3d9142ac58c48f21) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.profile.dose_response.range.paraphrase`].

Applicability: For `added.layers.profile.dose_response.range`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `profile` is required → `dose_response` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.profile`, refuse [matches at least one of [has `added.layers.profile.combination`; has `added.layers.profile.dose_response`; has `added.layers.profile.harm`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]]; In formats `1.0`, at `added.layers.profile`, refuse [has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it equals `"ohf:aging@1"`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-960167d00959f28e"></a>

## Field `use:added.layers.profile.dose_response.shape`

Meaning: The added [profile.dose_response.shape](fields.md#profiledose_responseshape) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.profile.dose_response.shape`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `profile` is required → `dose_response` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.profile`, refuse [matches at least one of [has `added.layers.profile.combination`; has `added.layers.profile.dose_response`; has `added.layers.profile.harm`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]]; In formats `1.0`, at `added.layers.profile`, refuse [has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it equals `"ohf:aging@1"`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-9a5dc3ce7e2ee24a"></a>

## Field `use:added.layers.profile.dose_response.x_axis`

Meaning: The added [profile.dose_response.x_axis](fields.md#profiledose_responsex_axis) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:TextAndQuantity](serialized-types.md#contract-04b60e40fa130fa3) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.profile.dose_response.x_axis.paraphrase`].

Applicability: For `added.layers.profile.dose_response.x_axis`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `profile` is required → `dose_response` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.profile`, refuse [matches at least one of [has `added.layers.profile.combination`; has `added.layers.profile.dose_response`; has `added.layers.profile.harm`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]]; In formats `1.0`, at `added.layers.profile`, refuse [has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it equals `"ohf:aging@1"`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-2b5e425b3cab1813"></a>

## Field `use:added.layers.profile.function_process`

Meaning: The added [profile.function_process](fields.md#profilefunction_process) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.profile.function_process`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `profile` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, at `added.layers.profile`, refuse [has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it equals `"ohf:aging@1"`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-67bc5046d24a84e7"></a>

## Field `use:added.layers.profile.harm`

Meaning: The added [profile.harm](fields.md#profileharm) field.

Representation: use [source object](serialized-types.md#contract-99e41c30d946f032) with value [Logical:PredictionOrOutcomeReference](serialized-types.md#contract-85e151bcbfad144d) form.

Applicability: For `added.layers.profile.harm`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `profile` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.profile`, refuse [matches at least one of [has `added.layers.profile.combination`; has `added.layers.profile.dose_response`; has `added.layers.profile.harm`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]]; In formats `1.0`, at `added.layers.profile`, refuse [has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it equals `"ohf:aging@1"`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-e37a69646dab83b7"></a>

## Field `use:added.layers.profile.human_testability`

Meaning: The added [profile.human_testability](fields.md#profilehuman_testability) field.

Representation: Use Form 1 or Form 2.
- Form 1: type "object"; members `ethical_constraints`, `feasible`, `prerequisites`, `regulatory_path`; required ; `feasible` is one of `"yes"`, `"with_conditions"`, `"no"`, `"unknown"`; allOf [Form 3]; `ethical_constraints` follows Form 4; `feasible` follows Form 5; `prerequisites` follows Form 4; `regulatory_path` follows Form 6; additional properties forbidden; minProperties `1`.
- Form 2: the [$defs/extended:added:profile.human_testability](serialized-types.md#contract-c6102fb9143f0c83) representation.
- Form 3: then Form 7 when [has `this record.feasible` and if `this record.feasible` is present, it equals `"with_conditions"`].
- Form 4: type "array"; items Form 6; minItems `0`.
- Form 5: enum ["yes","with_conditions","no","unknown"].
- Form 6: type "string"; minLength `1`; pattern `"\\S"`.
- Form 7: members `prerequisites`; required `prerequisites`; `prerequisites` follows Form 8.
- Form 8: minItems `1`.
- use [source object](serialized-types.md#contract-fbd1f31b11b877af) with value Form 1.
- field follows Form 2.

Applicability: For `added.layers.profile.human_testability`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `profile` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, at `added.layers.profile`, refuse [has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it equals `"ohf:aging@1"`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-83bbb45e83cc3cf4"></a>

## Field `use:added.layers.profile.transfer_scope`

Meaning: The added [profile.transfer_scope](fields.md#profiletransfer_scope) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:TextAndEvidence](serialized-types.md#contract-d1a323ac0d7f86a3) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.profile.transfer_scope.paraphrase`].

Applicability: For `added.layers.profile.transfer_scope`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `profile` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, at `added.layers.profile`, refuse [has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it equals `"ohf:aging@1"`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-4759b59c139ef40f"></a>

## Field `use:added.layers.provenance.author_type`

Meaning: The added [provenance.author_type](fields.md#provenanceauthor_type) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.provenance.author_type`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `provenance` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-9302ccefc8e5f8f4"></a>

## Field `use:added.layers.provenance.claim_author`

Meaning: The added [provenance.claim_author](fields.md#provenanceclaim_author) field.

Representation: use [source object](serialized-types.md#contract-99e41c30d946f032) with value [Logical:AgentReference](serialized-types.md#contract-41131028258d38eb) form.

Applicability: For `added.layers.provenance.claim_author`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `provenance` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-ea6f96b62a10fce0"></a>

## Field `use:added.layers.provenance.claim_author_coi`

Meaning: The added [provenance.claim_author_coi](fields.md#provenanceclaim_author_coi) field.

Representation: Use Form 1 or Form 2.
- Form 1: type "object"; members `coi_declared`, `funders`; required ; `coi_declared` follows Form 3; `funders` follows Form 4; additional properties forbidden; minProperties `1`.
- Form 2: the [$defs/extended:added:evidence.references[].funding_coi](serialized-types.md#contract-4bc4594517e8a41b) representation.
- Form 3: oneOf [Form 5, Form 6].
- Form 4: type "array"; items Form 7; minItems `0`.
- Form 5: type "object"; members `kind`, `text`; required `kind`, `text`; `kind` equals `"text"`; `kind` follows Form 8; `text` follows Form 7; additional properties forbidden.
- Form 6: type "object"; members `kind`; required `kind`; `kind` is one of `"none_declared"`, `"not_reported"`; `kind` follows Form 9; additional properties forbidden.
- Form 7: type "string"; minLength `1`; pattern `"\\S"`.
- Form 8: const "text".
- Form 9: enum ["none_declared","not_reported"].
- use [source object](serialized-types.md#contract-fbd1f31b11b877af) with value Form 1.
- field follows Form 2.

Applicability: For `added.layers.provenance.claim_author_coi`:
- Formats: `1.2–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `provenance` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, `1.1`, at `added.layers.provenance`, refuse [has `added.layers.provenance.claim_author_coi`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`].

<a id="contract-34206ea92d983483"></a>

## Field `use:added.layers.provenance.contributions[]`

Meaning: The added [provenance.contributions[]](fields.md) field.

Representation: use [source object](serialized-types.md#contract-99e41c30d946f032) with value [Logical:Contribution](serialized-types.md#contract-2f35fd3ebe3ba0cc) form.

Applicability: For `added.layers.provenance.contributions[]`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `provenance` is required → `contributions` is optional.
- Requiredness: `contributions[]` is each supplied array item; cardinality follows its array representation.
- Prohibitions: None additional at this path.

<a id="contract-1d4aaea1ee09f898"></a>

## Field `use:added.layers.provenance.field_sources[]`

Meaning: The added [provenance.field_sources[]](fields.md) field.

Representation: use [source object](serialized-types.md#contract-99e41c30d946f032) with value [Logical:FieldSource](serialized-types.md#contract-5920e6aae7b75814) form.

Applicability: For `added.layers.provenance.field_sources[]`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `provenance` is required → `field_sources` is optional.
- Requiredness: `field_sources[]` is each supplied array item; cardinality follows its array representation.
- Prohibitions: None additional at this path.

<a id="contract-dda09d9c7f10110a"></a>

## Field `use:added.layers.provenance.foreknowledge`

Meaning: The added [provenance.foreknowledge](fields.md#provenanceforeknowledge) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:SourceBoundRecord](serialized-types.md#contract-c246a8f0984cca3a) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.provenance.foreknowledge.paraphrase`].

Applicability: For `added.layers.provenance.foreknowledge`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `provenance` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-0bcbf4cbde7aac78"></a>

## Field `use:added.layers.provenance.generation_heuristic`

Meaning: The added [provenance.generation_heuristic](fields.md#provenancegeneration_heuristic) field.

Representation: use [source object](serialized-types.md#contract-424a7779ab7a6745) with a nonblank JSON string value.

Applicability: For `added.layers.provenance.generation_heuristic`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `provenance` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-9b91d427c83b9e1d"></a>

## Field `use:added.layers.provenance.heuristic_principle`

Meaning: The added [provenance.heuristic_principle](fields.md) field.

Representation: Use Form 1.
- Form 1: type "array"; items Form 2; minItems `1`.
- Form 2: type "object"; members `basis_quote`, `note`, `term`; required `basis_quote`, `term`; `term` is one of `"accelerate-then-reverse"`, `"shared-cause"`, `"trigger-vs-maintenance"`, `"time-divisions-load"`, `"cell-state-vs-composition"`, `"cross-disease-transfer"`, `"cell-vs-organism-conflict"`, `"precursor-causality"`, `"amplifier"`, `"competing-explanations"`, `"break-positive-feedback"`, `"long-lived-species-transfer"`, `"split-target-functions"`, `"reuse-developmental-programs"`, `"antagonistic-pleiotropy"`, `"reaction-byproducts"`, `"other"`; allOf [Form 3]; additional properties forbidden.
- Form 3: then Form 4 when [has `this record.term` and if `this record.term` is present, it equals `"other"`].
- Form 4: required `note`.
- use [source object](serialized-types.md#contract-99e41c30d946f032) with value Form 1.

Applicability: For `added.layers.provenance.heuristic_principle`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `provenance` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-3240137a7b999eb0"></a>

## Field `use:added.layers.provenance.inspiration_refs[]`

Meaning: The added [provenance.inspiration_refs[]](fields.md) field.

Representation: use [source object](serialized-types.md#contract-99e41c30d946f032) with value [Logical:Reference](serialized-types.md#contract-2fdc5f73fbc53d22) form.

Applicability: For `added.layers.provenance.inspiration_refs[]`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `provenance` is required → `inspiration_refs` is optional.
- Requiredness: `inspiration_refs[]` is each supplied array item; cardinality follows its array representation.
- Prohibitions: None additional at this path.

<a id="contract-ad856826560d3355"></a>

## Field `use:added.layers.provenance.licence`

Meaning: The added [provenance.licence](fields.md#provenancelicence) field.

Representation: Use Form 1 or Form 2 or Form 3.
- Form 1: the [$defs/Logical:RightsRecord](serialized-types.md#contract-cfd2a09e683ae269) representation.
- Form 2: members `value`; `value` follows Form 3.
- Form 3: members `basis`; `basis` follows Form 4.
- Form 4: not Form 5.
- Form 5: const "public_domain_term".
- use [source object](serialized-types.md#contract-99e41c30d946f032) with value Form 1.
- field follows Form 2 in 1.0, 1.1 when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`].
- value follows Form 3 in 1.0, 1.1 when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`].

Applicability: For `added.layers.provenance.licence`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `provenance` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-00d2da8dc5f5ffd5"></a>

## Field `use:added.layers.provenance.model`

Meaning: The added [provenance.model](fields.md#provenancemodel) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:SourceBoundRecord](serialized-types.md#contract-c246a8f0984cca3a) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.provenance.model.paraphrase`].

Applicability: For `added.layers.provenance.model`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `provenance` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-d82997b1dcd333ef"></a>

## Field `use:added.layers.provenance.origin_method`

Meaning: The added [provenance.origin_method](fields.md#provenanceorigin_method) field.

Representation: use [source object](serialized-types.md#contract-ec778b7b3047c1c4) with a nonblank JSON string value.

Applicability: For `added.layers.provenance.origin_method`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `provenance` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-2019a6e0a289a897"></a>

## Field `use:added.layers.provenance.original_artifact`

Meaning: The added [provenance.original_artifact](fields.md#provenanceoriginal_artifact) field.

Representation: use [source object](serialized-types.md#contract-99e41c30d946f032) with value [Logical:ByteArtifact](serialized-types.md#contract-5a488a9ff0ff0358) form.

Applicability: For `added.layers.provenance.original_artifact`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `provenance` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-811a1548549b8e43"></a>

## Field `use:added.layers.provenance.parent_refs[]`

Meaning: The added [provenance.parent_refs[]](fields.md) field.

Representation: use [source object](serialized-types.md#contract-99e41c30d946f032) with value [Logical:VersionReference](serialized-types.md#contract-491e17b7e4de7742) form.

Applicability: For `added.layers.provenance.parent_refs[]`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `provenance` is required → `parent_refs` is optional.
- Requiredness: `parent_refs[]` is each supplied array item; cardinality follows its array representation.
- Prohibitions: None additional at this path.

<a id="contract-770f2637b349b13c"></a>

## Field `use:added.layers.provenance.registration`

Meaning: The added [provenance.registration](fields.md#provenanceregistration) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:SourceBoundRecord](serialized-types.md#contract-c246a8f0984cca3a) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.provenance.registration.paraphrase`].

Applicability: For `added.layers.provenance.registration`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `provenance` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-626594f918119eb9"></a>

## Field `use:added.layers.provenance.transformation`

Meaning: The added [provenance.transformation](fields.md#provenancetransformation) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:SourceBoundRecord](serialized-types.md#contract-c246a8f0984cca3a) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-a0cf285ea7f32eb8) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.provenance.transformation.paraphrase`].

Applicability: For `added.layers.provenance.transformation`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `provenance` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-9b53bbc92435db9e"></a>

## Field `use:added.layers.provenance.translation`

Meaning: The added [provenance.translation](fields.md#provenancetranslation) field.

Representation: Use Form 1 or Form 2.
- Form 1: the [$defs/Logical:TranslationRecord](serialized-types.md#contract-c04b3c3ce45f6a16) representation.
- Form 2: type "string".
- use [source object](serialized-types.md#contract-8b139bd158b8a0e4) with value Form 1.
- use [source object](serialized-types.md#contract-e380c557a6a00f8d) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 when [has `added.layers.provenance.translation.paraphrase`].

Applicability: For `added.layers.provenance.translation`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `provenance` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-7795c9a9eb0005b5"></a>

## Field `use:author.layers.appendix.experiment_plan`

Meaning: The author [appendix.experiment_plan](fields.md#appendixexperiment_plan) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:TextOrArtifact](serialized-types.md#contract-1dd04ce622a66c35) form.

Applicability: For `author.layers.appendix.experiment_plan`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `appendix` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-fa749201239ed641"></a>

## Field `use:author.layers.appendix.limitations`

Meaning: The author [appendix.limitations](fields.md#appendixlimitations) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:TextAndAttribution](serialized-types.md#contract-c9b7ddb008296d7a) form.

Applicability: For `author.layers.appendix.limitations`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `appendix` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-6969397918431b77"></a>

## Field `use:author.layers.appendix.rationale`

Meaning: The author [appendix.rationale](fields.md#appendixrationale) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Text](serialized-types.md#contract-c78b699a312e5abe) form.

Applicability: For `author.layers.appendix.rationale`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `appendix` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-41bf32b7f3ebd255"></a>

## Field `use:author.layers.appendix.source_extensions`

Meaning: The author [appendix.source_extensions](fields.md#appendixsource_extensions) field.

Representation: Use Form 1.
- Form 1: anyOf [Form 2, Form 3].
- Form 2: the [$defs/Logical:SourceExtension](serialized-types.md#contract-86567fd1dde7ba35) representation.
- Form 3: type "array"; items Form 2; minItems `1`.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 1.

Applicability: For `author.layers.appendix.source_extensions`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `appendix` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-18febd1a84fb545e"></a>

## Field `use:author.layers.core.alternative_explanations`

Meaning: The author [core.alternative_explanations](fields.md) field.

Representation: Use Form 1 or Form 2 or Form 3 or Form 4.
- Form 1: type "array"; items Form 5; minItems `1`.
- Form 2: the [$defs/author:core.alternative_explanations[]](serialized-types.md#contract-91657139e169d6fe) representation.
- Form 3: members `value`; `value` follows Form 4.
- Form 4: items Form 6.
- Form 5: type "object"; members `claim_or_ref`, `distinguishing_prediction_refs`, `id`, `locator`, `shared_observation_refs`, `unresolved_reason`; required `claim_or_ref`; additional properties forbidden.
- Form 6: not Form 7.
- Form 7: anyOf [Form 8, Form 9].
- Form 8: required `locator`.
- Form 9: required `id`.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 1.
- field follows Form 2.
- field follows Form 3 in 1.0 when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].
- value follows Form 4 in 1.0 when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

Applicability: For `author.layers.core.alternative_explanations`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-7e103fd053de734d"></a>

## Field `use:author.layers.core.assumptions[].assessment`

Meaning: The author [core.assumptions[].assessment](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Assessment](serialized-types.md#contract-30f44253cd772007) form.

Applicability: For `author.layers.core.assumptions[].assessment`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `assumptions` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-929751d5f74a104c"></a>

## Field `use:author.layers.core.assumptions[].fundamental`

Meaning: The author [core.assumptions[].fundamental](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:Boolean](serialized-types.md#contract-9bd085a265798485) representation.
- Form 3: type "object"; members `locator`, `value`; required `locator`, `value`; `locator` follows Form 5; `value` follows Form 2; additional properties forbidden.
- Form 4: allOf [Form 2, Form 6].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: type ["string","number","boolean","null"].
- field follows Form 1.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `author.layers.core.assumptions[].fundamental`, which has `author.layers.core.assumptions[].fundamental.value`, `author.layers.core.assumptions[].fundamental.locator` and has JSON type `"object"`.

Applicability: For `author.layers.core.assumptions[].fundamental`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `assumptions` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-46e3a951915ff4c6"></a>

## Field `use:author.layers.core.assumptions[].id`

Meaning: The author [core.assumptions[].id](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:Identifier](serialized-types.md#contract-106be66d5d6d16f9) representation.
- Form 3: type "object"; members `locator`, `value`; required `locator`, `value`; `locator` follows Form 5; `value` follows Form 2; additional properties forbidden.
- Form 4: allOf [Form 2, Form 6].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: type ["string","number","boolean","null"].
- field follows Form 1.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `author.layers.core.assumptions[].id`, which has `author.layers.core.assumptions[].id.value`, `author.layers.core.assumptions[].id.locator` and has JSON type `"object"`.

Applicability: For `author.layers.core.assumptions[].id`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `assumptions` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-d02e1cf4cc4f8743"></a>

## Field `use:author.layers.core.assumptions[].text`

Meaning: The author [core.assumptions[].text](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Text](serialized-types.md#contract-c78b699a312e5abe) form.

Applicability: For `author.layers.core.assumptions[].text`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `assumptions` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-3710917d993155c9"></a>

## Field `use:author.layers.core.atoms[].context_override`

Meaning: The author [core.atoms[].context_override](fields.md) field.

Representation: Use Form 1.
- Form 1: anyOf [Form 2, Form 3].
- Form 2: the [$defs/Logical:Qualifier](serialized-types.md#contract-b1ee3d91a1a2aa16) representation.
- Form 3: type "array"; items Form 2; minItems `1`.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 1.

Applicability: For `author.layers.core.atoms[].context_override`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `atoms` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-77cbd77c4b85f34c"></a>

## Field `use:author.layers.core.atoms[].id`

Meaning: The author [core.atoms[].id](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:Identifier](serialized-types.md#contract-106be66d5d6d16f9) representation.
- Form 3: type "object"; members `locator`, `value`; required `locator`, `value`; `locator` follows Form 5; `value` follows Form 2; additional properties forbidden.
- Form 4: allOf [Form 2, Form 6].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: type ["string","number","boolean","null"].
- field follows Form 1.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `author.layers.core.atoms[].id`, which has `author.layers.core.atoms[].id.value`, `author.layers.core.atoms[].id.locator` and has JSON type `"object"`.

Applicability: For `author.layers.core.atoms[].id`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `atoms` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-755f0b434437f260"></a>

## Field `use:author.layers.core.atoms[].operator`

Meaning: The author [core.atoms[].operator](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:Term](serialized-types.md#contract-c16dd742a8e70155) representation.
- Form 3: type "object"; members `locator`, `value`; required `locator`, `value`; `locator` follows Form 5; `value` follows Form 2; additional properties forbidden.
- Form 4: allOf [Form 2, Form 6].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: type ["string","number","boolean","null"].
- field follows Form 1.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `author.layers.core.atoms[].operator`, which has `author.layers.core.atoms[].operator.value`, `author.layers.core.atoms[].operator.locator` and has JSON type `"object"`.

Applicability: For `author.layers.core.atoms[].operator`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `atoms` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-e745f683a1cd56b9"></a>

## Field `use:author.layers.core.atoms[].parent_ref`

Meaning: The author [core.atoms[].parent_ref](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:Reference](serialized-types.md#contract-2fdc5f73fbc53d22) representation.
- Form 3: type "object"; members `locator`, `value`; required `locator`, `value`; `locator` follows Form 5; `value` follows Form 2; additional properties forbidden.
- Form 4: allOf [Form 6, Form 7].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: anyOf [Form 2, Form 8].
- Form 7: type ["string","number","boolean","null"].
- Form 8: type "null".
- field follows Form 1.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `author.layers.core.atoms[].parent_ref`, which has `author.layers.core.atoms[].parent_ref.value`, `author.layers.core.atoms[].parent_ref.locator` and has JSON type `"object"`.

Applicability: For `author.layers.core.atoms[].parent_ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `atoms` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-aadb1377b69cc686"></a>

## Field `use:author.layers.core.atoms[].statement`

Meaning: The author [core.atoms[].statement](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Text](serialized-types.md#contract-c78b699a312e5abe) form.

Applicability: For `author.layers.core.atoms[].statement`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `atoms` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-784cd024d05bcf33"></a>

## Field `use:author.layers.core.base_rate`

Meaning: The author [core.base_rate](fields.md#corebase_rate) field.

Representation: Use Form 1 or Form 2.
- Form 1: type "object"; members `as_of`, `denominator`, `rate`, `reference_class`, `source`; required `as_of`, `denominator`, `rate`, `reference_class`, `source`; `as_of` follows Form 3; `denominator` follows Form 4; `rate` follows Form 5; `reference_class` follows Form 6; `source` follows Form 7; additional properties forbidden.
- Form 2: the [$defs/extended:author:core.base_rate](serialized-types.md#contract-bd1350b38c3096d8) representation.
- Form 3: oneOf [Form 8, Form 9].
- Form 4: type "integer"; minimum `1`.
- Form 5: type "number"; maximum `1`; minimum `0`.
- Form 6: type "string"; minLength `1`; pattern `"\\S"`.
- Form 7: the [$defs/extended:reference](serialized-types.md#contract-2334c7b022574eac) representation.
- Form 8: type "string"; format `"date"`; pattern `"^\\d{4}-\\d{2}-\\d{2}(?![\\s\\S])"`.
- Form 9: type "string"; format `"date-time"`; pattern `"^\\d{4}-\\d{2}-\\d{2}[Tt]"`.
- use [source object](serialized-types.md#contract-7e165fe1ce1c4e12) with value Form 1.
- field follows Form 2.

Applicability: For `author.layers.core.base_rate`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-5e16e1599385b4a6"></a>

## Field `use:author.layers.core.context[]`

Meaning: The author [core.context[]](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5663a3d864e58ea5) with value [Logical:Qualifier](serialized-types.md#contract-b1ee3d91a1a2aa16) form.

Applicability: For `author.layers.core.context[]`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `context` is optional.
- Requiredness: `context[]` is each supplied array item; cardinality follows its array representation.
- Prohibitions: None additional at this path.

<a id="contract-9060a7aa811fc7d1"></a>

## Field `use:author.layers.core.explains`

Meaning: The author [core.explains](fields.md) field.

Representation: Use Form 1 or Form 2 or Form 3 or Form 4.
- Form 1: type "array"; items Form 5; minItems `1`.
- Form 2: the [$defs/author:core.explains[]](serialized-types.md#contract-551c44bfb9132537) representation.
- Form 3: members `value`; `value` follows Form 4.
- Form 4: items Form 6.
- Form 5: type "object"; members `atom_refs`, `id`, `locator`, `mode`, `observation`, `observation_ref`, `prediction_refs`, `rival_ref`, `status`; required `id`, `mode`, `observation`, `status`; `mode` is one of `"direct"`, `"consequence"`; `status` is one of `"unexplained"`, `"contested"`, `"explained_by_rival"`, `"explained"`; anyOf [Form 7, Form 8]; then Form 9 when [if `this record.status` is present, it equals `"explained_by_rival"`]; else Form 10 unless [if `this record.status` is present, it equals `"explained_by_rival"`]; additional properties forbidden.
- Form 6: not Form 11.
- Form 7: required `atom_refs`.
- Form 8: required `prediction_refs`.
- Form 9: required `rival_ref`.
- Form 10: not Form 9.
- Form 11: anyOf [Form 12].
- Form 12: required `locator`.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 1.
- field follows Form 2.
- field follows Form 3 in 1.0 when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].
- value follows Form 4 in 1.0 when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

Applicability: For `author.layers.core.explains`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-954e49e1bfc88caf"></a>

## Field `use:author.layers.core.explanandum`

Meaning: The author [core.explanandum](fields.md#coreexplanandum) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Text](serialized-types.md#contract-c78b699a312e5abe) form.

Applicability: For `author.layers.core.explanandum`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-030df871f3efcf06"></a>

## Field `use:author.layers.core.falsification_condition`

Meaning: The author [core.falsification_condition](fields.md#corefalsification_condition) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Text](serialized-types.md#contract-c78b699a312e5abe) form.

Applicability: For `author.layers.core.falsification_condition`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-6f31bebed3e2ebf4"></a>

## Field `use:author.layers.core.first_proposed`

Meaning: The author [core.first_proposed](fields.md#corefirst_proposed) field.

Representation: Use Form 1 or Form 2.
- Form 1: type "object"; members `basis`, `date`, `note`, `precision`, `search_scope_ref`, `source_ref`; required `basis`, `date`, `precision`, `source_ref`; `basis` is one of `"author_statement"`, `"bounded_search"`; `precision` is one of `"year"`, `"month"`, `"day"`; allOf [Form 3, Form 4, Form 5, Form 6]; `basis` follows Form 7; `date` follows Form 8; `note` follows Form 9; `precision` follows Form 10; `search_scope_ref` follows Form 11; `source_ref` follows Form 12; additional properties forbidden.
- Form 2: the [$defs/author:core.first_proposed](serialized-types.md#contract-7113e962a952f91c) representation.
- Form 3: then Form 13 when [if `this record.precision` is present, it equals `"year"`].
- Form 4: then Form 14 when [if `this record.precision` is present, it equals `"month"`].
- Form 5: then Form 15 when [if `this record.precision` is present, it equals `"day"`].
- Form 6: then Form 16 when [if `this record.basis` is present, it equals `"bounded_search"`].
- Form 7: enum ["author_statement","bounded_search"].
- Form 8: type "string"; pattern `"^[0-9]{4}(?:-(?:0[1-9]|1[0-2])(?:-(?:0[1-9]|[12][0-9]|3[01]))?)?(?![\\s\\S])"`.
- Form 9: type "string"; minLength `1`; pattern `"\\S"`.
- Form 10: enum ["year","month","day"].
- Form 11: the [$defs/artifact_ref](serialized-types.md#contract-fcb6148ec97a0857) representation.
- Form 12: the [$defs/reference](serialized-types.md#contract-fcabd8185281480c) representation.
- Form 13: members `date`; `date` follows Form 17.
- Form 14: members `date`; `date` follows Form 18.
- Form 15: members `date`; `date` follows Form 19.
- Form 16: required `search_scope_ref`.
- Form 17: pattern `"^[0-9]{4}(?![\\s\\S])"`.
- Form 18: pattern `"^[0-9]{4}-[0-9]{2}(?![\\s\\S])"`.
- Form 19: pattern `"^[0-9]{4}-[0-9]{2}-[0-9]{2}(?![\\s\\S])"`.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 1.
- field follows Form 2.

Applicability: For `author.layers.core.first_proposed`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-e915d380ccf093b5"></a>

## Field `use:author.layers.core.kind`

Meaning: The author [core.kind](fields.md#corekind) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Term](serialized-types.md#contract-c16dd742a8e70155) form.

Applicability: For `author.layers.core.kind`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-190c2f46808e842e"></a>

## Field `use:author.layers.core.names[]`

Meaning: The author [core.names[]](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Text](serialized-types.md#contract-c78b699a312e5abe) form.

Applicability: For `author.layers.core.names[]`:
- Formats: `1.3`, `1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `names` is optional.
- Requiredness: `names[]` is each supplied array item; cardinality follows its array representation.
- Prohibitions: In formats `1.0–1.2`, at `author.layers.core`, refuse [has `author.layers.core.names`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`, `"1.2"`].

<a id="contract-a75c6ab2df7af4f1"></a>

## Field `use:author.layers.core.novelty_assessment`

Meaning: The author [core.novelty_assessment](fields.md#corenovelty_assessment) field.

Representation: Use Form 1 or Form 2 or Form 3 or Form 4.
- Form 1: type "object"; members `as_of`, `new_content`, `prior_claim_refs`, `review_ref`, `search_scope_ref`, `shared_content`, `status`; required `status`; `status` is one of `"claimed"`, `"bounded_search"`, `"expert_review"`, `"known_result"`; allOf [Form 5, Form 6, Form 7]; `as_of` follows Form 8; `new_content` follows Form 9; `prior_claim_refs` follows Form 10; `review_ref` follows Form 11; `search_scope_ref` follows Form 11; `shared_content` follows Form 9; `status` follows Form 12; additional properties forbidden.
- Form 2: the [$defs/author:core.novelty_assessment](serialized-types.md#contract-ec03f6dcebd67897) representation.
- Form 3: members `value`; `value` follows Form 4.
- Form 4: members `status`; `status` follows Form 13.
- Form 5: then Form 14 when [has `this record.status` and if `this record.status` is present, it equals `"bounded_search"`].
- Form 6: then Form 15 when [has `this record.status` and if `this record.status` is present, it equals `"expert_review"`].
- Form 7: then Form 16 when [has `this record.status` and if `this record.status` is present, it equals `"known_result"`]; else Form 17 unless [has `this record.status` and if `this record.status` is present, it equals `"known_result"`].
- Form 8: type "string"; format `"date-time"`.
- Form 9: type "string"; minLength `1`; pattern `"\\S"`.
- Form 10: type "array"; items Form 18; minItems `0`.
- Form 11: the [$defs/artifact_ref](serialized-types.md#contract-fcb6148ec97a0857) representation.
- Form 12: enum ["claimed","bounded_search","expert_review","known_result"].
- Form 13: not Form 19.
- Form 14: required `as_of`, `search_scope_ref`.
- Form 15: required `review_ref`.
- Form 16: members `prior_claim_refs`; required `as_of`, `prior_claim_refs`, `search_scope_ref`; not Form 17; `prior_claim_refs` follows Form 20.
- Form 17: required `new_content`.
- Form 18: the [$defs/reference](serialized-types.md#contract-fcabd8185281480c) representation.
- Form 19: const "known_result".
- Form 20: minItems `1`.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 1.
- field follows Form 2.
- field follows Form 3 in 1.0 when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].
- value follows Form 4 in 1.0 when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

Applicability: For `author.layers.core.novelty_assessment`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-7c1796d5945a4058"></a>

## Field `use:author.layers.core.opens`

Meaning: The author [core.opens](fields.md) field.

Representation: Use Form 1 or Form 2 or Form 3 or Form 4.
- Form 1: type "array"; items Form 5; minItems `1`.
- Form 2: the [$defs/author:core.opens[]](serialized-types.md#contract-aa76938bd4a6e957) representation.
- Form 3: members `value`; `value` follows Form 4.
- Form 4: items Form 6.
- Form 5: type "object"; members `atom_refs`, `enabling_method`, `id`, `locator`, `new_question`, `why_not_askable_today`; required `atom_refs`, `id`, `new_question`, `why_not_askable_today`; additional properties forbidden.
- Form 6: not Form 7.
- Form 7: anyOf [Form 8].
- Form 8: required `locator`.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 1.
- field follows Form 2.
- field follows Form 3 in 1.0 when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].
- value follows Form 4 in 1.0 when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

Applicability: For `author.layers.core.opens`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-3d19b23d6a3f33c7"></a>

## Field `use:author.layers.core.potential_benefit`

Meaning: The author [core.potential_benefit](fields.md#corepotential_benefit) field.

Representation: Use Form 1 or Form 2.
- Form 1: type "object"; members `beneficiaries_or_system`, `causal_bridge`, `constraints`, `horizon`, `magnitude`, `outcome`, `target_refs`; required `outcome`; `beneficiaries_or_system` follows Form 3; `causal_bridge` follows Form 3; `constraints` follows Form 4; `horizon` follows Form 3; `magnitude` follows Form 3; `outcome` follows Form 3; `target_refs` follows Form 5; additional properties forbidden.
- Form 2: the [$defs/author:core.potential_benefit](serialized-types.md#contract-4860b51781386212) representation.
- Form 3: type "string"; minLength `1`; pattern `"\\S"`.
- Form 4: type "array"; items Form 3; minItems `0`.
- Form 5: type "array"; items Form 6; minItems `0`.
- Form 6: the [$defs/reference](serialized-types.md#contract-fcabd8185281480c) representation.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 1.
- field follows Form 2.

Applicability: For `author.layers.core.potential_benefit`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-7831cd2ea4eab464"></a>

## Field `use:author.layers.core.reinterprets`

Meaning: The author [core.reinterprets](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: type "array"; items Form 3; minItems `1`.
- Form 2: the [$defs/author:core.reinterprets[]](serialized-types.md#contract-6569b81b8267ec61) representation.
- Form 3: type "object"; members `atom_refs`, `current_interpretation`, `finding`, `finding_ref`, `id`, `proposed_interpretation`; required `atom_refs`, `current_interpretation`, `finding`, `id`, `proposed_interpretation`; additional properties forbidden.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 1.
- field follows Form 2.

Applicability: For `author.layers.core.reinterprets`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-7f13dabf020f5403"></a>

## Field `use:author.layers.core.scope`

Meaning: The author [core.scope](fields.md#corescope) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Text](serialized-types.md#contract-c78b699a312e5abe) form.

Applicability: For `author.layers.core.scope`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-22d3768c15cd5d9d"></a>

## Field `use:author.layers.core.statement`

Meaning: The author [core.statement](fields.md#corestatement) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Text](serialized-types.md#contract-c78b699a312e5abe) form.

Applicability: For `author.layers.core.statement`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-0d73818cbae3dcaf"></a>

## Field `use:author.layers.core.testability`

Meaning: The author [core.testability](fields.md#coretestability) field.

Representation: Use Form 1 or Form 2.
- Form 1: type "object"; members `cheapest_test`, `in_practice`, `in_principle`, `justification`; required `in_principle`, `justification`; `in_practice` is one of `"feasible_now"`, `"needs_new_method"`, `"not_feasible"`, `"unclear"`; `in_principle` is one of `"testable"`, `"not_testable"`, `"unclear"`; `cheapest_test` follows Form 3; `in_practice` follows Form 4; `in_principle` follows Form 5; `justification` follows Form 6; additional properties forbidden.
- Form 2: the [$defs/author:core.testability](serialized-types.md#contract-89c09148d33bbff2) representation.
- Form 3: oneOf [Form 7, Form 8].
- Form 4: enum ["feasible_now","needs_new_method","not_feasible","unclear"].
- Form 5: enum ["testable","not_testable","unclear"].
- Form 6: type "string"; minLength `1`; pattern `"\\S"`.
- Form 7: type "object"; members `kind`, `text`; required `kind`, `text`; `kind` equals `"literal"`; `kind` follows Form 9; `text` follows Form 6; additional properties forbidden.
- Form 8: type "object"; members `kind`, `ref`; required `kind`, `ref`; `kind` equals `"reference"`; `kind` follows Form 10; `ref` follows Form 11; additional properties forbidden.
- Form 9: const "literal".
- Form 10: const "reference".
- Form 11: the [$defs/reference](serialized-types.md#contract-fcabd8185281480c) representation.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 1.
- field follows Form 2.

Applicability: For `author.layers.core.testability`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-6be193ffb358c255"></a>

## Field `use:author.layers.core.uncertainties`

Meaning: The author [core.uncertainties](fields.md) field.

Representation: Use Form 1 or Form 2 or Form 3 or Form 4.
- Form 1: type "array"; items Form 5; minItems `1`.
- Form 2: the [$defs/author:core.uncertainties[]](serialized-types.md#contract-a80308db671e9a70) representation.
- Form 3: members `value`; `value` follows Form 4.
- Form 4: items Form 6.
- Form 5: type "object"; members `assessment_status`, `consequence`, `id`, `kind`, `locator`, `question`, `resolution_test_ref`, `target_ref`; required `id`, `question`; additional properties forbidden.
- Form 6: not Form 7.
- Form 7: anyOf [Form 8].
- Form 8: required `locator`.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 1.
- field follows Form 2.
- field follows Form 3 in 1.0 when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].
- value follows Form 4 in 1.0 when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

Applicability: For `author.layers.core.uncertainties`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-9ce94641dcd3ac5d"></a>

## Field `use:author.layers.evidence.lines[].agent_type`

Meaning: The author [evidence.lines[].agent_type](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Term](serialized-types.md#contract-c16dd742a8e70155) form.

Applicability: For `author.layers.evidence.lines[].agent_type`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-4f43adde52ac98f8"></a>

## Field `use:author.layers.evidence.lines[].confidence_interval`

Meaning: The author [evidence.lines[].confidence_interval](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:IntervalAndSource](serialized-types.md#contract-7eda7918ed2b5b70) form.

Applicability: For `author.layers.evidence.lines[].confidence_interval`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-85df8bbd0fea0c92"></a>

## Field `use:author.layers.evidence.lines[].direction`

Meaning: The author [evidence.lines[].direction](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:Term](serialized-types.md#contract-c16dd742a8e70155) representation.
- Form 3: type "object"; members `locator`, `value`; required `locator`, `value`; `locator` follows Form 5; `value` follows Form 2; additional properties forbidden.
- Form 4: allOf [Form 2, Form 6].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: type ["string","number","boolean","null"].
- field follows Form 1.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `author.layers.evidence.lines[].direction`, which has `author.layers.evidence.lines[].direction.value`, `author.layers.evidence.lines[].direction.locator` and has JSON type `"object"`.

Applicability: For `author.layers.evidence.lines[].direction`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-ef928399db410f53"></a>

## Field `use:author.layers.evidence.lines[].evidence_type`

Meaning: The author [evidence.lines[].evidence_type](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:Term](serialized-types.md#contract-c16dd742a8e70155) representation.
- Form 3: type "object"; members `locator`, `value`; required `locator`, `value`; `locator` follows Form 5; `value` follows Form 2; additional properties forbidden.
- Form 4: allOf [Form 2, Form 6].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: type ["string","number","boolean","null"].
- field follows Form 1.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `author.layers.evidence.lines[].evidence_type`, which has `author.layers.evidence.lines[].evidence_type.value`, `author.layers.evidence.lines[].evidence_type.locator` and has JSON type `"object"`.

Applicability: For `author.layers.evidence.lines[].evidence_type`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-7d17c823a6a57af0"></a>

## Field `use:author.layers.evidence.lines[].hypothesis_flag`

Meaning: The author [evidence.lines[].hypothesis_flag](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Boolean](serialized-types.md#contract-9bd085a265798485) form.

Applicability: For `author.layers.evidence.lines[].hypothesis_flag`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-1d06a002e289fa29"></a>

## Field `use:author.layers.evidence.lines[].id`

Meaning: The author [evidence.lines[].id](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:Identifier](serialized-types.md#contract-106be66d5d6d16f9) representation.
- Form 3: type "object"; members `locator`, `value`; required `locator`, `value`; `locator` follows Form 5; `value` follows Form 2; additional properties forbidden.
- Form 4: allOf [Form 2, Form 6].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: type ["string","number","boolean","null"].
- field follows Form 1.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `author.layers.evidence.lines[].id`, which has `author.layers.evidence.lines[].id.value`, `author.layers.evidence.lines[].id.locator` and has JSON type `"object"`.

Applicability: For `author.layers.evidence.lines[].id`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-657bb978b2d81b82"></a>

## Field `use:author.layers.evidence.lines[].intervention.agent`

Meaning: The author [evidence.lines[].intervention.agent](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:TextOrTerm](serialized-types.md#contract-cb58de0e2486216c) form.

Applicability: For `author.layers.evidence.lines[].intervention.agent`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, at `author.layers.evidence.lines[]`, refuse [matches at least one of [has `author.layers.evidence.lines[].system`; has `author.layers.evidence.lines[].intervention`; has `author.layers.evidence.lines[].sample_size`; has `author.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-260bf67722d0b557"></a>

## Field `use:author.layers.evidence.lines[].intervention.dose`

Meaning: The author [evidence.lines[].intervention.dose](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Quantity](serialized-types.md#contract-1455031b13a5c917) form.

Applicability: For `author.layers.evidence.lines[].intervention.dose`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, at `author.layers.evidence.lines[]`, refuse [matches at least one of [has `author.layers.evidence.lines[].system`; has `author.layers.evidence.lines[].intervention`; has `author.layers.evidence.lines[].sample_size`; has `author.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-405ba2d5fceee628"></a>

## Field `use:author.layers.evidence.lines[].intervention.duration`

Meaning: The author [evidence.lines[].intervention.duration](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:QuantityOrInterval](serialized-types.md#contract-8c318e09adcd03dc) form.

Applicability: For `author.layers.evidence.lines[].intervention.duration`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, at `author.layers.evidence.lines[]`, refuse [matches at least one of [has `author.layers.evidence.lines[].system`; has `author.layers.evidence.lines[].intervention`; has `author.layers.evidence.lines[].sample_size`; has `author.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-bd7256e46f3f68b3"></a>

## Field `use:author.layers.evidence.lines[].intervention.formulation`

Meaning: The author [evidence.lines[].intervention.formulation](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Text](serialized-types.md#contract-c78b699a312e5abe) form.

Applicability: For `author.layers.evidence.lines[].intervention.formulation`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, at `author.layers.evidence.lines[]`, refuse [matches at least one of [has `author.layers.evidence.lines[].system`; has `author.layers.evidence.lines[].intervention`; has `author.layers.evidence.lines[].sample_size`; has `author.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-5fb43598a39b95b6"></a>

## Field `use:author.layers.evidence.lines[].intervention.intake`

Meaning: The author [evidence.lines[].intervention.intake](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:QuantityAndSource](serialized-types.md#contract-c861c8a59e3f1630) form.

Applicability: For `author.layers.evidence.lines[].intervention.intake`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, at `author.layers.evidence.lines[]`, refuse [matches at least one of [has `author.layers.evidence.lines[].system`; has `author.layers.evidence.lines[].intervention`; has `author.layers.evidence.lines[].sample_size`; has `author.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-d426ca4a85af70ab"></a>

## Field `use:author.layers.evidence.lines[].intervention.measured_concentration`

Meaning: The author [evidence.lines[].intervention.measured_concentration](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:QuantityAndSource](serialized-types.md#contract-c861c8a59e3f1630) form.

Applicability: For `author.layers.evidence.lines[].intervention.measured_concentration`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, at `author.layers.evidence.lines[]`, refuse [matches at least one of [has `author.layers.evidence.lines[].system`; has `author.layers.evidence.lines[].intervention`; has `author.layers.evidence.lines[].sample_size`; has `author.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-f67b203c8426539a"></a>

## Field `use:author.layers.evidence.lines[].intervention.nominal_concentration`

Meaning: The author [evidence.lines[].intervention.nominal_concentration](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Quantity](serialized-types.md#contract-1455031b13a5c917) form.

Applicability: For `author.layers.evidence.lines[].intervention.nominal_concentration`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, at `author.layers.evidence.lines[]`, refuse [matches at least one of [has `author.layers.evidence.lines[].system`; has `author.layers.evidence.lines[].intervention`; has `author.layers.evidence.lines[].sample_size`; has `author.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-db5a308de316d30a"></a>

## Field `use:author.layers.evidence.lines[].intervention.regimen`

Meaning: The author [evidence.lines[].intervention.regimen](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Text](serialized-types.md#contract-c78b699a312e5abe) form.

Applicability: For `author.layers.evidence.lines[].intervention.regimen`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, at `author.layers.evidence.lines[]`, refuse [matches at least one of [has `author.layers.evidence.lines[].system`; has `author.layers.evidence.lines[].intervention`; has `author.layers.evidence.lines[].sample_size`; has `author.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-60308c5a708dec34"></a>

## Field `use:author.layers.evidence.lines[].intervention.route`

Meaning: The author [evidence.lines[].intervention.route](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:TextOrTerm](serialized-types.md#contract-cb58de0e2486216c) form.

Applicability: For `author.layers.evidence.lines[].intervention.route`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, at `author.layers.evidence.lines[]`, refuse [matches at least one of [has `author.layers.evidence.lines[].system`; has `author.layers.evidence.lines[].intervention`; has `author.layers.evidence.lines[].sample_size`; has `author.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-7bbc68d023fc6a37"></a>

## Field `use:author.layers.evidence.lines[].intervention.systemic_exposure`

Meaning: The author [evidence.lines[].intervention.systemic_exposure](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:QuantityAndSource](serialized-types.md#contract-c861c8a59e3f1630) form.

Applicability: For `author.layers.evidence.lines[].intervention.systemic_exposure`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, at `author.layers.evidence.lines[]`, refuse [matches at least one of [has `author.layers.evidence.lines[].system`; has `author.layers.evidence.lines[].intervention`; has `author.layers.evidence.lines[].sample_size`; has `author.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-723c5e5fd1d405a3"></a>

## Field `use:author.layers.evidence.lines[].items[]`

Meaning: The author [evidence.lines[].items[]](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5663a3d864e58ea5) with value [Logical:EvidenceItem](serialized-types.md#contract-c472a949d87e5b15) form.

Applicability: For `author.layers.evidence.lines[].items[]`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `items` is optional.
- Requiredness: `items[]` is each supplied array item; cardinality follows its array representation.
- Prohibitions: None additional at this path.

<a id="contract-689ed239dd5d49d3"></a>

## Field `use:author.layers.evidence.lines[].knowledge_level`

Meaning: The author [evidence.lines[].knowledge_level](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Term](serialized-types.md#contract-c16dd742a8e70155) form.

Applicability: For `author.layers.evidence.lines[].knowledge_level`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-bf403e3b87cbb548"></a>

## Field `use:author.layers.evidence.lines[].negated_flag`

Meaning: The author [evidence.lines[].negated_flag](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Boolean](serialized-types.md#contract-9bd085a265798485) form.

Applicability: For `author.layers.evidence.lines[].negated_flag`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-ae2f16b81db95db7"></a>

## Field `use:author.layers.evidence.lines[].quote`

Meaning: The author [evidence.lines[].quote](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:SourceQuotation](serialized-types.md#contract-3fa37acd2f528212) representation.
- Form 3: type "object"; members `locator`, `value`; required `locator`, `value`; `locator` follows Form 5; `value` follows Form 2; additional properties forbidden.
- Form 4: allOf [Form 2, Form 6].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: type ["string","number","boolean","null"].
- field follows Form 1.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `author.layers.evidence.lines[].quote`, which has `author.layers.evidence.lines[].quote.value`, `author.layers.evidence.lines[].quote.locator` and has JSON type `"object"`.

Applicability: For `author.layers.evidence.lines[].quote`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-f52a2fd4d94aabcc"></a>

## Field `use:author.layers.evidence.lines[].replication`

Meaning: The author [evidence.lines[].replication](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: type "object"; members `failed`, `independent`, `status`; required `status`; `status` is one of `"replicated"`, `"partially"`, `"not_replicated"`, `"not_attempted"`, `"unknown"`; allOf [Form 3, Form 4]; `failed` follows Form 5; `independent` follows Form 5; `status` follows Form 6; additional properties forbidden.
- Form 2: the [$defs/extended:author:evidence.lines[].replication](serialized-types.md#contract-73a65d4ce92a7035) representation.
- Form 3: then Form 7 when [has `this record.status` and if `this record.status` is present, it is one of `"replicated"`, `"partially"`].
- Form 4: then Form 8 when [has `this record.status` and if `this record.status` is present, it equals `"not_replicated"`].
- Form 5: type "array"; items Form 9; minItems `0`.
- Form 6: enum ["replicated","partially","not_replicated","not_attempted","unknown"].
- Form 7: members `independent`; required `independent`; `independent` follows Form 10.
- Form 8: members `failed`; required `failed`; `failed` follows Form 10.
- Form 9: the [$defs/extended:reference](serialized-types.md#contract-2334c7b022574eac) representation.
- Form 10: minItems `1`.
- use [source object](serialized-types.md#contract-7e165fe1ce1c4e12) with value Form 1.
- field follows Form 2.

Applicability: For `author.layers.evidence.lines[].replication`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-38d36298d1858d1e"></a>

## Field `use:author.layers.evidence.lines[].result_estimate`

Meaning: The author [evidence.lines[].result_estimate](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:QuantityAndSource](serialized-types.md#contract-c861c8a59e3f1630) representation.
- Form 3: type "object"; members `locator`, `value`; required `locator`, `value`; `locator` follows Form 5; `value` follows Form 2; additional properties forbidden.
- Form 4: allOf [Form 2, Form 6].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: type ["string","number","boolean","null"].
- field follows Form 1.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `author.layers.evidence.lines[].result_estimate`, which has `author.layers.evidence.lines[].result_estimate.value`, `author.layers.evidence.lines[].result_estimate.locator` and has JSON type `"object"`.

Applicability: For `author.layers.evidence.lines[].result_estimate`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-656a4e91a31c633e"></a>

## Field `use:author.layers.evidence.lines[].retraction_status`

Meaning: The author [evidence.lines[].retraction_status](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:SourceBoundRecord](serialized-types.md#contract-c246a8f0984cca3a) form.

Applicability: For `author.layers.evidence.lines[].retraction_status`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-a75fcfcea43a3ac5"></a>

## Field `use:author.layers.evidence.lines[].statistical_procedure`

Meaning: The author [evidence.lines[].statistical_procedure](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:TextAndSource](serialized-types.md#contract-133d5141fa289a09) form.

Applicability: For `author.layers.evidence.lines[].statistical_procedure`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-ae5a8ebd93f423c5"></a>

## Field `use:author.layers.evidence.lines[].strength`

Meaning: The author [evidence.lines[].strength](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Assessment](serialized-types.md#contract-30f44253cd772007) form.

Applicability: For `author.layers.evidence.lines[].strength`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-0392d92da75da4f2"></a>

## Field `use:author.layers.evidence.lines[].study_system`

Meaning: The author [evidence.lines[].study_system](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:TextOrRecord](serialized-types.md#contract-ff59728e89881512) representation.
- Form 3: type "object"; members `locator`, `value`; required `locator`, `value`; `locator` follows Form 5; `value` follows Form 2; additional properties forbidden.
- Form 4: allOf [Form 2, Form 6].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: type ["string","number","boolean","null"].
- field follows Form 1.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `author.layers.evidence.lines[].study_system`, which has `author.layers.evidence.lines[].study_system.value`, `author.layers.evidence.lines[].study_system.locator` and has JSON type `"object"`.

Applicability: For `author.layers.evidence.lines[].study_system`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-d72c2226c05e2558"></a>

## Field `use:author.layers.evidence.lines[].study_type`

Meaning: The author [evidence.lines[].study_type](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:Term](serialized-types.md#contract-c16dd742a8e70155) representation.
- Form 3: type "object"; members `locator`, `value`; required `locator`, `value`; `locator` follows Form 5; `value` follows Form 2; additional properties forbidden.
- Form 4: allOf [Form 2, Form 6].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: type ["string","number","boolean","null"].
- field follows Form 1.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `author.layers.evidence.lines[].study_type`, which has `author.layers.evidence.lines[].study_type.value`, `author.layers.evidence.lines[].study_type.locator` and has JSON type `"object"`.

Applicability: For `author.layers.evidence.lines[].study_type`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-c0670a597cb62a92"></a>

## Field `use:author.layers.evidence.lines[].system.age_at_start`

Meaning: The author [evidence.lines[].system.age_at_start](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:QuantityOrInterval](serialized-types.md#contract-8c318e09adcd03dc) form.

Applicability: For `author.layers.evidence.lines[].system.age_at_start`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, at `author.layers.evidence.lines[]`, refuse [matches at least one of [has `author.layers.evidence.lines[].system`; has `author.layers.evidence.lines[].intervention`; has `author.layers.evidence.lines[].sample_size`; has `author.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-75a0aa19fc48945d"></a>

## Field `use:author.layers.evidence.lines[].system.assessment_age`

Meaning: The author [evidence.lines[].system.assessment_age](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:QuantityOrInterval](serialized-types.md#contract-8c318e09adcd03dc) form.

Applicability: For `author.layers.evidence.lines[].system.assessment_age`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, at `author.layers.evidence.lines[]`, refuse [matches at least one of [has `author.layers.evidence.lines[].system`; has `author.layers.evidence.lines[].intervention`; has `author.layers.evidence.lines[].sample_size`; has `author.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-a9353767ce4f0d00"></a>

## Field `use:author.layers.evidence.lines[].system.environment`

Meaning: The author [evidence.lines[].system.environment](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with a nonblank JSON string value.

Applicability: For `author.layers.evidence.lines[].system.environment`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, at `author.layers.evidence.lines[]`, refuse [matches at least one of [has `author.layers.evidence.lines[].system`; has `author.layers.evidence.lines[].intervention`; has `author.layers.evidence.lines[].sample_size`; has `author.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-b4d5c87f4472d15e"></a>

## Field `use:author.layers.evidence.lines[].system.kind`

Meaning: The author [evidence.lines[].system.kind](fields.md) field.

Representation: Use Form 1.
- Form 1: enum ["cell","tissue","organism","population","community","ecosystem","clade","in_silico","other"].
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 1.

Applicability: For `author.layers.evidence.lines[].system.kind`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, at `author.layers.evidence.lines[]`, refuse [matches at least one of [has `author.layers.evidence.lines[].system`; has `author.layers.evidence.lines[].intervention`; has `author.layers.evidence.lines[].sample_size`; has `author.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-edf752f5566e2a5d"></a>

## Field `use:author.layers.evidence.lines[].system.sex`

Meaning: The author [evidence.lines[].system.sex](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:TextOrTerm](serialized-types.md#contract-cb58de0e2486216c) form.

Applicability: For `author.layers.evidence.lines[].system.sex`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, at `author.layers.evidence.lines[]`, refuse [matches at least one of [has `author.layers.evidence.lines[].system`; has `author.layers.evidence.lines[].intervention`; has `author.layers.evidence.lines[].sample_size`; has `author.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-dbbfb2420de77fd5"></a>

## Field `use:author.layers.evidence.lines[].system.site`

Meaning: The author [evidence.lines[].system.site](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:TextOrReference](serialized-types.md#contract-c0a8fd82dd2b1209) form.

Applicability: For `author.layers.evidence.lines[].system.site`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, at `author.layers.evidence.lines[]`, refuse [matches at least one of [has `author.layers.evidence.lines[].system`; has `author.layers.evidence.lines[].intervention`; has `author.layers.evidence.lines[].sample_size`; has `author.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-17f69ee5ae02e818"></a>

## Field `use:author.layers.evidence.lines[].system.spatial_scale`

Meaning: The author [evidence.lines[].system.spatial_scale](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with a nonblank JSON string value.

Applicability: For `author.layers.evidence.lines[].system.spatial_scale`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, at `author.layers.evidence.lines[]`, refuse [matches at least one of [has `author.layers.evidence.lines[].system`; has `author.layers.evidence.lines[].intervention`; has `author.layers.evidence.lines[].sample_size`; has `author.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-236ff4afe008a0bd"></a>

## Field `use:author.layers.evidence.lines[].system.strain_or_line`

Meaning: The author [evidence.lines[].system.strain_or_line](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:TextOrTerm](serialized-types.md#contract-cb58de0e2486216c) form.

Applicability: For `author.layers.evidence.lines[].system.strain_or_line`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, at `author.layers.evidence.lines[]`, refuse [matches at least one of [has `author.layers.evidence.lines[].system`; has `author.layers.evidence.lines[].intervention`; has `author.layers.evidence.lines[].sample_size`; has `author.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-51b0135baeb5c089"></a>

## Field `use:author.layers.evidence.lines[].system.taxon`

Meaning: The author [evidence.lines[].system.taxon](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Term](serialized-types.md#contract-c16dd742a8e70155) form.

Applicability: For `author.layers.evidence.lines[].system.taxon`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, at `author.layers.evidence.lines[]`, refuse [matches at least one of [has `author.layers.evidence.lines[].system`; has `author.layers.evidence.lines[].intervention`; has `author.layers.evidence.lines[].sample_size`; has `author.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-afcf02ec698bec74"></a>

## Field `use:author.layers.evidence.lines[].system.temporal_scale`

Meaning: The author [evidence.lines[].system.temporal_scale](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with a nonblank JSON string value.

Applicability: For `author.layers.evidence.lines[].system.temporal_scale`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, at `author.layers.evidence.lines[]`, refuse [matches at least one of [has `author.layers.evidence.lines[].system`; has `author.layers.evidence.lines[].intervention`; has `author.layers.evidence.lines[].sample_size`; has `author.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-c5018ecf54d4c9c7"></a>

## Field `use:author.layers.evidence.lines[].target_ref`

Meaning: The author [evidence.lines[].target_ref](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:Reference](serialized-types.md#contract-2fdc5f73fbc53d22) representation.
- Form 3: type "object"; members `locator`, `value`; required `locator`, `value`; `locator` follows Form 5; `value` follows Form 2; additional properties forbidden.
- Form 4: allOf [Form 2, Form 6].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: type ["string","number","boolean","null"].
- field follows Form 1.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `author.layers.evidence.lines[].target_ref`, which has `author.layers.evidence.lines[].target_ref.value`, `author.layers.evidence.lines[].target_ref.locator` and has JSON type `"object"`.

Applicability: For `author.layers.evidence.lines[].target_ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-a39730299ea0dd4f"></a>

## Field `use:author.layers.evidence.references[].access_context`

Meaning: The author [evidence.references[].access_context](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: type "object"; members `alternate_source_refs`, `inspected_locator_range`, `limitation`, `retrieval_record_ref`, `retrieval_status`, `source_ref`, `text_scope`, `truncated`; required `inspected_locator_range`, `retrieval_record_ref`, `retrieval_status`, `source_ref`, `text_scope`, `truncated`; `retrieval_status` is one of `"retrieved"`, `"failed"`, `"excluded"`, `"unknown"`; `text_scope` is one of `"abstract"`, `"full_text"`, `"supplement"`, `"metadata"`, `"unknown"`; `alternate_source_refs` follows Form 3; `inspected_locator_range` follows Form 4; `limitation` follows Form 5; `retrieval_record_ref` follows Form 6; `retrieval_status` follows Form 7; `source_ref` follows Form 8; `text_scope` follows Form 9; `truncated` follows Form 10; additional properties forbidden.
- Form 2: the [$defs/author:evidence.references[].access_context](serialized-types.md#contract-4b5a9e9e8a7cae9e) representation.
- Form 3: type "array"; items Form 11; minItems `0`.
- Form 4: oneOf [Form 12, Form 13].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: the [$defs/artifact_ref](serialized-types.md#contract-fcb6148ec97a0857) representation.
- Form 7: enum ["retrieved","failed","excluded","unknown"].
- Form 8: oneOf [Form 6, Form 14].
- Form 9: enum ["abstract","full_text","supplement","metadata","unknown"].
- Form 10: type ["boolean","null"].
- Form 11: the [$defs/reference](serialized-types.md#contract-fcabd8185281480c) representation.
- Form 12: type "array"; items Form 15; minItems `1`.
- Form 13: type "null".
- Form 14: type "object"; members `kind`, `label`, `reason`; required `kind`, `label`, `reason`; `kind` equals `"unavailable"`; `kind` follows Form 16; `label` follows Form 5; `reason` follows Form 5; additional properties forbidden.
- Form 15: type "object"; members `end`, `start`, `unit`; required `end`, `start`, `unit`; `unit` is one of `"byte"`, `"unicode_codepoint"`; additional properties forbidden.
- Form 16: const "unavailable".
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 1.
- field follows Form 2.

Applicability: For `author.layers.evidence.references[].access_context`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `references` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-638f991daf97b5dd"></a>

## Field `use:author.layers.evidence.references[].citation_relation`

Meaning: The author [evidence.references[].citation_relation](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:Term](serialized-types.md#contract-c16dd742a8e70155) representation.
- Form 3: type "object"; members `locator`, `value`; required `locator`, `value`; `locator` follows Form 5; `value` follows Form 2; additional properties forbidden.
- Form 4: allOf [Form 2, Form 6].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: type ["string","number","boolean","null"].
- field follows Form 1.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `author.layers.evidence.references[].citation_relation`, which has `author.layers.evidence.references[].citation_relation.value`, `author.layers.evidence.references[].citation_relation.locator` and has JSON type `"object"`.

Applicability: For `author.layers.evidence.references[].citation_relation`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `references` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-78eda25b445d4ca7"></a>

## Field `use:author.layers.evidence.references[].funding_coi`

Meaning: The author [evidence.references[].funding_coi](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: type "object"; members `coi_declared`, `funders`; required ; `coi_declared` follows Form 3; `funders` follows Form 4; additional properties forbidden; minProperties `1`.
- Form 2: the [$defs/extended:author:evidence.references[].funding_coi](serialized-types.md#contract-cb6029d5ea274f42) representation.
- Form 3: oneOf [Form 5, Form 6].
- Form 4: type "array"; items Form 7; minItems `0`.
- Form 5: type "object"; members `kind`, `text`; required `kind`, `text`; `kind` equals `"text"`; `kind` follows Form 8; `text` follows Form 7; additional properties forbidden.
- Form 6: type "object"; members `kind`; required `kind`; `kind` is one of `"none_declared"`, `"not_reported"`; `kind` follows Form 9; additional properties forbidden.
- Form 7: type "string"; minLength `1`; pattern `"\\S"`.
- Form 8: const "text".
- Form 9: enum ["none_declared","not_reported"].
- use [source object](serialized-types.md#contract-7e165fe1ce1c4e12) with value Form 1.
- field follows Form 2.

Applicability: For `author.layers.evidence.references[].funding_coi`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `references` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-705e0ac137522b2a"></a>

## Field `use:author.layers.evidence.references[].identifier`

Meaning: The author [evidence.references[].identifier](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:IdentifierOrLocator](serialized-types.md#contract-7702a5e5964f5c48) representation.
- Form 3: type "object"; members `locator`, `value`; required `locator`, `value`; `locator` follows Form 5; `value` follows Form 2; additional properties forbidden.
- Form 4: allOf [Form 2, Form 6].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: type ["string","number","boolean","null"].
- field follows Form 1.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `author.layers.evidence.references[].identifier`, which has `author.layers.evidence.references[].identifier.value`, `author.layers.evidence.references[].identifier.locator` and has JSON type `"object"`.

Applicability: For `author.layers.evidence.references[].identifier`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `references` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-e36266c2054c7d71"></a>

## Field `use:author.layers.mechanism.black_box`

Meaning: The author [mechanism.black_box](fields.md#mechanismblack_box) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:Boolean](serialized-types.md#contract-9bd085a265798485) representation.
- Form 3: type "object"; members `locator`, `value`; required `locator`, `value`; `locator` follows Form 5; `value` follows Form 2; additional properties forbidden.
- Form 4: allOf [Form 2, Form 6].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: type ["string","number","boolean","null"].
- field follows Form 1.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `author.layers.mechanism.black_box`, which has `author.layers.mechanism.black_box.value`, `author.layers.mechanism.black_box.locator` and has JSON type `"object"`.

Applicability: For `author.layers.mechanism.black_box`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `mechanism` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-18c0c91f58aabc78"></a>

## Field `use:author.layers.mechanism.entities[].id`

Meaning: The author [mechanism.entities[].id](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:Identifier](serialized-types.md#contract-106be66d5d6d16f9) representation.
- Form 3: type "object"; members `locator`, `value`; required `locator`, `value`; `locator` follows Form 5; `value` follows Form 2; additional properties forbidden.
- Form 4: allOf [Form 2, Form 6].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: type ["string","number","boolean","null"].
- field follows Form 1.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `author.layers.mechanism.entities[].id`, which has `author.layers.mechanism.entities[].id.value`, `author.layers.mechanism.entities[].id.locator` and has JSON type `"object"`.

Applicability: For `author.layers.mechanism.entities[].id`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `mechanism` is required → `entities` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-ab45268bd9ebf76a"></a>

## Field `use:author.layers.mechanism.entities[].label`

Meaning: The author [mechanism.entities[].label](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Text](serialized-types.md#contract-c78b699a312e5abe) form.

Applicability: For `author.layers.mechanism.entities[].label`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `mechanism` is required → `entities` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-4d161d65489ffb3d"></a>

## Field `use:author.layers.mechanism.molecular_targets`

Meaning: The author [mechanism.molecular_targets](fields.md) field.

Representation: Use Form 1.
- Form 1: type "array"; items Form 2; minItems `1`.
- Form 2: type "object"; members `entity_ref`, `id`, `id_scheme`, `label`, `role`; required `id`, `id_scheme`, `label`, `role`; `id_scheme` is one of `"UniProt"`, `"HGNC"`, `"ChEMBL target"`, `"GO"`, `"Reactome"`; `role` is one of `"primary"`, `"downstream"`, `"off_target"`, `"biomarker"`; additional properties forbidden.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 1.

Applicability: For `author.layers.mechanism.molecular_targets`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `mechanism` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-a55d0f3d8139490d"></a>

## Field `use:author.layers.mechanism.steps[].context`

Meaning: The author [mechanism.steps[].context](fields.md) field.

Representation: Use Form 1.
- Form 1: anyOf [Form 2, Form 3].
- Form 2: the [$defs/Logical:Qualifier](serialized-types.md#contract-b1ee3d91a1a2aa16) representation.
- Form 3: type "array"; items Form 2; minItems `1`.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 1.

Applicability: For `author.layers.mechanism.steps[].context`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `mechanism` is required → `steps` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-b53bfa94541ba490"></a>

## Field `use:author.layers.mechanism.steps[].evidence_refs[]`

Meaning: The author [mechanism.steps[].evidence_refs[]](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5663a3d864e58ea5) with value [Logical:Reference](serialized-types.md#contract-2fdc5f73fbc53d22) form.

Applicability: For `author.layers.mechanism.steps[].evidence_refs[]`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `mechanism` is required → `steps` is optional → `[]` (each supplied array item) → `evidence_refs` is optional.
- Requiredness: `evidence_refs[]` is each supplied array item; cardinality follows its array representation.
- Prohibitions: None additional at this path.

<a id="contract-2b6ede26b30d84dc"></a>

## Field `use:author.layers.mechanism.steps[].evidence_type`

Meaning: The author [mechanism.steps[].evidence_type](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:Term](serialized-types.md#contract-c16dd742a8e70155) representation.
- Form 3: type "object"; members `locator`, `value`; required `locator`, `value`; `locator` follows Form 5; `value` follows Form 2; additional properties forbidden.
- Form 4: allOf [Form 2, Form 6].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: type ["string","number","boolean","null"].
- field follows Form 1.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `author.layers.mechanism.steps[].evidence_type`, which has `author.layers.mechanism.steps[].evidence_type.value`, `author.layers.mechanism.steps[].evidence_type.locator` and has JSON type `"object"`.

Applicability: For `author.layers.mechanism.steps[].evidence_type`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `mechanism` is required → `steps` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-f206826116622342"></a>

## Field `use:author.layers.mechanism.steps[].id`

Meaning: The author [mechanism.steps[].id](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:Identifier](serialized-types.md#contract-106be66d5d6d16f9) representation.
- Form 3: type "object"; members `locator`, `value`; required `locator`, `value`; `locator` follows Form 5; `value` follows Form 2; additional properties forbidden.
- Form 4: allOf [Form 2, Form 6].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: type ["string","number","boolean","null"].
- field follows Form 1.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `author.layers.mechanism.steps[].id`, which has `author.layers.mechanism.steps[].id.value`, `author.layers.mechanism.steps[].id.locator` and has JSON type `"object"`.

Applicability: For `author.layers.mechanism.steps[].id`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `mechanism` is required → `steps` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-c50fffc5d427a099"></a>

## Field `use:author.layers.mechanism.steps[].object_ref`

Meaning: The author [mechanism.steps[].object_ref](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:Reference](serialized-types.md#contract-2fdc5f73fbc53d22) representation.
- Form 3: type "object"; members `locator`, `value`; required `locator`, `value`; `locator` follows Form 5; `value` follows Form 2; additional properties forbidden.
- Form 4: allOf [Form 2, Form 6].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: type ["string","number","boolean","null"].
- field follows Form 1.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `author.layers.mechanism.steps[].object_ref`, which has `author.layers.mechanism.steps[].object_ref.value`, `author.layers.mechanism.steps[].object_ref.locator` and has JSON type `"object"`.

Applicability: For `author.layers.mechanism.steps[].object_ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `mechanism` is required → `steps` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-776aaf57c0cd5aad"></a>

## Field `use:author.layers.mechanism.steps[].relation`

Meaning: The author [mechanism.steps[].relation](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:Term](serialized-types.md#contract-c16dd742a8e70155) representation.
- Form 3: type "object"; members `locator`, `value`; required `locator`, `value`; `locator` follows Form 5; `value` follows Form 2; additional properties forbidden.
- Form 4: allOf [Form 2, Form 6].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: type ["string","number","boolean","null"].
- field follows Form 1.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `author.layers.mechanism.steps[].relation`, which has `author.layers.mechanism.steps[].relation.value`, `author.layers.mechanism.steps[].relation.locator` and has JSON type `"object"`.

Applicability: For `author.layers.mechanism.steps[].relation`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `mechanism` is required → `steps` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-f1e132f2bc911ecd"></a>

## Field `use:author.layers.mechanism.steps[].sign`

Meaning: The author [mechanism.steps[].sign](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:Term](serialized-types.md#contract-c16dd742a8e70155) representation.
- Form 3: type "object"; members `locator`, `value`; required `locator`, `value`; `locator` follows Form 5; `value` follows Form 2; additional properties forbidden.
- Form 4: allOf [Form 2, Form 6].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: type ["string","number","boolean","null"].
- field follows Form 1.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `author.layers.mechanism.steps[].sign`, which has `author.layers.mechanism.steps[].sign.value`, `author.layers.mechanism.steps[].sign.locator` and has JSON type `"object"`.

Applicability: For `author.layers.mechanism.steps[].sign`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `mechanism` is required → `steps` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-fd5d1f7a3ba7a27f"></a>

## Field `use:author.layers.mechanism.steps[].subject_ref`

Meaning: The author [mechanism.steps[].subject_ref](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:Reference](serialized-types.md#contract-2fdc5f73fbc53d22) representation.
- Form 3: type "object"; members `locator`, `value`; required `locator`, `value`; `locator` follows Form 5; `value` follows Form 2; additional properties forbidden.
- Form 4: allOf [Form 2, Form 6].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: type ["string","number","boolean","null"].
- field follows Form 1.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `author.layers.mechanism.steps[].subject_ref`, which has `author.layers.mechanism.steps[].subject_ref.value`, `author.layers.mechanism.steps[].subject_ref.locator` and has JSON type `"object"`.

Applicability: For `author.layers.mechanism.steps[].subject_ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `mechanism` is required → `steps` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-fe491adbbbc79397"></a>

## Field `use:author.layers.mechanism.summary`

Meaning: The author [mechanism.summary](fields.md#mechanismsummary) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Text](serialized-types.md#contract-c78b699a312e5abe) form.

Applicability: For `author.layers.mechanism.summary`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `mechanism` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-fff80fc2c584e082"></a>

## Field `use:author.layers.predictions[].age_window`

Meaning: The author [predictions[].age_window](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Interval](serialized-types.md#contract-d2fc3ac7bf041eb9) form.

Applicability: For `author.layers.predictions[].age_window`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-855b190572016c9b"></a>

## Field `use:author.layers.predictions[].also_expected_under`

Meaning: The author [predictions[].also_expected_under](fields.md) field.

Representation: Use Form 1.
- Form 1: type "array"; items Form 2; minItems `1`.
- Form 2: oneOf [Form 3, Form 4].
- Form 3: type "object"; members `kind`, `ref`; required `kind`, `ref`; `kind` equals `"alternative"`; additional properties forbidden.
- Form 4: type "object"; members `kind`, `value`; required `kind`, `value`; `kind` equals `"vocabulary"`; `value` equals `"unspecified_other_mechanism"`; additional properties forbidden.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 1.

Applicability: For `author.layers.predictions[].also_expected_under`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-4c9368f8ec4a90c7"></a>

## Field `use:author.layers.predictions[].comparator`

Meaning: The author [predictions[].comparator](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:TextOrRecord](serialized-types.md#contract-ff59728e89881512) form.

Applicability: For `author.layers.predictions[].comparator`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-b78c7a2101dca1d5"></a>

## Field `use:author.layers.predictions[].control_quality`

Meaning: The author [predictions[].control_quality](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Assessment](serialized-types.md#contract-30f44253cd772007) form.

Applicability: For `author.layers.predictions[].control_quality`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-1297235fcf2a7bd6"></a>

## Field `use:author.layers.predictions[].control_reference`

Meaning: The author [predictions[].control_reference](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:SourceBoundRecord](serialized-types.md#contract-c246a8f0984cca3a) form.

Applicability: For `author.layers.predictions[].control_reference`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-188ca2c1aa8717c5"></a>

## Field `use:author.layers.predictions[].derives_from_atom_refs`

Meaning: The author [predictions[].derives_from_atom_refs](fields.md) field.

Representation: Use Form 1.
- Form 1: type "array"; items Form 2; minItems `1`; uniqueItems `true`.
- Form 2: type "string"; minLength `1`; pattern `"\\S"`.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 1.

Applicability: For `author.layers.predictions[].derives_from_atom_refs`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-60c47100e0bc9d7f"></a>

## Field `use:author.layers.predictions[].direction`

Meaning: The author [predictions[].direction](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: anyOf [Form 3, Form 4].
- Form 2: the [$defs/Logical:Term](serialized-types.md#contract-c16dd742a8e70155) representation.
- Form 3: type "object"; members `locator`, `value`; required `locator`, `value`; `locator` follows Form 5; `value` follows Form 2; additional properties forbidden.
- Form 4: allOf [Form 2, Form 6].
- Form 5: type "string"; minLength `1`; pattern `"\\S"`.
- Form 6: type ["string","number","boolean","null"].
- field follows Form 1.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `author.layers.predictions[].direction`, which has `author.layers.predictions[].direction.value`, `author.layers.predictions[].direction.locator` and has JSON type `"object"`.

Applicability: For `author.layers.predictions[].direction`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-3b309c3e3754b21b"></a>

## Field `use:author.layers.predictions[].effect_modifiers[]`

Meaning: The author [predictions[].effect_modifiers[]](fields.md) field.

Representation: Use Form 1.
- Form 1: type "object"; members `basis_quote`, `direction`, `factor`, `prespecified`; required `basis_quote`, `direction`, `factor`, `prespecified`; `prespecified` equals `true`; `basis_quote` follows Form 2; `direction` follows Form 2; `factor` follows Form 2; `prespecified` follows Form 3; additional properties forbidden.
- Form 2: type "string"; minLength `1`.
- Form 3: const true.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 1.

Applicability: For `author.layers.predictions[].effect_modifiers[]`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `effect_modifiers` is optional.
- Requiredness: `effect_modifiers[]` is each supplied array item; cardinality follows its array representation.
- Prohibitions: None additional at this path.

<a id="contract-8bef46a6a143a85b"></a>

## Field `use:author.layers.predictions[].endpoint`

Meaning: The author [predictions[].endpoint](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:TextOrTerm](serialized-types.md#contract-cb58de0e2486216c) form.

Applicability: For `author.layers.predictions[].endpoint`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-22402389c65e70c8"></a>

## Field `use:author.layers.predictions[].endpoint_kind`

Meaning: The author [predictions[].endpoint_kind](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Term](serialized-types.md#contract-c16dd742a8e70155) form.

Applicability: For `author.layers.predictions[].endpoint_kind`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-46e3c7b3f407e795"></a>

## Field `use:author.layers.predictions[].endpoint_orientation`

Meaning: The author [predictions[].endpoint_orientation](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Text](serialized-types.md#contract-c78b699a312e5abe) form.

Applicability: For `author.layers.predictions[].endpoint_orientation`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-2f985989337357ae"></a>

## Field `use:author.layers.predictions[].epistemic_status`

Meaning: The author [predictions[].epistemic_status](fields.md) field.

Representation: Use Form 1.
- Form 1: enum ["novel","retrodicted","accommodated"].
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 1.

Applicability: For `author.layers.predictions[].epistemic_status`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-044f89e707720a98"></a>

## Field `use:author.layers.predictions[].equivalence_bounds`

Meaning: The author [predictions[].equivalence_bounds](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:IntervalAndRule](serialized-types.md#contract-f695b07f7893edc5) form.

Applicability: For `author.layers.predictions[].equivalence_bounds`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-e332662e741a9a83"></a>

## Field `use:author.layers.predictions[].existing_data_tests`

Meaning: The author [predictions[].existing_data_tests](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: type "array"; items Form 3; minItems `1`.
- Form 2: the [$defs/extended:author:predictions[].existing_data_tests[]](serialized-types.md#contract-677f43c9bad0582f) representation.
- Form 3: type "object"; members `access`, `dataset`, `est_cost`, `est_duration`, `estimate_basis`, `estimate_scope`, `what_it_can_show`; required `dataset`, `what_it_can_show`; `access` is one of `"open"`, `"controlled"`, `"commercial"`; allOf [Form 4]; additional properties forbidden.
- Form 4: then Form 5 when [matches at least one of [has `this record.est_duration`; has `this record.est_cost`]].
- Form 5: required `estimate_basis`, `estimate_scope`.
- use [source object](serialized-types.md#contract-7e165fe1ce1c4e12) with value Form 1.
- field follows Form 2.

Applicability: For `author.layers.predictions[].existing_data_tests`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-8b78311c92fcad81"></a>

## Field `use:author.layers.predictions[].experimental_unit`

Meaning: The author [predictions[].experimental_unit](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:TextOrTerm](serialized-types.md#contract-cb58de0e2486216c) form.

Applicability: For `author.layers.predictions[].experimental_unit`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-97ae87843adba409"></a>

## Field `use:author.layers.predictions[].form`

Meaning: The author [predictions[].form](fields.md) field.

Representation: Use Form 1.
- Form 1: enum ["directional_contrast","presence_absence","parameter_value","functional_form","pattern","distribution","phylogenetic_comparative","historical_counterfactual"].
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 1.

Applicability: For `author.layers.predictions[].form`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-1055a96767db5e80"></a>

## Field `use:author.layers.predictions[].horizon`

Meaning: The author [predictions[].horizon](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:QuantityOrInterval](serialized-types.md#contract-8c318e09adcd03dc) form.

Applicability: For `author.layers.predictions[].horizon`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-00c4b79c5487e2b4"></a>

## Field `use:author.layers.predictions[].intercurrent_events[].event`

Meaning: The author [predictions[].intercurrent_events[].event](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:TextOrTerm](serialized-types.md#contract-cb58de0e2486216c) form.

Applicability: For `author.layers.predictions[].intercurrent_events[].event`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intercurrent_events` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `author.layers.predictions[]`, refuse [matches at least one of [has `author.layers.predictions[].intercurrent_events`; has `author.layers.predictions[].intervention`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]].

<a id="contract-1f52d6fb8ff7f115"></a>

## Field `use:author.layers.predictions[].intercurrent_events[].justification`

Meaning: The author [predictions[].intercurrent_events[].justification](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:TextAndSource](serialized-types.md#contract-133d5141fa289a09) form.

Applicability: For `author.layers.predictions[].intercurrent_events[].justification`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intercurrent_events` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `author.layers.predictions[]`, refuse [matches at least one of [has `author.layers.predictions[].intercurrent_events`; has `author.layers.predictions[].intervention`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]].

<a id="contract-ad2969d04260d2a8"></a>

## Field `use:author.layers.predictions[].intercurrent_events[].strategy`

Meaning: The author [predictions[].intercurrent_events[].strategy](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Term](serialized-types.md#contract-c16dd742a8e70155) form.

Applicability: For `author.layers.predictions[].intercurrent_events[].strategy`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intercurrent_events` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `author.layers.predictions[]`, refuse [matches at least one of [has `author.layers.predictions[].intercurrent_events`; has `author.layers.predictions[].intervention`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]].

<a id="contract-e4d74a04ecb8695c"></a>

## Field `use:author.layers.predictions[].intermediate_tests[].h0`

Meaning: The author [predictions[].intermediate_tests[].h0](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with a nonblank JSON string value.

Applicability: For `author.layers.predictions[].intermediate_tests[].h0`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intermediate_tests` is optional → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-2041b7e6342adec6"></a>

## Field `use:author.layers.predictions[].intermediate_tests[].h1`

Meaning: The author [predictions[].intermediate_tests[].h1](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with a nonblank JSON string value.

Applicability: For `author.layers.predictions[].intermediate_tests[].h1`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intermediate_tests` is optional → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-2cc255248ed762b9"></a>

## Field `use:author.layers.predictions[].intermediate_tests[].observable`

Meaning: The author [predictions[].intermediate_tests[].observable](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with a nonblank JSON string value.

Applicability: For `author.layers.predictions[].intermediate_tests[].observable`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intermediate_tests` is optional → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-17797ef6b56dae59"></a>

## Field `use:author.layers.predictions[].intermediate_tests[].status`

Meaning: The author [predictions[].intermediate_tests[].status](fields.md) field.

Representation: Use Form 1.
- Form 1: enum ["planned","registered","ongoing","completed","stopped","unknown"].
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 1.

Applicability: For `author.layers.predictions[].intermediate_tests[].status`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intermediate_tests` is optional → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-53adeeabc829f44f"></a>

## Field `use:author.layers.predictions[].intermediate_tests[].test`

Meaning: The author [predictions[].intermediate_tests[].test](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with a nonblank JSON string value.

Applicability: For `author.layers.predictions[].intermediate_tests[].test`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intermediate_tests` is optional → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-a163528f51583eef"></a>

## Field `use:author.layers.predictions[].intermediate_tests[].validity_justification`

Meaning: The author [predictions[].intermediate_tests[].validity_justification](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with a nonblank JSON string value.

Applicability: For `author.layers.predictions[].intermediate_tests[].validity_justification`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intermediate_tests` is optional → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-4ff2352077358103"></a>

## Field `use:author.layers.predictions[].intervention.agent`

Meaning: The author [predictions[].intervention.agent](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:TextOrTerm](serialized-types.md#contract-cb58de0e2486216c) form.

Applicability: For `author.layers.predictions[].intervention.agent`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `author.layers.predictions[]`, refuse [matches at least one of [has `author.layers.predictions[].intercurrent_events`; has `author.layers.predictions[].intervention`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]].

<a id="contract-06fb24117c15af95"></a>

## Field `use:author.layers.predictions[].intervention.dose`

Meaning: The author [predictions[].intervention.dose](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Quantity](serialized-types.md#contract-1455031b13a5c917) form.

Applicability: For `author.layers.predictions[].intervention.dose`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `author.layers.predictions[]`, refuse [matches at least one of [has `author.layers.predictions[].intercurrent_events`; has `author.layers.predictions[].intervention`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]].

<a id="contract-5aaa438531edde62"></a>

## Field `use:author.layers.predictions[].intervention.duration`

Meaning: The author [predictions[].intervention.duration](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:QuantityOrInterval](serialized-types.md#contract-8c318e09adcd03dc) form.

Applicability: For `author.layers.predictions[].intervention.duration`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `author.layers.predictions[]`, refuse [matches at least one of [has `author.layers.predictions[].intercurrent_events`; has `author.layers.predictions[].intervention`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]].

<a id="contract-4284eef5501ccbe3"></a>

## Field `use:author.layers.predictions[].intervention.formulation`

Meaning: The author [predictions[].intervention.formulation](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Text](serialized-types.md#contract-c78b699a312e5abe) form.

Applicability: For `author.layers.predictions[].intervention.formulation`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `author.layers.predictions[]`, refuse [matches at least one of [has `author.layers.predictions[].intercurrent_events`; has `author.layers.predictions[].intervention`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]].

<a id="contract-8083ea50a1ce37fd"></a>

## Field `use:author.layers.predictions[].intervention.intake`

Meaning: The author [predictions[].intervention.intake](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:QuantityAndSource](serialized-types.md#contract-c861c8a59e3f1630) form.

Applicability: For `author.layers.predictions[].intervention.intake`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `author.layers.predictions[]`, refuse [matches at least one of [has `author.layers.predictions[].intercurrent_events`; has `author.layers.predictions[].intervention`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]].

<a id="contract-ee3ba5ec44190c63"></a>

## Field `use:author.layers.predictions[].intervention.measured_concentration`

Meaning: The author [predictions[].intervention.measured_concentration](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:QuantityAndSource](serialized-types.md#contract-c861c8a59e3f1630) form.

Applicability: For `author.layers.predictions[].intervention.measured_concentration`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `author.layers.predictions[]`, refuse [matches at least one of [has `author.layers.predictions[].intercurrent_events`; has `author.layers.predictions[].intervention`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]].

<a id="contract-b7737977fddba907"></a>

## Field `use:author.layers.predictions[].intervention.nominal_concentration`

Meaning: The author [predictions[].intervention.nominal_concentration](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Quantity](serialized-types.md#contract-1455031b13a5c917) form.

Applicability: For `author.layers.predictions[].intervention.nominal_concentration`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `author.layers.predictions[]`, refuse [matches at least one of [has `author.layers.predictions[].intercurrent_events`; has `author.layers.predictions[].intervention`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]].

<a id="contract-1d35ef5f3c440037"></a>

## Field `use:author.layers.predictions[].intervention.regimen`

Meaning: The author [predictions[].intervention.regimen](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Text](serialized-types.md#contract-c78b699a312e5abe) form.

Applicability: For `author.layers.predictions[].intervention.regimen`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `author.layers.predictions[]`, refuse [matches at least one of [has `author.layers.predictions[].intercurrent_events`; has `author.layers.predictions[].intervention`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]].

<a id="contract-11bc43a77d13f835"></a>

## Field `use:author.layers.predictions[].intervention.route`

Meaning: The author [predictions[].intervention.route](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:TextOrTerm](serialized-types.md#contract-cb58de0e2486216c) form.

Applicability: For `author.layers.predictions[].intervention.route`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `author.layers.predictions[]`, refuse [matches at least one of [has `author.layers.predictions[].intercurrent_events`; has `author.layers.predictions[].intervention`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]].

<a id="contract-9f885021008d4b66"></a>

## Field `use:author.layers.predictions[].intervention.systemic_exposure`

Meaning: The author [predictions[].intervention.systemic_exposure](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:QuantityAndSource](serialized-types.md#contract-c861c8a59e3f1630) form.

Applicability: For `author.layers.predictions[].intervention.systemic_exposure`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `intervention` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `author.layers.predictions[]`, refuse [matches at least one of [has `author.layers.predictions[].intercurrent_events`; has `author.layers.predictions[].intervention`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]].

<a id="contract-9b35da425867a64c"></a>

## Field `use:author.layers.predictions[].missing_data_plan`

Meaning: The author [predictions[].missing_data_plan](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Text](serialized-types.md#contract-c78b699a312e5abe) form.

Applicability: For `author.layers.predictions[].missing_data_plan`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-ed2ad0e70a570ae9"></a>

## Field `use:author.layers.predictions[].population`

Meaning: The author [predictions[].population](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Text](serialized-types.md#contract-c78b699a312e5abe) form.

Applicability: For `author.layers.predictions[].population`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-b4eaefb907ae8467"></a>

## Field `use:author.layers.predictions[].predictive_uncertainty`

Meaning: The author [predictions[].predictive_uncertainty](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:DistributionOrAssessment](serialized-types.md#contract-427abdfd1bed5c11) form.

Applicability: For `author.layers.predictions[].predictive_uncertainty`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-891ef2f0e32e7d07"></a>

## Field `use:author.layers.predictions[].relational_prediction`

Meaning: The author [predictions[].relational_prediction](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:RelationRecord](serialized-types.md#contract-21978b3bb9613cde) form.

Applicability: For `author.layers.predictions[].relational_prediction`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-ff7573e117452b56"></a>

## Field `use:author.layers.predictions[].resolution`

Meaning: The author [predictions[].resolution](fields.md) field.

Representation: Use Form 1 or Form 2.
- Form 1: type "object"; members `check_where`, `criterion`, `outcome`, `resolves_by`; required `outcome`; anyOf [Form 3, Form 4, Form 5]; `check_where` follows Form 6; `criterion` follows Form 7; `outcome` follows Form 8; `resolves_by` follows Form 9; additional properties forbidden.
- Form 2: the [$defs/extended:author:predictions[].resolution](serialized-types.md#contract-a4f78ffcc1bf1b1f) representation.
- Form 3: required `criterion`.
- Form 4: required `resolves_by`.
- Form 5: required `check_where`.
- Form 6: the [$defs/extended:reference](serialized-types.md#contract-2334c7b022574eac) representation.
- Form 7: type "string"; minLength `1`; pattern `"\\S"`.
- Form 8: oneOf [Form 10, Form 11].
- Form 9: oneOf [Form 12, Form 13, Form 14].
- Form 10: type "object"; members `status`; required `status`; `status` equals `"pending"`; `status` follows Form 15; additional properties forbidden.
- Form 11: type "object"; members `evidence_ref`, `recorded_at`, `recorded_by`, `status`; required `evidence_ref`, `recorded_at`, `recorded_by`, `status`; `status` is one of `"confirmed"`, `"refuted"`, `"ambiguous"`, `"withdrawn"`; `evidence_ref` follows Form 16; `recorded_at` follows Form 17; `recorded_by` follows Form 7; `status` follows Form 18; additional properties forbidden.
- Form 12: type "object"; members `kind`, `value`; required `kind`, `value`; `kind` equals `"date"`; `kind` follows Form 19; `value` follows Form 20; additional properties forbidden.
- Form 13: type "object"; members `kind`, `value`; required `kind`, `value`; `kind` equals `"timestamp"`; `kind` follows Form 21; `value` follows Form 17; additional properties forbidden.
- Form 14: type "object"; members `description`, `event_ref`, `kind`; required `description`, `kind`; `kind` equals `"event"`; `description` follows Form 7; `event_ref` follows Form 6; `kind` follows Form 22; additional properties forbidden.
- Form 15: const "pending".
- Form 16: the [$defs/extended:artifact_ref](serialized-types.md#contract-aa64da26119903a1) representation.
- Form 17: type "string"; format `"date-time"`.
- Form 18: enum ["confirmed","refuted","ambiguous","withdrawn"].
- Form 19: const "date".
- Form 20: type "string"; format `"date"`.
- Form 21: const "timestamp".
- Form 22: const "event".
- use [source object](serialized-types.md#contract-7e165fe1ce1c4e12) with value Form 1.
- field follows Form 2.

Applicability: For `author.layers.predictions[].resolution`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-083579f7caec5078"></a>

## Field `use:author.layers.predictions[].role`

Meaning: The author [predictions[].role](fields.md) field.

Representation: Use Form 1.
- Form 1: enum ["primary","secondary"].
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 1.

Applicability: For `author.layers.predictions[].role`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-09c98238f4841220"></a>

## Field `use:author.layers.predictions[].summary_measure.contrast`

Meaning: The author [predictions[].summary_measure.contrast](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:TextOrTerm](serialized-types.md#contract-cb58de0e2486216c) form.

Applicability: For `author.layers.predictions[].summary_measure.contrast`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `summary_measure` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-28af85a9eb0ca31e"></a>

## Field `use:author.layers.predictions[].summary_measure.scale`

Meaning: The author [predictions[].summary_measure.scale](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:TextOrTerm](serialized-types.md#contract-cb58de0e2486216c) form.

Applicability: For `author.layers.predictions[].summary_measure.scale`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `summary_measure` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-844f45e81d9a23c0"></a>

## Field `use:author.layers.predictions[].system.age_at_start`

Meaning: The author [predictions[].system.age_at_start](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:QuantityOrInterval](serialized-types.md#contract-8c318e09adcd03dc) form.

Applicability: For `author.layers.predictions[].system.age_at_start`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-02952cf0f84312aa"></a>

## Field `use:author.layers.predictions[].system.assessment_age`

Meaning: The author [predictions[].system.assessment_age](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:QuantityOrInterval](serialized-types.md#contract-8c318e09adcd03dc) form.

Applicability: For `author.layers.predictions[].system.assessment_age`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-e9b46a8315a6fa55"></a>

## Field `use:author.layers.predictions[].system.environment`

Meaning: The author [predictions[].system.environment](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with a nonblank JSON string value.

Applicability: For `author.layers.predictions[].system.environment`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-a0bb13256961584d"></a>

## Field `use:author.layers.predictions[].system.kind`

Meaning: The author [predictions[].system.kind](fields.md) field.

Representation: Use Form 1.
- Form 1: enum ["cell","tissue","organism","population","community","ecosystem","clade","in_silico","other"].
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 1.

Applicability: For `author.layers.predictions[].system.kind`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-93122657a5248353"></a>

## Field `use:author.layers.predictions[].system.sex`

Meaning: The author [predictions[].system.sex](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:TextOrTerm](serialized-types.md#contract-cb58de0e2486216c) form.

Applicability: For `author.layers.predictions[].system.sex`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-3a2ca2af03ab1909"></a>

## Field `use:author.layers.predictions[].system.site`

Meaning: The author [predictions[].system.site](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:TextOrReference](serialized-types.md#contract-c0a8fd82dd2b1209) form.

Applicability: For `author.layers.predictions[].system.site`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-3025d9ece2d60c8f"></a>

## Field `use:author.layers.predictions[].system.spatial_scale`

Meaning: The author [predictions[].system.spatial_scale](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with a nonblank JSON string value.

Applicability: For `author.layers.predictions[].system.spatial_scale`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-5460c9eee9fa1ecc"></a>

## Field `use:author.layers.predictions[].system.strain_or_line`

Meaning: The author [predictions[].system.strain_or_line](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:TextOrTerm](serialized-types.md#contract-cb58de0e2486216c) form.

Applicability: For `author.layers.predictions[].system.strain_or_line`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-85c9bf1f904e1606"></a>

## Field `use:author.layers.predictions[].system.taxon`

Meaning: The author [predictions[].system.taxon](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Term](serialized-types.md#contract-c16dd742a8e70155) form.

Applicability: For `author.layers.predictions[].system.taxon`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-1510ba37544607a0"></a>

## Field `use:author.layers.predictions[].system.temporal_scale`

Meaning: The author [predictions[].system.temporal_scale](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with a nonblank JSON string value.

Applicability: For `author.layers.predictions[].system.temporal_scale`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `system` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-2044d48328aff056"></a>

## Field `use:author.layers.predictions[].test_cost`

Meaning: The author [predictions[].test_cost](fields.md) field.

Representation: Use Form 1.
- Form 1: type "object"; members `basis`, `confidence`, `duration`, `money_range`, `resources`; required `basis`, `confidence`; `confidence` is one of `"low"`, `"medium"`, `"high"`; `basis` follows Form 2; `confidence` follows Form 3; `duration` follows Form 4; `money_range` follows Form 5; `resources` follows Form 6; additional properties forbidden.
- Form 2: type "string"; minLength `1`; pattern `"\\S"`.
- Form 3: enum ["low","medium","high"].
- Form 4: type "object"; members `unit`, `value`; required `unit`, `value`; `unit` follows Form 2; `value` follows Form 7; additional properties forbidden.
- Form 5: type "object"; members `currency`, `high`, `low`, `year`; required `currency`, `high`, `low`, `year`; `currency` follows Form 8; `high` follows Form 9; `low` follows Form 9; `year` follows Form 10; additional properties forbidden.
- Form 6: type "array"; items Form 2; minItems `1`.
- Form 7: type "number"; exclusiveMinimum `0`.
- Form 8: type "string"; pattern `"^[A-Z]{3}(?![\\s\\S])"`.
- Form 9: type "number"; minimum `0`.
- Form 10: type "integer"; minimum `1`.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 1.

Applicability: For `author.layers.predictions[].test_cost`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-b0a83226c075a297"></a>

## Field `use:author.layers.predictions[].test_plan_ref`

Meaning: The author [predictions[].test_plan_ref](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Reference](serialized-types.md#contract-2fdc5f73fbc53d22) form.

Applicability: For `author.layers.predictions[].test_plan_ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-91c05585ca171a9b"></a>

## Field `use:author.layers.predictions[].threshold`

Meaning: The author [predictions[].threshold](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:QuantityOrRule](serialized-types.md#contract-55cadf2295c068b1) form.

Applicability: For `author.layers.predictions[].threshold`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-19255e843717a1af"></a>

## Field `use:author.layers.profile.biomarker.role`

Meaning: The author [profile.biomarker.role](fields.md#profilebiomarkerrole) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Term](serialized-types.md#contract-c16dd742a8e70155) form.

Applicability: For `author.layers.profile.biomarker.role`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `profile` is required → `biomarker` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, at `author.layers.profile`, refuse [has `author.layers.profile.domain` and if `author.layers.profile.domain` is present, it equals `"ohf:aging@1"`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-92d66c6872199201"></a>

## Field `use:author.layers.profile.biomarker.validation`

Meaning: The author [profile.biomarker.validation](fields.md#profilebiomarkervalidation) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:EvidenceAssessment](serialized-types.md#contract-e12951d7204531dd) form.

Applicability: For `author.layers.profile.biomarker.validation`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `profile` is required → `biomarker` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, at `author.layers.profile`, refuse [has `author.layers.profile.domain` and if `author.layers.profile.domain` is present, it equals `"ohf:aging@1"`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-4f72dfdc0f8023f2"></a>

## Field `use:author.layers.profile.combination.components[]`

Meaning: The author [profile.combination.components[]](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5663a3d864e58ea5) with value [Logical:Intervention](serialized-types.md#contract-78c5049a3bf73ed8) form.

Applicability: For `author.layers.profile.combination.components[]`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `profile` is required → `combination` is optional → `components` is optional.
- Requiredness: `components[]` is each supplied array item; cardinality follows its array representation.
- Prohibitions: In formats `1.0–1.4`, at `author.layers.profile`, refuse [matches at least one of [has `author.layers.profile.combination`; has `author.layers.profile.dose_response`; has `author.layers.profile.harm`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]]; In formats `1.0`, at `author.layers.profile`, refuse [has `author.layers.profile.domain` and if `author.layers.profile.domain` is present, it equals `"ohf:aging@1"`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-f32302c61af8e34e"></a>

## Field `use:author.layers.profile.combination.effect`

Meaning: The author [profile.combination.effect](fields.md#profilecombinationeffect) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Assessment](serialized-types.md#contract-30f44253cd772007) form.

Applicability: For `author.layers.profile.combination.effect`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `profile` is required → `combination` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `author.layers.profile`, refuse [matches at least one of [has `author.layers.profile.combination`; has `author.layers.profile.dose_response`; has `author.layers.profile.harm`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]]; In formats `1.0`, at `author.layers.profile`, refuse [has `author.layers.profile.domain` and if `author.layers.profile.domain` is present, it equals `"ohf:aging@1"`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-3659ba266f9a6a4c"></a>

## Field `use:author.layers.profile.combination.reference_model`

Meaning: The author [profile.combination.reference_model](fields.md#profilecombinationreference_model) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Term](serialized-types.md#contract-c16dd742a8e70155) form.

Applicability: For `author.layers.profile.combination.reference_model`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `profile` is required → `combination` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `author.layers.profile`, refuse [matches at least one of [has `author.layers.profile.combination`; has `author.layers.profile.dose_response`; has `author.layers.profile.harm`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]]; In formats `1.0`, at `author.layers.profile`, refuse [has `author.layers.profile.domain` and if `author.layers.profile.domain` is present, it equals `"ohf:aging@1"`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-3fe5edd2f5cb5061"></a>

## Field `use:author.layers.profile.dose_response.endpoint_ref`

Meaning: The author [profile.dose_response.endpoint_ref](fields.md#profiledose_responseendpoint_ref) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Reference](serialized-types.md#contract-2fdc5f73fbc53d22) form.

Applicability: For `author.layers.profile.dose_response.endpoint_ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `profile` is required → `dose_response` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `author.layers.profile`, refuse [matches at least one of [has `author.layers.profile.combination`; has `author.layers.profile.dose_response`; has `author.layers.profile.harm`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]]; In formats `1.0`, at `author.layers.profile`, refuse [has `author.layers.profile.domain` and if `author.layers.profile.domain` is present, it equals `"ohf:aging@1"`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-092d814a9d62b625"></a>

## Field `use:author.layers.profile.dose_response.range`

Meaning: The author [profile.dose_response.range](fields.md#profiledose_responserange) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:QuantityInterval](serialized-types.md#contract-3d9142ac58c48f21) form.

Applicability: For `author.layers.profile.dose_response.range`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `profile` is required → `dose_response` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `author.layers.profile`, refuse [matches at least one of [has `author.layers.profile.combination`; has `author.layers.profile.dose_response`; has `author.layers.profile.harm`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]]; In formats `1.0`, at `author.layers.profile`, refuse [has `author.layers.profile.domain` and if `author.layers.profile.domain` is present, it equals `"ohf:aging@1"`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-a193e83fea4d9476"></a>

## Field `use:author.layers.profile.dose_response.shape`

Meaning: The author [profile.dose_response.shape](fields.md#profiledose_responseshape) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Term](serialized-types.md#contract-c16dd742a8e70155) form.

Applicability: For `author.layers.profile.dose_response.shape`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `profile` is required → `dose_response` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `author.layers.profile`, refuse [matches at least one of [has `author.layers.profile.combination`; has `author.layers.profile.dose_response`; has `author.layers.profile.harm`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]]; In formats `1.0`, at `author.layers.profile`, refuse [has `author.layers.profile.domain` and if `author.layers.profile.domain` is present, it equals `"ohf:aging@1"`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-5af7acb28dc70613"></a>

## Field `use:author.layers.profile.dose_response.x_axis`

Meaning: The author [profile.dose_response.x_axis](fields.md#profiledose_responsex_axis) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:TextAndQuantity](serialized-types.md#contract-04b60e40fa130fa3) form.

Applicability: For `author.layers.profile.dose_response.x_axis`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `profile` is required → `dose_response` is optional.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `author.layers.profile`, refuse [matches at least one of [has `author.layers.profile.combination`; has `author.layers.profile.dose_response`; has `author.layers.profile.harm`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]]; In formats `1.0`, at `author.layers.profile`, refuse [has `author.layers.profile.domain` and if `author.layers.profile.domain` is present, it equals `"ohf:aging@1"`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-fe93497e53b201c3"></a>

## Field `use:author.layers.profile.function_process`

Meaning: The author [profile.function_process](fields.md#profilefunction_process) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:TextOrTerm](serialized-types.md#contract-cb58de0e2486216c) form.

Applicability: For `author.layers.profile.function_process`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `profile` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, at `author.layers.profile`, refuse [has `author.layers.profile.domain` and if `author.layers.profile.domain` is present, it equals `"ohf:aging@1"`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-8ea42e6a1cb19a2b"></a>

## Field `use:author.layers.profile.harm`

Meaning: The author [profile.harm](fields.md#profileharm) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:PredictionOrOutcomeReference](serialized-types.md#contract-85e151bcbfad144d) form.

Applicability: For `author.layers.profile.harm`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `profile` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `author.layers.profile`, refuse [matches at least one of [has `author.layers.profile.combination`; has `author.layers.profile.dose_response`; has `author.layers.profile.harm`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]]; In formats `1.0`, at `author.layers.profile`, refuse [has `author.layers.profile.domain` and if `author.layers.profile.domain` is present, it equals `"ohf:aging@1"`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-41a7b478c1cf43cc"></a>

## Field `use:author.layers.profile.human_testability`

Meaning: The author [profile.human_testability](fields.md#profilehuman_testability) field.

Representation: Use Form 1 or Form 2.
- Form 1: type "object"; members `ethical_constraints`, `feasible`, `prerequisites`, `regulatory_path`; required ; `feasible` is one of `"yes"`, `"with_conditions"`, `"no"`, `"unknown"`; allOf [Form 3]; `ethical_constraints` follows Form 4; `feasible` follows Form 5; `prerequisites` follows Form 4; `regulatory_path` follows Form 6; additional properties forbidden; minProperties `1`.
- Form 2: the [$defs/extended:author:profile.human_testability](serialized-types.md#contract-d1747be5cf676a3f) representation.
- Form 3: then Form 7 when [has `this record.feasible` and if `this record.feasible` is present, it equals `"with_conditions"`].
- Form 4: type "array"; items Form 6; minItems `0`.
- Form 5: enum ["yes","with_conditions","no","unknown"].
- Form 6: type "string"; minLength `1`; pattern `"\\S"`.
- Form 7: members `prerequisites`; required `prerequisites`; `prerequisites` follows Form 8.
- Form 8: minItems `1`.
- use [source object](serialized-types.md#contract-7e165fe1ce1c4e12) with value Form 1.
- field follows Form 2.

Applicability: For `author.layers.profile.human_testability`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `profile` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, at `author.layers.profile`, refuse [has `author.layers.profile.domain` and if `author.layers.profile.domain` is present, it equals `"ohf:aging@1"`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-1cfac646b147370b"></a>

## Field `use:author.layers.profile.transfer_scope`

Meaning: The author [profile.transfer_scope](fields.md#profiletransfer_scope) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:TextAndEvidence](serialized-types.md#contract-d1a323ac0d7f86a3) form.

Applicability: For `author.layers.profile.transfer_scope`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `profile` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: In formats `1.0`, at `author.layers.profile`, refuse [has `author.layers.profile.domain` and if `author.layers.profile.domain` is present, it equals `"ohf:aging@1"`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-164b47e6d2b24583"></a>

## Field `use:author.layers.provenance.author_type`

Meaning: The author [provenance.author_type](fields.md#provenanceauthor_type) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Term](serialized-types.md#contract-c16dd742a8e70155) form.

Applicability: For `author.layers.provenance.author_type`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `provenance` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-486b2c60413f57f6"></a>

## Field `use:author.layers.provenance.claim_author`

Meaning: The author [provenance.claim_author](fields.md#provenanceclaim_author) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:AgentReference](serialized-types.md#contract-41131028258d38eb) form.

Applicability: For `author.layers.provenance.claim_author`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `provenance` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-4bf1c75ac52e0dc4"></a>

## Field `use:author.layers.provenance.contributions[]`

Meaning: The author [provenance.contributions[]](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5663a3d864e58ea5) with value [Logical:Contribution](serialized-types.md#contract-2f35fd3ebe3ba0cc) form.

Applicability: For `author.layers.provenance.contributions[]`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `provenance` is required → `contributions` is optional.
- Requiredness: `contributions[]` is each supplied array item; cardinality follows its array representation.
- Prohibitions: None additional at this path.

<a id="contract-754748b6412e35a9"></a>

## Field `use:author.layers.provenance.field_sources[]`

Meaning: The author [provenance.field_sources[]](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5663a3d864e58ea5) with value [Logical:FieldSource](serialized-types.md#contract-5920e6aae7b75814) form.

Applicability: For `author.layers.provenance.field_sources[]`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `provenance` is required → `field_sources` is optional.
- Requiredness: `field_sources[]` is each supplied array item; cardinality follows its array representation.
- Prohibitions: None additional at this path.

<a id="contract-4c6aa0adc05fad33"></a>

## Field `use:author.layers.provenance.foreknowledge`

Meaning: The author [provenance.foreknowledge](fields.md#provenanceforeknowledge) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:SourceBoundRecord](serialized-types.md#contract-c246a8f0984cca3a) form.

Applicability: For `author.layers.provenance.foreknowledge`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `provenance` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-77dc3b21d728ede7"></a>

## Field `use:author.layers.provenance.generation_heuristic`

Meaning: The author [provenance.generation_heuristic](fields.md#provenancegeneration_heuristic) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:TextOrTerm](serialized-types.md#contract-cb58de0e2486216c) form.

Applicability: For `author.layers.provenance.generation_heuristic`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `provenance` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-da57f633d313e8a6"></a>

## Field `use:author.layers.provenance.heuristic_principle`

Meaning: The author [provenance.heuristic_principle](fields.md) field.

Representation: Use Form 1.
- Form 1: type "array"; items Form 2; minItems `1`.
- Form 2: type "object"; members `author_text`, `note`, `term`; required `author_text`, `term`; `term` is one of `"accelerate-then-reverse"`, `"shared-cause"`, `"trigger-vs-maintenance"`, `"time-divisions-load"`, `"cell-state-vs-composition"`, `"cross-disease-transfer"`, `"cell-vs-organism-conflict"`, `"precursor-causality"`, `"amplifier"`, `"competing-explanations"`, `"break-positive-feedback"`, `"long-lived-species-transfer"`, `"split-target-functions"`, `"reuse-developmental-programs"`, `"antagonistic-pleiotropy"`, `"reaction-byproducts"`, `"other"`; allOf [Form 3]; additional properties forbidden.
- Form 3: then Form 4 when [has `this record.term` and if `this record.term` is present, it equals `"other"`].
- Form 4: required `note`.
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 1.

Applicability: For `author.layers.provenance.heuristic_principle`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `provenance` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-ba6ae6345ddb514f"></a>

## Field `use:author.layers.provenance.inspiration_refs[]`

Meaning: The author [provenance.inspiration_refs[]](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5663a3d864e58ea5) with value [Logical:Reference](serialized-types.md#contract-2fdc5f73fbc53d22) form.

Applicability: For `author.layers.provenance.inspiration_refs[]`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `provenance` is required → `inspiration_refs` is optional.
- Requiredness: `inspiration_refs[]` is each supplied array item; cardinality follows its array representation.
- Prohibitions: None additional at this path.

<a id="contract-0dc80d7e1c723b8f"></a>

## Field `use:author.layers.provenance.licence`

Meaning: The author [provenance.licence](fields.md#provenancelicence) field.

Representation: Use Form 1 or Form 2 or Form 3.
- Form 1: the [$defs/Logical:RightsRecord](serialized-types.md#contract-cfd2a09e683ae269) representation.
- Form 2: members `value`; `value` follows Form 3.
- Form 3: members `basis`; `basis` follows Form 4.
- Form 4: not Form 5.
- Form 5: const "public_domain_term".
- use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 1.
- field follows Form 2 in 1.0, 1.1 when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`].
- value follows Form 3 in 1.0, 1.1 when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`].

Applicability: For `author.layers.provenance.licence`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `provenance` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-f0f7f91abfaa2eaa"></a>

## Field `use:author.layers.provenance.model`

Meaning: The author [provenance.model](fields.md#provenancemodel) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:SourceBoundRecord](serialized-types.md#contract-c246a8f0984cca3a) form.

Applicability: For `author.layers.provenance.model`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `provenance` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-3154305557eff410"></a>

## Field `use:author.layers.provenance.origin_method`

Meaning: The author [provenance.origin_method](fields.md#provenanceorigin_method) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:Term](serialized-types.md#contract-c16dd742a8e70155) form.

Applicability: For `author.layers.provenance.origin_method`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `provenance` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-ca8ca69c9164b2d1"></a>

## Field `use:author.layers.provenance.original_artifact`

Meaning: The author [provenance.original_artifact](fields.md#provenanceoriginal_artifact) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:ByteArtifact](serialized-types.md#contract-5a488a9ff0ff0358) form.

Applicability: For `author.layers.provenance.original_artifact`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `provenance` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-52b6009ccdc6258e"></a>

## Field `use:author.layers.provenance.parent_refs[]`

Meaning: The author [provenance.parent_refs[]](fields.md) field.

Representation: use [source object](serialized-types.md#contract-5663a3d864e58ea5) with value [Logical:VersionReference](serialized-types.md#contract-491e17b7e4de7742) form.

Applicability: For `author.layers.provenance.parent_refs[]`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `provenance` is required → `parent_refs` is optional.
- Requiredness: `parent_refs[]` is each supplied array item; cardinality follows its array representation.
- Prohibitions: None additional at this path.

<a id="contract-075ca6af0a5b0206"></a>

## Field `use:author.layers.provenance.registration`

Meaning: The author [provenance.registration](fields.md#provenanceregistration) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:SourceBoundRecord](serialized-types.md#contract-c246a8f0984cca3a) form.

Applicability: For `author.layers.provenance.registration`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `provenance` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-356656fb23663083"></a>

## Field `use:author.layers.provenance.transformation`

Meaning: The author [provenance.transformation](fields.md#provenancetransformation) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:SourceBoundRecord](serialized-types.md#contract-c246a8f0984cca3a) form.

Applicability: For `author.layers.provenance.transformation`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `provenance` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-32657d7e58393060"></a>

## Field `use:author.layers.provenance.translation`

Meaning: The author [provenance.translation](fields.md#provenancetranslation) field.

Representation: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [Logical:TranslationRecord](serialized-types.md#contract-c04b3c3ce45f6a16) form.

Applicability: For `author.layers.provenance.translation`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `provenance` is required.
- Requiredness: Optional in the containing object.
- Prohibitions: None additional at this path.
