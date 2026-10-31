# Field reference

This reference lists all 220 logical catalogue paths. Definitions, types, profiles, mappings and version rules are normative. Illustrations describe invented software systems, not scientific evidence. A JSON pointer binds each card illustration to the supplied synthetic card. An absent concept is illustrated by an explicit gap; missing values are not invented.

Generated from [the reference data](field-reference.json). Public profiles are check-only: from the source repository root use `python tools/build_field_reference.py --check --profile public/standard-1/manifest.json`. Regenerate derived data and pins before sealing a new profile.

The `basis` key records the catalogue's conceptual source family; it is not evidence for the example's scientific claim. Source records in each card supply that evidence.

The class says how a missing value is treated. `searchable`: the value can be looked for in sources, and a gap records the search. `author_only`: only the author can state it; absence means "not declared", and no search is made. `system`: the value is assigned by the record itself; an empty value is a valid value.

The check says how an added value is checked in an OHF 1.2 card. `passage`: against the paragraph its `src` names, by an entailment checker. `resolution`: against an external record, by a tool. `card`: against the card itself, by `tools/check_refs.py`; no record is written. An object gives the check of each member.

## 0 Identity and versions

### `identity.proposition_id`

Stable local identifier for the scientific proposition, distinct from any speaker or publication.

Type: `Identifier`. Vocabulary: OHF namespace, with external identifiers retained separately. Basis: `sepio`. Class: `system`. Check: `card`.

Example value: Invented illustration for identity.proposition_id (Identifier); the logical type definition governs valid values.

### `identity.version`

Immutable version of this proposition record, to which matches bind.

Type: `Version`. Vocabulary: Positive integer. Basis: `ohf`. Class: `system`. Check: `card`.

Example value: Invented illustration for identity.version (Version); the logical type definition governs valid values.

### `identity.question_refs[]`

Optional references to the question, problem or knowledge gap addressed by the claim, retaining source attribution and any earlier bindings. Not required, and not a comparison or ranking key.

Type: `Reference[]`. Vocabulary: References to question or problem records, with source attribution. Basis: `ohf`. Class: `system`. Check: `card`.

Example value: Invented illustration for identity.question_refs[] (Reference[]); the logical type definition governs valid values.

### `identity.assertions[].id`

Identity of one attributed act of asserting or assessing a proposition.

Type: `Identifier`. Vocabulary: Card-local identifier, separate from the proposition identifier. Basis: `sepio`. Class: `system`. Check: `card`.

Example value: Invented illustration for identity.assertions[].id (Identifier); the logical type definition governs valid values.

### `identity.assertions[].text`

Source wording of this particular assertion, separate from canonical proposition text.

Type: `Text`. Vocabulary: SEPIO Statement.statementText. Basis: `sepio`. Class: `author_only`. Check: `passage`.

Example value: Invented illustration for identity.assertions[].text (Text); the logical type definition governs valid values.

### `identity.assertions[].agent_ref`

Person, organization or agent responsible for this assertion, not the converter.

Type: `Reference`. Vocabulary: SEPIO Contribution / Agent identity. Basis: `sepio`. Class: `author_only`. Check: `card`.

Example value: Invented illustration for identity.assertions[].agent_ref (Reference); the logical type definition governs valid values.

### `identity.assertions[].asserted_at`

Time the assertion was made, distinguished from extraction and registration time.

Type: `DateTime`. Vocabulary: ISO 8601 timestamp with stated precision. Basis: `sepio`. Class: `author_only`. Check: `passage`.

Example value: Invented illustration for identity.assertions[].asserted_at (DateTime); the logical type definition governs valid values.

### `identity.assertions[].stance`

Speaker's stated position on the proposition, with original wording retained.

Type: `Term`. Vocabulary: Source vocabulary plus reviewed OHF mapping. Basis: `sepio`. Class: `author_only`. Check: `passage`.

Example value: Invented illustration for identity.assertions[].stance (Term); the logical type definition governs valid values.

### `identity.assertions[].confidence`

Attributed confidence with scale, elicitation method and calibration status, not a BT score.

Type: `Assessment`. Vocabulary: Declared probability or ordinal scale. Basis: `hep`. Class: `author_only`. Check: `passage`.

Example value: Invented illustration for identity.assertions[].confidence (Assessment); the logical type definition governs valid values.

### `identity.duplicate_cluster_ref`

Curated similarity/deduplication cluster, not proof of identical wording or meaning.

Type: `Reference`. Vocabulary: Reference to a cluster record kept by the publisher, or null. Basis: `micropublications`. Class: `system`. Check: `card`.

Example value: Invented illustration for identity.duplicate_cluster_ref (Reference); the logical type definition governs valid values.

### `identity.representative_ref`

Versioned representative of that cluster, with selection reason retained.

Type: `Reference`. Vocabulary: Versioned reference to one card of the cluster, or null. Basis: `micropublications`. Class: `system`. Check: `card`.

Example value: Invented illustration for identity.representative_ref (Reference); the logical type definition governs valid values.

### `identity.supersedes[]`

Earlier versions explicitly superseded by an authorized author act, retaining history.

Type: `VersionReference[]`. Vocabulary: Versioned references to earlier records of the same proposition. Basis: `ohf`. Class: `system`. Check: `card`.

Example value: Invented illustration for identity.supersedes[] (VersionReference[]); the logical type definition governs valid values.

### `identity.retractions[]`

Author-issued withdrawal or source retraction with target, actor, time, reason and evidence.

Type: `Retraction[]`. Vocabulary: Retraction records; source notices are recorded separately. Basis: `nanopub`. Class: `system`. Check: `passage`.

Example value: Invented illustration for identity.retractions[] (Retraction[]); the logical type definition governs valid values.

### `identity.lifecycle`

The card's state in its publisher's process, as the publisher names it, not inferred from source praise. OHF 1.0 defines no states and no transitions.

Type: `Term`. Vocabulary: The publisher's own label, such as example or fixture; OHF 1.0 defines no lifecycle states or transitions. Basis: `hep`. Class: `system`. Check: `passage`.

Example value: Invented illustration for identity.lifecycle (Term); the logical type definition governs valid values.

## 1 Claim core

### `core.statement`

One bounded scientific assertion preserving negation, modality and quantities.

Type: `Text`. Vocabulary: Source wording plus confirmed canonical restatement. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for core.statement (Text); the logical type definition governs valid values.

Example from fictional card fx_public_switch at `/author/layers/core/statement`:

```json
{
  "value": "In the invented switch fixture, pressing square changes the display to circle.",
  "locator": "JSON:/statement"
}
```

### `core.names[]`

A name that the source itself gives the hypothesis, word for word, each with its own passage. The order carries no meaning. Absent or empty, the source gives no name, and no gap is needed.

Type: `Text[]`. Vocabulary: Source wording, word for word. Basis: `ohf`. Class: `searchable`. Check: `passage`. Since: OHF 1.3.

Example value: Invented illustration for core.names[] (Text[]); the logical type definition governs valid values.

### `core.kind`

Kind of claim, distinct from evidence type and generation method.

Type: `Term`. Vocabulary: OHF vocabulary: mechanism | association | intervention_effect | prediction. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for core.kind (Term); the logical type definition governs valid values.

### `core.explanandum`

Phenomenon or question the claim attempts to explain, without adding an unstated target. It names an observed phenomenon or an open question, not an intended outcome or the goal of an intervention.

Type: `Text`. Vocabulary: Author wording. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for core.explanandum (Text); the logical type definition governs valid values.

Example gap from fictional card fx_public_counter: `core.explanandum`: the invented source supplies no explanandum.

### `core.scope`

Systems and conditions to which the claim applies, including explicit exclusions.

Type: `Text`. Vocabulary: Author wording and domain qualifiers. Basis: `biolink`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for core.scope (Text); the logical type definition governs valid values.

### `core.context[]`

Typed context qualifiers with source locators and context inheritance rules.

Type: `Qualifier[]`. Vocabulary: Typed qualifiers, with the source terms retained. Basis: `biolink`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for core.context[] (Qualifier[]); the logical type definition governs valid values.

### `core.assumptions[].id`

Local identifier of one explicitly declared premise.

Type: `Identifier`. Vocabulary: OHF local identifiers. Basis: `micropublications`. Class: `system`. Check: `card`.

Example value: Invented illustration for core.assumptions[].id (Identifier); the logical type definition governs valid values.

### `core.assumptions[].text`

Author-stated premise, not background supplied by an extractor.

Type: `Text`. Vocabulary: Source wording. Basis: `micropublications`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for core.assumptions[].text (Text); the logical type definition governs valid values.

### `core.assumptions[].fundamental`

Author's explicit fundamental/non-fundamental classification, never guessed.

Type: `Boolean`. Vocabulary: OHF author declaration. Basis: `ohf`. Class: `author_only`. Check: `passage`.

Example value: Invented illustration for core.assumptions[].fundamental (Boolean); the logical type definition governs valid values.

### `core.assumptions[].assessment`

Separate attributed assessment of a premise, with direction, scale and evidence.

Type: `Assessment`. Vocabulary: Attributed assessment record. Basis: `sepio`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for core.assumptions[].assessment (Assessment); the logical type definition governs valid values.

### `core.falsification_condition`

Scoped contrary observation that would count against this claim.

Type: `Text`. Vocabulary: Author-defined resolution rule. Basis: `popper`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for core.falsification_condition (Text); the logical type definition governs valid values.

### `core.atoms[].id`

Identity of a subclaim, retaining its original text and provenance.

Type: `Identifier`. Vocabulary: OHF local identifiers. Basis: `hyque`. Class: `system`. Check: `card`.

Example value: Invented illustration for core.atoms[].id (Identifier); the logical type definition governs valid values.

### `core.atoms[].statement`

Atomic assertion without losing condition, uncertainty or negation.

Type: `Text`. Vocabulary: Source wording. Basis: `hyque`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for core.atoms[].statement (Text); the logical type definition governs valid values.

### `core.atoms[].parent_ref`

Parent claim or atomic group from which context may be inherited.

Type: `Reference`. Vocabulary: Reference to the parent claim or atom; null for a root atom. Basis: `hyque`. Class: `system`. Check: `card`.

Example value: Invented illustration for core.atoms[].parent_ref (Reference); the logical type definition governs valid values.

### `core.atoms[].operator`

Explicit connective among child claims, not an inference from a list.

Type: `Term`. Vocabulary: AND | OR | XOR. Basis: `hyque`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for core.atoms[].operator (Term); the logical type definition governs valid values.

### `core.atoms[].context_override`

Explicit child context differing from its parent, with locator.

Type: `Qualifier[]`. Vocabulary: Typed qualifiers, with a locator. Basis: `ohf`. Class: `system`. Check: `passage`.

Example value: Invented illustration for core.atoms[].context_override (Qualifier[]); the logical type definition governs valid values.

### `core.atoms[].claim_type`

What kind of claim the atom makes. The value other needs a note that says what the claim is.

Type: `Term`. Vocabulary: OHF vocabulary: existence | distribution | association | causal_effect | mechanism | functional_attribution | evolutionary_explanation | development | constitution | quantitative_law | model_sufficiency | historical_reconstruction | other. Basis: `ohf`. Class: `author_only`. Check: `passage`. Zones: `added`.

Example value: Invented illustration for core.atoms[].claim_type (Term); the logical type definition governs valid values.

### `core.atoms[].role`

The part the atom plays in the hypothesis: a core claim, an auxiliary assumption, a consequence of other atoms, or established background knowledge.

Type: `Term`. Vocabulary: OHF vocabulary: core | auxiliary | consequence | background_established. Basis: `ohf`. Class: `author_only`. Check: `passage`. Zones: `added`.

Example value: Invented illustration for core.atoms[].role (Term); the logical type definition governs valid values.

### `core.atoms[].modality`

How firmly the author asserts the atom, with the exact author wording on which the value rests. It records how firmly the author asserts the atom, not whether the document itself demonstrates it: an unhedged assertion is claimed_shown even when the document credits it to other work; a hedge in the author's words (may, likely, suggests) is recorded as such, whatever the document shows.

Type: `Term`. Vocabulary: OHF vocabulary: speculative | proposed | likely | claimed_shown. Basis: `ohf`. Class: `author_only`. Check: `passage`. Zones: `added`.

Example value: Invented illustration for core.atoms[].modality (Term); the logical type definition governs valid values.

### `core.atoms[].requires`

Atoms of this card that must hold for this atom to hold.

Type: `Reference`. Vocabulary: Identifiers of atoms of this card. Basis: `ohf`. Class: `author_only`. Check: `card`. Zones: `added`. Since: OHF 1.1.

Example value: Invented illustration for core.atoms[].requires (Reference); the logical type definition governs valid values.

### `core.atoms[].contradicts`

Atoms of this card that cannot hold together with this atom as stated, such as a version the card states and rejects. Not a relation between hypotheses: that is evidence.

Type: `Reference`. Vocabulary: Identifiers of atoms of this card. Basis: `ohf`. Class: `author_only`. Check: `card`. Zones: `added`. Since: OHF 1.1.

Example value: Invented illustration for core.atoms[].contradicts (Reference); the logical type definition governs valid values.

### `core.atoms[].triple`

The atom as subject, relation and object for machine linking. The statement stays the claim; the triple is a reading of it and may be coarser. Subject and object are ontology terms or mechanism entities of this card.

Type: `Triple`. Vocabulary: Relation from RO (RO:nnnnnnn) or the Biolink Model (biolink:slot); from OHF 1.2 a predicate of ohf:predicates@1 with its label there, and qualifiers from its qualifier slots; subject and object as CURIEs. Basis: `ohf`. Class: `author_only`. Check: `passage`. Zones: `added`. Since: OHF 1.1.

Example value: Invented illustration for core.atoms[].triple (Triple); the logical type definition governs valid values.

### `core.atoms[].scope`

The systems and conditions to which this atom applies, when they are narrower than the scope of the card. Absent, the atom has the scope of the card and needs no gap; a gap says that the passage narrows the atom and the card does not record how.

Type: `Text`. Vocabulary: Author wording and domain qualifiers. Basis: `ohf`. Class: `searchable`. Check: `passage`. Zones: `added`. Since: OHF 1.2.

Example value: Invented illustration for core.atoms[].scope (Text); the logical type definition governs valid values.

### `core.potential_benefit`

Source-grounded potential benefit, target system, causal bridge, horizon and constraints without an unsupported effect estimate.

Type: `PotentialBenefit`. Vocabulary: OHF record. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for core.potential_benefit (PotentialBenefit); the logical type definition governs valid values.

### `core.novelty_assessment`

Bounded, source-grounded assessment of new and shared content with retained search or review evidence.

Type: `NoveltyAssessment`. Vocabulary: OHF record; status claimed | bounded_search | expert_review | known_result (OHF 1.1: the result is already published, named by prior_claim_refs within a recorded search, and there is no new content). Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for core.novelty_assessment (NoveltyAssessment); the logical type definition governs valid values.

### `core.uncertainties[]`

Explicit unresolved scientific questions and their consequences, targets and possible resolution tests.

Type: `Uncertainty[]`. Vocabulary: OHF record. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for core.uncertainties[] (Uncertainty[]); the logical type definition governs valid values.

### `core.alternative_explanations[]`

Source-grounded alternative explanations outside the pinned comparison pool, retaining shared observations and distinguishing predictions. In-pool comparisons use pair-level diagnostics.

Type: `AlternativeExplanation[]`. Vocabulary: OHF record. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for core.alternative_explanations[] (AlternativeExplanation[]); the logical type definition governs valid values.

### `core.alternative_explanations[].id`

Identifier of the alternative explanation, so that an evidence line or a prediction can name it without depending on its position in the list.

Type: `Identifier`. Vocabulary: Card-local identifier, unique among alternatives. Basis: `ohf`. Class: `system`. Check: `card`. Since: OHF 1.1.

Example value: Invented illustration for core.alternative_explanations[].id (Identifier); the logical type definition governs valid values.

### `core.base_rate`

Source-grounded rate in an explicit reference class, with denominator and source horizon preserving its stated precision.

Type: `BaseRate`. Vocabulary: OHF record. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for core.base_rate (BaseRate); the logical type definition governs valid values.

### `core.explains[]`

Observations the hypothesis accounts for. Each item records the observation, its current status (unexplained, contested, explained by a rival hypothesis, or explained by an accepted account), whether the hypothesis explains it directly or as a consequence, and the atoms or predictions that do the explaining. Only unexplained and contested observations count as gaps in knowledge. Serves the question: which gaps in knowledge would the hypothesis close if confirmed?

Type: `Explanandum[]`. Vocabulary: OHF vocabulary: status unexplained | contested | explained_by_rival | explained; mode direct | consequence. Basis: `ohf`. Class: `searchable`. Check: `passage`. Question part: `gaps_closed`.

Example value: Invented illustration for core.explains[] (Explanandum[]); the logical type definition governs valid values.

### `core.reinterprets[]`

Existing findings that the hypothesis reads differently: the finding, its current interpretation, the proposed interpretation and the atoms that ground it. Serves the question: which existing data would the hypothesis make us reinterpret?

Type: `Reinterpretation[]`. Vocabulary: No fixed vocabulary; each item holds the finding, its current and proposed interpretations and the atom identifiers. Basis: `ohf`. Class: `searchable`. Check: `passage`. Question part: `data_reinterpreted`.

Example value: Invented illustration for core.reinterprets[] (Reinterpretation[]); the logical type definition governs valid values.

### `core.opens[]`

New questions that the hypothesis makes worth asking, why they are not asked today and, when known, the method that would answer them. Serves the question: which new directions would the hypothesis open?

Type: `OpenedQuestion[]`. Vocabulary: No fixed vocabulary; each item holds the question, why it could not be asked before, the enabling method and the atom identifiers. Basis: `ohf`. Class: `searchable`. Check: `passage`. Question part: `directions_opened`.

Example value: Invented illustration for core.opens[] (OpenedQuestion[]); the logical type definition governs valid values.

### `core.testability`

Whether the claim can be tested in any system, in principle and in practice, with a justification and the cheapest known test. When a human study is the cheapest test, the test refers to profile.human_testability instead of restating it.

Type: `Testability`. Vocabulary: OHF vocabulary: in_principle testable | not_testable | unclear; in_practice feasible_now | needs_new_method | not_feasible | unclear. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for core.testability (Testability); the logical type definition governs valid values.

### `core.first_proposed`

When the idea was first proposed: a date at the stated precision, the record that shows it, and whether the date comes from the author's statement or from a bounded search. A bounded search names its search scope.

Type: `FirstProposal`. Vocabulary: OHF vocabulary: precision year | month | day; basis author_statement | bounded_search. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for core.first_proposed (FirstProposal); the logical type definition governs valid values.

## 2 Mechanism

### `mechanism.summary`

Author's narrative mechanism, separate from a verified causal conclusion.

Type: `Text`. Vocabulary: Source wording. Basis: `indra`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for mechanism.summary (Text); the logical type definition governs valid values.

### `mechanism.black_box`

Whether mechanism is explicitly treated as unknown/black-box, not merely omitted.

Type: `Boolean`. Vocabulary: OHF author declaration. Basis: `ohf`. Class: `author_only`. Check: `passage`.

Example value: Invented illustration for mechanism.black_box (Boolean); the logical type definition governs valid values.

### `mechanism.entities[].id`

Stable identifier for an explicitly grounded biological entity.

Type: `Identifier`. Vocabulary: Identifiers from ChEBI, UniProt, GO, Reactome or another named registry. Basis: `indra`. Class: `searchable`. Check: `card`.

Example value: Invented illustration for mechanism.entities[].id (Identifier); the logical type definition governs valid values.

### `mechanism.entities[].label`

Source name of the entity and any verified normalized label.

Type: `Text`. Vocabulary: Source wording; a normalized label names its registry release. Basis: `indra`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for mechanism.entities[].label (Text); the logical type definition governs valid values.

### `mechanism.steps[].id`

Identity of one proposed mechanistic step.

Type: `Identifier`. Vocabulary: OHF local identifiers. Basis: `indra`. Class: `system`. Check: `card`.

Example value: Invented illustration for mechanism.steps[].id (Identifier); the logical type definition governs valid values.

### `mechanism.steps[].subject_ref`

Grounded subject entity of the proposed step.

Type: `Reference`. Vocabulary: Identifier of an entity in mechanism.entities[]. Basis: `indra`. Class: `searchable`. Check: `card`.

Example value: Invented illustration for mechanism.steps[].subject_ref (Reference); the logical type definition governs valid values.

### `mechanism.steps[].relation`

Typed relation, with its ontology identifier and version when mapped.

Type: `Term`. Vocabulary: RO or a reviewed domain relation mapping. Basis: `biolink`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for mechanism.steps[].relation (Term); the logical type definition governs valid values.

### `mechanism.steps[].sign`

Declared positive, negative or unspecified effect, distinct from truth/negation.

Type: `Term`. Vocabulary: OHF vocabulary: positive | negative | unspecified. Basis: `indra`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for mechanism.steps[].sign (Term); the logical type definition governs valid values.

### `mechanism.steps[].object_ref`

Grounded object entity of the proposed step.

Type: `Reference`. Vocabulary: Identifier of an entity in mechanism.entities[]. Basis: `indra`. Class: `searchable`. Check: `card`.

Example value: Invented illustration for mechanism.steps[].object_ref (Reference); the logical type definition governs valid values.

### `mechanism.steps[].evidence_type`

Type of support for this step, not a numeric confidence invented from a citation.

Type: `Term`. Vocabulary: ECO identifier with release/source locator. Basis: `eco`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for mechanism.steps[].evidence_type (Term); the logical type definition governs valid values.

### `mechanism.steps[].evidence_refs[]`

Evidence lines that assess this exact step.

Type: `Reference[]`. Vocabulary: Identifiers of evidence.lines[] in this card. Basis: `sepio`. Class: `searchable`. Check: `card`.

Example value: Invented illustration for mechanism.steps[].evidence_refs[] (Reference[]); the logical type definition governs valid values.

### `mechanism.steps[].context`

System and conditions of this step, retaining explicit deviations from the claim.

Type: `Qualifier[]`. Vocabulary: Typed qualifiers, with the source terms retained. Basis: `biolink`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for mechanism.steps[].context (Qualifier[]); the logical type definition governs valid values.

### `mechanism.molecular_targets[]`

Identified molecular targets and their supported roles in the proposed mechanism.

Type: `MolecularTarget[]`. Vocabulary: OHF record. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for mechanism.molecular_targets[] (MolecularTarget[]); the logical type definition governs valid values.

## 3 Predictions and estimands

### `predictions[].id`

Local identity of one prediction, distinct from an observed outcome.

Type: `Identifier`. Vocabulary: OHF local identifiers. Basis: `ohf`. Class: `system`. Check: `card`.

Example value: Invented illustration for predictions[].id (Identifier); the logical type definition governs valid values.

### `predictions[].population`

Target population/system definition, not a convenience sample inferred by the converter.

Type: `Text`. Vocabulary: ICH estimand population, in the source terms. Basis: `ich`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].population (Text); the logical type definition governs valid values.

### `predictions[].system.taxon`

Source-stated organism, with a verified taxonomy mapping when available.

Type: `Term`. Vocabulary: NCBI Taxonomy, otherwise explicit missingness. Basis: `arrive`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].system.taxon (Term); the logical type definition governs valid values.

### `predictions[].system.taxon_id`

NCBI Taxonomy identifier of the taxon named in taxon.

Type: `Identifier`. Vocabulary: NCBI Taxonomy, as NCBITaxon:<number>. Basis: `ohf`. Class: `searchable`. Check: `resolution`. Zones: `added`. Since: OHF 1.1.

Example value: Invented illustration for predictions[].system.taxon_id (Identifier); the logical type definition governs valid values.

### `predictions[].system.strain_or_line`

Strain, genotype or cell-line identity, keeping supplied identifiers.

Type: `TextOrTerm`. Vocabulary: Free text; use a strain or cell-line registry identifier where one exists. Basis: `arrive`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].system.strain_or_line (TextOrTerm); the logical type definition governs valid values.

### `predictions[].system.sex`

Source-stated sex or applicable population description.

Type: `TextOrTerm`. Vocabulary: Source wording, without defaulting to both sexes. Basis: `arrive`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].system.sex (TextOrTerm); the logical type definition governs valid values.

### `predictions[].system.age_at_start`

Age when treatment or observation starts, with units and origin.

Type: `QuantityOrInterval`. Vocabulary: UCUM-compatible units and explicit time origin. Basis: `arrive`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].system.age_at_start (QuantityOrInterval); the logical type definition governs valid values.

### `predictions[].experimental_unit`

Unit assigned to intervention or observed, distinct from organism label and analysis unit.

Type: `TextOrTerm`. Vocabulary: Source study design. Basis: `arrive`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].experimental_unit (TextOrTerm); the logical type definition governs valid values.

### `predictions[].system.assessment_age`

Age at endpoint assessment, distinguished from treatment-start age and follow-up.

Type: `QuantityOrInterval`. Vocabulary: Source-defined time origin. Basis: `arrive`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].system.assessment_age (QuantityOrInterval); the logical type definition governs valid values.

### `predictions[].system.site`

Experimental site, laboratory or cohort context when relevant.

Type: `TextOrReference`. Vocabulary: Source identifiers. Basis: `arrive`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].system.site (TextOrReference); the logical type definition governs valid values.

### `predictions[].system.kind`

Level of organization of the test system.

Type: `Term`. Vocabulary: OHF vocabulary: cell | tissue | organism | population | community | ecosystem | clade | in_silico | other. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].system.kind (Term); the logical type definition governs valid values.

### `predictions[].system.environment`

Conditions in which the system is studied, such as laboratory culture, a field site or a simulation.

Type: `Text`. Vocabulary: Source text. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].system.environment (Text); the logical type definition governs valid values.

### `predictions[].system.spatial_scale`

Spatial extent of the system or of the observation, such as a culture well, a lake or a continent.

Type: `Text`. Vocabulary: Source text. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].system.spatial_scale (Text); the logical type definition governs valid values.

### `predictions[].system.temporal_scale`

Time span over which the prediction applies, such as hours, a growing season or evolutionary time.

Type: `Text`. Vocabulary: Source text. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].system.temporal_scale (Text); the logical type definition governs valid values.

### `predictions[].intervention.agent`

Intervention identity, preserving mixtures and unresolved names.

Type: `TextOrTerm`. Vocabulary: ChEBI or another named registry, otherwise the source name. Basis: `ich`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].intervention.agent (TextOrTerm); the logical type definition governs valid values.

### `predictions[].intervention.dose`

Dose value or range with unit, denominator and administration basis.

Type: `Quantity`. Vocabulary: UCUM-compatible expression plus original dose string. Basis: `ucum`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].intervention.dose (Quantity); the logical type definition governs valid values.

### `predictions[].intervention.regimen`

Frequency and administration schedule, without deriving it from a dose.

Type: `Text`. Vocabulary: Source wording. Basis: `ich`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].intervention.regimen (Text); the logical type definition governs valid values.

### `predictions[].intervention.duration`

Length of intervention, separate from observation horizon.

Type: `QuantityOrInterval`. Vocabulary: UCUM-compatible duration. Basis: `ucum`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].intervention.duration (QuantityOrInterval); the logical type definition governs valid values.

### `predictions[].intervention.route`

Administration route when stated and applicable.

Type: `TextOrTerm`. Vocabulary: Source wording in value; in the added zone also a closed term (ohf:terms@1, route), required from OHF 1.1, with a note for other. Basis: `arrive`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].intervention.route (TextOrTerm); the logical type definition governs valid values.

### `predictions[].intervention.formulation`

Source-stated formulation and preparation, not inferred from the agent name.

Type: `Text`. Vocabulary: Free text; use a domain registry identifier where one exists. Basis: `arrive`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].intervention.formulation (Text); the logical type definition governs valid values.

### `predictions[].intervention.nominal_concentration`

Nominal feed/medium concentration, with its own denominator and original unit.

Type: `Quantity`. Vocabulary: UCUM-compatible syntax plus biological basis. Basis: `ucum`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].intervention.nominal_concentration (Quantity); the logical type definition governs valid values.

### `predictions[].intervention.measured_concentration`

Assayed concentration in the named preparation, with measurement context.

Type: `QuantityAndSource`. Vocabulary: Declared assay/context. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].intervention.measured_concentration (QuantityAndSource); the logical type definition governs valid values.

### `predictions[].intervention.intake`

Consumed quantity and timing when supplied, separate from concentration.

Type: `QuantityAndSource`. Vocabulary: Source intake basis. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].intervention.intake (QuantityAndSource); the logical type definition governs valid values.

### `predictions[].intervention.systemic_exposure`

Measured or predicted systemic exposure, retaining specimen/time context.

Type: `QuantityAndSource`. Vocabulary: Source assay, with specimen and time. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].intervention.systemic_exposure (QuantityAndSource); the logical type definition governs valid values.

### `predictions[].comparator`

Treatment/control condition defining the contrast.

Type: `TextOrRecord`. Vocabulary: ICH treatment conditions, PICO comparator. Basis: `ich`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].comparator (TextOrRecord); the logical type definition governs valid values.

### `predictions[].control_reference`

Reference control distribution, line or protocol used to assess control quality.

Type: `SourceBoundRecord`. Vocabulary: Source-bound record of the control. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].control_reference (SourceBoundRecord); the logical type definition governs valid values.

### `predictions[].control_quality`

Attributed assessment of control comparability against that reference.

Type: `Assessment`. Vocabulary: Declared criteria, not an imported p-value. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].control_quality (Assessment); the logical type definition governs valid values.

### `predictions[].control_type`

Kind of each control condition of the comparator, as closed terms. The value other needs a note that says what the control is.

Type: `Term[]`. Vocabulary: OHF terms vocabulary (ohf:terms@1, control_type): placebo | vehicle | untreated | wild_type | active_comparator | baseline | historical | none | not_stated | other. Basis: `ohf`. Class: `searchable`. Check: `passage`. Zones: `added`. Since: OHF 1.1.

Example value: Invented illustration for predictions[].control_type (Term[]); the logical type definition governs valid values.

### `predictions[].endpoint`

Variable measured and its operational definition, not a summary statistic.

Type: `TextOrTerm`. Vocabulary: PATO/MP or reviewed phenotype mapping. Basis: `ich`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].endpoint (TextOrTerm); the logical type definition governs valid values.

### `predictions[].endpoint_orientation`

Meaning of increasing or decreasing this endpoint, without assuming benefit.

Type: `Text`. Vocabulary: Source-defined endpoint semantics. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].endpoint_orientation (Text); the logical type definition governs valid values.

### `predictions[].relational_prediction`

Declared multi-arm ordering or interaction contrast, not invented independent binary effects.

Type: `RelationRecord`. Vocabulary: Author-stated ordering and conditions. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].relational_prediction (RelationRecord); the logical type definition governs valid values.

### `predictions[].endpoint_kind`

Kind of endpoint: what is measured, such as lifespan, function or a biomarker. The level of the system, such as in vitro, is evidence.lines[].human_proximity.

Type: `Term`. Vocabulary: Source wording in value; in the added zone also a closed term (ohf:terms@1, endpoint_kind), required from OHF 1.1, with a note for other. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].endpoint_kind (Term); the logical type definition governs valid values.

### `predictions[].summary_measure`

Population-level summary and contrast, including scale and statistic identity.

Type: `SummaryMeasure`. Vocabulary: ICH estimand, STATO where verified. Basis: `ich`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].summary_measure (SummaryMeasure); the logical type definition governs valid values.

### `predictions[].summary_measure.contrast`

Exact difference, ratio or other contrast and reference direction.

Type: `TextOrTerm`. Vocabulary: Author-defined contrast. Basis: `ich`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].summary_measure.contrast (TextOrTerm); the logical type definition governs valid values.

### `predictions[].summary_measure.scale`

Scale of the target summary, not the inferential test used.

Type: `TextOrTerm`. Vocabulary: Source definition and verified STATO mapping when available. Basis: `ich`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].summary_measure.scale (TextOrTerm); the logical type definition governs valid values.

### `predictions[].intercurrent_events[].event`

Event affecting interpretation of the stated endpoint.

Type: `TextOrTerm`. Vocabulary: Source event definition. Basis: `ich`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].intercurrent_events[].event (TextOrTerm); the logical type definition governs valid values.

### `predictions[].intercurrent_events[].strategy`

Declared strategy for this particular event.

Type: `Term`. Vocabulary: ICH strategy family only when source-stated. Basis: `ich`. Class: `author_only`. Check: `passage`.

Example value: Invented illustration for predictions[].intercurrent_events[].strategy (Term); the logical type definition governs valid values.

### `predictions[].intercurrent_events[].justification`

Source rationale for the event strategy and target scientific question.

Type: `TextAndSource`. Vocabulary: ICH-informed OHF adaptation. Basis: `ich`. Class: `author_only`. Check: `passage`.

Example value: Invented illustration for predictions[].intercurrent_events[].justification (TextAndSource); the logical type definition governs valid values.

### `predictions[].intercurrent_events[]`

Each event affecting interpretation and its declared estimand strategy.

Type: `EventStrategy[]`. Vocabulary: ICH five strategy families. Basis: `ich`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].intercurrent_events[] (EventStrategy[]); the logical type definition governs valid values.

### `predictions[].missing_data_plan`

Missing observations and administrative censoring, separate from intercurrent events.

Type: `Text`. Vocabulary: Study/analysis plan. Basis: `ich`. Class: `author_only`. Check: `passage`.

Example value: Invented illustration for predictions[].missing_data_plan (Text); the logical type definition governs valid values.

### `predictions[].direction`

Source-stated increase, decrease, qualitative no-change, exact-null or bounded equivalence, retaining modality and reference direction. Missing equivalence margins remain an operationalization gap; a non-significant result establishes none of these claims.

Type: `Term`. Vocabulary: Term for one of the directions in the definition; bounded equivalence requires explicit margins, scale and decision rule. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].direction (Term); the logical type definition governs valid values.

### `predictions[].threshold`

Author-stated decision/effect threshold, its units and strictness.

Type: `QuantityOrRule`. Vocabulary: Source wording. Basis: `ohf`. Class: `author_only`. Check: `passage`.

Example value: Invented illustration for predictions[].threshold (QuantityOrRule); the logical type definition governs valid values.

### `predictions[].equivalence_bounds`

Prespecified equivalence margins and scale; absence of significance is not equivalence.

Type: `IntervalAndRule`. Vocabulary: Declared SESOI/TOST-style design, not inferred. Basis: `ohf`. Class: `author_only`. Check: `passage`.

Example value: Invented illustration for predictions[].equivalence_bounds (IntervalAndRule); the logical type definition governs valid values.

### `predictions[].horizon`

Time from an explicitly stated origin to the predicted endpoint.

Type: `QuantityOrInterval`. Vocabulary: UCUM-compatible duration. Basis: `ich`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].horizon (QuantityOrInterval); the logical type definition governs valid values.

### `predictions[].age_window`

Age range in which the effect is asserted, separate from study start age.

Type: `Interval`. Vocabulary: Source wording, with the age unit the source states. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].age_window (Interval); the logical type definition governs valid values.

### `predictions[].effect_modifiers[]`

Prespecified factors modifying the predicted effect and their stated directions.

Type: `Qualifier[]`. Vocabulary: Typed qualifiers declared by the author. Basis: `biolink`. Class: `author_only`. Check: `passage`.

Example value: Invented illustration for predictions[].effect_modifiers[] (Qualifier[]); the logical type definition governs valid values.

### `predictions[].predictive_uncertainty`

Declared predictive interval or event probability with target and scale; its source binding identifies who stated it.

Type: `DistributionOrAssessment`. Vocabulary: Explicit method/coverage or elicitation. Basis: `ohf`. Class: `author_only`. Check: `passage`.

Example value: Invented illustration for predictions[].predictive_uncertainty (DistributionOrAssessment); the logical type definition governs valid values.

### `predictions[].intermediate_tests[].observable`

Intermediate observable and null/alternative hypotheses. This path is the sourced observable component; H0, H1, procedure and phase are its TestRecord siblings.

Type: `Text`. Vocabulary: Source text of the observable. Basis: `popper`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].intermediate_tests[].observable (Text); the logical type definition governs valid values.

### `predictions[].intermediate_tests[].validity_justification`

Separate justification for the required main-null implies subtest-null relation.

Type: `TextAndSource`. Vocabulary: A declared proof/argument, never inferred from the prompt. Basis: `popper`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].intermediate_tests[].validity_justification (TextAndSource); the logical type definition governs valid values.

### `predictions[].test_plan_ref`

Source-bound experimental plan, kept separate from actual results.

Type: `Reference`. Vocabulary: Reference to appendix.experiment_plan or to a preregistration. Basis: `osf`. Class: `searchable`. Check: `card`.

Example value: Invented illustration for predictions[].test_plan_ref (Reference); the logical type definition governs valid values.

### `predictions[].test_cost`

Source-grounded basis and confidence for estimated test resources, duration and monetary cost; unavailable components remain gaps.

Type: `TestCost`. Vocabulary: OHF record. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].test_cost (TestCost); the logical type definition governs valid values.

### `predictions[].role`

Source-grounded primary or secondary role of the prediction.

Type: `primary|secondary`. Vocabulary: OHF record. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].role (primary|secondary); the logical type definition governs valid values.

### `predictions[].resolution`

Source-supported resolution criterion, event or check location, official outcome and separately attributed candidate observations; unavailable components remain gaps.

Type: `Resolution`. Vocabulary: OHF record. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].resolution (Resolution); the logical type definition governs valid values.

### `predictions[].existing_data_tests[]`

Identified existing datasets and what each could test, with source-supported access and partial duration or cost estimates. Retaining a reference or access record does not imply possession of the dataset.

Type: `ExistingDataTest[]`. Vocabulary: OHF record. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].existing_data_tests[] (ExistingDataTest[]); the logical type definition governs valid values.

### `predictions[].epistemic_status`

Whether the prediction was stated before its result was known (novel), derived for a result already known (retrodicted), or adjusted to fit a known result (accommodated).

Type: `Term`. Vocabulary: OHF vocabulary: novel | retrodicted | accommodated. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].epistemic_status (Term); the logical type definition governs valid values.

### `predictions[].known_result_ref`

The known result that a retrodicted or accommodated prediction was derived for or fitted to: an evidence line of this card or an external record. Required for those two statuses.

Type: `Reference`. Vocabulary: Card pointer or external reference. Basis: `ohf`. Class: `searchable`. Check: `card`.

Example value: Invented illustration for predictions[].known_result_ref (Reference); the logical type definition governs valid values.

### `predictions[].form`

Logical form of the prediction, which says what kind of observation tests it. A direction is needed only for a directional contrast.

Type: `Term`. Vocabulary: OHF vocabulary: directional_contrast | presence_absence | parameter_value | functional_form | pattern | distribution | phylogenetic_comparative | historical_counterfactual. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for predictions[].form (Term); the logical type definition governs valid values.

### `predictions[].derives_from_atom_refs[]`

Identifiers of the claim atoms from which the prediction follows.

Type: `Identifier[]`. Vocabulary: Identifiers of core.atoms[] in this card. Basis: `ohf`. Class: `searchable`. Check: `card`.

Example value: Invented illustration for predictions[].derives_from_atom_refs[] (Identifier[]); the logical type definition governs valid values.

### `predictions[].also_expected_under[]`

Alternatives under which the same outcome is also expected: a reference to an item of core.alternative_explanations[], or the vocabulary value unspecified_other_mechanism. Free text is not allowed.

Type: `AlternativeReference[]`. Vocabulary: OHF vocabulary: card pointer or unspecified_other_mechanism. Basis: `ohf`. Class: `searchable`. Check: `card`.

Example value: Invented illustration for predictions[].also_expected_under[] (AlternativeReference[]); the logical type definition governs valid values.

### `predictions[].discrimination`

How well the outcome separates the hypothesis from the alternatives that also expect it: none, weak or strong. It is the assessment of whoever recorded it, held in the added zone with its assessor, not a statement of the hypothesis author.

Type: `Assessment`. Vocabulary: OHF vocabulary: none | weak | strong. Basis: `ohf`. Class: `author_only`. Check: `passage`. Zones: `added`.

Example value: Invented illustration for predictions[].discrimination (Assessment); the logical type definition governs valid values.

## 4 Evidence

### `evidence.lines[].id`

Identity of one evidence assessment about an exact claim, step or prediction.

Type: `Identifier`. Vocabulary: Card-local identifier. Basis: `sepio`. Class: `system`. Check: `card`.

Example value: Invented illustration for evidence.lines[].id (Identifier); the logical type definition governs valid values.

### `evidence.lines[].target_ref`

Versioned proposition, atom, mechanism step or prediction being assessed.

Type: `Reference`. Vocabulary: OHF scoped references. Basis: `sepio`. Class: `searchable`. Check: `card`.

Example value: Invented illustration for evidence.lines[].target_ref (Reference); the logical type definition governs valid values.

### `evidence.lines[].direction`

Whether the assessed evidence supports, disputes or is neutral toward the target.

Type: `Term`. Vocabulary: SEPIO direction with original source stance retained. Basis: `sepio`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for evidence.lines[].direction (Term); the logical type definition governs valid values.

### `evidence.lines[].items[]`

Data, study or passage items supporting the assessment, with versions and locators.

Type: `SourceBoundRecord[]`. Vocabulary: SEPIO evidence items. Basis: `sepio`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for evidence.lines[].items[] (SourceBoundRecord[]); the logical type definition governs valid values.

### `evidence.lines[].quote`

Exact quoted text with byte/text locator, verification state and reuse basis.

Type: `SourceQuotation`. Vocabulary: OHF quotation contract. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for evidence.lines[].quote (SourceQuotation); the logical type definition governs valid values.

### `evidence.lines[].quote_withheld`

The quote of the line is not reproduced because the text may not be quoted: its licence is unknown, it forbids derivatives (NC-ND), or no open text exists. The line keeps the locator and the record of the source, a paraphrase in the added zone, and the sentence of the abstract that entails the paraphrase. Such a line counts in the card and is shown to judges, but it does not make the disputing side for completeness full.

Type: `WithheldQuotation`. Vocabulary: reason licence_unknown | nc_nd | no_open_text; record_ref scheme doi | pmid. Basis: `ohf`. Class: `searchable`. Check by member: `reason` resolution, `record_ref` resolution, `locator` card, `paraphrase` passage, `abstract_quote` passage. Zones: `added`. Since: OHF 1.1.

Example value: Invented illustration for evidence.lines[].quote_withheld (WithheldQuotation); the logical type definition governs valid values.

### `evidence.lines[].data_availability`

Whether the data on which the line rests can be obtained, as the source states it: public, on request, or not available, with the restriction and, on request, the route to them.

Type: `DataAvailability`. Vocabulary: OHF vocabulary: availability public | on_request | not_available; restriction and route as text; route required for on_request. Basis: `ohf`. Class: `searchable`. Check: `passage`. Zones: `added`. Since: OHF 1.2.

Example value: Invented illustration for evidence.lines[].data_availability (DataAvailability); the logical type definition governs valid values.

### `evidence.lines[].evidence_type`

Evidence category, not a quality score.

Type: `Term`. Vocabulary: ECO with pinned term/version. Basis: `eco`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for evidence.lines[].evidence_type (Term); the logical type definition governs valid values.

### `evidence.lines[].knowledge_level`

Knowledge-level qualifier for the particular association/assertion.

Type: `Term`. Vocabulary: Pinned Biolink enum. Basis: `biolink`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for evidence.lines[].knowledge_level (Term); the logical type definition governs valid values.

### `evidence.lines[].agent_type`

How the evidence assertion was produced, attached to the specific association.

Type: `Term`. Vocabulary: Pinned Biolink enum. Basis: `biolink`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for evidence.lines[].agent_type (Term); the logical type definition governs valid values.

### `evidence.lines[].hypothesis_flag`

Explicit source epistemic hypothesis flag; absence is not false.

Type: `Boolean`. Vocabulary: INDRA optional epistemics. Basis: `indra`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for evidence.lines[].hypothesis_flag (Boolean); the logical type definition governs valid values.

### `evidence.lines[].negated_flag`

Explicit source negation flag; distinguish negating a relation from negative evidence.

Type: `Boolean`. Vocabulary: INDRA optional epistemics. Basis: `indra`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for evidence.lines[].negated_flag (Boolean); the logical type definition governs valid values.

### `evidence.lines[].study_system`

System, population and context of the evidence, not automatically that of the claim.

Type: `TextOrRecord`. Vocabulary: Source wording of the study system. Basis: `arrive`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for evidence.lines[].study_system (TextOrRecord); the logical type definition governs valid values.

### `evidence.lines[].system.taxon`

Source-stated organism, with a verified taxonomy mapping when available. Here: of the study the evidence line reports, not of the claim.

Type: `Term`. Vocabulary: NCBI Taxonomy, otherwise explicit missingness. Basis: `arrive`. Class: `searchable`. Check: `passage`. Since: OHF 1.1.

Example value: Invented illustration for evidence.lines[].system.taxon (Term); the logical type definition governs valid values.

### `evidence.lines[].system.taxon_id`

NCBI Taxonomy identifier of the taxon named in taxon.

Type: `Identifier`. Vocabulary: NCBI Taxonomy, as NCBITaxon:<number>. Basis: `ohf`. Class: `searchable`. Check: `resolution`. Zones: `added`. Since: OHF 1.1.

Example value: Invented illustration for evidence.lines[].system.taxon_id (Identifier); the logical type definition governs valid values.

### `evidence.lines[].system.strain_or_line`

Strain, genotype or cell-line identity, keeping supplied identifiers. Here: of the study the evidence line reports, not of the claim.

Type: `TextOrTerm`. Vocabulary: Free text; use a strain or cell-line registry identifier where one exists. Basis: `arrive`. Class: `searchable`. Check: `passage`. Since: OHF 1.1.

Example value: Invented illustration for evidence.lines[].system.strain_or_line (TextOrTerm); the logical type definition governs valid values.

### `evidence.lines[].system.sex`

Source-stated sex or applicable population description. Here: of the study the evidence line reports, not of the claim.

Type: `TextOrTerm`. Vocabulary: Source wording, without defaulting to both sexes. Basis: `arrive`. Class: `searchable`. Check: `passage`. Since: OHF 1.1.

Example value: Invented illustration for evidence.lines[].system.sex (TextOrTerm); the logical type definition governs valid values.

### `evidence.lines[].system.age_at_start`

Age when treatment or observation starts, with units and origin. Here: of the study the evidence line reports, not of the claim.

Type: `QuantityOrInterval`. Vocabulary: UCUM-compatible units and explicit time origin. Basis: `arrive`. Class: `searchable`. Check: `passage`. Since: OHF 1.1.

Example value: Invented illustration for evidence.lines[].system.age_at_start (QuantityOrInterval); the logical type definition governs valid values.

### `evidence.lines[].system.assessment_age`

Age at endpoint assessment, distinguished from treatment-start age and follow-up. Here: of the study the evidence line reports, not of the claim.

Type: `QuantityOrInterval`. Vocabulary: Source-defined time origin. Basis: `arrive`. Class: `searchable`. Check: `passage`. Since: OHF 1.1.

Example value: Invented illustration for evidence.lines[].system.assessment_age (QuantityOrInterval); the logical type definition governs valid values.

### `evidence.lines[].system.site`

Experimental site, laboratory or cohort context when relevant. Here: of the study the evidence line reports, not of the claim.

Type: `TextOrReference`. Vocabulary: Source identifiers. Basis: `arrive`. Class: `searchable`. Check: `passage`. Since: OHF 1.1.

Example value: Invented illustration for evidence.lines[].system.site (TextOrReference); the logical type definition governs valid values.

### `evidence.lines[].system.kind`

Level of organization of the test system. Here: of the study the evidence line reports, not of the claim.

Type: `Term`. Vocabulary: OHF vocabulary: cell | tissue | organism | population | community | ecosystem | clade | in_silico | other. Basis: `ohf`. Class: `searchable`. Check: `passage`. Since: OHF 1.1.

Example value: Invented illustration for evidence.lines[].system.kind (Term); the logical type definition governs valid values.

### `evidence.lines[].system.environment`

Conditions in which the system is studied, such as laboratory culture, a field site or a simulation. Here: of the study the evidence line reports, not of the claim.

Type: `Text`. Vocabulary: Source text. Basis: `ohf`. Class: `searchable`. Check: `passage`. Since: OHF 1.1.

Example value: Invented illustration for evidence.lines[].system.environment (Text); the logical type definition governs valid values.

### `evidence.lines[].system.spatial_scale`

Spatial extent of the system or of the observation, such as a culture well, a lake or a continent. Here: of the study the evidence line reports, not of the claim.

Type: `Text`. Vocabulary: Source text. Basis: `ohf`. Class: `searchable`. Check: `passage`. Since: OHF 1.1.

Example value: Invented illustration for evidence.lines[].system.spatial_scale (Text); the logical type definition governs valid values.

### `evidence.lines[].system.temporal_scale`

Time span of the study the evidence line reports, such as hours, a growing season or evolutionary time.

Type: `Text`. Vocabulary: Source text. Basis: `ohf`. Class: `searchable`. Check: `passage`. Since: OHF 1.1.

Example value: Invented illustration for evidence.lines[].system.temporal_scale (Text); the logical type definition governs valid values.

### `evidence.lines[].intervention.agent`

Intervention identity, preserving mixtures and unresolved names. Here: of the study the evidence line reports, not of the claim.

Type: `TextOrTerm`. Vocabulary: ChEBI or another named registry, otherwise the source name. Basis: `ich`. Class: `searchable`. Check: `passage`. Since: OHF 1.1.

Example value: Invented illustration for evidence.lines[].intervention.agent (TextOrTerm); the logical type definition governs valid values.

### `evidence.lines[].intervention.dose`

Dose value or range with unit, denominator and administration basis. Here: of the study the evidence line reports, not of the claim.

Type: `Quantity`. Vocabulary: UCUM-compatible expression plus original dose string. Basis: `ucum`. Class: `searchable`. Check: `passage`. Since: OHF 1.1.

Example value: Invented illustration for evidence.lines[].intervention.dose (Quantity); the logical type definition governs valid values.

### `evidence.lines[].intervention.regimen`

Frequency and administration schedule, without deriving it from a dose. Here: of the study the evidence line reports, not of the claim.

Type: `Text`. Vocabulary: Source wording. Basis: `ich`. Class: `searchable`. Check: `passage`. Since: OHF 1.1.

Example value: Invented illustration for evidence.lines[].intervention.regimen (Text); the logical type definition governs valid values.

### `evidence.lines[].intervention.duration`

Length of intervention, separate from observation horizon. Here: of the study the evidence line reports, not of the claim.

Type: `QuantityOrInterval`. Vocabulary: UCUM-compatible duration. Basis: `ucum`. Class: `searchable`. Check: `passage`. Since: OHF 1.1.

Example value: Invented illustration for evidence.lines[].intervention.duration (QuantityOrInterval); the logical type definition governs valid values.

### `evidence.lines[].intervention.route`

Administration route when stated and applicable. Here: of the study the evidence line reports, not of the claim.

Type: `TextOrTerm`. Vocabulary: Source wording in value; in the added zone also a closed term (ohf:terms@1, route), required from OHF 1.1, with a note for other. Basis: `arrive`. Class: `searchable`. Check: `passage`. Since: OHF 1.1.

Example value: Invented illustration for evidence.lines[].intervention.route (TextOrTerm); the logical type definition governs valid values.

### `evidence.lines[].intervention.formulation`

Source-stated formulation and preparation, not inferred from the agent name. Here: of the study the evidence line reports, not of the claim.

Type: `Text`. Vocabulary: Free text; use a domain registry identifier where one exists. Basis: `arrive`. Class: `searchable`. Check: `passage`. Since: OHF 1.1.

Example value: Invented illustration for evidence.lines[].intervention.formulation (Text); the logical type definition governs valid values.

### `evidence.lines[].intervention.nominal_concentration`

Nominal feed/medium concentration, with its own denominator and original unit. Here: of the study the evidence line reports, not of the claim.

Type: `Quantity`. Vocabulary: UCUM-compatible syntax plus biological basis. Basis: `ucum`. Class: `searchable`. Check: `passage`. Since: OHF 1.1.

Example value: Invented illustration for evidence.lines[].intervention.nominal_concentration (Quantity); the logical type definition governs valid values.

### `evidence.lines[].intervention.measured_concentration`

Assayed concentration in the named preparation, with measurement context. Here: of the study the evidence line reports, not of the claim.

Type: `QuantityAndSource`. Vocabulary: Declared assay/context. Basis: `ohf`. Class: `searchable`. Check: `passage`. Since: OHF 1.1.

Example value: Invented illustration for evidence.lines[].intervention.measured_concentration (QuantityAndSource); the logical type definition governs valid values.

### `evidence.lines[].intervention.intake`

Consumed quantity and timing when supplied, separate from concentration. Here: of the study the evidence line reports, not of the claim.

Type: `QuantityAndSource`. Vocabulary: Source intake basis. Basis: `ohf`. Class: `searchable`. Check: `passage`. Since: OHF 1.1.

Example value: Invented illustration for evidence.lines[].intervention.intake (QuantityAndSource); the logical type definition governs valid values.

### `evidence.lines[].intervention.systemic_exposure`

Measured or predicted systemic exposure, retaining specimen/time context. Here: of the study the evidence line reports, not of the claim.

Type: `QuantityAndSource`. Vocabulary: Source assay, with specimen and time. Basis: `ohf`. Class: `searchable`. Check: `passage`. Since: OHF 1.1.

Example value: Invented illustration for evidence.lines[].intervention.systemic_exposure (QuantityAndSource); the logical type definition governs valid values.

### `evidence.lines[].multi_site_program`

The result comes from a programme that runs the same protocol at several sites, and how many.

Type: `Record`. Vocabulary: Programme name and number of sites, at least 2. Basis: `ohf`. Class: `searchable`. Check: `passage`. Zones: `added`. Since: OHF 1.1.

Example value: Invented illustration for evidence.lines[].multi_site_program (Record); the logical type definition governs valid values.

### `evidence.lines[].sample`

Which part of the study the result comes from: the whole sample or a named subgroup; a primary or secondary outcome; a pre-specified or post hoc analysis.

Type: `Record`. Vocabulary: population: whole_sample | subgroup (with the subgroup named); outcome: primary | secondary | not_stated; analysis: pre_specified | post_hoc | not_stated. Basis: `ohf`. Class: `searchable`. Check: `passage`. Zones: `added`. Since: OHF 1.1.

Example value: Invented illustration for evidence.lines[].sample (Record); the logical type definition governs valid values.

### `evidence.lines[].endpoint_kind`

Kind of endpoint the evidence line measures, as for predictions[].endpoint_kind.

Type: `Term`. Vocabulary: Source wording in value and a closed term (ohf:terms@1, endpoint_kind), with a note for other. Basis: `ohf`. Class: `searchable`. Check: `passage`. Zones: `added`. Since: OHF 1.1.

Example value: Invented illustration for evidence.lines[].endpoint_kind (Term); the logical type definition governs valid values.

### `evidence.lines[].human_proximity`

How close the system of the evidence is to humans. Derived where it can be: from the taxon (ohf:terms@1, taxa) and the endpoint kind, by the rule in spec/README.md; in vitro and ex vivo are stated, not derived.

Type: `Term`. Vocabulary: ohf:terms@1, human_proximity: in_vitro | ex_vivo | invertebrate | non_mammal_vertebrate | mammal | human_marker | human_clinical. Basis: `ohf`. Class: `searchable`. Check: `resolution`. Zones: `added`. Since: OHF 1.1.

Example value: Invented illustration for evidence.lines[].human_proximity (Term); the logical type definition governs valid values.

### `evidence.lines[].sample_size`

Number of experimental units the result rests on, as the source states it.

Type: `Quantity`. Vocabulary: Positive integer. Basis: `ohf`. Class: `searchable`. Check: `passage`. Zones: `added`. Since: OHF 1.1.

Example value: Invented illustration for evidence.lines[].sample_size (Quantity); the logical type definition governs valid values.

### `evidence.lines[].study_type`

Study design and status, including whether proposed or executed.

Type: `Term`. Vocabulary: Source design vocabulary with reviewed mapping. Basis: `arrive`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for evidence.lines[].study_type (Term); the logical type definition governs valid values.

### `evidence.lines[].result_estimate`

Observed estimate with units, contrast, sample/context and source, separate from its target quantity.

Type: `QuantityAndSource`. Vocabulary: Source analysis output. In the added zone of a 1.1 card a record: reported, the words of the quote that give the result; measure, contrast and scale, each as the source states it or not_stated. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for evidence.lines[].result_estimate (QuantityAndSource); the logical type definition governs valid values.

### `evidence.lines[].confidence_interval`

Interval for an estimate with confidence level/method, not a predictive interval or author belief.

Type: `IntervalAndSource`. Vocabulary: Source statistical report. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for evidence.lines[].confidence_interval (IntervalAndSource); the logical type definition governs valid values.

### `evidence.lines[].statistical_procedure`

Analysis/test actually proposed or performed, with status and assumptions.

Type: `TextAndSource`. Vocabulary: Study analysis report. Basis: `arrive`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for evidence.lines[].statistical_procedure (TextAndSource); the logical type definition governs valid values.

### `evidence.lines[].strength`

Attributed strength/score with scale, assessor and interpretation retained. It is the assessment of whoever recorded it, with that assessor and a justification, not necessarily the hypothesis author.

Type: `Assessment`. Vocabulary: SEPIO strength/score, no automatic OHF scale. Basis: `sepio`. Class: `author_only`. Check: `passage`.

Example value: Invented illustration for evidence.lines[].strength (Assessment); the logical type definition governs valid values.

### `evidence.lines[].retraction_status`

Source notices, corrections and retractions with verification date and locator.

Type: `SourceBoundRecord`. Vocabulary: Publisher or registry notices, with the date of the check. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for evidence.lines[].retraction_status (SourceBoundRecord); the logical type definition governs valid values.

### `evidence.references[].identifier`

Persistent source identifier or unresolved source reference without fabrication.

Type: `IdentifierOrLocator`. Vocabulary: DOI/PMID/accession when supplied. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for evidence.references[].identifier (IdentifierOrLocator); the logical type definition governs valid values.

### `evidence.references[].citation_relation`

Typed relation of this citation to the current assertion, distinct from biological causation.

Type: `Term`. Vocabulary: CiTO when explicitly reviewed. Basis: `cito`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for evidence.references[].citation_relation (Term); the logical type definition governs valid values.

### `evidence.references[].access_context`

Retained retrieval and inspection context distinguishing available material from material actually inspected.

Type: `AccessContext`. Vocabulary: OHF record. Basis: `ohf`. Class: `system`. Check: `passage`.

Example value: Invented illustration for evidence.references[].access_context (AccessContext); the logical type definition governs valid values.

### `evidence.lines[].replication`

Source-supported independent and failed replication evidence with an explicit assessment status.

Type: `Replication`. Vocabulary: OHF record. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for evidence.lines[].replication (Replication); the logical type definition governs valid values.

### `evidence.lines[].indirectness`

How far the evidence is from the claim it is attached to, judged separately for the test system, the endpoint, the intervention and the comparison: none, some, serious or not applicable. It is the assessment of whoever recorded it. It covers only the system, the endpoint, the intervention and the comparison; that a line cites data rather than reporting them is recorded in its independence group.

Type: `Assessment`. Vocabulary: OHF vocabulary, not GRADE or RoB 2: a mapping to external schemes follows only after a check against their primary sources; none | some | serious | not_applicable. Basis: `ohf`. Class: `author_only`. Check: `passage`. Zones: `added`.

Example value: Invented illustration for evidence.lines[].indirectness (Assessment); the logical type definition governs valid values.

### `evidence.lines[].risk_of_bias`

Risk that the study behind the line is biased: low, some, high or not assessed, with an optional tool reference and note. It is the assessment of whoever recorded it.

Type: `Assessment`. Vocabulary: OHF vocabulary, not GRADE or RoB 2: a mapping to external schemes follows only after a check against their primary sources; low | some | high | not_assessed. Basis: `ohf`. Class: `author_only`. Check: `passage`. Zones: `added`.

Example value: Invented illustration for evidence.lines[].risk_of_bias (Assessment); the logical type definition governs valid values.

### `evidence.lines[].independence_group`

Lines with the same group label rest on the same data, study or laboratory and are not independent of each other. It records who observed: a line that cites observations of a named work has the group of that work, so a review of other work is not a further independent source. When the cited work is not named, the line keeps the document's own group.

Type: `Identifier`. Vocabulary: Card-local label. Basis: `ohf`. Class: `author_only`. Check: `card`. Zones: `added`.

Example value: Invented illustration for evidence.lines[].independence_group (Identifier); the logical type definition governs valid values.

### `evidence.lines[].independence_group.key`

Where the data of the group first appeared: the article, registry record or accession. Lines of two cards with the same key rest on the same data, whatever their labels.

Type: `Identifier`. Vocabulary: scheme doi | pmid | pmcid | registry | accession, and its identifier. Basis: `ohf`. Class: `searchable`. Check: `resolution`. Zones: `added`. Since: OHF 1.1.

Example value: Invented illustration for evidence.lines[].independence_group.key (Identifier); the logical type definition governs valid values.

### `evidence.lines[].argument_kind`

Whether the line rests on observation or experiment (empirical), on a simulation, or on a mathematical derivation or proof. It is the kind of argument, not whose data it is: empirical: the line rests on observation or experiment, whether the document reports it or cites it. How far the line is from the data is recorded in its indirectness and independence group, not here.

Type: `Term`. Vocabulary: OHF vocabulary: empirical | simulation | derivation. Basis: `ohf`. Class: `author_only`. Check: `passage`. Zones: `added`.

Example value: Invented illustration for evidence.lines[].argument_kind (Term); the logical type definition governs valid values.

### `evidence.selection_record`

How the evidence lines were selected: the queries run and the number of records identified, screened and included, with the reasons and counts for exclusions.

Type: `SelectionRecord`. Vocabulary: OHF vocabulary: counts, not a PRISMA flow diagram. Basis: `ohf`. Class: `system`. Check: `passage`. Zones: `added`.

Example value: Invented illustration for evidence.selection_record (SelectionRecord); the logical type definition governs valid values.

### `evidence.excluded[]`

A record that was found for a target and not used as an evidence line, with the type of the mismatch, its quotation and where it stands; the counts stay in selection_record.

Type: `Record`. Vocabulary: reason from ohf:terms@1, exclusion_reason: species_mismatch | direction_mismatch | endpoint_mismatch | type_mismatch | inherited_mismatch | other (with a note). Basis: `ohf`. Class: `searchable`. Check: `passage`. Zones: `added`. Since: OHF 1.1.

Example value: Invented illustration for evidence.excluded[] (Record); the logical type definition governs valid values.

### `evidence.references[].funding_coi`

Source-reported funding and conflict-of-interest declarations, distinguishing explicit absence from unreported information.

Type: `FundingCOI`. Vocabulary: OHF record. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for evidence.references[].funding_coi (FundingCOI); the logical type definition governs valid values.

## 5 Provenance

### `provenance.claim_author`

Author of the scientific content, separate from whoever entered the record and from any translator.

Type: `AgentReference`. Vocabulary: Declared person/organization/AI identity. Basis: `sepio`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for provenance.claim_author (AgentReference); the logical type definition governs valid values.

### `provenance.claim_author_coi`

Funding and conflict-of-interest declarations of the author whose claim the card records, as the source states them, distinguishing explicit absence from unreported information. A cited work's declarations are in evidence.references[].funding_coi.

Type: `FundingCOI`. Vocabulary: OHF record, as for evidence.references[].funding_coi. Basis: `ohf`. Class: `searchable`. Check: `passage`. Zones: `added`. Since: OHF 1.2.

Example value: Invented illustration for provenance.claim_author_coi (FundingCOI); the logical type definition governs valid values.

### `provenance.author_type`

Declared author/agent kind without inferring legal identity.

Type: `Term`. Vocabulary: OHF agent vocabulary, with source declaration. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for provenance.author_type (Term); the logical type definition governs valid values.

### `provenance.model`

Actual declared model and version used for generation or extraction, with attestation basis.

Type: `SourceBoundRecord`. Vocabulary: Provider report or explicitly client-declared identity. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for provenance.model (SourceBoundRecord); the logical type definition governs valid values.

### `provenance.origin_method`

How this claim arose, distinct from who authored it.

Type: `Term`. Vocabulary: OHF: de_novo, the claim is proposed in the work the card is made from and derives from no earlier hypothesis record, so it has no parent_refs (what inspired it goes in inspiration_refs); refine, the claim changes one earlier hypothesis, named in parent_refs, by narrowing, extending or correcting it; merge, the claim joins two or more earlier hypotheses, each named in parent_refs; import, the claim is taken over unchanged from a record of another registry or format; published_restatement, the card restates a claim that a published work already states, read from author.source. The value says how this record's claim arose, not who wrote it: the author of the source and the means of writing it are in author.generator. Basis: `hep`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for provenance.origin_method (Term); the logical type definition governs valid values.

### `provenance.generation_heuristic`

Author-declared method such as anomaly, analogy or screening.

Type: `TextOrTerm`. Vocabulary: Method declared by the author, not inferred from writing style. Basis: `ohf`. Class: `author_only`. Check: `passage`.

Example value: Invented illustration for provenance.generation_heuristic (TextOrTerm); the logical type definition governs valid values.

### `provenance.parent_refs[]`

Actual refinement/merge parents with versioned lineage and transformation scope.

Type: `VersionReference[]`. Vocabulary: HEP generation lineage. Basis: `hep`. Class: `system`. Check: `card`.

Example value: Invented illustration for provenance.parent_refs[] (VersionReference[]); the logical type definition governs valid values.

### `provenance.inspiration_refs[]`

Attributed inspirations; inspiration does not itself create a descendant relation.

Type: `Reference[]`. Vocabulary: References to attributed sources of inspiration. Basis: `moose`. Class: `searchable`. Check: `card`.

Example value: Invented illustration for provenance.inspiration_refs[] (Reference[]); the logical type definition governs valid values.

### `provenance.foreknowledge`

What relevant data/results the author knew, with declaration time and scope.

Type: `SourceBoundRecord`. Vocabulary: Source-bound declaration of what the author knew. Basis: `osf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for provenance.foreknowledge (SourceBoundRecord); the logical type definition governs valid values.

### `provenance.original_artifact`

Exact original bytes or retained artifact reference, encoding/media type and byte hash.

Type: `ByteArtifact`. Vocabulary: OHF SHA-256 byte binding, not a Trusty URI. Basis: `nanopub`. Class: `system`. Check: `passage`.

Example value: Invented illustration for provenance.original_artifact (ByteArtifact); the logical type definition governs valid values.

### `provenance.field_sources[]`

Field path, exact source artifact hash and locator for each extracted assertion.

Type: `FieldSource[]`. Vocabulary: OHF extraction provenance. Basis: `ohf`. Class: `system`. Check: `passage`.

Example value: Invented illustration for provenance.field_sources[] (FieldSource[]); the logical type definition governs valid values.

### `provenance.transformation`

Converter versions, prompt or configuration references, and explicit changes.

Type: `SourceBoundRecord`. Vocabulary: OHF immutable component identity. Basis: `ohf`. Class: `system`. Check: `passage`.

Example value: Invented illustration for provenance.transformation (SourceBoundRecord); the logical type definition governs valid values.

### `provenance.translation`

Original language/text, translated proposal and translator identity/basis.

Type: `TranslationRecord`. Vocabulary: OHF labelled translation contract. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for provenance.translation (TranslationRecord); the logical type definition governs valid values.

### `provenance.licence`

Asset-specific licence/permission and conditions, distinct from source-site software licence.

Type: `RightsRecord`. Vocabulary: SPDX identifier only when verified, otherwise verbatim terms. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for provenance.licence (RightsRecord); the logical type definition governs valid values.

### `provenance.contributions[]`

Who created, curated, translated or reviewed each record and when.

Type: `Contribution[]`. Vocabulary: SEPIO Contribution, nanopub publication provenance. Basis: `sepio`. Class: `system`. Check: `passage`.

Example value: Invented illustration for provenance.contributions[] (Contribution[]); the logical type definition governs valid values.

### `provenance.registration`

Registration time and immutable record, distinct from assertion/source times. It records the registration of this hypothesis record itself; registrations of studies cited as evidence, such as trial registry entries, belong in evidence.references.

Type: `SourceBoundRecord`. Vocabulary: Source-bound record of the registration event. Basis: `ohf`. Class: `system`. Check: `passage`.

Example value: Invented illustration for provenance.registration (SourceBoundRecord); the logical type definition governs valid values.

### `provenance.heuristic_principle[]`

Source-grounded heuristic principles used in the claim, with a pinned vocabulary and explicit justification.

Type: `HeuristicPrinciple[]`. Vocabulary: OHF record. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for provenance.heuristic_principle[] (HeuristicPrinciple[]); the logical type definition governs valid values.

## 6 Profile

### `profile.dose_response.shape`

Author-stated form of the dose-response relation, not fitted from prose.

Type: `Term`. Vocabulary: Source wording, such as monotone; OHF 1.0 fixes no list. Basis: `ohf`. Class: `author_only`. Check: `passage`.

Example value: Invented illustration for profile.dose_response.shape (Term); the logical type definition governs valid values.

### `profile.dose_response.x_axis`

What varies along the curve: concentration, delivered dose or exposure, with units.

Type: `TextAndQuantity`. Vocabulary: Source declaration. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for profile.dose_response.x_axis (TextAndQuantity); the logical type definition governs valid values.

### `profile.dose_response.endpoint_ref`

Endpoint and system whose response shape is claimed.

Type: `Reference`. Vocabulary: Versioned prediction/context. Basis: `ohf`. Class: `searchable`. Check: `card`.

Example value: Invented illustration for profile.dose_response.endpoint_ref (Reference); the logical type definition governs valid values.

### `profile.dose_response.range`

Dose range and conditions to which that shape applies.

Type: `QuantityInterval`. Vocabulary: UCUM-compatible quantities with original wording. Basis: `ucum`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for profile.dose_response.range (QuantityInterval); the logical type definition governs valid values.

### `profile.combination.components[]`

Individual agents/doses and how their combination is administered.

Type: `Intervention[]`. Vocabulary: Intervention records, as in predictions[].intervention. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for profile.combination.components[] (Intervention[]); the logical type definition governs valid values.

### `profile.combination.reference_model`

Named reference expectation for the exact endpoint/system, with its assumptions and scale; reference models are not interchangeable additive formulas.

Type: `Term`. Vocabulary: Bliss, Loewe, HSA or ZIP when explicitly supplied. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for profile.combination.reference_model (Term); the logical type definition governs valid values.

### `profile.combination.effect`

Observed or predicted combination contrast under that named model.

Type: `Assessment`. Vocabulary: Declared scale and study context. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for profile.combination.effect (Assessment); the logical type definition governs valid values.

### `profile.biomarker.role`

Repeatable attributed roles bound to an explicit readout/prediction reference and context of use; roles may include exposure, target engagement, mediator, prognostic marker, clock, surrogate or direct endpoint.

Type: `Term`. Vocabulary: Source wording of the role; OHF 1.0 fixes no list. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for profile.biomarker.role (Term); the logical type definition governs valid values.

### `profile.biomarker.validation`

Repeatable validation assessments bound to an explicit readout/prediction reference, target outcome, system/population and intervention context; validation cannot transfer between predictions by proximity.

Type: `EvidenceAssessment`. Vocabulary: Endpoint/population/intervention-specific validation. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for profile.biomarker.validation (EvidenceAssessment); the logical type definition governs valid values.

### `profile.harm`

Predicted or observed adverse effects with dose/system/time context and source.

Type: `PredictionOrOutcomeReference`. Vocabulary: Separate harm endpoint and provenance. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for profile.harm (PredictionOrOutcomeReference); the logical type definition governs valid values.

### `profile.transfer_scope`

Limits on transfer across sex, strain, species or human populations.

Type: `TextAndEvidence`. Vocabulary: Declared applicability assessment. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for profile.transfer_scope (TextAndEvidence); the logical type definition governs valid values.

### `profile.function_process`

Function/process under discussion, with optional hallmarks mapping kept separate.

Type: `TextOrTerm`. Vocabulary: Reviewed GO/Reactome mapping, no mandatory hallmarks ontology. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for profile.function_process (TextOrTerm); the logical type definition governs valid values.

### `profile.aging_hallmarks[]`

Hallmarks of aging that atoms of this card concern, each with the atoms that concern it. A classification of the card, not a claim of the source; only in the aging profile.

Type: `Term[]`. Vocabulary: ohf:hallmarks@1: the twelve hallmarks of López-Otín et al. 2023. Basis: `ohf`. Class: `author_only`. Check: `passage`. Zones: `added`. Since: OHF 1.1.

Example value: Invented illustration for profile.aging_hallmarks[] (Term[]); the logical type definition governs valid values.

### `profile.human_testability`

Source-supported human feasibility, ethical constraints, regulatory path and prerequisites, preserving unknown components.

Type: `HumanTestability`. Vocabulary: OHF record. Basis: `ohf`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for profile.human_testability (HumanTestability); the logical type definition governs valid values.

## 7 Free appendix

### `appendix.rationale`

Source-attributed scientific explanation/background kept separate from field extraction.

Type: `Text`. Vocabulary: Author narrative. Basis: `coscientist`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for appendix.rationale (Text); the logical type definition governs valid values.

### `appendix.experiment_plan`

Detailed proposed experiment with design, sampling, controls and analysis plan.

Type: `TextOrArtifact`. Vocabulary: OSF/ARRIVE-informed plan, not a completed study. Basis: `osf`. Class: `author_only`. Check: `passage`.

Example value: Invented illustration for appendix.experiment_plan (TextOrArtifact); the logical type definition governs valid values.

### `appendix.source_extensions`

Lossless retained external sections that no card field represents.

Type: `SourceBoundRecord[]`. Vocabulary: Versioned foreign-format extension. Basis: `ai-scientist`. Class: `system`. Check: `passage`.

Example value: Invented illustration for appendix.source_extensions (SourceBoundRecord[]); the logical type definition governs valid values.

### `appendix.limitations`

Author-stated limitations and separate curator commentary with clear attribution.

Type: `TextAndAttribution`. Vocabulary: Source narrative. Basis: `ai-scientist`. Class: `searchable`. Check: `passage`.

Example value: Invented illustration for appendix.limitations (TextAndAttribution); the logical type definition governs valid values.

## Pair-level record

### `pair.hypothesis_refs`

The two fixed hypothesis versions being related or compared.

Type: `VersionReference[2]`. Vocabulary: OHF pair record. Basis: `ohf`. Class: `system`. Check: `card`.

Example value: Invented illustration for pair.hypothesis_refs (VersionReference[2]); the logical type definition governs valid values.

### `pair.relation`

Curated relation of claims, not forced mutual exclusivity.

Type: `Term`. Vocabulary: The relation types of ohf:hypothesis-relations@1: rival_same_explanandum | nested | compatible_independent | duplicate | refines | unrelated | analog | mechanism_neighbour. Basis: `ohf`. Class: `system`. Check: `passage`.

Example value: Invented illustration for pair.relation (Term); the logical type definition governs valid values.

### `pair.discriminability`

Whether a scoped observation could distinguish the pair, with assessor/reason.

Type: `Assessment`. Vocabulary: OHF comparison context. Basis: `ohf`. Class: `system`. Check: `passage`.

Example value: Invented illustration for pair.discriminability (Assessment); the logical type definition governs valid values.

### `pair.diagnosticity_matrix`

Observation alternatives and each hypothesis's predicted result/likelihood, retaining unknowns.

Type: `DiagnosticityRecord[]`. Vocabulary: OHF adaptation of competing-hypothesis reasoning. Basis: `ohf`. Class: `system`. Check: `passage`.

Example value: Invented illustration for pair.diagnosticity_matrix (DiagnosticityRecord[]); the logical type definition governs valid values.

### `pair.decisive_test`

Proposed discriminating test with context, predictions and resolution rule.

Type: `TestRecord`. Vocabulary: Declared pair-level design. Basis: `ohf`. Class: `system`. Check: `passage`.

Example value: Invented illustration for pair.decisive_test (TestRecord); the logical type definition governs valid values.

### `pair.assumptions`

Shared and differing assumptions needed to interpret the pair test.

Type: `Reference[]`. Vocabulary: References to separately attributed premises. Basis: `ohf`. Class: `system`. Check: `card`.

Example value: Invented illustration for pair.assumptions (Reference[]); the logical type definition governs valid values.

### `pair.context_ref`

Reference to the comparison context binding the pool, criterion version and protocol, together with the exact hypothesis versions and displayed-source/brief contracts. A question is optional claim context, not the comparison key.

Type: `Reference`. Vocabulary: OHF pool / versioned criterion / protocol context. Basis: `ohf`. Class: `system`. Check: `card`.

Example value: Invented illustration for pair.context_ref (Reference); the logical type definition governs valid values.
