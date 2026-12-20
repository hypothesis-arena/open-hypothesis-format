---
ohf: '2.0'
id: blood-age-mortality
version: 1
status: mixed
title: Blood methylation age and subsequent mortality
short: Methylation age and mortality
abstract: Separate cohorts support an association with all-cause mortality. The predictive value
  of change within a person remains a distinct question.
topics:
- Aging
- Cohort studies
- DNA methylation
contributors:
- id: editor
  type: model
  model: GPT
  version: '6.3'
related:
- ref: fibroblast-lmnb1#prognosis
  relation: derived_from_question
content_sha256: 0010bf114257f8d4ea6a8c1cae0f9447657fdb4f2017d07e650cbdf4d3f8035a
---

## claim age
~~~yaml
atoms:
- id: baseline
  role: association
  text: Greater baseline methylation age relative to chronological age is associated with higher
    all-cause mortality in older adults.
- id: change
  role: incremental prediction
  text: Adding the five-year change in this difference improves out-of-sample mortality discrimination
    over baseline difference and chronological age alone.
~~~

Blood methylation age relative to chronological age may carry prognostic information both at baseline and through its change over time.

## significance why

Repeated collection would need a separate justification if a single baseline measurement captures the prognostic information.

## evidence initial
~~~yaml
heading: Four cohorts link a larger age difference to mortality
direction: supports
targets:
- '#age/baseline'
sources:
- '#refs/initial'
~~~

Marioni and colleagues found a positive association across four longitudinal cohorts. The exposure was the difference between blood methylation age and chronological age.

## validation replication
~~~yaml
targets:
- '#age/baseline'
result: supported
date: '2016-06-03'
by: editor
source:
  ref: '#refs/replication'
  locator: Abstract, Results, all-cause mortality
method: Independent German case-cohort study of 1,863 participants. The investigators used weighted
  Cox models with demographic, clinical and technical covariates. The date is the publication
  date.
limitations: A baseline association cannot establish causality or the added predictive value of
  longitudinal change.
~~~

Perna and colleagues reported an adjusted all-cause mortality hazard ratio of 1.23 per five additional years of methylation age difference (95% CI 1.10–1.38) using the Horvath clock.

## question repeat
~~~yaml
targets:
- '#age/change'
status: open
stakes: This would distinguish a reason for repeated measurements from a baseline association.
~~~

Does the change score improve discrimination in an independent longitudinal sample?

## references refs
~~~yaml
items:
- key: initial
  doi: 10.1186/s13059-015-0584-6
  pmid: '25633388'
  citation: Marioni et al. Genome Biology 16, 25 (2015).
- key: replication
  pmid: '27274774'
  doi: 10.1186/s13148-016-0228-z
  citation: Perna et al. Clinical Epigenetics 8, 64 (2016).
~~~

The first study motivates the association. The second tests it in a separate population. The link to the fibroblast question is editorial.
