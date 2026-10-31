# Scientific serialized members

Use the [reading rules](serialized-fields.md#reading-the-contracts) and [JSON index](serialized-field-contracts.json).

<a id="contract-4df703366186b923"></a>

## Field `record:layers.core.alternative_explanations.value[].claim_or_ref/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories.

Representation: Use Form 1 or Form 2.
- Form 1: const "literal".
- Form 2: const "reference".

Applicability: For `added.layers.core.alternative_explanations.value[].claim_or_ref.kind`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `alternative_explanations` is optional → `value` is required in formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`] OR formats `1.0–1.4` in oneOf option 1 at `added.layers.core.alternative_explanations`, which matches the referenced form `#/$defs/added%3Acore.alternative_explanations%5B%5D` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.alternative_explanations`, which matches the referenced form `#/$defs/added%3Acore.alternative_explanations%5B%5D%3Achildren` → `[]` (each supplied array item) → `claim_or_ref` is required in formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`] OR formats `1.0–1.4` in oneOf option 1 at `added.layers.core.alternative_explanations`, which matches the referenced form `#/$defs/added%3Acore.alternative_explanations%5B%5D` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.alternative_explanations`, which matches the referenced form `#/$defs/added%3Acore.alternative_explanations%5B%5D%3Achildren`.
- Requiredness: `kind` is required in its containing object in formats `1.0–1.4` in oneOf option 1 at `added.layers.core.alternative_explanations`, which matches the referenced form `#/$defs/added%3Acore.alternative_explanations%5B%5D`; in oneOf option 2 at `added.layers.core.alternative_explanations.value[].claim_or_ref`, which has `added.layers.core.alternative_explanations.value[].claim_or_ref.kind`, `added.layers.core.alternative_explanations.value[].claim_or_ref.ref` and has JSON type `"object"` and selects `added.layers.core.alternative_explanations.value[].claim_or_ref.kind` that equals `"reference"` OR formats `1.0–1.4` in oneOf option 1 at `added.layers.core.alternative_explanations`, which matches the referenced form `#/$defs/added%3Acore.alternative_explanations%5B%5D`; in oneOf option 1 at `added.layers.core.alternative_explanations.value[].claim_or_ref`, which has `added.layers.core.alternative_explanations.value[].claim_or_ref.kind`, `added.layers.core.alternative_explanations.value[].claim_or_ref.text` and has JSON type `"object"` and selects `added.layers.core.alternative_explanations.value[].claim_or_ref.kind` that equals `"literal"` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.alternative_explanations`, which matches the referenced form `#/$defs/added%3Acore.alternative_explanations%5B%5D%3Achildren`; in oneOf option 2 at `added.layers.core.alternative_explanations.value[].claim_or_ref`, which has `added.layers.core.alternative_explanations.value[].claim_or_ref.kind`, `added.layers.core.alternative_explanations.value[].claim_or_ref.ref` and has JSON type `"object"` and selects `added.layers.core.alternative_explanations.value[].claim_or_ref.kind` that equals `"reference"` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.alternative_explanations`, which matches the referenced form `#/$defs/added%3Acore.alternative_explanations%5B%5D%3Achildren`; in oneOf option 1 at `added.layers.core.alternative_explanations.value[].claim_or_ref`, which has `added.layers.core.alternative_explanations.value[].claim_or_ref.kind`, `added.layers.core.alternative_explanations.value[].claim_or_ref.text` and has JSON type `"object"` and selects `added.layers.core.alternative_explanations.value[].claim_or_ref.kind` that equals `"literal"` OR formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`]; in oneOf option 2 at `added.layers.core.alternative_explanations.value[].claim_or_ref`, which has `added.layers.core.alternative_explanations.value[].claim_or_ref.kind`, `added.layers.core.alternative_explanations.value[].claim_or_ref.ref` and has JSON type `"object"` and selects `added.layers.core.alternative_explanations.value[].claim_or_ref.kind` that equals `"reference"` OR formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`]; in oneOf option 1 at `added.layers.core.alternative_explanations.value[].claim_or_ref`, which has `added.layers.core.alternative_explanations.value[].claim_or_ref.kind`, `added.layers.core.alternative_explanations.value[].claim_or_ref.text` and has JSON type `"object"` and selects `added.layers.core.alternative_explanations.value[].claim_or_ref.kind` that equals `"literal"`.
- Prohibitions: None additional at this path.
For `author.layers.core.alternative_explanations.value[].claim_or_ref.kind`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `alternative_explanations` is optional → `value` is required → `[]` (each supplied array item) → `claim_or_ref` is required.
- Requiredness: `kind` is required in its containing object in formats `1.0–1.4` in oneOf option 2 at `author.layers.core.alternative_explanations.value[].claim_or_ref`, which has `author.layers.core.alternative_explanations.value[].claim_or_ref.kind`, `author.layers.core.alternative_explanations.value[].claim_or_ref.ref` and has JSON type `"object"` and selects `author.layers.core.alternative_explanations.value[].claim_or_ref.kind` that equals `"reference"` OR formats `1.0–1.4` in oneOf option 1 at `author.layers.core.alternative_explanations.value[].claim_or_ref`, which has `author.layers.core.alternative_explanations.value[].claim_or_ref.kind`, `author.layers.core.alternative_explanations.value[].claim_or_ref.text` and has JSON type `"object"` and selects `author.layers.core.alternative_explanations.value[].claim_or_ref.kind` that equals `"literal"`.
- Prohibitions: None additional at this path.

<a id="contract-2447f800834f0603"></a>

## Field `record:layers.core.alternative_explanations.value[].claim_or_ref/ref`

Meaning: Typed reference to the alternative, dataset or other target selected by this record form.

Representation: Use Form 1.
- Form 1: the [$defs/reference](serialized-types.md#contract-fcabd8185281480c) representation.

Applicability: For `added.layers.core.alternative_explanations.value[].claim_or_ref.ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `alternative_explanations` is optional → `value` is required in formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`] OR formats `1.0–1.4` in oneOf option 1 at `added.layers.core.alternative_explanations`, which matches the referenced form `#/$defs/added%3Acore.alternative_explanations%5B%5D` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.alternative_explanations`, which matches the referenced form `#/$defs/added%3Acore.alternative_explanations%5B%5D%3Achildren` → `[]` (each supplied array item) → `claim_or_ref` is required in formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`] OR formats `1.0–1.4` in oneOf option 1 at `added.layers.core.alternative_explanations`, which matches the referenced form `#/$defs/added%3Acore.alternative_explanations%5B%5D` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.alternative_explanations`, which matches the referenced form `#/$defs/added%3Acore.alternative_explanations%5B%5D%3Achildren`.
- Requiredness: `ref` is required in its containing object in formats `1.0–1.4` in oneOf option 1 at `added.layers.core.alternative_explanations`, which matches the referenced form `#/$defs/added%3Acore.alternative_explanations%5B%5D`; in oneOf option 2 at `added.layers.core.alternative_explanations.value[].claim_or_ref`, which has `added.layers.core.alternative_explanations.value[].claim_or_ref.kind`, `added.layers.core.alternative_explanations.value[].claim_or_ref.ref` and has JSON type `"object"` and selects `added.layers.core.alternative_explanations.value[].claim_or_ref.kind` that equals `"reference"` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.alternative_explanations`, which matches the referenced form `#/$defs/added%3Acore.alternative_explanations%5B%5D%3Achildren`; in oneOf option 2 at `added.layers.core.alternative_explanations.value[].claim_or_ref`, which has `added.layers.core.alternative_explanations.value[].claim_or_ref.kind`, `added.layers.core.alternative_explanations.value[].claim_or_ref.ref` and has JSON type `"object"` and selects `added.layers.core.alternative_explanations.value[].claim_or_ref.kind` that equals `"reference"` OR formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`]; in oneOf option 2 at `added.layers.core.alternative_explanations.value[].claim_or_ref`, which has `added.layers.core.alternative_explanations.value[].claim_or_ref.kind`, `added.layers.core.alternative_explanations.value[].claim_or_ref.ref` and has JSON type `"object"` and selects `added.layers.core.alternative_explanations.value[].claim_or_ref.kind` that equals `"reference"`.
- Prohibitions: None additional at this path.
For `author.layers.core.alternative_explanations.value[].claim_or_ref.ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `alternative_explanations` is optional → `value` is required → `[]` (each supplied array item) → `claim_or_ref` is required.
- Requiredness: `ref` is required in its containing object in formats `1.0–1.4` in oneOf option 2 at `author.layers.core.alternative_explanations.value[].claim_or_ref`, which has `author.layers.core.alternative_explanations.value[].claim_or_ref.kind`, `author.layers.core.alternative_explanations.value[].claim_or_ref.ref` and has JSON type `"object"` and selects `author.layers.core.alternative_explanations.value[].claim_or_ref.kind` that equals `"reference"`.
- Prohibitions: None additional at this path.

<a id="contract-d05da5402e65ef0b"></a>

## Field `record:layers.core.alternative_explanations.value[].claim_or_ref/text`

Meaning: Literal claim or description selected by this record form, rather than a reference to another value.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.core.alternative_explanations.value[].claim_or_ref.text`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `alternative_explanations` is optional → `value` is required in formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`] OR formats `1.0–1.4` in oneOf option 1 at `added.layers.core.alternative_explanations`, which matches the referenced form `#/$defs/added%3Acore.alternative_explanations%5B%5D` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.alternative_explanations`, which matches the referenced form `#/$defs/added%3Acore.alternative_explanations%5B%5D%3Achildren` → `[]` (each supplied array item) → `claim_or_ref` is required in formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`] OR formats `1.0–1.4` in oneOf option 1 at `added.layers.core.alternative_explanations`, which matches the referenced form `#/$defs/added%3Acore.alternative_explanations%5B%5D` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.alternative_explanations`, which matches the referenced form `#/$defs/added%3Acore.alternative_explanations%5B%5D%3Achildren`.
- Requiredness: `text` is required in its containing object in formats `1.0–1.4` in oneOf option 1 at `added.layers.core.alternative_explanations`, which matches the referenced form `#/$defs/added%3Acore.alternative_explanations%5B%5D`; in oneOf option 1 at `added.layers.core.alternative_explanations.value[].claim_or_ref`, which has `added.layers.core.alternative_explanations.value[].claim_or_ref.kind`, `added.layers.core.alternative_explanations.value[].claim_or_ref.text` and has JSON type `"object"` and selects `added.layers.core.alternative_explanations.value[].claim_or_ref.kind` that equals `"literal"` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.alternative_explanations`, which matches the referenced form `#/$defs/added%3Acore.alternative_explanations%5B%5D%3Achildren`; in oneOf option 1 at `added.layers.core.alternative_explanations.value[].claim_or_ref`, which has `added.layers.core.alternative_explanations.value[].claim_or_ref.kind`, `added.layers.core.alternative_explanations.value[].claim_or_ref.text` and has JSON type `"object"` and selects `added.layers.core.alternative_explanations.value[].claim_or_ref.kind` that equals `"literal"` OR formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`]; in oneOf option 1 at `added.layers.core.alternative_explanations.value[].claim_or_ref`, which has `added.layers.core.alternative_explanations.value[].claim_or_ref.kind`, `added.layers.core.alternative_explanations.value[].claim_or_ref.text` and has JSON type `"object"` and selects `added.layers.core.alternative_explanations.value[].claim_or_ref.kind` that equals `"literal"`.
- Prohibitions: None additional at this path.
For `author.layers.core.alternative_explanations.value[].claim_or_ref.text`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `alternative_explanations` is optional → `value` is required → `[]` (each supplied array item) → `claim_or_ref` is required.
- Requiredness: `text` is required in its containing object in formats `1.0–1.4` in oneOf option 1 at `author.layers.core.alternative_explanations.value[].claim_or_ref`, which has `author.layers.core.alternative_explanations.value[].claim_or_ref.kind`, `author.layers.core.alternative_explanations.value[].claim_or_ref.text` and has JSON type `"object"` and selects `author.layers.core.alternative_explanations.value[].claim_or_ref.kind` that equals `"literal"`.
- Prohibitions: None additional at this path.

<a id="contract-bf9246063608c431"></a>

## Field `record:layers.core.alternative_explanations.value[]/claim_or_ref`

Meaning: The alternative explanation, given either as literal claim text or as an explicitly typed reference.

Representation: Use Form 1.
- Form 1: oneOf [Form 2, Form 3].
- Form 2: type "object"; members `kind`, `text`; required `kind`, `text`; `kind` equals `"literal"`; additional properties forbidden.
- Form 3: type "object"; members `kind`, `ref`; required `kind`, `ref`; `kind` equals `"reference"`; additional properties forbidden.

Applicability: For `added.layers.core.alternative_explanations.value[].claim_or_ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `alternative_explanations` is optional → `value` is required in formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`] OR formats `1.0–1.4` in oneOf option 1 at `added.layers.core.alternative_explanations`, which matches the referenced form `#/$defs/added%3Acore.alternative_explanations%5B%5D` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.alternative_explanations`, which matches the referenced form `#/$defs/added%3Acore.alternative_explanations%5B%5D%3Achildren` → `[]` (each supplied array item).
- Requiredness: `claim_or_ref` is required in its containing object in formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`] OR formats `1.0–1.4` in oneOf option 1 at `added.layers.core.alternative_explanations`, which matches the referenced form `#/$defs/added%3Acore.alternative_explanations%5B%5D` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.alternative_explanations`, which matches the referenced form `#/$defs/added%3Acore.alternative_explanations%5B%5D%3Achildren`.
- Prohibitions: None additional at this path.
For `author.layers.core.alternative_explanations.value[].claim_or_ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `alternative_explanations` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-66554a5c4208d1e3"></a>

## Field `record:layers.core.atoms[].triple.value.object/entity_ref`

Meaning: Card-local identity of the entity used in this triple slot. The containing concept is: The atom as subject, relation and object for machine linking. The statement stays the claim; the triple is a reading of it and may be coarser. Subject and object are ontology terms or mechanism entities of this card.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.core.atoms[].triple.value.object.entity_ref`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `atoms` is optional → `[]` (each supplied array item) → `triple` is optional → `value` is required → `object` is required.
- Requiredness: `entity_ref` is required in its containing object in formats `1.1–1.4` in oneOf option 2 at `added.layers.core.atoms[].triple.value.object`, which has `added.layers.core.atoms[].triple.value.object.entity_ref` and has JSON type `"object"`.
- Prohibitions: In formats `1.0`, at `added.layers.core.atoms[]`, refuse [has `added.layers.core.atoms[].triple`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-9bd7ecb32a9b2481"></a>

## Field `record:layers.core.atoms[].triple.value.object/id`

Meaning: Identifier of the record described here; its namespace and representation distinguish it from a display label. The containing concept is: The atom as subject, relation and object for machine linking. The statement stays the claim; the triple is a reading of it and may be coarser. Subject and object are ontology terms or mechanism entities of this card.

Representation: Use Form 1.
- Form 1: type "string"; pattern `"^[A-Za-z][A-Za-z0-9._-]*:[^\\s:][^\\s]*(?![\\s\\S])"`.

Applicability: For `added.layers.core.atoms[].triple.value.object.id`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `atoms` is optional → `[]` (each supplied array item) → `triple` is optional → `value` is required → `object` is required.
- Requiredness: `id` is required in its containing object in formats `1.1–1.4` in oneOf option 1 at `added.layers.core.atoms[].triple.value.object`, which has `added.layers.core.atoms[].triple.value.object.id`, `added.layers.core.atoms[].triple.value.object.label` and has JSON type `"object"`.
- Prohibitions: In formats `1.0`, at `added.layers.core.atoms[]`, refuse [has `added.layers.core.atoms[].triple`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-02122d695b5b3a88"></a>

## Field `record:layers.core.atoms[].triple.value.object/label`

Meaning: Human-readable designation of the entity or unavailable record; it does not replace its identifier. The containing concept is: The atom as subject, relation and object for machine linking. The statement stays the claim; the triple is a reading of it and may be coarser. Subject and object are ontology terms or mechanism entities of this card.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.core.atoms[].triple.value.object.label`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `atoms` is optional → `[]` (each supplied array item) → `triple` is optional → `value` is required → `object` is required.
- Requiredness: `label` is required in its containing object in formats `1.1–1.4` in oneOf option 1 at `added.layers.core.atoms[].triple.value.object`, which has `added.layers.core.atoms[].triple.value.object.id`, `added.layers.core.atoms[].triple.value.object.label` and has JSON type `"object"`.
- Prohibitions: In formats `1.0`, at `added.layers.core.atoms[]`, refuse [has `added.layers.core.atoms[].triple`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-c3b23cb4345f18cf"></a>

## Field `record:layers.core.atoms[].triple.value.qualifiers[]/type`

Meaning: Type of qualifier, rather than an untyped free-form relation. The containing concept is: The atom as subject, relation and object for machine linking. The statement stays the claim; the triple is a reading of it and may be coarser. Subject and object are ontology terms or mechanism entities of this card.

Representation: Use Form 1.
- Form 1: type "string"; pattern `"^biolink:[a-z][a-z0-9_]*(?![\\s\\S])"`.

Applicability: For `added.layers.core.atoms[].triple.value.qualifiers[].type`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `atoms` is optional → `[]` (each supplied array item) → `triple` is optional → `value` is required → `qualifiers` is optional → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0`, at `added.layers.core.atoms[]`, refuse [has `added.layers.core.atoms[].triple`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-d14a4e734061444a"></a>

## Field `record:layers.core.atoms[].triple.value.qualifiers[]/value`

Meaning: Value of the named logical field in its declared representation; source-literal wording and explicit paraphrase rules are preserved. The containing concept is: The atom as subject, relation and object for machine linking. The statement stays the claim; the triple is a reading of it and may be coarser. Subject and object are ontology terms or mechanism entities of this card.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.core.atoms[].triple.value.qualifiers[].value`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `atoms` is optional → `[]` (each supplied array item) → `triple` is optional → `value` is required → `qualifiers` is optional → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0`, at `added.layers.core.atoms[]`, refuse [has `added.layers.core.atoms[].triple`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-b8a3546d0276ddf6"></a>

## Field `record:layers.core.atoms[].triple.value.relation/id`

Meaning: Identifier of the record described here; its namespace and representation distinguish it from a display label. The containing concept is: The atom as subject, relation and object for machine linking. The statement stays the claim; the triple is a reading of it and may be coarser. Subject and object are ontology terms or mechanism entities of this card.

Representation: Use Form 1.
- Form 1: type "string"; pattern `"^(?:RO:[0-9]{7}|biolink:[a-z][a-z0-9_]*)(?![\\s\\S])"`.

Applicability: For `added.layers.core.atoms[].triple.value.relation.id`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `atoms` is optional → `[]` (each supplied array item) → `triple` is optional → `value` is required → `relation` is required.
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0`, at `added.layers.core.atoms[]`, refuse [has `added.layers.core.atoms[].triple`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-3ccacc5b5e4b408e"></a>

## Field `record:layers.core.atoms[].triple.value.relation/label`

Meaning: Human-readable designation of the entity or unavailable record; it does not replace its identifier. The containing concept is: The atom as subject, relation and object for machine linking. The statement stays the claim; the triple is a reading of it and may be coarser. Subject and object are ontology terms or mechanism entities of this card.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.core.atoms[].triple.value.relation.label`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `atoms` is optional → `[]` (each supplied array item) → `triple` is optional → `value` is required → `relation` is required.
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0`, at `added.layers.core.atoms[]`, refuse [has `added.layers.core.atoms[].triple`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-0ae8eb3c1d009915"></a>

## Field `record:layers.core.atoms[].triple.value.subject/entity_ref`

Meaning: Card-local identity of the entity used in this triple slot. The containing concept is: The atom as subject, relation and object for machine linking. The statement stays the claim; the triple is a reading of it and may be coarser. Subject and object are ontology terms or mechanism entities of this card.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.core.atoms[].triple.value.subject.entity_ref`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `atoms` is optional → `[]` (each supplied array item) → `triple` is optional → `value` is required → `subject` is required.
- Requiredness: `entity_ref` is required in its containing object in formats `1.1–1.4` in oneOf option 2 at `added.layers.core.atoms[].triple.value.subject`, which has `added.layers.core.atoms[].triple.value.subject.entity_ref` and has JSON type `"object"`.
- Prohibitions: In formats `1.0`, at `added.layers.core.atoms[]`, refuse [has `added.layers.core.atoms[].triple`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-bea0eba7706f6669"></a>

## Field `record:layers.core.atoms[].triple.value.subject/id`

Meaning: Identifier of the record described here; its namespace and representation distinguish it from a display label. The containing concept is: The atom as subject, relation and object for machine linking. The statement stays the claim; the triple is a reading of it and may be coarser. Subject and object are ontology terms or mechanism entities of this card.

Representation: Use Form 1.
- Form 1: type "string"; pattern `"^[A-Za-z][A-Za-z0-9._-]*:[^\\s:][^\\s]*(?![\\s\\S])"`.

Applicability: For `added.layers.core.atoms[].triple.value.subject.id`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `atoms` is optional → `[]` (each supplied array item) → `triple` is optional → `value` is required → `subject` is required.
- Requiredness: `id` is required in its containing object in formats `1.1–1.4` in oneOf option 1 at `added.layers.core.atoms[].triple.value.subject`, which has `added.layers.core.atoms[].triple.value.subject.id`, `added.layers.core.atoms[].triple.value.subject.label` and has JSON type `"object"`.
- Prohibitions: In formats `1.0`, at `added.layers.core.atoms[]`, refuse [has `added.layers.core.atoms[].triple`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-e6bbafcb38aa6cab"></a>

## Field `record:layers.core.atoms[].triple.value.subject/label`

Meaning: Human-readable designation of the entity or unavailable record; it does not replace its identifier. The containing concept is: The atom as subject, relation and object for machine linking. The statement stays the claim; the triple is a reading of it and may be coarser. Subject and object are ontology terms or mechanism entities of this card.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.core.atoms[].triple.value.subject.label`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `atoms` is optional → `[]` (each supplied array item) → `triple` is optional → `value` is required → `subject` is required.
- Requiredness: `label` is required in its containing object in formats `1.1–1.4` in oneOf option 1 at `added.layers.core.atoms[].triple.value.subject`, which has `added.layers.core.atoms[].triple.value.subject.id`, `added.layers.core.atoms[].triple.value.subject.label` and has JSON type `"object"`.
- Prohibitions: In formats `1.0`, at `added.layers.core.atoms[]`, refuse [has `added.layers.core.atoms[].triple`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-387b1fa81879a22e"></a>

## Field `record:layers.core.atoms[].triple.value/object`

Meaning: Object slot of the typed claim triple, as an external identifier or an entity of the card. The containing concept is: The atom as subject, relation and object for machine linking. The statement stays the claim; the triple is a reading of it and may be coarser. Subject and object are ontology terms or mechanism entities of this card.

Representation: Use Form 1.
- Form 1: oneOf [Form 2, Form 3].
- Form 2: type "object"; members `id`, `label`; required `id`, `label`; additional properties forbidden.
- Form 3: type "object"; members `entity_ref`; required `entity_ref`; additional properties forbidden.

Applicability: For `added.layers.core.atoms[].triple.value.object`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `atoms` is optional → `[]` (each supplied array item) → `triple` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0`, at `added.layers.core.atoms[]`, refuse [has `added.layers.core.atoms[].triple`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-44e2c2349fcf937d"></a>

## Field `record:layers.core.atoms[].triple.value/relation`

Meaning: Predicate relating the subject and object of an atom triple; it is not a detached edge between cards. The containing concept is: The atom as subject, relation and object for machine linking. The statement stays the claim; the triple is a reading of it and may be coarser. Subject and object are ontology terms or mechanism entities of this card.

Representation: Use Form 1.
- Form 1: type "object"; members `id`, `label`; required `id`, `label`; additional properties forbidden.

Applicability: For `added.layers.core.atoms[].triple.value.relation`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `atoms` is optional → `[]` (each supplied array item) → `triple` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0`, at `added.layers.core.atoms[]`, refuse [has `added.layers.core.atoms[].triple`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-0c7149441aa9f266"></a>

## Field `record:layers.core.atoms[].triple.value/subject`

Meaning: Subject slot of the typed atom triple, bound to an external identifier or a card entity. The containing concept is: The atom as subject, relation and object for machine linking. The statement stays the claim; the triple is a reading of it and may be coarser. Subject and object are ontology terms or mechanism entities of this card.

Representation: Use Form 1.
- Form 1: oneOf [Form 2, Form 3].
- Form 2: type "object"; members `id`, `label`; required `id`, `label`; additional properties forbidden.
- Form 3: type "object"; members `entity_ref`; required `entity_ref`; additional properties forbidden.

Applicability: For `added.layers.core.atoms[].triple.value.subject`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `atoms` is optional → `[]` (each supplied array item) → `triple` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0`, at `added.layers.core.atoms[]`, refuse [has `added.layers.core.atoms[].triple`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-6cc5a0bbfd193987"></a>

## Field `record:layers.core.atoms[]/claim_type`

Meaning: Kind of claim made by this atom, using the declared closed vocabulary and its other-note rule.

Representation: Use Form 1.
- Form 1: enum ["existence","distribution","association","causal_effect","mechanism","functional_attribution","evolutionary_explanation","development","constitution","quantitative_law","model_sufficiency","historical_reconstruction","other"].
- use [source object](serialized-types.md#contract-b9c33d63c459e0ca) with value Form 1.

Applicability: For `added.layers.core.atoms[].claim_type`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `atoms` is optional → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.core.atoms[].claim_type`, refuse [has `added.layers.core.atoms[].claim_type.note`] when it is false that [if `added.layers.core.atoms[].claim_type.value` is present, it equals `"other"`].

<a id="contract-36bad89b42c0d94c"></a>

## Field `record:layers.core.atoms[]/modality`

Meaning: Modal force of this atom, such as an asserted or tentative statement, in the declared vocabulary.

Representation: Use Form 1.
- Form 1: enum ["speculative","proposed","likely","claimed_shown"].
- use [source object](serialized-types.md#contract-fedc4f02b2eebe58) with value Form 1.

Applicability: For `added.layers.core.atoms[].modality`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `atoms` is optional → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-0fff25f40d4032de"></a>

## Field `record:layers.core.atoms[]/role`

Meaning: Contribution or claim-atom role assigned in the vocabulary of this record.

Representation: Use Form 1.
- Form 1: enum ["core","auxiliary","consequence","background_established"].
- use [source object](serialized-types.md#contract-f0cc6fb5733b2627) with value Form 1.

Applicability: For `added.layers.core.atoms[].role`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `atoms` is optional → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-a0d99d2ce0f21f01"></a>

## Field `record:layers.core.base_rate.value/as_of`

Meaning: Date at which the recorded knowledge, search or frequency statement applies. The containing concept is: Source-grounded rate in an explicit reference class, with denominator and source horizon preserving its stated precision.

Representation: Use Form 1.
- Form 1: oneOf [Form 2, Form 3].
- Form 2: type "string"; format `"date"`; pattern `"^\\d{4}-\\d{2}-\\d{2}(?![\\s\\S])"`.
- Form 3: type "string"; format `"date-time"`; pattern `"^\\d{4}-\\d{2}-\\d{2}[Tt]"`.

Applicability: For `added.layers.core.base_rate.value.as_of`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `base_rate` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.core.base_rate.value.as_of`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `base_rate` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-97db994c15557203"></a>

## Field `record:layers.core.base_rate.value/denominator`

Meaning: Population, exposure or other denominator to which the reported rate applies. The containing concept is: Source-grounded rate in an explicit reference class, with denominator and source horizon preserving its stated precision.

Representation: Use Form 1.
- Form 1: type "integer"; minimum `1`.

Applicability: For `added.layers.core.base_rate.value.denominator`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `base_rate` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.core.base_rate.value.denominator`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `base_rate` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-fcdfd8f0349ef0ab"></a>

## Field `record:layers.core.base_rate.value/rate`

Meaning: Reported base rate in the stated reference class and denominator. The containing concept is: Source-grounded rate in an explicit reference class, with denominator and source horizon preserving its stated precision.

Representation: Use Form 1.
- Form 1: type "number"; maximum `1`; minimum `0`.

Applicability: For `added.layers.core.base_rate.value.rate`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `base_rate` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.core.base_rate.value.rate`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `base_rate` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-32226429b6ffa912"></a>

## Field `record:layers.core.base_rate.value/reference_class`

Meaning: Population or class of comparable cases to which the stated base rate applies. The containing concept is: Source-grounded rate in an explicit reference class, with denominator and source horizon preserving its stated precision.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.core.base_rate.value.reference_class`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `base_rate` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.core.base_rate.value.reference_class`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `base_rate` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-73027f60052a20c3"></a>

## Field `record:layers.core.base_rate.value/source`

Meaning: Source record or citation from which the containing record obtains its information. The containing concept is: Source-grounded rate in an explicit reference class, with denominator and source horizon preserving its stated precision.

Representation: Use Form 1.
- Form 1: the [$defs/extended:reference](serialized-types.md#contract-2334c7b022574eac) representation.

Applicability: For `added.layers.core.base_rate.value.source`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `base_rate` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.core.base_rate.value.source`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `base_rate` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-50cfa1c45cc7be4a"></a>

## Field `record:layers.core.explains.value[]/atom_refs`

Meaning: Card-local identifiers of the claim atoms to which this record is attributed.

Representation: Use Form 1.
- Form 1: type "array"; items Form 2; minItems `1`; uniqueItems `true`.
- Form 2: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.core.explains.value[].atom_refs`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `explains` is optional → `value` is required in formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`] OR formats `1.0–1.4` in oneOf option 1 at `added.layers.core.explains`, which matches the referenced form `#/$defs/added%3Acore.explains%5B%5D` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.explains`, which matches the referenced form `#/$defs/added%3Acore.explains%5B%5D%3Achildren` → `[]` (each supplied array item).
- Requiredness: `atom_refs` is required in its containing object in formats `1.0–1.4` in oneOf option 1 at `added.layers.core.explains`, which matches the referenced form `#/$defs/added%3Acore.explains%5B%5D`; in anyOf option 1 at `added.layers.core.explains.value[]`, which has `added.layers.core.explains.value[].atom_refs` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.explains`, which matches the referenced form `#/$defs/added%3Acore.explains%5B%5D%3Achildren`; in anyOf option 1 at `added.layers.core.explains.value[]`, which has `added.layers.core.explains.value[].atom_refs` OR formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`]; in anyOf option 1 at `added.layers.core.explains.value[]`, which has `added.layers.core.explains.value[].atom_refs`.
- Prohibitions: None additional at this path.
For `author.layers.core.explains.value[].atom_refs`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `explains` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: `atom_refs` is required in its containing object in formats `1.0–1.4` in anyOf option 1 at `author.layers.core.explains.value[]`, which has `author.layers.core.explains.value[].atom_refs`.
- Prohibitions: None additional at this path.

<a id="contract-f9e63d13c448b304"></a>

## Field `record:layers.core.explains.value[]/id`

Meaning: Identifier of the record described here; its namespace and representation distinguish it from a display label.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.core.explains.value[].id`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `explains` is optional → `value` is required in formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`] OR formats `1.0–1.4` in oneOf option 1 at `added.layers.core.explains`, which matches the referenced form `#/$defs/added%3Acore.explains%5B%5D` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.explains`, which matches the referenced form `#/$defs/added%3Acore.explains%5B%5D%3Achildren` → `[]` (each supplied array item).
- Requiredness: `id` is required in its containing object in formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`] OR formats `1.0–1.4` in oneOf option 1 at `added.layers.core.explains`, which matches the referenced form `#/$defs/added%3Acore.explains%5B%5D` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.explains`, which matches the referenced form `#/$defs/added%3Acore.explains%5B%5D%3Achildren`.
- Prohibitions: None additional at this path.
For `author.layers.core.explains.value[].id`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `explains` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-e9dac24311b3ef54"></a>

## Field `record:layers.core.explains.value[]/mode`

Meaning: Way in which the hypothesis explains the observation under the listed explanatory modes.

Representation: Use Form 1.
- Form 1: enum ["direct","consequence"].

Applicability: For `added.layers.core.explains.value[].mode`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `explains` is optional → `value` is required in formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`] OR formats `1.0–1.4` in oneOf option 1 at `added.layers.core.explains`, which matches the referenced form `#/$defs/added%3Acore.explains%5B%5D` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.explains`, which matches the referenced form `#/$defs/added%3Acore.explains%5B%5D%3Achildren` → `[]` (each supplied array item).
- Requiredness: `mode` is required in its containing object in formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`] OR formats `1.0–1.4` in oneOf option 1 at `added.layers.core.explains`, which matches the referenced form `#/$defs/added%3Acore.explains%5B%5D` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.explains`, which matches the referenced form `#/$defs/added%3Acore.explains%5B%5D%3Achildren`.
- Prohibitions: None additional at this path.
For `author.layers.core.explains.value[].mode`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `explains` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-c02d206a9c33f0f4"></a>

## Field `record:layers.core.explains.value[]/observation`

Meaning: Observation that the hypothesis is offered to explain.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.core.explains.value[].observation`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `explains` is optional → `value` is required in formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`] OR formats `1.0–1.4` in oneOf option 1 at `added.layers.core.explains`, which matches the referenced form `#/$defs/added%3Acore.explains%5B%5D` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.explains`, which matches the referenced form `#/$defs/added%3Acore.explains%5B%5D%3Achildren` → `[]` (each supplied array item).
- Requiredness: `observation` is required in its containing object in formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`] OR formats `1.0–1.4` in oneOf option 1 at `added.layers.core.explains`, which matches the referenced form `#/$defs/added%3Acore.explains%5B%5D` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.explains`, which matches the referenced form `#/$defs/added%3Acore.explains%5B%5D%3Achildren`.
- Prohibitions: None additional at this path.
For `author.layers.core.explains.value[].observation`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `explains` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-d4a5d8df21ec07f6"></a>

## Field `record:layers.core.explains.value[]/prediction_refs`

Meaning: Card-local identifiers of the predictions through which the observation is explained.

Representation: Use Form 1.
- Form 1: type "array"; items Form 2; minItems `1`; uniqueItems `true`.
- Form 2: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.core.explains.value[].prediction_refs`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `explains` is optional → `value` is required in formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`] OR formats `1.0–1.4` in oneOf option 1 at `added.layers.core.explains`, which matches the referenced form `#/$defs/added%3Acore.explains%5B%5D` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.explains`, which matches the referenced form `#/$defs/added%3Acore.explains%5B%5D%3Achildren` → `[]` (each supplied array item).
- Requiredness: `prediction_refs` is required in its containing object in formats `1.0–1.4` in oneOf option 1 at `added.layers.core.explains`, which matches the referenced form `#/$defs/added%3Acore.explains%5B%5D`; in anyOf option 2 at `added.layers.core.explains.value[]`, which has `added.layers.core.explains.value[].prediction_refs` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.explains`, which matches the referenced form `#/$defs/added%3Acore.explains%5B%5D%3Achildren`; in anyOf option 2 at `added.layers.core.explains.value[]`, which has `added.layers.core.explains.value[].prediction_refs` OR formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`]; in anyOf option 2 at `added.layers.core.explains.value[]`, which has `added.layers.core.explains.value[].prediction_refs`.
- Prohibitions: None additional at this path.
For `author.layers.core.explains.value[].prediction_refs`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `explains` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: `prediction_refs` is required in its containing object in formats `1.0–1.4` in anyOf option 2 at `author.layers.core.explains.value[]`, which has `author.layers.core.explains.value[].prediction_refs`.
- Prohibitions: None additional at this path.

<a id="contract-5caf4c5c6b1b832c"></a>

## Field `record:layers.core.explains.value[]/rival_ref`

Meaning: Reference to the rival claim under which the observation is also explained.

Representation: Use Form 1.
- Form 1: the [$defs/reference](serialized-types.md#contract-fcabd8185281480c) representation.

Applicability: For `added.layers.core.explains.value[].rival_ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `explains` is optional → `value` is required in formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`] OR formats `1.0–1.4` in oneOf option 1 at `added.layers.core.explains`, which matches the referenced form `#/$defs/added%3Acore.explains%5B%5D` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.explains`, which matches the referenced form `#/$defs/added%3Acore.explains%5B%5D%3Achildren` → `[]` (each supplied array item).
- Requiredness: `rival_ref` is required in its containing object in formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`]; when [if `added.layers.core.explains.value[].status` is present, it equals `"explained_by_rival"`] OR formats `1.0–1.4` when [if `added.layers.core.explains.value[].status` is present, it equals `"explained_by_rival"`]; in oneOf option 1 at `added.layers.core.explains`, which matches the referenced form `#/$defs/added%3Acore.explains%5B%5D` OR formats `1.0–1.4` when [if `added.layers.core.explains.value[].status` is present, it equals `"explained_by_rival"`]; in oneOf option 2 at `added.layers.core.explains`, which matches the referenced form `#/$defs/added%3Acore.explains%5B%5D%3Achildren`.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.core.explains.value[]`, refuse [has `added.layers.core.explains.value[].rival_ref`] when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`]; when it is false that [if `added.layers.core.explains.value[].status` is present, it equals `"explained_by_rival"`]; In formats `1.0–1.4`, at `added.layers.core.explains.value[]`, refuse [has `added.layers.core.explains.value[].rival_ref`] when it is false that [if `added.layers.core.explains.value[].status` is present, it equals `"explained_by_rival"`]; in oneOf option 1 at `added.layers.core.explains`, which matches the referenced form `#/$defs/added%3Acore.explains%5B%5D`; In formats `1.0–1.4`, at `added.layers.core.explains.value[]`, refuse [has `added.layers.core.explains.value[].rival_ref`] when it is false that [if `added.layers.core.explains.value[].status` is present, it equals `"explained_by_rival"`]; in oneOf option 2 at `added.layers.core.explains`, which matches the referenced form `#/$defs/added%3Acore.explains%5B%5D%3Achildren`.
For `author.layers.core.explains.value[].rival_ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `explains` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: `rival_ref` is required in its containing object in formats `1.0–1.4` when [if `author.layers.core.explains.value[].status` is present, it equals `"explained_by_rival"`].
- Prohibitions: In formats `1.0–1.4`, at `author.layers.core.explains.value[]`, refuse [has `author.layers.core.explains.value[].rival_ref`] when it is false that [if `author.layers.core.explains.value[].status` is present, it equals `"explained_by_rival"`].

<a id="contract-a17df3751ac21f4b"></a>

## Field `record:layers.core.explains.value[]/status`

Meaning: State of the activity, assessment or test described by this containing record, using its listed closed vocabulary.

Representation: Use Form 1.
- Form 1: enum ["unexplained","contested","explained_by_rival","explained"].

Applicability: For `added.layers.core.explains.value[].status`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `explains` is optional → `value` is required in formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`] OR formats `1.0–1.4` in oneOf option 1 at `added.layers.core.explains`, which matches the referenced form `#/$defs/added%3Acore.explains%5B%5D` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.explains`, which matches the referenced form `#/$defs/added%3Acore.explains%5B%5D%3Achildren` → `[]` (each supplied array item).
- Requiredness: `status` is required in its containing object in formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`] OR formats `1.0–1.4` in oneOf option 1 at `added.layers.core.explains`, which matches the referenced form `#/$defs/added%3Acore.explains%5B%5D` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.explains`, which matches the referenced form `#/$defs/added%3Acore.explains%5B%5D%3Achildren`.
- Prohibitions: None additional at this path.
For `author.layers.core.explains.value[].status`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `explains` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-1de65e815cf8f8d8"></a>

## Field `record:layers.core.first_proposed.value/basis`

Meaning: Basis for the first-proposal date: a source statement, a documented search result or unknown.

Representation: Use Form 1.
- Form 1: enum ["author_statement","bounded_search"].

Applicability: For `added.layers.core.first_proposed.value.basis`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `first_proposed` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.core.first_proposed.value.basis`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `first_proposed` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-97c97a1c48656914"></a>

## Field `record:layers.core.first_proposed.value/date`

Meaning: Calendar date recorded for the event, retaining the stated precision. The containing concept is: When the idea was first proposed: a date at the stated precision, the record that shows it, and whether the date comes from the author's statement or from a bounded search. A bounded search names its search scope.

Representation: Use Form 1.
- Form 1: type "string"; pattern `"^[0-9]{4}(?:-(?:0[1-9]|1[0-2])(?:-(?:0[1-9]|[12][0-9]|3[01]))?)?(?![\\s\\S])"`.

Applicability: For `added.layers.core.first_proposed.value.date`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `first_proposed` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.core.first_proposed.value.date`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `first_proposed` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-bba7b62366c02b43"></a>

## Field `record:layers.core.first_proposed.value/precision`

Meaning: Precision of the recorded first-proposal date, including an explicit unknown state. The containing concept is: When the idea was first proposed: a date at the stated precision, the record that shows it, and whether the date comes from the author's statement or from a bounded search. A bounded search names its search scope.

Representation: Use Form 1.
- Form 1: enum ["year","month","day"].

Applicability: For `added.layers.core.first_proposed.value.precision`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `first_proposed` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.core.first_proposed.value.precision`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `first_proposed` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-db62998a7992e8d6"></a>

## Field `record:layers.core.first_proposed.value/search_scope_ref`

Meaning: Reference to the retained search-scope record behind the novelty or first-proposal assessment. The containing concept is: When the idea was first proposed: a date at the stated precision, the record that shows it, and whether the date comes from the author's statement or from a bounded search. A bounded search names its search scope.

Representation: Use Form 1.
- Form 1: the [$defs/artifact_ref](serialized-types.md#contract-fcb6148ec97a0857) representation.

Applicability: For `added.layers.core.first_proposed.value.search_scope_ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `first_proposed` is optional → `value` is required.
- Requiredness: `search_scope_ref` is required in its containing object in formats `1.0–1.4` when [if `added.layers.core.first_proposed.value.basis` is present, it equals `"bounded_search"`].
- Prohibitions: None additional at this path.
For `author.layers.core.first_proposed.value.search_scope_ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `first_proposed` is optional → `value` is required.
- Requiredness: `search_scope_ref` is required in its containing object in formats `1.0–1.4` when [if `author.layers.core.first_proposed.value.basis` is present, it equals `"bounded_search"`].
- Prohibitions: None additional at this path.

<a id="contract-42ab80c5b940f54a"></a>

## Field `record:layers.core.first_proposed.value/source_ref`

Meaning: Typed reference to the retained source, or an explicitly unavailable source record. The containing concept is: When the idea was first proposed: a date at the stated precision, the record that shows it, and whether the date comes from the author's statement or from a bounded search. A bounded search names its search scope.

Representation: Use Form 1.
- Form 1: the [$defs/reference](serialized-types.md#contract-fcabd8185281480c) representation.

Applicability: For `added.layers.core.first_proposed.value.source_ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `first_proposed` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.core.first_proposed.value.source_ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `first_proposed` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-8396be8bf9670e83"></a>

## Field `record:layers.core.novelty_assessment.value/as_of`

Meaning: Date at which the recorded knowledge, search or frequency statement applies. The containing concept is: Bounded, source-grounded assessment of new and shared content with retained search or review evidence.

Representation: Use Form 1.
- Form 1: type "string"; format `"date-time"`.

Applicability: For `added.layers.core.novelty_assessment.value.as_of`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `novelty_assessment` is optional → `value` is required.
- Requiredness: `as_of` is required in its containing object in formats `1.0–1.4` when [has `added.layers.core.novelty_assessment.value.status` and if `added.layers.core.novelty_assessment.value.status` is present, it equals `"bounded_search"`] OR formats `1.0–1.4` when [has `added.layers.core.novelty_assessment.value.status` and if `added.layers.core.novelty_assessment.value.status` is present, it equals `"known_result"`].
- Prohibitions: None additional at this path.
For `author.layers.core.novelty_assessment.value.as_of`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `novelty_assessment` is optional → `value` is required.
- Requiredness: `as_of` is required in its containing object in formats `1.0–1.4` when [has `author.layers.core.novelty_assessment.value.status` and if `author.layers.core.novelty_assessment.value.status` is present, it equals `"bounded_search"`] OR formats `1.0–1.4` when [has `author.layers.core.novelty_assessment.value.status` and if `author.layers.core.novelty_assessment.value.status` is present, it equals `"known_result"`].
- Prohibitions: None additional at this path.

<a id="contract-2eea80c890aac56f"></a>

## Field `record:layers.core.novelty_assessment.value/new_content`

Meaning: What the proposition adds beyond the already known claims named in its novelty assessment. The containing concept is: Bounded, source-grounded assessment of new and shared content with retained search or review evidence.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.core.novelty_assessment.value.new_content`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `novelty_assessment` is optional → `value` is required.
- Requiredness: `new_content` is required in its containing object in formats `1.0–1.4` when it is false that [has `added.layers.core.novelty_assessment.value.status` and if `added.layers.core.novelty_assessment.value.status` is present, it equals `"known_result"`].
- Prohibitions: In formats `1.0–1.4`, at `added.layers.core.novelty_assessment.value`, refuse [has `added.layers.core.novelty_assessment.value.new_content`] when [has `added.layers.core.novelty_assessment.value.status` and if `added.layers.core.novelty_assessment.value.status` is present, it equals `"known_result"`].
For `author.layers.core.novelty_assessment.value.new_content`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `novelty_assessment` is optional → `value` is required.
- Requiredness: `new_content` is required in its containing object in formats `1.0–1.4` when it is false that [has `author.layers.core.novelty_assessment.value.status` and if `author.layers.core.novelty_assessment.value.status` is present, it equals `"known_result"`].
- Prohibitions: In formats `1.0–1.4`, at `author.layers.core.novelty_assessment.value`, refuse [has `author.layers.core.novelty_assessment.value.new_content`] when [has `author.layers.core.novelty_assessment.value.status` and if `author.layers.core.novelty_assessment.value.status` is present, it equals `"known_result"`].

<a id="contract-8c48dd7ba08f2e97"></a>

## Field `record:layers.core.novelty_assessment.value/prior_claim_refs`

Meaning: References to the already published claims on which a not_new assessment rests.

Representation: Use Form 1.
- Form 1: minItems `1`.

Applicability: For `added.layers.core.novelty_assessment.value.prior_claim_refs`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `novelty_assessment` is optional → `value` is required.
- Requiredness: `prior_claim_refs` is required in its containing object in formats `1.0–1.4` when [has `added.layers.core.novelty_assessment.value.status` and if `added.layers.core.novelty_assessment.value.status` is present, it equals `"known_result"`].
- Prohibitions: None additional at this path.
For `author.layers.core.novelty_assessment.value.prior_claim_refs`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `novelty_assessment` is optional → `value` is required.
- Requiredness: `prior_claim_refs` is required in its containing object in formats `1.0–1.4` when [has `author.layers.core.novelty_assessment.value.status` and if `author.layers.core.novelty_assessment.value.status` is present, it equals `"known_result"`].
- Prohibitions: None additional at this path.

<a id="contract-a479aeafe8e94b85"></a>

## Field `record:layers.core.novelty_assessment.value/review_ref`

Meaning: Reference to the review supporting the novelty assessment. The containing concept is: Bounded, source-grounded assessment of new and shared content with retained search or review evidence.

Representation: Use Form 1.
- Form 1: the [$defs/artifact_ref](serialized-types.md#contract-fcb6148ec97a0857) representation.

Applicability: For `added.layers.core.novelty_assessment.value.review_ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `novelty_assessment` is optional → `value` is required.
- Requiredness: `review_ref` is required in its containing object in formats `1.0–1.4` when [has `added.layers.core.novelty_assessment.value.status` and if `added.layers.core.novelty_assessment.value.status` is present, it equals `"expert_review"`].
- Prohibitions: None additional at this path.
For `author.layers.core.novelty_assessment.value.review_ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `novelty_assessment` is optional → `value` is required.
- Requiredness: `review_ref` is required in its containing object in formats `1.0–1.4` when [has `author.layers.core.novelty_assessment.value.status` and if `author.layers.core.novelty_assessment.value.status` is present, it equals `"expert_review"`].
- Prohibitions: None additional at this path.

<a id="contract-93ffd5e25f8aeb91"></a>

## Field `record:layers.core.novelty_assessment.value/search_scope_ref`

Meaning: Reference to the retained search-scope record behind the novelty or first-proposal assessment. The containing concept is: Bounded, source-grounded assessment of new and shared content with retained search or review evidence.

Representation: Use Form 1.
- Form 1: the [$defs/artifact_ref](serialized-types.md#contract-fcb6148ec97a0857) representation.

Applicability: For `added.layers.core.novelty_assessment.value.search_scope_ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `novelty_assessment` is optional → `value` is required.
- Requiredness: `search_scope_ref` is required in its containing object in formats `1.0–1.4` when [has `added.layers.core.novelty_assessment.value.status` and if `added.layers.core.novelty_assessment.value.status` is present, it equals `"bounded_search"`] OR formats `1.0–1.4` when [has `added.layers.core.novelty_assessment.value.status` and if `added.layers.core.novelty_assessment.value.status` is present, it equals `"known_result"`].
- Prohibitions: None additional at this path.
For `author.layers.core.novelty_assessment.value.search_scope_ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `novelty_assessment` is optional → `value` is required.
- Requiredness: `search_scope_ref` is required in its containing object in formats `1.0–1.4` when [has `author.layers.core.novelty_assessment.value.status` and if `author.layers.core.novelty_assessment.value.status` is present, it equals `"bounded_search"`] OR formats `1.0–1.4` when [has `author.layers.core.novelty_assessment.value.status` and if `author.layers.core.novelty_assessment.value.status` is present, it equals `"known_result"`].
- Prohibitions: None additional at this path.

<a id="contract-25ac906c77cd8175"></a>

## Field `record:layers.core.novelty_assessment.value/status`

Meaning: Declared novelty state relative to the retained search and prior published claims; missing search coverage is not proof of novelty.

Representation: Use Form 1.
- Form 1: enum ["claimed","bounded_search","expert_review","known_result"].

Applicability: For `added.layers.core.novelty_assessment.value.status`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `novelty_assessment` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.core.novelty_assessment.value.status`, refuse [equals `"claimed"`] without an additional condition; In formats `1.0`, at `added.layers.core.novelty_assessment.value.status`, refuse [equals `"known_result"`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].
For `author.layers.core.novelty_assessment.value.status`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `novelty_assessment` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0`, at `author.layers.core.novelty_assessment.value.status`, refuse [equals `"known_result"`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-7cc1126298940be6"></a>

## Field `record:layers.core.opens.value[]/atom_refs`

Meaning: Card-local identifiers of the claim atoms to which this record is attributed.

Representation: Use Form 1.
- Form 1: type "array"; items Form 2; minItems `1`; uniqueItems `true`.
- Form 2: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.core.opens.value[].atom_refs`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `opens` is optional → `value` is required in formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`] OR formats `1.0–1.4` in oneOf option 1 at `added.layers.core.opens`, which matches the referenced form `#/$defs/added%3Acore.opens%5B%5D` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.opens`, which matches the referenced form `#/$defs/added%3Acore.opens%5B%5D%3Achildren` → `[]` (each supplied array item).
- Requiredness: `atom_refs` is required in its containing object in formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`] OR formats `1.0–1.4` in oneOf option 1 at `added.layers.core.opens`, which matches the referenced form `#/$defs/added%3Acore.opens%5B%5D` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.opens`, which matches the referenced form `#/$defs/added%3Acore.opens%5B%5D%3Achildren`.
- Prohibitions: None additional at this path.
For `author.layers.core.opens.value[].atom_refs`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `opens` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-f06dbd973acd368a"></a>

## Field `record:layers.core.opens.value[]/id`

Meaning: Identifier of the record described here; its namespace and representation distinguish it from a display label.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.core.opens.value[].id`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `opens` is optional → `value` is required in formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`] OR formats `1.0–1.4` in oneOf option 1 at `added.layers.core.opens`, which matches the referenced form `#/$defs/added%3Acore.opens%5B%5D` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.opens`, which matches the referenced form `#/$defs/added%3Acore.opens%5B%5D%3Achildren` → `[]` (each supplied array item).
- Requiredness: `id` is required in its containing object in formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`] OR formats `1.0–1.4` in oneOf option 1 at `added.layers.core.opens`, which matches the referenced form `#/$defs/added%3Acore.opens%5B%5D` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.opens`, which matches the referenced form `#/$defs/added%3Acore.opens%5B%5D%3Achildren`.
- Prohibitions: None additional at this path.
For `author.layers.core.opens.value[].id`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `opens` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-42b63854adada601"></a>

## Field `record:layers.core.opens.value[]/new_question`

Meaning: Question made expressible or investigable by the hypothesis.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.core.opens.value[].new_question`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `opens` is optional → `value` is required in formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`] OR formats `1.0–1.4` in oneOf option 1 at `added.layers.core.opens`, which matches the referenced form `#/$defs/added%3Acore.opens%5B%5D` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.opens`, which matches the referenced form `#/$defs/added%3Acore.opens%5B%5D%3Achildren` → `[]` (each supplied array item).
- Requiredness: `new_question` is required in its containing object in formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`] OR formats `1.0–1.4` in oneOf option 1 at `added.layers.core.opens`, which matches the referenced form `#/$defs/added%3Acore.opens%5B%5D` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.opens`, which matches the referenced form `#/$defs/added%3Acore.opens%5B%5D%3Achildren`.
- Prohibitions: None additional at this path.
For `author.layers.core.opens.value[].new_question`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `opens` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-f5c7232d27dc9f33"></a>

## Field `record:layers.core.opens.value[]/why_not_askable_today`

Meaning: Why the new question cannot currently be asked or tested without what this hypothesis adds.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.core.opens.value[].why_not_askable_today`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `opens` is optional → `value` is required in formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`] OR formats `1.0–1.4` in oneOf option 1 at `added.layers.core.opens`, which matches the referenced form `#/$defs/added%3Acore.opens%5B%5D` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.opens`, which matches the referenced form `#/$defs/added%3Acore.opens%5B%5D%3Achildren` → `[]` (each supplied array item).
- Requiredness: `why_not_askable_today` is required in its containing object in formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`] OR formats `1.0–1.4` in oneOf option 1 at `added.layers.core.opens`, which matches the referenced form `#/$defs/added%3Acore.opens%5B%5D` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.opens`, which matches the referenced form `#/$defs/added%3Acore.opens%5B%5D%3Achildren`.
- Prohibitions: None additional at this path.
For `author.layers.core.opens.value[].why_not_askable_today`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `opens` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-3e26c990e9a5ed56"></a>

## Field `record:layers.core.potential_benefit.value/outcome`

Meaning: Beneficial outcome claimed for the hypothesis, in the source wording.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.core.potential_benefit.value.outcome`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `potential_benefit` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.core.potential_benefit.value.outcome`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `potential_benefit` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-0cf9bf826755d51a"></a>

## Field `record:layers.core.reinterprets.value[]/atom_refs`

Meaning: Card-local identifiers of the claim atoms to which this record is attributed.

Representation: Use Form 1.
- Form 1: type "array"; items Form 2; minItems `1`; uniqueItems `true`.
- Form 2: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.core.reinterprets.value[].atom_refs`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `reinterprets` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.core.reinterprets.value[].atom_refs`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `reinterprets` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-dbf1255ea6a93277"></a>

## Field `record:layers.core.reinterprets.value[]/current_interpretation`

Meaning: Interpretation currently given to the finding that the hypothesis proposes to reinterpret.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.core.reinterprets.value[].current_interpretation`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `reinterprets` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.core.reinterprets.value[].current_interpretation`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `reinterprets` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-f50325f5962aed4e"></a>

## Field `record:layers.core.reinterprets.value[]/finding`

Meaning: Existing finding for which the hypothesis proposes a different interpretation.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.core.reinterprets.value[].finding`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `reinterprets` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.core.reinterprets.value[].finding`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `reinterprets` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-aa407962a90828f0"></a>

## Field `record:layers.core.reinterprets.value[]/id`

Meaning: Identifier of the record described here; its namespace and representation distinguish it from a display label.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.core.reinterprets.value[].id`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `reinterprets` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.core.reinterprets.value[].id`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `reinterprets` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-86f0c7e6ca0419b3"></a>

## Field `record:layers.core.reinterprets.value[]/proposed_interpretation`

Meaning: Interpretation of the finding proposed by this hypothesis, separate from its current interpretation.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.core.reinterprets.value[].proposed_interpretation`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `reinterprets` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.core.reinterprets.value[].proposed_interpretation`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `reinterprets` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-b06b29d257c8534a"></a>

## Field `record:layers.core.testability.value.cheapest_test/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories. The containing concept is: Whether the claim can be tested in any system, in principle and in practice, with a justification and the cheapest known test. When a human study is the cheapest test, the test refers to profile.human_testability instead of restating it.

Representation: Use Form 1 or Form 2.
- Form 1: const "literal".
- Form 2: const "reference".

Applicability: For `added.layers.core.testability.value.cheapest_test.kind`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `testability` is optional → `value` is required → `cheapest_test` is optional.
- Requiredness: `kind` is required in its containing object in formats `1.0–1.4` in oneOf option 2 at `added.layers.core.testability.value.cheapest_test`, which has `added.layers.core.testability.value.cheapest_test.kind`, `added.layers.core.testability.value.cheapest_test.ref` and has JSON type `"object"` and selects `added.layers.core.testability.value.cheapest_test.kind` that equals `"reference"` OR formats `1.0–1.4` in oneOf option 1 at `added.layers.core.testability.value.cheapest_test`, which has `added.layers.core.testability.value.cheapest_test.kind`, `added.layers.core.testability.value.cheapest_test.text` and has JSON type `"object"` and selects `added.layers.core.testability.value.cheapest_test.kind` that equals `"literal"`.
- Prohibitions: None additional at this path.
For `author.layers.core.testability.value.cheapest_test.kind`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `testability` is optional → `value` is required → `cheapest_test` is optional.
- Requiredness: `kind` is required in its containing object in formats `1.0–1.4` in oneOf option 2 at `author.layers.core.testability.value.cheapest_test`, which has `author.layers.core.testability.value.cheapest_test.kind`, `author.layers.core.testability.value.cheapest_test.ref` and has JSON type `"object"` and selects `author.layers.core.testability.value.cheapest_test.kind` that equals `"reference"` OR formats `1.0–1.4` in oneOf option 1 at `author.layers.core.testability.value.cheapest_test`, which has `author.layers.core.testability.value.cheapest_test.kind`, `author.layers.core.testability.value.cheapest_test.text` and has JSON type `"object"` and selects `author.layers.core.testability.value.cheapest_test.kind` that equals `"literal"`.
- Prohibitions: None additional at this path.

<a id="contract-cf93377cdf8957cc"></a>

## Field `record:layers.core.testability.value.cheapest_test/ref`

Meaning: Typed reference to the alternative, dataset or other target selected by this record form. The containing concept is: Whether the claim can be tested in any system, in principle and in practice, with a justification and the cheapest known test. When a human study is the cheapest test, the test refers to profile.human_testability instead of restating it.

Representation: Use Form 1.
- Form 1: the [$defs/reference](serialized-types.md#contract-fcabd8185281480c) representation.

Applicability: For `added.layers.core.testability.value.cheapest_test.ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `testability` is optional → `value` is required → `cheapest_test` is optional.
- Requiredness: `ref` is required in its containing object in formats `1.0–1.4` in oneOf option 2 at `added.layers.core.testability.value.cheapest_test`, which has `added.layers.core.testability.value.cheapest_test.kind`, `added.layers.core.testability.value.cheapest_test.ref` and has JSON type `"object"` and selects `added.layers.core.testability.value.cheapest_test.kind` that equals `"reference"`.
- Prohibitions: None additional at this path.
For `author.layers.core.testability.value.cheapest_test.ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `testability` is optional → `value` is required → `cheapest_test` is optional.
- Requiredness: `ref` is required in its containing object in formats `1.0–1.4` in oneOf option 2 at `author.layers.core.testability.value.cheapest_test`, which has `author.layers.core.testability.value.cheapest_test.kind`, `author.layers.core.testability.value.cheapest_test.ref` and has JSON type `"object"` and selects `author.layers.core.testability.value.cheapest_test.kind` that equals `"reference"`.
- Prohibitions: None additional at this path.

<a id="contract-e6165e8fcca07961"></a>

## Field `record:layers.core.testability.value.cheapest_test/text`

Meaning: Literal claim or description selected by this record form, rather than a reference to another value. The containing concept is: Whether the claim can be tested in any system, in principle and in practice, with a justification and the cheapest known test. When a human study is the cheapest test, the test refers to profile.human_testability instead of restating it.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.core.testability.value.cheapest_test.text`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `testability` is optional → `value` is required → `cheapest_test` is optional.
- Requiredness: `text` is required in its containing object in formats `1.0–1.4` in oneOf option 1 at `added.layers.core.testability.value.cheapest_test`, which has `added.layers.core.testability.value.cheapest_test.kind`, `added.layers.core.testability.value.cheapest_test.text` and has JSON type `"object"` and selects `added.layers.core.testability.value.cheapest_test.kind` that equals `"literal"`.
- Prohibitions: None additional at this path.
For `author.layers.core.testability.value.cheapest_test.text`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `testability` is optional → `value` is required → `cheapest_test` is optional.
- Requiredness: `text` is required in its containing object in formats `1.0–1.4` in oneOf option 1 at `author.layers.core.testability.value.cheapest_test`, which has `author.layers.core.testability.value.cheapest_test.kind`, `author.layers.core.testability.value.cheapest_test.text` and has JSON type `"object"` and selects `author.layers.core.testability.value.cheapest_test.kind` that equals `"literal"`.
- Prohibitions: None additional at this path.

<a id="contract-b69613472a20006a"></a>

## Field `record:layers.core.testability.value/in_principle`

Meaning: Whether a test is possible in principle, as assessed in this record. The containing concept is: Whether the claim can be tested in any system, in principle and in practice, with a justification and the cheapest known test. When a human study is the cheapest test, the test refers to profile.human_testability instead of restating it.

Representation: Use Form 1.
- Form 1: enum ["testable","not_testable","unclear"].

Applicability: For `added.layers.core.testability.value.in_principle`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `testability` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.core.testability.value.in_principle`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `testability` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-11cf71a9f887cf1b"></a>

## Field `record:layers.core.testability.value/justification`

Meaning: Reason for the testability judgement, rather than a replacement for the proposed test. The containing concept is: Whether the claim can be tested in any system, in principle and in practice, with a justification and the cheapest known test. When a human study is the cheapest test, the test refers to profile.human_testability instead of restating it.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.core.testability.value.justification`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `testability` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.core.testability.value.justification`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `testability` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-8296628ecceba309"></a>

## Field `record:layers.core.uncertainties.value[]/id`

Meaning: Identifier of the record described here; its namespace and representation distinguish it from a display label.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.core.uncertainties.value[].id`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `uncertainties` is optional → `value` is required in formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`] OR formats `1.0–1.4` in oneOf option 1 at `added.layers.core.uncertainties`, which matches the referenced form `#/$defs/added%3Acore.uncertainties%5B%5D` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.uncertainties`, which matches the referenced form `#/$defs/added%3Acore.uncertainties%5B%5D%3Achildren` → `[]` (each supplied array item).
- Requiredness: `id` is required in its containing object in formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`] OR formats `1.0–1.4` in oneOf option 1 at `added.layers.core.uncertainties`, which matches the referenced form `#/$defs/added%3Acore.uncertainties%5B%5D` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.uncertainties`, which matches the referenced form `#/$defs/added%3Acore.uncertainties%5B%5D%3Achildren`.
- Prohibitions: None additional at this path.
For `author.layers.core.uncertainties.value[].id`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `uncertainties` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-af4ab4da3d626fa0"></a>

## Field `record:layers.core.uncertainties.value[]/question`

Meaning: Unresolved question represented by this uncertainty record.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.core.uncertainties.value[].question`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `core` is required → `uncertainties` is optional → `value` is required in formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`] OR formats `1.0–1.4` in oneOf option 1 at `added.layers.core.uncertainties`, which matches the referenced form `#/$defs/added%3Acore.uncertainties%5B%5D` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.uncertainties`, which matches the referenced form `#/$defs/added%3Acore.uncertainties%5B%5D%3Achildren` → `[]` (each supplied array item).
- Requiredness: `question` is required in its containing object in formats `1.0–1.4` when it is false that [has `standard_version`, `added` and if `added` is present, it has `added.by` and if `added.by` is present, it has `added.by.standard_release` and if `added.by.standard_release` is present, it has `added.by.standard_release.version` and if `added.by.standard_release.version` is present, it is one of `"1.4.2"` and if `standard_version` is present, it equals `"1.4"`] OR formats `1.0–1.4` in oneOf option 1 at `added.layers.core.uncertainties`, which matches the referenced form `#/$defs/added%3Acore.uncertainties%5B%5D` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.core.uncertainties`, which matches the referenced form `#/$defs/added%3Acore.uncertainties%5B%5D%3Achildren`.
- Prohibitions: None additional at this path.
For `author.layers.core.uncertainties.value[].question`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `core` is required → `uncertainties` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-a54292dc64152a93"></a>

## Field `record:layers.evidence.excluded[]/artifact`

Meaning: The retained artifact on which this record relies, identified in the representation stated below. The containing concept is: A record that was found for a target and not used as an evidence line, with the type of the mismatch, its quotation and where it stands; the counts stay in selection_record.

Representation: Use Form 1.
- Form 1: the [$defs/Logical:EvidenceArtifact](serialized-types.md#contract-dbb3ec5718ebc2f5) representation.

Applicability: For `added.layers.evidence.excluded[].artifact`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `excluded` is optional → `[]` (each supplied array item).
- Requiredness: `artifact` is required in its containing object in formats `1.1–1.4` in anyOf option 1 at `added.layers.evidence.excluded[]`, which has `added.layers.evidence.excluded[].artifact`.
- Prohibitions: In formats `1.0`, at `added.layers.evidence`, refuse [has `added.layers.evidence.excluded`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-34914af8104aee34"></a>

## Field `record:layers.evidence.excluded[]/id`

Meaning: Identifier of the record described here; its namespace and representation distinguish it from a display label. The containing concept is: A record that was found for a target and not used as an evidence line, with the type of the mismatch, its quotation and where it stands; the counts stay in selection_record.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.evidence.excluded[].id`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `excluded` is optional → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0`, at `added.layers.evidence`, refuse [has `added.layers.evidence.excluded`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-751aa6cf52eba4b2"></a>

## Field `record:layers.evidence.excluded[]/note`

Meaning: Additional explanation required by the selected other, partial or no form; it remains tied to this record. The containing concept is: A record that was found for a target and not used as an evidence line, with the type of the mismatch, its quotation and where it stands; the counts stay in selection_record.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.evidence.excluded[].note`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `excluded` is optional → `[]` (each supplied array item).
- Requiredness: `note` is required in its containing object in formats `1.1–1.4` when [has `added.layers.evidence.excluded[].reason` and if `added.layers.evidence.excluded[].reason` is present, it equals `"other"`].
- Prohibitions: In formats `1.0`, at `added.layers.evidence`, refuse [has `added.layers.evidence.excluded`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`]; In formats `1.0–1.4`, at `added.layers.evidence.excluded[]`, refuse [has `added.layers.evidence.excluded[].note`] when it is false that [has `added.layers.evidence.excluded[].reason` and if `added.layers.evidence.excluded[].reason` is present, it equals `"other"`].

<a id="contract-126f9a86f4547f4f"></a>

## Field `record:layers.evidence.excluded[]/quote`

Meaning: Exact source passage carried by the evidence or exclusion record. The containing concept is: A record that was found for a target and not used as an evidence line, with the type of the mismatch, its quotation and where it stands; the counts stay in selection_record.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.evidence.excluded[].quote`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `excluded` is optional → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0`, at `added.layers.evidence`, refuse [has `added.layers.evidence.excluded`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-6dd834279d436584"></a>

## Field `record:layers.evidence.excluded[]/reason`

Meaning: Explanation for the selected disposition, restriction or outcome, grounded in what was actually established. The containing concept is: A record that was found for a target and not used as an evidence line, with the type of the mismatch, its quotation and where it stands; the counts stay in selection_record.

Representation: Use Form 1.
- Form 1: enum ["species_mismatch","direction_mismatch","endpoint_mismatch","type_mismatch","inherited_mismatch","other"].

Applicability: For `added.layers.evidence.excluded[].reason`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `excluded` is optional → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0`, at `added.layers.evidence`, refuse [has `added.layers.evidence.excluded`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-2d6469412e01d73c"></a>

## Field `record:layers.evidence.excluded[]/record`

Meaning: External-record identity retained when this exclusion has no quotable passage artifact. The containing concept is: A record that was found for a target and not used as an evidence line, with the type of the mismatch, its quotation and where it stands; the counts stay in selection_record.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.evidence.excluded[].record`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `excluded` is optional → `[]` (each supplied array item).
- Requiredness: `record` is required in its containing object in formats `1.1–1.4` in anyOf option 2 at `added.layers.evidence.excluded[]`, which has `added.layers.evidence.excluded[].record`.
- Prohibitions: In formats `1.0`, at `added.layers.evidence`, refuse [has `added.layers.evidence.excluded`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-77eb6fba522bdf7d"></a>

## Field `record:layers.evidence.excluded[]/src`

Meaning: Card-local key of the added.sources record that supplies this added value. The containing concept is: A record that was found for a target and not used as an evidence line, with the type of the mismatch, its quotation and where it stands; the counts stay in selection_record.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.evidence.excluded[].src`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `excluded` is optional → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0`, at `added.layers.evidence`, refuse [has `added.layers.evidence.excluded`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-2e62e4b520b8c1ff"></a>

## Field `record:layers.evidence.excluded[]/target_ref`

Meaning: Identity of the claim, prediction, mechanism step or alternative that this evidence record bears on. The containing concept is: A record that was found for a target and not used as an evidence line, with the type of the mismatch, its quotation and where it stands; the counts stay in selection_record.

Representation: Use Form 1.
- Form 1: the [$defs/Logical:Reference](serialized-types.md#contract-2fdc5f73fbc53d22) representation.

Applicability: For `added.layers.evidence.excluded[].target_ref`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `excluded` is optional → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0`, at `added.layers.evidence`, refuse [has `added.layers.evidence.excluded`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`]; In formats `1.2–1.4`, at `added.layers.evidence.excluded[].target_ref`, refuse [has `added.layers.evidence.excluded[].target_ref.src` and has JSON type `"object"`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.2"`, `"1.3"`, `"1.4"`].

<a id="contract-7fa83e1d941388dd"></a>

## Field `record:layers.evidence.lines[].data_availability.value/availability`

Meaning: Whether the data underlying this evidence line can be obtained, as reported by its source. The containing concept is: Whether the data on which the line rests can be obtained, as the source states it: public, on request, or not available, with the restriction and, on request, the route to them.

Representation: Use Form 1.
- Form 1: enum ["public","on_request","not_available"].

Applicability: For `added.layers.evidence.lines[].data_availability.value.availability`:
- Formats: `1.2–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `data_availability` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, `1.1`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].data_availability`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`].

<a id="contract-2e3196400e40a7ed"></a>

## Field `record:layers.evidence.lines[].data_availability.value/route`

Meaning: How the underlying data can be obtained when availability is on_request. The containing concept is: Whether the data on which the line rests can be obtained, as the source states it: public, on request, or not available, with the restriction and, on request, the route to them.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.evidence.lines[].data_availability.value.route`:
- Formats: `1.2–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `data_availability` is optional → `value` is required.
- Requiredness: `route` is required in its containing object in formats `1.2–1.4` when [if `added.layers.evidence.lines[].data_availability.value.availability` is present, it equals `"on_request"`].
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, `1.1`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].data_availability`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`].

<a id="contract-6c1f92350a596068"></a>

## Field `record:layers.evidence.lines[].indirectness.value/comparison`

Meaning: Indirectness judgement for the comparison used in this evidence line. The containing concept is: How far the evidence is from the claim it is attached to, judged separately for the test system, the endpoint, the intervention and the comparison: none, some, serious or not applicable. It is the assessment of whoever recorded it. It covers only the system, the endpoint, the intervention and the comparison; that a line cites data rather than reporting them is recorded in its independence group.

Representation: Use Form 1.
- Form 1: enum ["none","some","serious","not_applicable"].

Applicability: For `added.layers.evidence.lines[].indirectness.value.comparison`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `indirectness` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition.

<a id="contract-8f942a81ff0f6d8b"></a>

## Field `record:layers.evidence.lines[].indirectness.value/endpoint`

Meaning: Outcome or quantity whose change is predicted or measured. The containing concept is: How far the evidence is from the claim it is attached to, judged separately for the test system, the endpoint, the intervention and the comparison: none, some, serious or not applicable. It is the assessment of whoever recorded it. It covers only the system, the endpoint, the intervention and the comparison; that a line cites data rather than reporting them is recorded in its independence group.

Representation: Use Form 1.
- Form 1: enum ["none","some","serious","not_applicable"].

Applicability: For `added.layers.evidence.lines[].indirectness.value.endpoint`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `indirectness` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition.

<a id="contract-97b5be54e8b02341"></a>

## Field `record:layers.evidence.lines[].indirectness.value/intervention`

Meaning: Indirectness judgement for the intervention used by this evidence line. The containing concept is: How far the evidence is from the claim it is attached to, judged separately for the test system, the endpoint, the intervention and the comparison: none, some, serious or not applicable. It is the assessment of whoever recorded it. It covers only the system, the endpoint, the intervention and the comparison; that a line cites data rather than reporting them is recorded in its independence group.

Representation: Use Form 1.
- Form 1: enum ["none","some","serious","not_applicable"].

Applicability: For `added.layers.evidence.lines[].indirectness.value.intervention`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `indirectness` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition.

<a id="contract-20a8f5df0b7cc033"></a>

## Field `record:layers.evidence.lines[].indirectness.value/system`

Meaning: System that generated the hypothesis, or the system aspect of an indirectness judgement as selected by the containing record. The containing concept is: How far the evidence is from the claim it is attached to, judged separately for the test system, the endpoint, the intervention and the comparison: none, some, serious or not applicable. It is the assessment of whoever recorded it. It covers only the system, the endpoint, the intervention and the comparison; that a line cites data rather than reporting them is recorded in its independence group.

Representation: Use Form 1.
- Form 1: enum ["none","some","serious","not_applicable"].

Applicability: For `added.layers.evidence.lines[].indirectness.value.system`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `indirectness` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition.

<a id="contract-ad9c8fb594a4bd1f"></a>

## Field `record:layers.evidence.lines[].multi_site_program.value/program`

Meaning: Name or identifier of the multi-site study program described by this evidence line. The containing concept is: The result comes from a programme that runs the same protocol at several sites, and how many.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.evidence.lines[].multi_site_program.value.program`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `multi_site_program` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [matches at least one of [has `added.layers.evidence.lines[].system`; has `added.layers.evidence.lines[].intervention`; has `added.layers.evidence.lines[].sample_size`; has `added.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-f91edfb854052b06"></a>

## Field `record:layers.evidence.lines[].multi_site_program.value/sites`

Meaning: Sites participating in the stated multi-site study program. The containing concept is: The result comes from a programme that runs the same protocol at several sites, and how many.

Representation: Use Form 1.
- Form 1: type "integer"; minimum `2`.

Applicability: For `added.layers.evidence.lines[].multi_site_program.value.sites`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `multi_site_program` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [matches at least one of [has `added.layers.evidence.lines[].system`; has `added.layers.evidence.lines[].intervention`; has `added.layers.evidence.lines[].sample_size`; has `added.layers.evidence.lines[].multi_site_program`]] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-72a5051a5b26071d"></a>

## Field `record:layers.evidence.lines[].quote_withheld.value.record_ref/id`

Meaning: Identifier of the record described here; its namespace and representation distinguish it from a display label. The containing concept is: The quote of the line is not reproduced because the text may not be quoted: its licence is unknown, it forbids derivatives (NC-ND), or no open text exists. The line keeps the locator and the record of the source, a paraphrase in the added zone, and the sentence of the abstract that entails the paraphrase. Such a line counts in the card and is shown to judges, but it does not make the disputing side for completeness full.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.evidence.lines[].quote_withheld.value.record_ref.id`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `quote_withheld` is optional → `value` is required → `record_ref` is required.
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote_withheld`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-997a7e8a9c0cffe4"></a>

## Field `record:layers.evidence.lines[].quote_withheld.value.record_ref/scheme`

Meaning: Namespace under which this external-record or data/source identity is interpreted. The containing concept is: The quote of the line is not reproduced because the text may not be quoted: its licence is unknown, it forbids derivatives (NC-ND), or no open text exists. The line keeps the locator and the record of the source, a paraphrase in the added zone, and the sentence of the abstract that entails the paraphrase. Such a line counts in the card and is shown to judges, but it does not make the disputing side for completeness full.

Representation: Use Form 1.
- Form 1: enum ["doi","pmid"].

Applicability: For `added.layers.evidence.lines[].quote_withheld.value.record_ref.scheme`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `quote_withheld` is optional → `value` is required → `record_ref` is required.
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote_withheld`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-a3eb73782aa0d5cf"></a>

## Field `record:layers.evidence.lines[].quote_withheld.value/abstract_quote`

Meaning: The retained sentence from the bibliographic abstract used with a withheld body quotation; it remains a quotation with its own attribution. The containing concept is: The quote of the line is not reproduced because the text may not be quoted: its licence is unknown, it forbids derivatives (NC-ND), or no open text exists. The line keeps the locator and the record of the source, a paraphrase in the added zone, and the sentence of the abstract that entails the paraphrase. Such a line counts in the card and is shown to judges, but it does not make the disputing side for completeness full.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.evidence.lines[].quote_withheld.value.abstract_quote`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `quote_withheld` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote_withheld`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-947eabbe0bb27b8e"></a>

## Field `record:layers.evidence.lines[].quote_withheld.value/locator`

Meaning: Address of the source passage or artifact portion used for this value. The containing concept is: The quote of the line is not reproduced because the text may not be quoted: its licence is unknown, it forbids derivatives (NC-ND), or no open text exists. The line keeps the locator and the record of the source, a paraphrase in the added zone, and the sentence of the abstract that entails the paraphrase. Such a line counts in the card and is shown to judges, but it does not make the disputing side for completeness full.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.evidence.lines[].quote_withheld.value.locator`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `quote_withheld` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote_withheld`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-819b6dba21a279bb"></a>

## Field `record:layers.evidence.lines[].quote_withheld.value/paraphrase`

Meaning: Explicit true marker that the added value is a restatement rather than a literal quotation; basis_quote gives the supporting passage. The containing concept is: The quote of the line is not reproduced because the text may not be quoted: its licence is unknown, it forbids derivatives (NC-ND), or no open text exists. The line keeps the locator and the record of the source, a paraphrase in the added zone, and the sentence of the abstract that entails the paraphrase. Such a line counts in the card and is shown to judges, but it does not make the disputing side for completeness full.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.evidence.lines[].quote_withheld.value.paraphrase`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `quote_withheld` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote_withheld`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-b77134371c93fde2"></a>

## Field `record:layers.evidence.lines[].quote_withheld.value/reason`

Meaning: Explanation for the selected disposition, restriction or outcome, grounded in what was actually established. The containing concept is: The quote of the line is not reproduced because the text may not be quoted: its licence is unknown, it forbids derivatives (NC-ND), or no open text exists. The line keeps the locator and the record of the source, a paraphrase in the added zone, and the sentence of the abstract that entails the paraphrase. Such a line counts in the card and is shown to judges, but it does not make the disputing side for completeness full.

Representation: Use Form 1.
- Form 1: enum ["licence_unknown","nc_nd","no_open_text"].

Applicability: For `added.layers.evidence.lines[].quote_withheld.value.reason`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `quote_withheld` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote_withheld`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-604ac3555b3188df"></a>

## Field `record:layers.evidence.lines[].quote_withheld.value/record_ref`

Meaning: Namespace and identifier of the work whose quotation is withheld. The containing concept is: The quote of the line is not reproduced because the text may not be quoted: its licence is unknown, it forbids derivatives (NC-ND), or no open text exists. The line keeps the locator and the record of the source, a paraphrase in the added zone, and the sentence of the abstract that entails the paraphrase. Such a line counts in the card and is shown to judges, but it does not make the disputing side for completeness full.

Representation: Use Form 1.
- Form 1: type "object"; members `id`, `scheme`; required `id`, `scheme`; `scheme` is one of `"doi"`, `"pmid"`; allOf [Form 2, Form 3]; additional properties forbidden.
- Form 2: then Form 4 when [if `this record.scheme` is present, it equals `"doi"`].
- Form 3: then Form 5 when [if `this record.scheme` is present, it equals `"pmid"`].
- Form 4: members `id`; `id` follows Form 6.
- Form 5: members `id`; `id` follows Form 7.
- Form 6: pattern `"^10\\.[0-9]{4,9}/\\S+(?![\\s\\S])"`.
- Form 7: pattern `"^[1-9][0-9]*(?![\\s\\S])"`.

Applicability: For `added.layers.evidence.lines[].quote_withheld.value.record_ref`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `quote_withheld` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote_withheld`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-fd54898404e3fe2d"></a>

## Field `record:layers.evidence.lines[].replication.value/failed`

Meaning: Replication failures reported by the source; absence of an assessment is not a count of zero. The containing concept is: Source-supported independent and failed replication evidence with an explicit assessment status.

Representation: Use Form 1.
- Form 1: minItems `1`.

Applicability: For `added.layers.evidence.lines[].replication.value.failed`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `replication` is optional → `value` is required.
- Requiredness: `failed` is required in its containing object in formats `1.0–1.4` when [has `added.layers.evidence.lines[].replication.value.status` and if `added.layers.evidence.lines[].replication.value.status` is present, it equals `"not_replicated"`].
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition.
For `author.layers.evidence.lines[].replication.value.failed`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `replication` is optional → `value` is required.
- Requiredness: `failed` is required in its containing object in formats `1.0–1.4` when [has `author.layers.evidence.lines[].replication.value.status` and if `author.layers.evidence.lines[].replication.value.status` is present, it equals `"not_replicated"`].
- Prohibitions: None additional at this path.

<a id="contract-4d36ba21ea4d5361"></a>

## Field `record:layers.evidence.lines[].replication.value/independent`

Meaning: Replication independence reported by the source; the declaration does not itself establish scientific independence. The containing concept is: Source-supported independent and failed replication evidence with an explicit assessment status.

Representation: Use Form 1.
- Form 1: minItems `1`.

Applicability: For `added.layers.evidence.lines[].replication.value.independent`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `replication` is optional → `value` is required.
- Requiredness: `independent` is required in its containing object in formats `1.0–1.4` when [has `added.layers.evidence.lines[].replication.value.status` and if `added.layers.evidence.lines[].replication.value.status` is present, it is one of `"replicated"`, `"partially"`].
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition.
For `author.layers.evidence.lines[].replication.value.independent`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `replication` is optional → `value` is required.
- Requiredness: `independent` is required in its containing object in formats `1.0–1.4` when [has `author.layers.evidence.lines[].replication.value.status` and if `author.layers.evidence.lines[].replication.value.status` is present, it is one of `"replicated"`, `"partially"`].
- Prohibitions: None additional at this path.

<a id="contract-323a1a852a87884b"></a>

## Field `record:layers.evidence.lines[].replication.value/status`

Meaning: State of the activity, assessment or test described by this containing record, using its listed closed vocabulary. The containing concept is: Source-supported independent and failed replication evidence with an explicit assessment status.

Representation: Use Form 1.
- Form 1: enum ["replicated","partially","not_replicated","not_attempted","unknown"].

Applicability: For `added.layers.evidence.lines[].replication.value.status`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `replication` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition.
For `author.layers.evidence.lines[].replication.value.status`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `replication` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-909b40b88ff742a1"></a>

## Field `record:layers.evidence.lines[].result_estimate.value/contrast`

Meaning: The groups, quantities or conditions compared by the reported result. The containing concept is: Observed estimate with units, contrast, sample/context and source, separate from its target quantity.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.evidence.lines[].result_estimate.value.contrast`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `result_estimate` is optional → `value` is required in formats `1.0–1.4` in anyOf option 1 at `added.layers.evidence.lines[].result_estimate`, which has `added.layers.evidence.lines[].result_estimate.value`, `added.layers.evidence.lines[].result_estimate.src` and has JSON type `"object"` and selects `added.layers.evidence.lines[].result_estimate.paraphrase` that equals `true`.
- Requiredness: `contrast` is required in its containing object in formats `1.1–1.4` in anyOf option 1 at `added.layers.evidence.lines[].result_estimate`, which has `added.layers.evidence.lines[].result_estimate.value`, `added.layers.evidence.lines[].result_estimate.src` and has JSON type `"object"` and selects `added.layers.evidence.lines[].result_estimate.paraphrase` that equals `true`; in anyOf option 2 at `added.layers.evidence.lines[].result_estimate.value`, which has `added.layers.evidence.lines[].result_estimate.value.reported`, `added.layers.evidence.lines[].result_estimate.value.measure`, `added.layers.evidence.lines[].result_estimate.value.contrast`, `added.layers.evidence.lines[].result_estimate.value.scale` and has JSON type `"object"`.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition.

<a id="contract-1ba92583b0a7705d"></a>

## Field `record:layers.evidence.lines[].result_estimate.value/measure`

Meaning: Kind of effect measure reported, retaining the source wording rather than normalizing it silently. The containing concept is: Observed estimate with units, contrast, sample/context and source, separate from its target quantity.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.evidence.lines[].result_estimate.value.measure`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `result_estimate` is optional → `value` is required in formats `1.0–1.4` in anyOf option 1 at `added.layers.evidence.lines[].result_estimate`, which has `added.layers.evidence.lines[].result_estimate.value`, `added.layers.evidence.lines[].result_estimate.src` and has JSON type `"object"` and selects `added.layers.evidence.lines[].result_estimate.paraphrase` that equals `true`.
- Requiredness: `measure` is required in its containing object in formats `1.1–1.4` in anyOf option 1 at `added.layers.evidence.lines[].result_estimate`, which has `added.layers.evidence.lines[].result_estimate.value`, `added.layers.evidence.lines[].result_estimate.src` and has JSON type `"object"` and selects `added.layers.evidence.lines[].result_estimate.paraphrase` that equals `true`; in anyOf option 2 at `added.layers.evidence.lines[].result_estimate.value`, which has `added.layers.evidence.lines[].result_estimate.value.reported`, `added.layers.evidence.lines[].result_estimate.value.measure`, `added.layers.evidence.lines[].result_estimate.value.contrast`, `added.layers.evidence.lines[].result_estimate.value.scale` and has JSON type `"object"`.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition.

<a id="contract-56ad367e0eb62a02"></a>

## Field `record:layers.evidence.lines[].result_estimate.value/reported`

Meaning: Whether the source reports the estimate, including an explicit not-reported state. The containing concept is: Observed estimate with units, contrast, sample/context and source, separate from its target quantity.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.evidence.lines[].result_estimate.value.reported`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `result_estimate` is optional → `value` is required in formats `1.0–1.4` in anyOf option 1 at `added.layers.evidence.lines[].result_estimate`, which has `added.layers.evidence.lines[].result_estimate.value`, `added.layers.evidence.lines[].result_estimate.src` and has JSON type `"object"` and selects `added.layers.evidence.lines[].result_estimate.paraphrase` that equals `true`.
- Requiredness: `reported` is required in its containing object in formats `1.1–1.4` in anyOf option 1 at `added.layers.evidence.lines[].result_estimate`, which has `added.layers.evidence.lines[].result_estimate.value`, `added.layers.evidence.lines[].result_estimate.src` and has JSON type `"object"` and selects `added.layers.evidence.lines[].result_estimate.paraphrase` that equals `true`; in anyOf option 2 at `added.layers.evidence.lines[].result_estimate.value`, which has `added.layers.evidence.lines[].result_estimate.value.reported`, `added.layers.evidence.lines[].result_estimate.value.measure`, `added.layers.evidence.lines[].result_estimate.value.contrast`, `added.layers.evidence.lines[].result_estimate.value.scale` and has JSON type `"object"`.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition.

<a id="contract-2f3702b373fc7db6"></a>

## Field `record:layers.evidence.lines[].result_estimate.value/scale`

Meaning: Scale on which the reported contrast or interval is expressed. The containing concept is: Observed estimate with units, contrast, sample/context and source, separate from its target quantity.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.evidence.lines[].result_estimate.value.scale`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `result_estimate` is optional → `value` is required in formats `1.0–1.4` in anyOf option 1 at `added.layers.evidence.lines[].result_estimate`, which has `added.layers.evidence.lines[].result_estimate.value`, `added.layers.evidence.lines[].result_estimate.src` and has JSON type `"object"` and selects `added.layers.evidence.lines[].result_estimate.paraphrase` that equals `true`.
- Requiredness: `scale` is required in its containing object in formats `1.1–1.4` in anyOf option 1 at `added.layers.evidence.lines[].result_estimate`, which has `added.layers.evidence.lines[].result_estimate.value`, `added.layers.evidence.lines[].result_estimate.src` and has JSON type `"object"` and selects `added.layers.evidence.lines[].result_estimate.paraphrase` that equals `true`; in anyOf option 2 at `added.layers.evidence.lines[].result_estimate.value`, which has `added.layers.evidence.lines[].result_estimate.value.reported`, `added.layers.evidence.lines[].result_estimate.value.measure`, `added.layers.evidence.lines[].result_estimate.value.contrast`, `added.layers.evidence.lines[].result_estimate.value.scale` and has JSON type `"object"`.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition.

<a id="contract-d052ccccce6f9343"></a>

## Field `record:layers.evidence.lines[].risk_of_bias.value/level`

Meaning: Risk-of-bias judgement recorded for this evidence line, including the existing not_assessed state and the sourced-value binding rules.

Representation: Use Form 1.
- Form 1: enum ["low","some","high","not_assessed"].

Applicability: For `added.layers.evidence.lines[].risk_of_bias.value.level`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `risk_of_bias` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition.

<a id="contract-38f8648014b3bab2"></a>

## Field `record:layers.evidence.lines[].sample.value/analysis`

Meaning: Whether this result was prespecified or selected after inspection of the data. The containing concept is: Which part of the study the result comes from: the whole sample or a named subgroup; a primary or secondary outcome; a pre-specified or post hoc analysis.

Representation: Use Form 1.
- Form 1: enum ["pre_specified","post_hoc","not_stated"].

Applicability: For `added.layers.evidence.lines[].sample.value.analysis`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `sample` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].sample`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-26c095b4cca3cdb8"></a>

## Field `record:layers.evidence.lines[].sample.value/outcome`

Meaning: Result or state described by this record; the listed representation distinguishes its possible forms. The containing concept is: Which part of the study the result comes from: the whole sample or a named subgroup; a primary or secondary outcome; a pre-specified or post hoc analysis.

Representation: Use Form 1.
- Form 1: enum ["primary","secondary","not_stated"].

Applicability: For `added.layers.evidence.lines[].sample.value.outcome`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `sample` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].sample`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-3e5cde3b504b6fd0"></a>

## Field `record:layers.evidence.lines[].sample.value/population`

Meaning: Population or test system to which the prediction or sample applies. The containing concept is: Which part of the study the result comes from: the whole sample or a named subgroup; a primary or secondary outcome; a pre-specified or post hoc analysis.

Representation: Use Form 1.
- Form 1: enum ["whole_sample","subgroup"].

Applicability: For `added.layers.evidence.lines[].sample.value.population`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `sample` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].sample`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-e2005e375f4003d2"></a>

## Field `record:layers.evidence.lines[].sample.value/subgroup`

Meaning: Named subset to which the evidence result applies when the sample is a subgroup. The containing concept is: Which part of the study the result comes from: the whole sample or a named subgroup; a primary or secondary outcome; a pre-specified or post hoc analysis.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.evidence.lines[].sample.value.subgroup`:
- Formats: `1.1–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `lines` is optional → `[]` (each supplied array item) → `sample` is optional → `value` is required.
- Requiredness: `subgroup` is required in its containing object in formats `1.1–1.4` when [if `added.layers.evidence.lines[].sample.value.population` is present, it equals `"subgroup"`].
- Prohibitions: In formats `1.0–1.4`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].quote`, `added.layers.evidence.lines[].quote_withheld`] without an additional condition; In formats `1.0`, at `added.layers.evidence.lines[]`, refuse [has `added.layers.evidence.lines[].sample`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`]; In formats `1.0–1.4`, at `added.layers.evidence.lines[].sample.value`, refuse [has `added.layers.evidence.lines[].sample.value.subgroup`] when it is false that [if `added.layers.evidence.lines[].sample.value.population` is present, it equals `"subgroup"`].

<a id="contract-3ca12893e05066df"></a>

## Field `record:layers.evidence.references[].access_context.value.inspected_locator_range[]/end`

Meaning: End position of the inspected locator range, measured in the stated unit. The containing concept is: Retained retrieval and inspection context distinguishing available material from material actually inspected.

Representation: Use Form 1.
- Form 1: type "integer"; minimum `1`.

Applicability: For `added.layers.evidence.references[].access_context.value.inspected_locator_range[].end`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `references` is optional → `[]` (each supplied array item) → `access_context` is optional → `value` is required → `inspected_locator_range` is required → `[]` (each supplied array item).
- Requiredness: `end` is required in its containing object in formats `1.0–1.4` in oneOf option 1 at `added.layers.evidence.references[].access_context.value.inspected_locator_range`, which has JSON type `"array"`.
- Prohibitions: None additional at this path.
For `author.layers.evidence.references[].access_context.value.inspected_locator_range[].end`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `references` is optional → `[]` (each supplied array item) → `access_context` is optional → `value` is required → `inspected_locator_range` is required → `[]` (each supplied array item).
- Requiredness: `end` is required in its containing object in formats `1.0–1.4` in oneOf option 1 at `author.layers.evidence.references[].access_context.value.inspected_locator_range`, which has JSON type `"array"`.
- Prohibitions: None additional at this path.

<a id="contract-13b27d91499a1e35"></a>

## Field `record:layers.evidence.references[].access_context.value.inspected_locator_range[]/start`

Meaning: Start position of the inspected locator range in the declared unit. The containing concept is: Retained retrieval and inspection context distinguishing available material from material actually inspected.

Representation: Use Form 1.
- Form 1: type "integer"; minimum `0`.

Applicability: For `added.layers.evidence.references[].access_context.value.inspected_locator_range[].start`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `references` is optional → `[]` (each supplied array item) → `access_context` is optional → `value` is required → `inspected_locator_range` is required → `[]` (each supplied array item).
- Requiredness: `start` is required in its containing object in formats `1.0–1.4` in oneOf option 1 at `added.layers.evidence.references[].access_context.value.inspected_locator_range`, which has JSON type `"array"`.
- Prohibitions: None additional at this path.
For `author.layers.evidence.references[].access_context.value.inspected_locator_range[].start`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `references` is optional → `[]` (each supplied array item) → `access_context` is optional → `value` is required → `inspected_locator_range` is required → `[]` (each supplied array item).
- Requiredness: `start` is required in its containing object in formats `1.0–1.4` in oneOf option 1 at `author.layers.evidence.references[].access_context.value.inspected_locator_range`, which has JSON type `"array"`.
- Prohibitions: None additional at this path.

<a id="contract-0c7141340b2dd343"></a>

## Field `record:layers.evidence.references[].access_context.value.inspected_locator_range[]/unit`

Meaning: Unit in which this duration, quantity or locator position is expressed. The containing concept is: Retained retrieval and inspection context distinguishing available material from material actually inspected.

Representation: Use Form 1.
- Form 1: enum ["byte","unicode_codepoint"].

Applicability: For `added.layers.evidence.references[].access_context.value.inspected_locator_range[].unit`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `references` is optional → `[]` (each supplied array item) → `access_context` is optional → `value` is required → `inspected_locator_range` is required → `[]` (each supplied array item).
- Requiredness: `unit` is required in its containing object in formats `1.0–1.4` in oneOf option 1 at `added.layers.evidence.references[].access_context.value.inspected_locator_range`, which has JSON type `"array"`.
- Prohibitions: None additional at this path.
For `author.layers.evidence.references[].access_context.value.inspected_locator_range[].unit`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `references` is optional → `[]` (each supplied array item) → `access_context` is optional → `value` is required → `inspected_locator_range` is required → `[]` (each supplied array item).
- Requiredness: `unit` is required in its containing object in formats `1.0–1.4` in oneOf option 1 at `author.layers.evidence.references[].access_context.value.inspected_locator_range`, which has JSON type `"array"`.
- Prohibitions: None additional at this path.

<a id="contract-6d72ada3c8d867b8"></a>

## Field `record:layers.evidence.references[].access_context.value.source_ref/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories. The containing concept is: Retained retrieval and inspection context distinguishing available material from material actually inspected.

Representation: Use Form 1.
- Form 1: const "unavailable".

Applicability: For `added.layers.evidence.references[].access_context.value.source_ref.kind`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `references` is optional → `[]` (each supplied array item) → `access_context` is optional → `value` is required → `source_ref` is required.
- Requiredness: `kind` is required in its containing object in formats `1.0–1.4` in oneOf option 1 at `added.layers.evidence.references[].access_context.value.source_ref`, which matches the referenced form `#/$defs/artifact_ref` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.evidence.references[].access_context.value.source_ref`, which has `added.layers.evidence.references[].access_context.value.source_ref.kind`, `added.layers.evidence.references[].access_context.value.source_ref.label`, `added.layers.evidence.references[].access_context.value.source_ref.reason` and has JSON type `"object"` and selects `added.layers.evidence.references[].access_context.value.source_ref.kind` that equals `"unavailable"`.
- Prohibitions: None additional at this path.
For `author.layers.evidence.references[].access_context.value.source_ref.kind`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `references` is optional → `[]` (each supplied array item) → `access_context` is optional → `value` is required → `source_ref` is required.
- Requiredness: `kind` is required in its containing object in formats `1.0–1.4` in oneOf option 1 at `author.layers.evidence.references[].access_context.value.source_ref`, which matches the referenced form `#/$defs/artifact_ref` OR formats `1.0–1.4` in oneOf option 2 at `author.layers.evidence.references[].access_context.value.source_ref`, which has `author.layers.evidence.references[].access_context.value.source_ref.kind`, `author.layers.evidence.references[].access_context.value.source_ref.label`, `author.layers.evidence.references[].access_context.value.source_ref.reason` and has JSON type `"object"` and selects `author.layers.evidence.references[].access_context.value.source_ref.kind` that equals `"unavailable"`.
- Prohibitions: None additional at this path.

<a id="contract-617bcc0f9b4d0787"></a>

## Field `record:layers.evidence.references[].access_context.value.source_ref/label`

Meaning: Human-readable designation of the entity or unavailable record; it does not replace its identifier. The containing concept is: Retained retrieval and inspection context distinguishing available material from material actually inspected.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.evidence.references[].access_context.value.source_ref.label`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `references` is optional → `[]` (each supplied array item) → `access_context` is optional → `value` is required → `source_ref` is required.
- Requiredness: `label` is required in its containing object in formats `1.0–1.4` in oneOf option 2 at `added.layers.evidence.references[].access_context.value.source_ref`, which has `added.layers.evidence.references[].access_context.value.source_ref.kind`, `added.layers.evidence.references[].access_context.value.source_ref.label`, `added.layers.evidence.references[].access_context.value.source_ref.reason` and has JSON type `"object"` and selects `added.layers.evidence.references[].access_context.value.source_ref.kind` that equals `"unavailable"`.
- Prohibitions: None additional at this path.
For `author.layers.evidence.references[].access_context.value.source_ref.label`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `references` is optional → `[]` (each supplied array item) → `access_context` is optional → `value` is required → `source_ref` is required.
- Requiredness: `label` is required in its containing object in formats `1.0–1.4` in oneOf option 2 at `author.layers.evidence.references[].access_context.value.source_ref`, which has `author.layers.evidence.references[].access_context.value.source_ref.kind`, `author.layers.evidence.references[].access_context.value.source_ref.label`, `author.layers.evidence.references[].access_context.value.source_ref.reason` and has JSON type `"object"` and selects `author.layers.evidence.references[].access_context.value.source_ref.kind` that equals `"unavailable"`.
- Prohibitions: None additional at this path.

<a id="contract-3656aebfb6265045"></a>

## Field `record:layers.evidence.references[].access_context.value.source_ref/reason`

Meaning: Explanation for the selected disposition, restriction or outcome, grounded in what was actually established. The containing concept is: Retained retrieval and inspection context distinguishing available material from material actually inspected.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.evidence.references[].access_context.value.source_ref.reason`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `references` is optional → `[]` (each supplied array item) → `access_context` is optional → `value` is required → `source_ref` is required.
- Requiredness: `reason` is required in its containing object in formats `1.0–1.4` in oneOf option 2 at `added.layers.evidence.references[].access_context.value.source_ref`, which has `added.layers.evidence.references[].access_context.value.source_ref.kind`, `added.layers.evidence.references[].access_context.value.source_ref.label`, `added.layers.evidence.references[].access_context.value.source_ref.reason` and has JSON type `"object"` and selects `added.layers.evidence.references[].access_context.value.source_ref.kind` that equals `"unavailable"`.
- Prohibitions: None additional at this path.
For `author.layers.evidence.references[].access_context.value.source_ref.reason`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `references` is optional → `[]` (each supplied array item) → `access_context` is optional → `value` is required → `source_ref` is required.
- Requiredness: `reason` is required in its containing object in formats `1.0–1.4` in oneOf option 2 at `author.layers.evidence.references[].access_context.value.source_ref`, which has `author.layers.evidence.references[].access_context.value.source_ref.kind`, `author.layers.evidence.references[].access_context.value.source_ref.label`, `author.layers.evidence.references[].access_context.value.source_ref.reason` and has JSON type `"object"` and selects `author.layers.evidence.references[].access_context.value.source_ref.kind` that equals `"unavailable"`.
- Prohibitions: None additional at this path.

<a id="contract-b2e42e6c7de872c8"></a>

## Field `record:layers.evidence.references[].access_context.value/inspected_locator_range`

Meaning: Portions of the source that were inspected; null denotes the whole retained text. The containing concept is: Retained retrieval and inspection context distinguishing available material from material actually inspected.

Representation: Use Form 1.
- Form 1: oneOf [Form 2, Form 3].
- Form 2: type "array"; items Form 4; minItems `1`.
- Form 3: type "null".
- Form 4: type "object"; members `end`, `start`, `unit`; required `end`, `start`, `unit`; `unit` is one of `"byte"`, `"unicode_codepoint"`; additional properties forbidden.

Applicability: For `added.layers.evidence.references[].access_context.value.inspected_locator_range`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `references` is optional → `[]` (each supplied array item) → `access_context` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.evidence.references[].access_context.value.inspected_locator_range`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `references` is optional → `[]` (each supplied array item) → `access_context` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-8d1da9696e133bac"></a>

## Field `record:layers.evidence.references[].access_context.value/retrieval_record_ref`

Meaning: Reference to the retained record of the retrieval operation itself. The containing concept is: Retained retrieval and inspection context distinguishing available material from material actually inspected.

Representation: Use Form 1.
- Form 1: the [$defs/artifact_ref](serialized-types.md#contract-fcb6148ec97a0857) representation.

Applicability: For `added.layers.evidence.references[].access_context.value.retrieval_record_ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `references` is optional → `[]` (each supplied array item) → `access_context` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.evidence.references[].access_context.value.retrieval_record_ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `references` is optional → `[]` (each supplied array item) → `access_context` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-5a2a8774a371a83d"></a>

## Field `record:layers.evidence.references[].access_context.value/retrieval_status`

Meaning: Whether retrieval succeeded, failed, was excluded or remains unknown. The containing concept is: Retained retrieval and inspection context distinguishing available material from material actually inspected.

Representation: Use Form 1.
- Form 1: enum ["retrieved","failed","excluded","unknown"].

Applicability: For `added.layers.evidence.references[].access_context.value.retrieval_status`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `references` is optional → `[]` (each supplied array item) → `access_context` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.evidence.references[].access_context.value.retrieval_status`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `references` is optional → `[]` (each supplied array item) → `access_context` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-0a8e72e3e0485ae7"></a>

## Field `record:layers.evidence.references[].access_context.value/source_ref`

Meaning: Typed reference to the retained source, or an explicitly unavailable source record. The containing concept is: Retained retrieval and inspection context distinguishing available material from material actually inspected.

Representation: Use Form 1.
- Form 1: oneOf [Form 2, Form 3].
- Form 2: the [$defs/artifact_ref](serialized-types.md#contract-fcb6148ec97a0857) representation.
- Form 3: type "object"; members `kind`, `label`, `reason`; required `kind`, `label`, `reason`; `kind` equals `"unavailable"`; additional properties forbidden.

Applicability: For `added.layers.evidence.references[].access_context.value.source_ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `references` is optional → `[]` (each supplied array item) → `access_context` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.evidence.references[].access_context.value.source_ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `references` is optional → `[]` (each supplied array item) → `access_context` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-8514b4c71e9a379a"></a>

## Field `record:layers.evidence.references[].access_context.value/text_scope`

Meaning: Which part of the source was available: abstract, full text, supplement, metadata or unknown. The containing concept is: Retained retrieval and inspection context distinguishing available material from material actually inspected.

Representation: Use Form 1.
- Form 1: enum ["abstract","full_text","supplement","metadata","unknown"].

Applicability: For `added.layers.evidence.references[].access_context.value.text_scope`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `references` is optional → `[]` (each supplied array item) → `access_context` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.evidence.references[].access_context.value.text_scope`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `references` is optional → `[]` (each supplied array item) → `access_context` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-a210134907f7f94e"></a>

## Field `record:layers.evidence.references[].access_context.value/truncated`

Meaning: Whether the retained source view was truncated before inspection. The containing concept is: Retained retrieval and inspection context distinguishing available material from material actually inspected.

Representation: Use Form 1.
- Form 1: type ["boolean","null"].

Applicability: For `added.layers.evidence.references[].access_context.value.truncated`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `references` is optional → `[]` (each supplied array item) → `access_context` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.evidence.references[].access_context.value.truncated`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `references` is optional → `[]` (each supplied array item) → `access_context` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-dc0d4bc477594e86"></a>

## Field `record:layers.evidence.references[].funding_coi.value.coi_declared/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories. The containing concept is: Source-reported funding and conflict-of-interest declarations, distinguishing explicit absence from unreported information.

Representation: Use Form 1 or Form 2.
- Form 1: const "text".
- Form 2: enum ["none_declared","not_reported"].

Applicability: For `added.layers.evidence.references[].funding_coi.value.coi_declared.kind`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `references` is optional → `[]` (each supplied array item) → `funding_coi` is optional → `value` is required → `coi_declared` is optional.
- Requiredness: `kind` is required in its containing object in formats `1.0–1.4` in oneOf option 1 at `added.layers.evidence.references[].funding_coi.value.coi_declared`, which has `added.layers.evidence.references[].funding_coi.value.coi_declared.kind`, `added.layers.evidence.references[].funding_coi.value.coi_declared.text` and has JSON type `"object"` and selects `added.layers.evidence.references[].funding_coi.value.coi_declared.kind` that equals `"text"` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.evidence.references[].funding_coi.value.coi_declared`, which has `added.layers.evidence.references[].funding_coi.value.coi_declared.kind` and has JSON type `"object"` and selects `added.layers.evidence.references[].funding_coi.value.coi_declared.kind` that is one of `"none_declared"`, `"not_reported"`.
- Prohibitions: None additional at this path.
For `author.layers.evidence.references[].funding_coi.value.coi_declared.kind`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `references` is optional → `[]` (each supplied array item) → `funding_coi` is optional → `value` is required → `coi_declared` is optional.
- Requiredness: `kind` is required in its containing object in formats `1.0–1.4` in oneOf option 1 at `author.layers.evidence.references[].funding_coi.value.coi_declared`, which has `author.layers.evidence.references[].funding_coi.value.coi_declared.kind`, `author.layers.evidence.references[].funding_coi.value.coi_declared.text` and has JSON type `"object"` and selects `author.layers.evidence.references[].funding_coi.value.coi_declared.kind` that equals `"text"` OR formats `1.0–1.4` in oneOf option 2 at `author.layers.evidence.references[].funding_coi.value.coi_declared`, which has `author.layers.evidence.references[].funding_coi.value.coi_declared.kind` and has JSON type `"object"` and selects `author.layers.evidence.references[].funding_coi.value.coi_declared.kind` that is one of `"none_declared"`, `"not_reported"`.
- Prohibitions: None additional at this path.

<a id="contract-1d20facd0349a1bd"></a>

## Field `record:layers.evidence.references[].funding_coi.value.coi_declared/text`

Meaning: Literal claim or description selected by this record form, rather than a reference to another value. The containing concept is: Source-reported funding and conflict-of-interest declarations, distinguishing explicit absence from unreported information.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.evidence.references[].funding_coi.value.coi_declared.text`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `references` is optional → `[]` (each supplied array item) → `funding_coi` is optional → `value` is required → `coi_declared` is optional.
- Requiredness: `text` is required in its containing object in formats `1.0–1.4` in oneOf option 1 at `added.layers.evidence.references[].funding_coi.value.coi_declared`, which has `added.layers.evidence.references[].funding_coi.value.coi_declared.kind`, `added.layers.evidence.references[].funding_coi.value.coi_declared.text` and has JSON type `"object"` and selects `added.layers.evidence.references[].funding_coi.value.coi_declared.kind` that equals `"text"`.
- Prohibitions: None additional at this path.
For `author.layers.evidence.references[].funding_coi.value.coi_declared.text`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `evidence` is required → `references` is optional → `[]` (each supplied array item) → `funding_coi` is optional → `value` is required → `coi_declared` is optional.
- Requiredness: `text` is required in its containing object in formats `1.0–1.4` in oneOf option 1 at `author.layers.evidence.references[].funding_coi.value.coi_declared`, which has `author.layers.evidence.references[].funding_coi.value.coi_declared.kind`, `author.layers.evidence.references[].funding_coi.value.coi_declared.text` and has JSON type `"object"` and selects `author.layers.evidence.references[].funding_coi.value.coi_declared.kind` that equals `"text"`.
- Prohibitions: None additional at this path.

<a id="contract-df3ccb844cc35107"></a>

## Field `record:layers.evidence.selection_record.value.excluded[]/count`

Meaning: Number of records in this exclusion category, rather than a judgement of their evidential weight. The containing concept is: How the evidence lines were selected: the queries run and the number of records identified, screened and included, with the reasons and counts for exclusions.

Representation: Use Form 1.
- Form 1: type "integer"; minimum `0`.

Applicability: For `added.layers.evidence.selection_record.value.excluded[].count`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `selection_record` is optional → `value` is required → `excluded` is optional → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-c446aa206f440c5d"></a>

## Field `record:layers.evidence.selection_record.value.excluded[]/reason`

Meaning: Explanation for the selected disposition, restriction or outcome, grounded in what was actually established. The containing concept is: How the evidence lines were selected: the queries run and the number of records identified, screened and included, with the reasons and counts for exclusions.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.evidence.selection_record.value.excluded[].reason`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `selection_record` is optional → `value` is required → `excluded` is optional → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-48375b6a82534bda"></a>

## Field `record:layers.evidence.selection_record.value/identified`

Meaning: Number of records identified by the recorded evidence search. The containing concept is: How the evidence lines were selected: the queries run and the number of records identified, screened and included, with the reasons and counts for exclusions.

Representation: Use Form 1.
- Form 1: type "integer"; minimum `0`.

Applicability: For `added.layers.evidence.selection_record.value.identified`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `selection_record` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-538dbab169114d82"></a>

## Field `record:layers.evidence.selection_record.value/included`

Meaning: Number of searched records included as evidence after screening. The containing concept is: How the evidence lines were selected: the queries run and the number of records identified, screened and included, with the reasons and counts for exclusions.

Representation: Use Form 1.
- Form 1: type "integer"; minimum `0`.

Applicability: For `added.layers.evidence.selection_record.value.included`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `selection_record` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-88be2f741cb7b06e"></a>

## Field `record:layers.evidence.selection_record.value/query_ids`

Meaning: Identifiers of the actual search queries behind this search or gap record. The containing concept is: How the evidence lines were selected: the queries run and the number of records identified, screened and included, with the reasons and counts for exclusions.

Representation: Use Form 1.
- Form 1: type "array"; items Form 2; minItems `1`; uniqueItems `true`.
- Form 2: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.evidence.selection_record.value.query_ids`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `selection_record` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-e03d6f11f178baae"></a>

## Field `record:layers.evidence.selection_record.value/screened`

Meaning: Number of identified records screened for inclusion as evidence. The containing concept is: How the evidence lines were selected: the queries run and the number of records identified, screened and included, with the reasons and counts for exclusions.

Representation: Use Form 1.
- Form 1: type "integer"; minimum `0`.

Applicability: For `added.layers.evidence.selection_record.value.screened`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `evidence` is required → `selection_record` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-9f002af838c9e023"></a>

## Field `record:layers.mechanism.molecular_targets.value[]/id`

Meaning: Identifier of the record described here; its namespace and representation distinguish it from a display label.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.mechanism.molecular_targets.value[].id`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `mechanism` is required → `molecular_targets` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.mechanism.molecular_targets.value[].id`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `mechanism` is required → `molecular_targets` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-1bea48d24d44e5d5"></a>

## Field `record:layers.mechanism.molecular_targets.value[]/id_scheme`

Meaning: Namespace or identifier scheme under which the molecular target identifier is interpreted.

Representation: Use Form 1.
- Form 1: enum ["UniProt","HGNC","ChEMBL target","GO","Reactome"].

Applicability: For `added.layers.mechanism.molecular_targets.value[].id_scheme`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `mechanism` is required → `molecular_targets` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.mechanism.molecular_targets.value[].id_scheme`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `mechanism` is required → `molecular_targets` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-0d8aa66abd0db85f"></a>

## Field `record:layers.mechanism.molecular_targets.value[]/label`

Meaning: Human-readable designation of the entity or unavailable record; it does not replace its identifier.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.mechanism.molecular_targets.value[].label`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `mechanism` is required → `molecular_targets` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.mechanism.molecular_targets.value[].label`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `mechanism` is required → `molecular_targets` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-356309e787e21878"></a>

## Field `record:layers.mechanism.molecular_targets.value[]/role`

Meaning: Contribution or claim-atom role assigned in the vocabulary of this record.

Representation: Use Form 1.
- Form 1: enum ["primary","downstream","off_target","biomarker"].

Applicability: For `added.layers.mechanism.molecular_targets.value[].role`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `mechanism` is required → `molecular_targets` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.mechanism.molecular_targets.value[].role`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `mechanism` is required → `molecular_targets` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-03e7d96802bab28c"></a>

## Field `record:layers.predictions[].also_expected_under.value[]/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories.

Representation: Use Form 1 or Form 2.
- Form 1: const "alternative".
- Form 2: const "vocabulary".

Applicability: For `added.layers.predictions[].also_expected_under.value[].kind`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `also_expected_under` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: `kind` is required in its containing object in formats `1.0–1.4` in oneOf option 1 at `added.layers.predictions[].also_expected_under.value[]`, which has `added.layers.predictions[].also_expected_under.value[].kind`, `added.layers.predictions[].also_expected_under.value[].ref` and has JSON type `"object"` and selects `added.layers.predictions[].also_expected_under.value[].kind` that equals `"alternative"` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.predictions[].also_expected_under.value[]`, which has `added.layers.predictions[].also_expected_under.value[].kind`, `added.layers.predictions[].also_expected_under.value[].value` and has JSON type `"object"` and selects `added.layers.predictions[].also_expected_under.value[].kind` that equals `"vocabulary"` and selects `added.layers.predictions[].also_expected_under.value[].value` that equals `"unspecified_other_mechanism"`.
- Prohibitions: None additional at this path.
For `author.layers.predictions[].also_expected_under.value[].kind`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `also_expected_under` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: `kind` is required in its containing object in formats `1.0–1.4` in oneOf option 1 at `author.layers.predictions[].also_expected_under.value[]`, which has `author.layers.predictions[].also_expected_under.value[].kind`, `author.layers.predictions[].also_expected_under.value[].ref` and has JSON type `"object"` and selects `author.layers.predictions[].also_expected_under.value[].kind` that equals `"alternative"` OR formats `1.0–1.4` in oneOf option 2 at `author.layers.predictions[].also_expected_under.value[]`, which has `author.layers.predictions[].also_expected_under.value[].kind`, `author.layers.predictions[].also_expected_under.value[].value` and has JSON type `"object"` and selects `author.layers.predictions[].also_expected_under.value[].kind` that equals `"vocabulary"` and selects `author.layers.predictions[].also_expected_under.value[].value` that equals `"unspecified_other_mechanism"`.
- Prohibitions: None additional at this path.

<a id="contract-f392840b3c8f15e1"></a>

## Field `record:layers.predictions[].also_expected_under.value[]/ref`

Meaning: Typed reference to the alternative, dataset or other target selected by this record form.

Representation: Use Form 1.
- Form 1: the [$defs/reference](serialized-types.md#contract-fcabd8185281480c) representation.

Applicability: For `added.layers.predictions[].also_expected_under.value[].ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `also_expected_under` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: `ref` is required in its containing object in formats `1.0–1.4` in oneOf option 1 at `added.layers.predictions[].also_expected_under.value[]`, which has `added.layers.predictions[].also_expected_under.value[].kind`, `added.layers.predictions[].also_expected_under.value[].ref` and has JSON type `"object"` and selects `added.layers.predictions[].also_expected_under.value[].kind` that equals `"alternative"`.
- Prohibitions: None additional at this path.
For `author.layers.predictions[].also_expected_under.value[].ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `also_expected_under` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: `ref` is required in its containing object in formats `1.0–1.4` in oneOf option 1 at `author.layers.predictions[].also_expected_under.value[]`, which has `author.layers.predictions[].also_expected_under.value[].kind`, `author.layers.predictions[].also_expected_under.value[].ref` and has JSON type `"object"` and selects `author.layers.predictions[].also_expected_under.value[].kind` that equals `"alternative"`.
- Prohibitions: None additional at this path.

<a id="contract-9508e14e70744723"></a>

## Field `record:layers.predictions[].also_expected_under.value[]/value`

Meaning: Value of the named logical field in its declared representation; source-literal wording and explicit paraphrase rules are preserved.

Representation: Use Form 1.
- Form 1: const "unspecified_other_mechanism".

Applicability: For `added.layers.predictions[].also_expected_under.value[].value`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `also_expected_under` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: `value` is required in its containing object in formats `1.0–1.4` in oneOf option 2 at `added.layers.predictions[].also_expected_under.value[]`, which has `added.layers.predictions[].also_expected_under.value[].kind`, `added.layers.predictions[].also_expected_under.value[].value` and has JSON type `"object"` and selects `added.layers.predictions[].also_expected_under.value[].kind` that equals `"vocabulary"` and selects `added.layers.predictions[].also_expected_under.value[].value` that equals `"unspecified_other_mechanism"`.
- Prohibitions: None additional at this path.
For `author.layers.predictions[].also_expected_under.value[].value`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `also_expected_under` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: `value` is required in its containing object in formats `1.0–1.4` in oneOf option 2 at `author.layers.predictions[].also_expected_under.value[]`, which has `author.layers.predictions[].also_expected_under.value[].kind`, `author.layers.predictions[].also_expected_under.value[].value` and has JSON type `"object"` and selects `author.layers.predictions[].also_expected_under.value[].kind` that equals `"vocabulary"` and selects `author.layers.predictions[].also_expected_under.value[].value` that equals `"unspecified_other_mechanism"`.
- Prohibitions: None additional at this path.

<a id="contract-06ff14cc7fc47590"></a>

## Field `record:layers.predictions[].effect_modifiers[].value/basis_quote`

Meaning: Exact passage that supports a restatement; it accompanies the explicit paraphrase marker. The containing concept is: Prespecified factors modifying the predicted effect and their stated directions.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`.

Applicability: For `added.layers.predictions[].effect_modifiers[].value.basis_quote`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `effect_modifiers` is optional → `[]` (each supplied array item) → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.predictions[].effect_modifiers[].value.basis_quote`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `effect_modifiers` is optional → `[]` (each supplied array item) → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-1c7e8f229fedcbc6"></a>

## Field `record:layers.predictions[].effect_modifiers[].value/direction`

Meaning: Direction of the stated effect or of the evidence relative to its declared target, as appropriate to this record. The containing concept is: Prespecified factors modifying the predicted effect and their stated directions.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`.

Applicability: For `added.layers.predictions[].effect_modifiers[].value.direction`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `effect_modifiers` is optional → `[]` (each supplied array item) → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.predictions[].effect_modifiers[].value.direction`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `effect_modifiers` is optional → `[]` (each supplied array item) → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-398f7d06bf174679"></a>

## Field `record:layers.predictions[].effect_modifiers[].value/factor`

Meaning: Condition proposed to modify the effect, expressed in the source wording. The containing concept is: Prespecified factors modifying the predicted effect and their stated directions.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`.

Applicability: For `added.layers.predictions[].effect_modifiers[].value.factor`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `effect_modifiers` is optional → `[]` (each supplied array item) → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.predictions[].effect_modifiers[].value.factor`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `effect_modifiers` is optional → `[]` (each supplied array item) → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-3863fb489c11a385"></a>

## Field `record:layers.predictions[].effect_modifiers[].value/prespecified`

Meaning: Whether this effect modifier was specified before examining the result. The containing concept is: Prespecified factors modifying the predicted effect and their stated directions.

Representation: Use Form 1.
- Form 1: const true.

Applicability: For `added.layers.predictions[].effect_modifiers[].value.prespecified`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `effect_modifiers` is optional → `[]` (each supplied array item) → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.predictions[].effect_modifiers[].value.prespecified`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `effect_modifiers` is optional → `[]` (each supplied array item) → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-0ec8105bb7214331"></a>

## Field `record:layers.predictions[].existing_data_tests.value[].dataset/name`

Meaning: Name identifying the pipeline, checker or data resource described by this record.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.predictions[].existing_data_tests.value[].dataset.name`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `existing_data_tests` is optional → `value` is required → `[]` (each supplied array item) → `dataset` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.predictions[].existing_data_tests.value[].dataset.name`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `existing_data_tests` is optional → `value` is required → `[]` (each supplied array item) → `dataset` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-a4831d556fd12c52"></a>

## Field `record:layers.predictions[].existing_data_tests.value[].dataset/ref`

Meaning: Typed reference to the alternative, dataset or other target selected by this record form.

Representation: Use Form 1.
- Form 1: the [$defs/extended:reference](serialized-types.md#contract-2334c7b022574eac) representation.

Applicability: For `added.layers.predictions[].existing_data_tests.value[].dataset.ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `existing_data_tests` is optional → `value` is required → `[]` (each supplied array item) → `dataset` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.predictions[].existing_data_tests.value[].dataset.ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `existing_data_tests` is optional → `value` is required → `[]` (each supplied array item) → `dataset` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-a4c6cd3c98586a59"></a>

## Field `record:layers.predictions[].existing_data_tests.value[]/dataset`

Meaning: Data resource proposed for an existing-data test, identified by its name or by a typed reference.

Representation: Use Form 1.
- Form 1: type "object"; members `name`, `ref`; required `name`, `ref`; additional properties forbidden.

Applicability: For `added.layers.predictions[].existing_data_tests.value[].dataset`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `existing_data_tests` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.predictions[].existing_data_tests.value[].dataset`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `existing_data_tests` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-922538755174a1db"></a>

## Field `record:layers.predictions[].existing_data_tests.value[]/estimate_basis`

Meaning: What the existing-data test estimate is based on; it distinguishes a calculation from an unsupported expectation.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.predictions[].existing_data_tests.value[].estimate_basis`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `existing_data_tests` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: `estimate_basis` is required in its containing object in formats `1.0–1.4` when [matches at least one of [has `added.layers.predictions[].existing_data_tests.value[].est_duration`; has `added.layers.predictions[].existing_data_tests.value[].est_cost`]].
- Prohibitions: None additional at this path.
For `author.layers.predictions[].existing_data_tests.value[].estimate_basis`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `existing_data_tests` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: `estimate_basis` is required in its containing object in formats `1.0–1.4` when [matches at least one of [has `author.layers.predictions[].existing_data_tests.value[].est_duration`; has `author.layers.predictions[].existing_data_tests.value[].est_cost`]].
- Prohibitions: None additional at this path.

<a id="contract-177e52b73b764d9d"></a>

## Field `record:layers.predictions[].existing_data_tests.value[]/estimate_scope`

Meaning: Population, subset or other scope to which that estimate applies.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.predictions[].existing_data_tests.value[].estimate_scope`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `existing_data_tests` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: `estimate_scope` is required in its containing object in formats `1.0–1.4` when [matches at least one of [has `added.layers.predictions[].existing_data_tests.value[].est_duration`; has `added.layers.predictions[].existing_data_tests.value[].est_cost`]].
- Prohibitions: None additional at this path.
For `author.layers.predictions[].existing_data_tests.value[].estimate_scope`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `existing_data_tests` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: `estimate_scope` is required in its containing object in formats `1.0–1.4` when [matches at least one of [has `author.layers.predictions[].existing_data_tests.value[].est_duration`; has `author.layers.predictions[].existing_data_tests.value[].est_cost`]].
- Prohibitions: None additional at this path.

<a id="contract-0e0ae8393b2b0279"></a>

## Field `record:layers.predictions[].existing_data_tests.value[]/what_it_can_show`

Meaning: What an analysis of this existing dataset could establish about the prediction.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.predictions[].existing_data_tests.value[].what_it_can_show`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `existing_data_tests` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.predictions[].existing_data_tests.value[].what_it_can_show`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `existing_data_tests` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-7e82f561954e5373"></a>

## Field `record:layers.predictions[].resolution.value.outcome/evidence_ref`

Meaning: Typed reference to the retained evidence on which this assessment or outcome is based. The containing concept is: Source-supported resolution criterion, event or check location, official outcome and separately attributed candidate observations; unavailable components remain gaps.

Representation: Use Form 1.
- Form 1: the [$defs/extended:artifact_ref](serialized-types.md#contract-aa64da26119903a1) representation.

Applicability: For `added.layers.predictions[].resolution.value.outcome.evidence_ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `resolution` is optional → `value` is required → `outcome` is required.
- Requiredness: `evidence_ref` is required in its containing object in formats `1.0–1.4` in oneOf option 2 at `added.layers.predictions[].resolution.value.outcome`, which has `added.layers.predictions[].resolution.value.outcome.status`, `added.layers.predictions[].resolution.value.outcome.evidence_ref`, `added.layers.predictions[].resolution.value.outcome.recorded_at`, `added.layers.predictions[].resolution.value.outcome.recorded_by` and has JSON type `"object"` and selects `added.layers.predictions[].resolution.value.outcome.status` that is one of `"confirmed"`, `"refuted"`, `"ambiguous"`, `"withdrawn"`.
- Prohibitions: None additional at this path.
For `author.layers.predictions[].resolution.value.outcome.evidence_ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `resolution` is optional → `value` is required → `outcome` is required.
- Requiredness: `evidence_ref` is required in its containing object in formats `1.0–1.4` in oneOf option 2 at `author.layers.predictions[].resolution.value.outcome`, which has `author.layers.predictions[].resolution.value.outcome.status`, `author.layers.predictions[].resolution.value.outcome.evidence_ref`, `author.layers.predictions[].resolution.value.outcome.recorded_at`, `author.layers.predictions[].resolution.value.outcome.recorded_by` and has JSON type `"object"` and selects `author.layers.predictions[].resolution.value.outcome.status` that is one of `"confirmed"`, `"refuted"`, `"ambiguous"`, `"withdrawn"`.
- Prohibitions: None additional at this path.

<a id="contract-d7a3e2c17827b34b"></a>

## Field `record:layers.predictions[].resolution.value.outcome/recorded_at`

Meaning: Time at which the prediction outcome was recorded. The containing concept is: Source-supported resolution criterion, event or check location, official outcome and separately attributed candidate observations; unavailable components remain gaps.

Representation: Use Form 1.
- Form 1: type "string"; format `"date-time"`.

Applicability: For `added.layers.predictions[].resolution.value.outcome.recorded_at`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `resolution` is optional → `value` is required → `outcome` is required.
- Requiredness: `recorded_at` is required in its containing object in formats `1.0–1.4` in oneOf option 2 at `added.layers.predictions[].resolution.value.outcome`, which has `added.layers.predictions[].resolution.value.outcome.status`, `added.layers.predictions[].resolution.value.outcome.evidence_ref`, `added.layers.predictions[].resolution.value.outcome.recorded_at`, `added.layers.predictions[].resolution.value.outcome.recorded_by` and has JSON type `"object"` and selects `added.layers.predictions[].resolution.value.outcome.status` that is one of `"confirmed"`, `"refuted"`, `"ambiguous"`, `"withdrawn"`.
- Prohibitions: None additional at this path.
For `author.layers.predictions[].resolution.value.outcome.recorded_at`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `resolution` is optional → `value` is required → `outcome` is required.
- Requiredness: `recorded_at` is required in its containing object in formats `1.0–1.4` in oneOf option 2 at `author.layers.predictions[].resolution.value.outcome`, which has `author.layers.predictions[].resolution.value.outcome.status`, `author.layers.predictions[].resolution.value.outcome.evidence_ref`, `author.layers.predictions[].resolution.value.outcome.recorded_at`, `author.layers.predictions[].resolution.value.outcome.recorded_by` and has JSON type `"object"` and selects `author.layers.predictions[].resolution.value.outcome.status` that is one of `"confirmed"`, `"refuted"`, `"ambiguous"`, `"withdrawn"`.
- Prohibitions: None additional at this path.

<a id="contract-04416d65652ddcf3"></a>

## Field `record:layers.predictions[].resolution.value.outcome/recorded_by`

Meaning: Person or system that recorded the prediction outcome. The containing concept is: Source-supported resolution criterion, event or check location, official outcome and separately attributed candidate observations; unavailable components remain gaps.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.predictions[].resolution.value.outcome.recorded_by`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `resolution` is optional → `value` is required → `outcome` is required.
- Requiredness: `recorded_by` is required in its containing object in formats `1.0–1.4` in oneOf option 2 at `added.layers.predictions[].resolution.value.outcome`, which has `added.layers.predictions[].resolution.value.outcome.status`, `added.layers.predictions[].resolution.value.outcome.evidence_ref`, `added.layers.predictions[].resolution.value.outcome.recorded_at`, `added.layers.predictions[].resolution.value.outcome.recorded_by` and has JSON type `"object"` and selects `added.layers.predictions[].resolution.value.outcome.status` that is one of `"confirmed"`, `"refuted"`, `"ambiguous"`, `"withdrawn"`.
- Prohibitions: None additional at this path.
For `author.layers.predictions[].resolution.value.outcome.recorded_by`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `resolution` is optional → `value` is required → `outcome` is required.
- Requiredness: `recorded_by` is required in its containing object in formats `1.0–1.4` in oneOf option 2 at `author.layers.predictions[].resolution.value.outcome`, which has `author.layers.predictions[].resolution.value.outcome.status`, `author.layers.predictions[].resolution.value.outcome.evidence_ref`, `author.layers.predictions[].resolution.value.outcome.recorded_at`, `author.layers.predictions[].resolution.value.outcome.recorded_by` and has JSON type `"object"` and selects `author.layers.predictions[].resolution.value.outcome.status` that is one of `"confirmed"`, `"refuted"`, `"ambiguous"`, `"withdrawn"`.
- Prohibitions: None additional at this path.

<a id="contract-1a4ab3b28b0ab853"></a>

## Field `record:layers.predictions[].resolution.value.outcome/status`

Meaning: State of the activity, assessment or test described by this containing record, using its listed closed vocabulary. The containing concept is: Source-supported resolution criterion, event or check location, official outcome and separately attributed candidate observations; unavailable components remain gaps.

Representation: Use Form 1 or Form 2.
- Form 1: const "pending".
- Form 2: enum ["confirmed","refuted","ambiguous","withdrawn"].

Applicability: For `added.layers.predictions[].resolution.value.outcome.status`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `resolution` is optional → `value` is required → `outcome` is required.
- Requiredness: `status` is required in its containing object in formats `1.0–1.4` in anyOf option 4 at `added.layers.predictions[].resolution.value`, which has `added.layers.predictions[].resolution.value.outcome`, `added.layers.predictions[].resolution.value.outcome_candidates` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.predictions[].resolution.value.outcome`, which has `added.layers.predictions[].resolution.value.outcome.status`, `added.layers.predictions[].resolution.value.outcome.evidence_ref`, `added.layers.predictions[].resolution.value.outcome.recorded_at`, `added.layers.predictions[].resolution.value.outcome.recorded_by` and has JSON type `"object"` and selects `added.layers.predictions[].resolution.value.outcome.status` that is one of `"confirmed"`, `"refuted"`, `"ambiguous"`, `"withdrawn"` OR formats `1.0–1.4` in oneOf option 1 at `added.layers.predictions[].resolution.value.outcome`, which has `added.layers.predictions[].resolution.value.outcome.status` and has JSON type `"object"` and selects `added.layers.predictions[].resolution.value.outcome.status` that equals `"pending"`.
- Prohibitions: None additional at this path.
For `author.layers.predictions[].resolution.value.outcome.status`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `resolution` is optional → `value` is required → `outcome` is required.
- Requiredness: `status` is required in its containing object in formats `1.0–1.4` in oneOf option 2 at `author.layers.predictions[].resolution.value.outcome`, which has `author.layers.predictions[].resolution.value.outcome.status`, `author.layers.predictions[].resolution.value.outcome.evidence_ref`, `author.layers.predictions[].resolution.value.outcome.recorded_at`, `author.layers.predictions[].resolution.value.outcome.recorded_by` and has JSON type `"object"` and selects `author.layers.predictions[].resolution.value.outcome.status` that is one of `"confirmed"`, `"refuted"`, `"ambiguous"`, `"withdrawn"` OR formats `1.0–1.4` in oneOf option 1 at `author.layers.predictions[].resolution.value.outcome`, which has `author.layers.predictions[].resolution.value.outcome.status` and has JSON type `"object"` and selects `author.layers.predictions[].resolution.value.outcome.status` that equals `"pending"`.
- Prohibitions: None additional at this path.

<a id="contract-b9878aa9b33f275a"></a>

## Field `record:layers.predictions[].resolution.value.outcome_candidates[]/basis`

Meaning: Ground on which this declaration is made; choose the stated basis rather than inventing support for an unknown fact. The containing concept is: Source-supported resolution criterion, event or check location, official outcome and separately attributed candidate observations; unavailable components remain gaps.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.predictions[].resolution.value.outcome_candidates[].basis`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `resolution` is optional → `value` is required → `outcome_candidates` is required in formats `1.0–1.4` in anyOf option 4 at `added.layers.predictions[].resolution.value`, which has `added.layers.predictions[].resolution.value.outcome`, `added.layers.predictions[].resolution.value.outcome_candidates` → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-403ab54c744d36fc"></a>

## Field `record:layers.predictions[].resolution.value.outcome_candidates[]/evidence_ref`

Meaning: Typed reference to the retained evidence on which this assessment or outcome is based. The containing concept is: Source-supported resolution criterion, event or check location, official outcome and separately attributed candidate observations; unavailable components remain gaps.

Representation: Use Form 1.
- Form 1: the [$defs/extended:artifact_ref](serialized-types.md#contract-aa64da26119903a1) representation.

Applicability: For `added.layers.predictions[].resolution.value.outcome_candidates[].evidence_ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `resolution` is optional → `value` is required → `outcome_candidates` is required in formats `1.0–1.4` in anyOf option 4 at `added.layers.predictions[].resolution.value`, which has `added.layers.predictions[].resolution.value.outcome`, `added.layers.predictions[].resolution.value.outcome_candidates` → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-10767883e22aead1"></a>

## Field `record:layers.predictions[].resolution.value.outcome_candidates[]/found_at`

Meaning: Time at which this candidate outcome was found, distinct from a final resolution decision. The containing concept is: Source-supported resolution criterion, event or check location, official outcome and separately attributed candidate observations; unavailable components remain gaps.

Representation: Use Form 1.
- Form 1: type "string"; format `"date-time"`.

Applicability: For `added.layers.predictions[].resolution.value.outcome_candidates[].found_at`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `resolution` is optional → `value` is required → `outcome_candidates` is required in formats `1.0–1.4` in anyOf option 4 at `added.layers.predictions[].resolution.value`, which has `added.layers.predictions[].resolution.value.outcome`, `added.layers.predictions[].resolution.value.outcome_candidates` → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-3328514e38acea94"></a>

## Field `record:layers.predictions[].resolution.value.outcome_candidates[]/status`

Meaning: State of the activity, assessment or test described by this containing record, using its listed closed vocabulary. The containing concept is: Source-supported resolution criterion, event or check location, official outcome and separately attributed candidate observations; unavailable components remain gaps.

Representation: Use Form 1.
- Form 1: enum ["confirmed","refuted","ambiguous"].

Applicability: For `added.layers.predictions[].resolution.value.outcome_candidates[].status`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `resolution` is optional → `value` is required → `outcome_candidates` is required in formats `1.0–1.4` in anyOf option 4 at `added.layers.predictions[].resolution.value`, which has `added.layers.predictions[].resolution.value.outcome`, `added.layers.predictions[].resolution.value.outcome_candidates` → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-701be195019229e6"></a>

## Field `record:layers.predictions[].resolution.value.resolves_by/description`

Meaning: Human-readable account of the referenced observation, event or resolution route. The containing concept is: Source-supported resolution criterion, event or check location, official outcome and separately attributed candidate observations; unavailable components remain gaps.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.predictions[].resolution.value.resolves_by.description`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `resolution` is optional → `value` is required → `resolves_by` is required in formats `1.0–1.4` in anyOf option 2 at `added.layers.predictions[].resolution.value`, which has `added.layers.predictions[].resolution.value.resolves_by`.
- Requiredness: `description` is required in its containing object in formats `1.0–1.4` in oneOf option 3 at `added.layers.predictions[].resolution.value.resolves_by`, which has `added.layers.predictions[].resolution.value.resolves_by.kind`, `added.layers.predictions[].resolution.value.resolves_by.description` and has JSON type `"object"` and selects `added.layers.predictions[].resolution.value.resolves_by.kind` that equals `"event"`.
- Prohibitions: None additional at this path.
For `author.layers.predictions[].resolution.value.resolves_by.description`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `resolution` is optional → `value` is required → `resolves_by` is required in formats `1.0–1.4` in anyOf option 2 at `author.layers.predictions[].resolution.value`, which has `author.layers.predictions[].resolution.value.resolves_by`.
- Requiredness: `description` is required in its containing object in formats `1.0–1.4` in oneOf option 3 at `author.layers.predictions[].resolution.value.resolves_by`, which has `author.layers.predictions[].resolution.value.resolves_by.kind`, `author.layers.predictions[].resolution.value.resolves_by.description` and has JSON type `"object"` and selects `author.layers.predictions[].resolution.value.resolves_by.kind` that equals `"event"`.
- Prohibitions: None additional at this path.

<a id="contract-35288988136f0c3b"></a>

## Field `record:layers.predictions[].resolution.value.resolves_by/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories. The containing concept is: Source-supported resolution criterion, event or check location, official outcome and separately attributed candidate observations; unavailable components remain gaps.

Representation: Use Form 1 or Form 2 or Form 3.
- Form 1: const "date".
- Form 2: const "event".
- Form 3: const "timestamp".

Applicability: For `added.layers.predictions[].resolution.value.resolves_by.kind`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `resolution` is optional → `value` is required → `resolves_by` is required in formats `1.0–1.4` in anyOf option 2 at `added.layers.predictions[].resolution.value`, which has `added.layers.predictions[].resolution.value.resolves_by`.
- Requiredness: `kind` is required in its containing object in formats `1.0–1.4` in oneOf option 3 at `added.layers.predictions[].resolution.value.resolves_by`, which has `added.layers.predictions[].resolution.value.resolves_by.kind`, `added.layers.predictions[].resolution.value.resolves_by.description` and has JSON type `"object"` and selects `added.layers.predictions[].resolution.value.resolves_by.kind` that equals `"event"` OR formats `1.0–1.4` in oneOf option 1 at `added.layers.predictions[].resolution.value.resolves_by`, which has `added.layers.predictions[].resolution.value.resolves_by.kind`, `added.layers.predictions[].resolution.value.resolves_by.value` and has JSON type `"object"` and selects `added.layers.predictions[].resolution.value.resolves_by.kind` that equals `"date"` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.predictions[].resolution.value.resolves_by`, which has `added.layers.predictions[].resolution.value.resolves_by.kind`, `added.layers.predictions[].resolution.value.resolves_by.value` and has JSON type `"object"` and selects `added.layers.predictions[].resolution.value.resolves_by.kind` that equals `"timestamp"`.
- Prohibitions: None additional at this path.
For `author.layers.predictions[].resolution.value.resolves_by.kind`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `resolution` is optional → `value` is required → `resolves_by` is required in formats `1.0–1.4` in anyOf option 2 at `author.layers.predictions[].resolution.value`, which has `author.layers.predictions[].resolution.value.resolves_by`.
- Requiredness: `kind` is required in its containing object in formats `1.0–1.4` in oneOf option 3 at `author.layers.predictions[].resolution.value.resolves_by`, which has `author.layers.predictions[].resolution.value.resolves_by.kind`, `author.layers.predictions[].resolution.value.resolves_by.description` and has JSON type `"object"` and selects `author.layers.predictions[].resolution.value.resolves_by.kind` that equals `"event"` OR formats `1.0–1.4` in oneOf option 1 at `author.layers.predictions[].resolution.value.resolves_by`, which has `author.layers.predictions[].resolution.value.resolves_by.kind`, `author.layers.predictions[].resolution.value.resolves_by.value` and has JSON type `"object"` and selects `author.layers.predictions[].resolution.value.resolves_by.kind` that equals `"date"` OR formats `1.0–1.4` in oneOf option 2 at `author.layers.predictions[].resolution.value.resolves_by`, which has `author.layers.predictions[].resolution.value.resolves_by.kind`, `author.layers.predictions[].resolution.value.resolves_by.value` and has JSON type `"object"` and selects `author.layers.predictions[].resolution.value.resolves_by.kind` that equals `"timestamp"`.
- Prohibitions: None additional at this path.

<a id="contract-15dd47de1572ad97"></a>

## Field `record:layers.predictions[].resolution.value.resolves_by/value`

Meaning: Value of the named logical field in its declared representation; source-literal wording and explicit paraphrase rules are preserved. The containing concept is: Source-supported resolution criterion, event or check location, official outcome and separately attributed candidate observations; unavailable components remain gaps.

Representation: Use Form 1 or Form 2.
- Form 1: type "string"; format `"date"`.
- Form 2: type "string"; format `"date-time"`.

Applicability: For `added.layers.predictions[].resolution.value.resolves_by.value`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `resolution` is optional → `value` is required → `resolves_by` is required in formats `1.0–1.4` in anyOf option 2 at `added.layers.predictions[].resolution.value`, which has `added.layers.predictions[].resolution.value.resolves_by`.
- Requiredness: `value` is required in its containing object in formats `1.0–1.4` in oneOf option 1 at `added.layers.predictions[].resolution.value.resolves_by`, which has `added.layers.predictions[].resolution.value.resolves_by.kind`, `added.layers.predictions[].resolution.value.resolves_by.value` and has JSON type `"object"` and selects `added.layers.predictions[].resolution.value.resolves_by.kind` that equals `"date"` OR formats `1.0–1.4` in oneOf option 2 at `added.layers.predictions[].resolution.value.resolves_by`, which has `added.layers.predictions[].resolution.value.resolves_by.kind`, `added.layers.predictions[].resolution.value.resolves_by.value` and has JSON type `"object"` and selects `added.layers.predictions[].resolution.value.resolves_by.kind` that equals `"timestamp"`.
- Prohibitions: None additional at this path.
For `author.layers.predictions[].resolution.value.resolves_by.value`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `resolution` is optional → `value` is required → `resolves_by` is required in formats `1.0–1.4` in anyOf option 2 at `author.layers.predictions[].resolution.value`, which has `author.layers.predictions[].resolution.value.resolves_by`.
- Requiredness: `value` is required in its containing object in formats `1.0–1.4` in oneOf option 1 at `author.layers.predictions[].resolution.value.resolves_by`, which has `author.layers.predictions[].resolution.value.resolves_by.kind`, `author.layers.predictions[].resolution.value.resolves_by.value` and has JSON type `"object"` and selects `author.layers.predictions[].resolution.value.resolves_by.kind` that equals `"date"` OR formats `1.0–1.4` in oneOf option 2 at `author.layers.predictions[].resolution.value.resolves_by`, which has `author.layers.predictions[].resolution.value.resolves_by.kind`, `author.layers.predictions[].resolution.value.resolves_by.value` and has JSON type `"object"` and selects `author.layers.predictions[].resolution.value.resolves_by.kind` that equals `"timestamp"`.
- Prohibitions: None additional at this path.

<a id="contract-69dae2d0aabd0968"></a>

## Field `record:layers.predictions[].resolution.value/check_where`

Meaning: Where the prediction outcome can be checked, without treating the proposed check as already performed. The containing concept is: Source-supported resolution criterion, event or check location, official outcome and separately attributed candidate observations; unavailable components remain gaps.

Representation: Use Form 1.
- Form 1: the [$defs/extended:reference](serialized-types.md#contract-2334c7b022574eac) representation.

Applicability: For `added.layers.predictions[].resolution.value.check_where`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `resolution` is optional → `value` is required.
- Requiredness: `check_where` is required in its containing object in formats `1.0–1.4` in anyOf option 3 at `added.layers.predictions[].resolution.value`, which has `added.layers.predictions[].resolution.value.check_where`.
- Prohibitions: None additional at this path.
For `author.layers.predictions[].resolution.value.check_where`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `resolution` is optional → `value` is required.
- Requiredness: `check_where` is required in its containing object in formats `1.0–1.4` in anyOf option 3 at `author.layers.predictions[].resolution.value`, which has `author.layers.predictions[].resolution.value.check_where`.
- Prohibitions: None additional at this path.

<a id="contract-0c7441ea381a201d"></a>

## Field `record:layers.predictions[].resolution.value/criterion`

Meaning: Rule under which an observation resolves the prediction, stated before recording the outcome. The containing concept is: Source-supported resolution criterion, event or check location, official outcome and separately attributed candidate observations; unavailable components remain gaps.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.predictions[].resolution.value.criterion`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `resolution` is optional → `value` is required.
- Requiredness: `criterion` is required in its containing object in formats `1.0–1.4` in anyOf option 1 at `added.layers.predictions[].resolution.value`, which has `added.layers.predictions[].resolution.value.criterion`.
- Prohibitions: None additional at this path.
For `author.layers.predictions[].resolution.value.criterion`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `resolution` is optional → `value` is required.
- Requiredness: `criterion` is required in its containing object in formats `1.0–1.4` in anyOf option 1 at `author.layers.predictions[].resolution.value`, which has `author.layers.predictions[].resolution.value.criterion`.
- Prohibitions: None additional at this path.

<a id="contract-e2136c5e5a51e89d"></a>

## Field `record:layers.predictions[].resolution.value/outcome`

Meaning: Retained final outcome of this prediction, with its status, evidence and recording provenance; candidates remain separate.

Representation: Use Form 1 or Form 2.
- Form 1: members `status`; required `status`; `status` equals `"pending"`.
- Form 2: oneOf [Form 3, Form 4].
- Form 3: type "object"; members `status`; required `status`; `status` equals `"pending"`; additional properties forbidden.
- Form 4: type "object"; members `evidence_ref`, `recorded_at`, `recorded_by`, `status`; required `evidence_ref`, `recorded_at`, `recorded_by`, `status`; `status` is one of `"confirmed"`, `"refuted"`, `"ambiguous"`, `"withdrawn"`; additional properties forbidden.

Applicability: For `added.layers.predictions[].resolution.value.outcome`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `resolution` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.predictions[].resolution.value.outcome`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `resolution` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-cf5ceaac7bb9e1db"></a>

## Field `record:layers.predictions[].resolution.value/outcome_candidates`

Meaning: Unresolved candidate outcomes, retained as candidates rather than promoted to a final resolution. The containing concept is: Source-supported resolution criterion, event or check location, official outcome and separately attributed candidate observations; unavailable components remain gaps.

Representation: Use Form 1.
- Form 1: type "array"; minItems `1`.

Applicability: For `added.layers.predictions[].resolution.value.outcome_candidates`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `resolution` is optional → `value` is required.
- Requiredness: `outcome_candidates` is required in its containing object in formats `1.0–1.4` in anyOf option 4 at `added.layers.predictions[].resolution.value`, which has `added.layers.predictions[].resolution.value.outcome`, `added.layers.predictions[].resolution.value.outcome_candidates`.
- Prohibitions: None additional at this path.

<a id="contract-16b0ba33e17c39a4"></a>

## Field `record:layers.predictions[].resolution.value/resolves_by`

Meaning: Time or observable event by which the prediction can be resolved. The containing concept is: Source-supported resolution criterion, event or check location, official outcome and separately attributed candidate observations; unavailable components remain gaps.

Representation: Use Form 1.
- Form 1: oneOf [Form 2, Form 3, Form 4].
- Form 2: type "object"; members `kind`, `value`; required `kind`, `value`; `kind` equals `"date"`; additional properties forbidden.
- Form 3: type "object"; members `kind`, `value`; required `kind`, `value`; `kind` equals `"timestamp"`; additional properties forbidden.
- Form 4: type "object"; members `description`, `event_ref`, `kind`; required `description`, `kind`; `kind` equals `"event"`; additional properties forbidden.

Applicability: For `added.layers.predictions[].resolution.value.resolves_by`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `resolution` is optional → `value` is required.
- Requiredness: `resolves_by` is required in its containing object in formats `1.0–1.4` in anyOf option 2 at `added.layers.predictions[].resolution.value`, which has `added.layers.predictions[].resolution.value.resolves_by`.
- Prohibitions: None additional at this path.
For `author.layers.predictions[].resolution.value.resolves_by`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `resolution` is optional → `value` is required.
- Requiredness: `resolves_by` is required in its containing object in formats `1.0–1.4` in anyOf option 2 at `author.layers.predictions[].resolution.value`, which has `author.layers.predictions[].resolution.value.resolves_by`.
- Prohibitions: None additional at this path.

<a id="contract-9e7f29c440d5ac0f"></a>

## Field `record:layers.predictions[].test_cost.value.duration/unit`

Meaning: Unit in which this duration, quantity or locator position is expressed. The containing concept is: Source-grounded basis and confidence for estimated test resources, duration and monetary cost; unavailable components remain gaps.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.predictions[].test_cost.value.duration.unit`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `test_cost` is optional → `value` is required → `duration` is optional.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.predictions[].test_cost.value.duration.unit`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `test_cost` is optional → `value` is required → `duration` is optional.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-bfc0ab8b741be8eb"></a>

## Field `record:layers.predictions[].test_cost.value.duration/value`

Meaning: Value of the named logical field in its declared representation; source-literal wording and explicit paraphrase rules are preserved. The containing concept is: Source-grounded basis and confidence for estimated test resources, duration and monetary cost; unavailable components remain gaps.

Representation: Use Form 1.
- Form 1: type "number"; exclusiveMinimum `0`.

Applicability: For `added.layers.predictions[].test_cost.value.duration.value`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `test_cost` is optional → `value` is required → `duration` is optional.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.predictions[].test_cost.value.duration.value`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `test_cost` is optional → `value` is required → `duration` is optional.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-3bd4a86f40fea389"></a>

## Field `record:layers.predictions[].test_cost.value.money_range/currency`

Meaning: Currency of the monetary estimate, together with its stated price year. The containing concept is: Source-grounded basis and confidence for estimated test resources, duration and monetary cost; unavailable components remain gaps.

Representation: Use Form 1.
- Form 1: type "string"; pattern `"^[A-Z]{3}(?![\\s\\S])"`.

Applicability: For `added.layers.predictions[].test_cost.value.money_range.currency`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `test_cost` is optional → `value` is required → `money_range` is optional.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.predictions[].test_cost.value.money_range.currency`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `test_cost` is optional → `value` is required → `money_range` is optional.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-b7d16e908d1e042a"></a>

## Field `record:layers.predictions[].test_cost.value.money_range/high`

Meaning: Upper bound of the monetary estimate, without inventing precision that the estimate does not supply. The containing concept is: Source-grounded basis and confidence for estimated test resources, duration and monetary cost; unavailable components remain gaps.

Representation: Use Form 1.
- Form 1: type "number"; minimum `0`.

Applicability: For `added.layers.predictions[].test_cost.value.money_range.high`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `test_cost` is optional → `value` is required → `money_range` is optional.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.predictions[].test_cost.value.money_range.high`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `test_cost` is optional → `value` is required → `money_range` is optional.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-b6dea7b4a9ae9d42"></a>

## Field `record:layers.predictions[].test_cost.value.money_range/low`

Meaning: Lower bound of the monetary estimate in the stated currency and price year. The containing concept is: Source-grounded basis and confidence for estimated test resources, duration and monetary cost; unavailable components remain gaps.

Representation: Use Form 1.
- Form 1: type "number"; minimum `0`.

Applicability: For `added.layers.predictions[].test_cost.value.money_range.low`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `test_cost` is optional → `value` is required → `money_range` is optional.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.predictions[].test_cost.value.money_range.low`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `test_cost` is optional → `value` is required → `money_range` is optional.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-86400d09741b4b66"></a>

## Field `record:layers.predictions[].test_cost.value.money_range/year`

Meaning: Price year of the monetary estimate, so amounts are not compared as if they had the same purchasing context. The containing concept is: Source-grounded basis and confidence for estimated test resources, duration and monetary cost; unavailable components remain gaps.

Representation: Use Form 1.
- Form 1: type "integer"; minimum `1`.

Applicability: For `added.layers.predictions[].test_cost.value.money_range.year`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `test_cost` is optional → `value` is required → `money_range` is optional.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.predictions[].test_cost.value.money_range.year`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `test_cost` is optional → `value` is required → `money_range` is optional.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-1a1c2dd44e5fa93e"></a>

## Field `record:layers.predictions[].test_cost.value/basis`

Meaning: Ground on which this declaration is made; choose the stated basis rather than inventing support for an unknown fact. The containing concept is: Source-grounded basis and confidence for estimated test resources, duration and monetary cost; unavailable components remain gaps.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.predictions[].test_cost.value.basis`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `test_cost` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.predictions[].test_cost.value.basis`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `test_cost` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-00b1f40c835ce621"></a>

## Field `record:layers.predictions[].test_cost.value/confidence`

Meaning: Confidence in the stated estimate or judgement on its declared scale. The containing concept is: Source-grounded basis and confidence for estimated test resources, duration and monetary cost; unavailable components remain gaps.

Representation: Use Form 1.
- Form 1: enum ["low","medium","high"].

Applicability: For `added.layers.predictions[].test_cost.value.confidence`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `test_cost` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.predictions[].test_cost.value.confidence`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item) → `test_cost` is optional → `value` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-ee9f2378599c75a0"></a>

## Field `record:layers.predictions[]/id`

Meaning: Identifier of the record described here; its namespace and representation distinguish it from a display label.

Representation: Use Form 1 or Form 2 or Form 3.
- Form 1: anyOf [Form 4, Form 5].
- Form 2: the [$defs/Logical:Identifier](serialized-types.md#contract-106be66d5d6d16f9) representation.
- Form 3: anyOf [Form 6, Form 5].
- Form 4: type "object"; members `src`, `value`; required `src`, `value`; `src` follows Form 7; `value` follows Form 2; additional properties forbidden.
- Form 5: allOf [Form 2, Form 8].
- Form 6: type "object"; members `locator`, `value`; required `locator`, `value`; `locator` follows Form 7; `value` follows Form 2; additional properties forbidden.
- Form 7: type "string"; minLength `1`; pattern `"\\S"`.
- Form 8: type ["string","number","boolean","null"].
- For `added`: field follows Form 1.
- For `added`: use [source object](serialized-types.md#contract-99e41c30d946f032) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `added.layers.predictions[].id`, which has `added.layers.predictions[].id.value`, `added.layers.predictions[].id.src` and has JSON type `"object"`.
- For `author`: field follows Form 3.
- For `author`: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value Form 2 in 1.0, 1.1, 1.2, 1.3, 1.4 in anyOf option 1 at `author.layers.predictions[].id`, which has `author.layers.predictions[].id.value`, `author.layers.predictions[].id.locator` and has JSON type `"object"`.

Applicability: For `added.layers.predictions[].id`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.predictions[].id`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-fb3cd935a98ad4c5"></a>

## Field `record:layers.predictions[]/known_result_ref`

Meaning: Typed reference to an already known result when a prediction retrodicts or accommodates it.

Representation: For `added`: use [source object](serialized-types.md#contract-059e742506e23fe2) with value [reference](serialized-types.md#contract-fcabd8185281480c) form.
For `author`: use [source object](serialized-types.md#contract-5a2d697748b112ac) with value [reference](serialized-types.md#contract-fcabd8185281480c) form.

Applicability: For `added.layers.predictions[].known_result_ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: `known_result_ref` is required in its containing object in formats `1.0–1.4` when [has `added.layers.predictions[].epistemic_status` and if `added.layers.predictions[].epistemic_status` is present, it has `added.layers.predictions[].epistemic_status.value` and if `added.layers.predictions[].epistemic_status.value` is present, it is one of `"retrodicted"`, `"accommodated"`].
- Prohibitions: None additional at this path.
For `author.layers.predictions[].known_result_ref`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `predictions` is required → `[]` (each supplied array item).
- Requiredness: `known_result_ref` is required in its containing object in formats `1.0–1.4` when [has `author.layers.predictions[].epistemic_status` and if `author.layers.predictions[].epistemic_status` is present, it has `author.layers.predictions[].epistemic_status.value` and if `author.layers.predictions[].epistemic_status.value` is present, it is one of `"retrodicted"`, `"accommodated"`].
- Prohibitions: None additional at this path.

<a id="contract-1e084e5dc9ec896d"></a>

## Field `record:layers.profile.aging_hallmarks.value[]/atom_refs`

Meaning: Card-local identifiers of the claim atoms to which this record is attributed.

Representation: Use Form 1.
- Form 1: type "array"; items Form 2; minItems `1`; uniqueItems `true`.
- Form 2: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.profile.aging_hallmarks.value[].atom_refs`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `profile` is required → `aging_hallmarks` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.profile`, refuse [has `added.layers.profile.aging_hallmarks`] when it is false that [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"ohf:aging@1"`; has JSON type `"array"` and has at least one item matching [equals `"ohf:aging@1"`]]]; In formats `1.0`, at `added.layers.profile`, refuse [has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it equals `"ohf:aging@1"`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-8da8fe961686e893"></a>

## Field `record:layers.profile.aging_hallmarks.value[]/hallmark`

Meaning: Aging hallmark identifier under the pinned hallmark vocabulary.

Representation: Use Form 1.
- Form 1: enum ["genomic_instability","telomere_attrition","epigenetic_alterations","loss_of_proteostasis","disabled_macroautophagy","deregulated_nutrient_sensing","mitochondrial_dysfunction","cellular_senescence","stem_cell_exhaustion","altered_intercellular_communication","chronic_inflammation","dysbiosis"].

Applicability: For `added.layers.profile.aging_hallmarks.value[].hallmark`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `profile` is required → `aging_hallmarks` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.profile`, refuse [has `added.layers.profile.aging_hallmarks`] when it is false that [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"ohf:aging@1"`; has JSON type `"array"` and has at least one item matching [equals `"ohf:aging@1"`]]]; In formats `1.0`, at `added.layers.profile`, refuse [has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it equals `"ohf:aging@1"`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-ca24fbc9cbef01a6"></a>

## Field `record:layers.profile.human_testability.value/prerequisites`

Meaning: Conditions or resources that must be available before the proposed human test can be performed. The containing concept is: Source-supported human feasibility, ethical constraints, regulatory path and prerequisites, preserving unknown components.

Representation: Use Form 1.
- Form 1: minItems `1`.

Applicability: For `added.layers.profile.human_testability.value.prerequisites`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `profile` is required → `human_testability` is optional → `value` is required.
- Requiredness: `prerequisites` is required in its containing object in formats `1.0–1.4` when [has `added.layers.profile.human_testability.value.feasible` and if `added.layers.profile.human_testability.value.feasible` is present, it equals `"with_conditions"`].
- Prohibitions: In formats `1.0`, at `added.layers.profile`, refuse [has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it equals `"ohf:aging@1"`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].
For `author.layers.profile.human_testability.value.prerequisites`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `profile` is required → `human_testability` is optional → `value` is required.
- Requiredness: `prerequisites` is required in its containing object in formats `1.0–1.4` when [has `author.layers.profile.human_testability.value.feasible` and if `author.layers.profile.human_testability.value.feasible` is present, it equals `"with_conditions"`].
- Prohibitions: In formats `1.0`, at `author.layers.profile`, refuse [has `author.layers.profile.domain` and if `author.layers.profile.domain` is present, it equals `"ohf:aging@1"`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-881f46080ac7b2d2"></a>

## Field `record:layers.profile/domain`

Meaning: Declared domain profile, kept distinct from the intervention details and checked by the profile rules.

Representation: Use Form 1.
- Form 1: anyOf [Form 2, Form 3].
- Form 2: enum ["ohf:intervention-pharmacology@1","ohf:aging@1","none"].
- Form 3: type "array"; items Form 2; then Form 4 when [has at least one item matching [equals `"none"`]]; minItems `1`; uniqueItems `true`.
- Form 4: maxItems `1`.

Applicability: For `added.layers.profile.domain`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `profile` is required.
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0`, at `added.layers.profile`, refuse [has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it equals `"ohf:aging@1"`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-f19b0a272dc7246e"></a>

## Field `record:layers.provenance.claim_author_coi.value.coi_declared/kind`

Meaning: Discriminator selecting one of the explicitly listed record forms or source categories. The containing concept is: Funding and conflict-of-interest declarations of the author whose claim the card records, as the source states them, distinguishing explicit absence from unreported information. A cited work's declarations are in evidence.references[].funding_coi.

Representation: Use Form 1 or Form 2.
- Form 1: const "text".
- Form 2: enum ["none_declared","not_reported"].

Applicability: For `added.layers.provenance.claim_author_coi.value.coi_declared.kind`:
- Formats: `1.2–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `provenance` is required → `claim_author_coi` is optional → `value` is required → `coi_declared` is optional.
- Requiredness: `kind` is required in its containing object in formats `1.2–1.4` in oneOf option 1 at `added.layers.provenance.claim_author_coi.value.coi_declared`, which has `added.layers.provenance.claim_author_coi.value.coi_declared.kind`, `added.layers.provenance.claim_author_coi.value.coi_declared.text` and has JSON type `"object"` and selects `added.layers.provenance.claim_author_coi.value.coi_declared.kind` that equals `"text"` OR formats `1.2–1.4` in oneOf option 2 at `added.layers.provenance.claim_author_coi.value.coi_declared`, which has `added.layers.provenance.claim_author_coi.value.coi_declared.kind` and has JSON type `"object"` and selects `added.layers.provenance.claim_author_coi.value.coi_declared.kind` that is one of `"none_declared"`, `"not_reported"`.
- Prohibitions: In formats `1.0`, `1.1`, at `added.layers.provenance`, refuse [has `added.layers.provenance.claim_author_coi`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`].

<a id="contract-756da0bc4edbbb33"></a>

## Field `record:layers.provenance.claim_author_coi.value.coi_declared/text`

Meaning: Literal claim or description selected by this record form, rather than a reference to another value. The containing concept is: Funding and conflict-of-interest declarations of the author whose claim the card records, as the source states them, distinguishing explicit absence from unreported information. A cited work's declarations are in evidence.references[].funding_coi.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.provenance.claim_author_coi.value.coi_declared.text`:
- Formats: `1.2–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `provenance` is required → `claim_author_coi` is optional → `value` is required → `coi_declared` is optional.
- Requiredness: `text` is required in its containing object in formats `1.2–1.4` in oneOf option 1 at `added.layers.provenance.claim_author_coi.value.coi_declared`, which has `added.layers.provenance.claim_author_coi.value.coi_declared.kind`, `added.layers.provenance.claim_author_coi.value.coi_declared.text` and has JSON type `"object"` and selects `added.layers.provenance.claim_author_coi.value.coi_declared.kind` that equals `"text"`.
- Prohibitions: In formats `1.0`, `1.1`, at `added.layers.provenance`, refuse [has `added.layers.provenance.claim_author_coi`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`].

<a id="contract-4f46d752990f09d8"></a>

## Field `record:layers.provenance.heuristic_principle.value[]/author_text`

Meaning: The author wording from which the recorded heuristic designation was taken.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `author.layers.provenance.heuristic_principle.value[].author_text`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `provenance` is required → `heuristic_principle` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-41131e9e00bb09c3"></a>

## Field `record:layers.provenance.heuristic_principle.value[]/basis_quote`

Meaning: Exact passage that supports a restatement; it accompanies the explicit paraphrase marker.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.provenance.heuristic_principle.value[].basis_quote`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `provenance` is required → `heuristic_principle` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-058f46b012947039"></a>

## Field `record:layers.provenance.heuristic_principle.value[]/note`

Meaning: Additional explanation required by the selected other, partial or no form; it remains tied to this record.

Representation: Use Form 1.
- Form 1: type "string"; minLength `1`; pattern `"\\S"`.

Applicability: For `added.layers.provenance.heuristic_principle.value[].note`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `provenance` is required → `heuristic_principle` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: `note` is required in its containing object in formats `1.0–1.4` when [has `added.layers.provenance.heuristic_principle.value[].term` and if `added.layers.provenance.heuristic_principle.value[].term` is present, it equals `"other"`].
- Prohibitions: None additional at this path.
For `author.layers.provenance.heuristic_principle.value[].note`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `provenance` is required → `heuristic_principle` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: `note` is required in its containing object in formats `1.0–1.4` when [has `author.layers.provenance.heuristic_principle.value[].term` and if `author.layers.provenance.heuristic_principle.value[].term` is present, it equals `"other"`].
- Prohibitions: None additional at this path.

<a id="contract-50fb6980241066e2"></a>

## Field `record:layers.provenance.heuristic_principle.value[]/term`

Meaning: Closed-vocabulary designation for the source value, using the pinned vocabulary and its slot.

Representation: Use Form 1.
- Form 1: enum ["accelerate-then-reverse","shared-cause","trigger-vs-maintenance","time-divisions-load","cell-state-vs-composition","cross-disease-transfer","cell-vs-organism-conflict","precursor-causality","amplifier","competing-explanations","break-positive-feedback","long-lived-species-transfer","split-target-functions","reuse-developmental-programs","antagonistic-pleiotropy","reaction-byproducts","other"].

Applicability: For `added.layers.provenance.heuristic_principle.value[].term`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required → `provenance` is required → `heuristic_principle` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.provenance.heuristic_principle.value[].term`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required → `provenance` is required → `heuristic_principle` is optional → `value` is required → `[]` (each supplied array item).
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-1392028d00e37439"></a>

## Field `record:layers/appendix`

Meaning: Container for retained source extensions and supplementary material, including an empty container when none is supplied.

Representation: Use Form 1.
- Form 1: type "object"; members `experiment_plan`, `limitations`, `rationale`, `source_extensions`, `src`; additional properties forbidden.

Applicability: For `added.layers.appendix`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.appendix`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-446af229754ac80f"></a>

## Field `record:layers/core`

Meaning: Container for the claim, its scope, atoms and related explanatory content.

Representation: Use Form 1.
- Form 1: type "object"; members `alternative_explanations`, `assumptions`, `atoms`, `base_rate`, `context`, `explains`, `explanandum`, `falsification_condition`, `first_proposed`, `kind`, `names`, `novelty_assessment`, `opens`, `potential_benefit`, `reinterprets`, `scope`, `src`, `statement`, `testability`, `uncertainties`; additional properties forbidden.

Applicability: For `added.layers.core`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required.
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0–1.2`, at `added.layers.core`, refuse [has `added.layers.core.names`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`, `"1.2"`].
For `author.layers.core`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required.
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0–1.2`, at `author.layers.core`, refuse [has `author.layers.core.names`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`, `"1.2"`].

<a id="contract-a0fe4ad63a4aefc9"></a>

## Field `record:layers/evidence`

Meaning: Container for evidence lines, cited records, selection information and retained exclusions.

Representation: Use Form 1 or Form 2.
- Form 1: type "object"; members `excluded`, `lines`, `references`, `selection_record`, `src`; additional properties forbidden.
- Form 2: type "object"; members `lines`, `references`, `src`; additional properties forbidden.

Applicability: For `added.layers.evidence`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required.
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0`, at `added.layers.evidence`, refuse [has `added.layers.evidence.excluded`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].
For `author.layers.evidence`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-6ec1f802d39c4722"></a>

## Field `record:layers/mechanism`

Meaning: Container for mechanism statements, entities and steps; absence of a mechanism does not invent one.

Representation: Use Form 1.
- Form 1: type "object"; members `black_box`, `entities`, `molecular_targets`, `src`, `steps`, `summary`; additional properties forbidden.

Applicability: For `added.layers.mechanism`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.mechanism`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-ddf39d9ce80e5ab5"></a>

## Field `record:layers/predictions`

Meaning: Array of predictions, each with its own identity and supplied conditions.

Representation: Use Form 1 or Form 2.
- Form 1: type "array"; items Form 3.
- Form 2: type "array"; items Form 4.
- Form 3: type "object"; members `age_window`, `also_expected_under`, `comparator`, `control_quality`, `control_reference`, `control_type`, `derives_from_atom_refs`, `direction`, `discrimination`, `effect_modifiers`, `endpoint`, `endpoint_kind`, `endpoint_orientation`, `epistemic_status`, `equivalence_bounds`, `existing_data_tests`, `experimental_unit`, `extends`, `form`, `horizon`, `id`, `intercurrent_events`, `intermediate_tests`, `intervention`, `known_result_ref`, `missing_data_plan`, `population`, `predictive_uncertainty`, `relational_prediction`, `resolution`, `role`, `src`, `summary_measure`, `system`, `test_cost`, `test_plan_ref`, `threshold`; required `id`; allOf [Form 5]; additional properties forbidden.
- Form 4: type "object"; members `age_window`, `also_expected_under`, `comparator`, `control_quality`, `control_reference`, `derives_from_atom_refs`, `direction`, `effect_modifiers`, `endpoint`, `endpoint_kind`, `endpoint_orientation`, `epistemic_status`, `equivalence_bounds`, `existing_data_tests`, `experimental_unit`, `extends`, `form`, `horizon`, `id`, `intercurrent_events`, `intermediate_tests`, `intervention`, `known_result_ref`, `missing_data_plan`, `population`, `predictive_uncertainty`, `relational_prediction`, `resolution`, `role`, `src`, `summary_measure`, `system`, `test_cost`, `test_plan_ref`, `threshold`; required `id`; allOf [Form 5]; additional properties forbidden.
- Form 5: then Form 6 when [has `this record.epistemic_status` and if `this record.epistemic_status` is present, it has `this record.epistemic_status.value` and if `this record.epistemic_status.value` is present, it is one of `"retrodicted"`, `"accommodated"`].
- Form 6: required `known_result_ref`.

Applicability: For `added.layers.predictions`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
For `author.layers.predictions`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.

<a id="contract-4f8e891d1bf1aafb"></a>

## Field `record:layers/profile`

Meaning: Container for domain-specific content under the selected domain profile.

Representation: Use Form 1 or Form 2.
- Form 1: type "object"; members `aging_hallmarks`, `biomarker`, `combination`, `domain`, `dose_response`, `function_process`, `harm`, `human_testability`, `src`, `transfer_scope`; required `domain`; additional properties forbidden.
- Form 2: type "object"; members `biomarker`, `combination`, `domain`, `dose_response`, `function_process`, `harm`, `human_testability`, `src`, `transfer_scope`; additional properties forbidden.

Applicability: For `added.layers.profile`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required.
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `added.layers.profile`, refuse [has `added.layers.profile.aging_hallmarks`] when it is false that [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"ohf:aging@1"`; has JSON type `"array"` and has at least one item matching [equals `"ohf:aging@1"`]]]; In formats `1.0–1.4`, at `added.layers.profile`, refuse [matches at least one of [has `added.layers.profile.combination`; has `added.layers.profile.dose_response`; has `added.layers.profile.harm`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]]; In formats `1.0`, at `added.layers.profile`, refuse [has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it equals `"ohf:aging@1"`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].
For `author.layers.profile`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required.
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0–1.4`, at `author.layers.profile`, refuse [matches at least one of [has `author.layers.profile.combination`; has `author.layers.profile.dose_response`; has `author.layers.profile.harm`]] when [if `added` is present, it if `added.layers` is present, it if `added.layers.profile` is present, it has `added.layers.profile.domain` and if `added.layers.profile.domain` is present, it matches at least one of [equals `"none"`; equals `["none"]`]]; In formats `1.0`, at `author.layers.profile`, refuse [has `author.layers.profile.domain` and if `author.layers.profile.domain` is present, it equals `"ohf:aging@1"`] when [has `standard_version` and if `standard_version` is present, it equals `"1.0"`].

<a id="contract-587499b0a14de27d"></a>

## Field `record:layers/provenance`

Meaning: Container for source-attributed authorship, heuristic, conflict-of-interest and rights statements.

Representation: Use Form 1 or Form 2.
- Form 1: type "object"; members `author_type`, `claim_author`, `claim_author_coi`, `contributions`, `field_sources`, `foreknowledge`, `generation_heuristic`, `heuristic_principle`, `inspiration_refs`, `licence`, `model`, `origin_method`, `original_artifact`, `parent_refs`, `registration`, `src`, `transformation`, `translation`; additional properties forbidden.
- Form 2: type "object"; members `author_type`, `claim_author`, `contributions`, `field_sources`, `foreknowledge`, `generation_heuristic`, `heuristic_principle`, `inspiration_refs`, `licence`, `model`, `origin_method`, `original_artifact`, `parent_refs`, `registration`, `src`, `transformation`, `translation`; additional properties forbidden.

Applicability: For `added.layers.provenance`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `added` is required → `layers` is required.
- Requiredness: Required in the containing object.
- Prohibitions: In formats `1.0`, `1.1`, at `added.layers.provenance`, refuse [has `added.layers.provenance.claim_author_coi`] when [has `standard_version` and if `standard_version` is present, it is one of `"1.0"`, `"1.1"`].
For `author.layers.provenance`:
- Formats: `1.0–1.4`.
- Containment: `$` (required card) → `author` is required → `layers` is required.
- Requiredness: Required in the containing object.
- Prohibitions: None additional at this path.
