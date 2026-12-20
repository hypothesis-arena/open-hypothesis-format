---
ohf: '2.0'
id: h_biostasis-kidney-cold-storage-and-nmp
version: 1
status: conjecture
contributors:
- id: editor
  type: model
  model: GPT
  version: '6.3'
title: Delayed graft function after kidney preservation
short: Kidney preservation and graft function
abstract: The reported comparison leaves uncertainty about the direction of the effect.
content_sha256: d0e096ebe2c623443d777fa347d3ffa90f0ea21ae01e834929addef9d6f2b2d8
---

## claim claim
~~~yaml
source:
  ref: '#refs/work'
  locator: Trial objective and primary outcome
~~~

An additional period of normothermic perfusion may reduce delayed graft function compared with static cold storage alone in the reported transplant population.

## significance value

The endpoint connects preservation research with early dialysis use.

## evidence trial
~~~yaml
heading: The trial leaves both directions plausible
direction: mixed
targets:
- '#claim'
sources:
- '#refs/work'
~~~

The adjusted odds ratio was 1.13 with a 95% confidence interval from 0.69 to 1.84. The interval spans odds ratios on both sides of one.

## profile:biostasis preservation
~~~yaml
studies:
- id: biostasis-kidney-cold-storage-and-nmp
  arms:
  - id: scs
    role: control
    specimen:
      kind: organ
      term: UBERON:0002113
      taxon: NCBITaxon:9606
    stages:
    - id: cold-storage
      phase: storage
      method: static_cold_storage
    - id: transplant
      phase: transplant
    n:
      value: 168
      unit: '1'
    outcomes:
    - id: dgf
      type: function
      measure: Dialysis during the first week after transplantation
      stage_ref: transplant
      assessment_time:
        value: 7
        unit: d
      assessment_time_origin: transplant
      quantity:
        value: 58.5
        unit: '%'
      n_measured:
        value: 142
        unit: '1'
      n_event:
        value: 83
        unit: '1'
      event_direction: failure
  - id: nmp
    role: experimental
    specimen:
      kind: organ
      term: UBERON:0002113
      taxon: NCBITaxon:9606
    stages:
    - id: cold-storage
      phase: storage
      method: static_cold_storage
    - id: nmp
      phase: perfusion
      method: normothermic_machine_perfusion
      duration:
        value: 1
        unit: h
    - id: transplant
      phase: transplant
    n:
      value: 170
      unit: '1'
    outcomes:
    - id: dgf
      type: function
      measure: Dialysis during the first week after transplantation
      stage_ref: transplant
      assessment_time:
        value: 7
        unit: d
      assessment_time_origin: transplant
      quantity:
        value: 60.7
        unit: '%'
      n_measured:
        value: 135
        unit: '1'
      n_event:
        value: 82
        unit: '1'
      event_direction: failure
  comparisons:
  - id: dgf
    arm_ref: nmp
    reference_arm_ref: scs
    measure: Delayed graft function
    statistics:
    - measure: Adjusted odds ratio
      quantity:
        value: 1.13
        unit: '1'
        uncertainty:
          kind: ci
          lower: 0.69
          upper: 1.84
          level: 95
      p:
        value: 0.624
        unit: '1'
source:
  ref: '#refs/work'
  locator: Primary endpoint and trial design
~~~

Two randomized groups are shown with their measured denominators and adjusted comparison.

## references refs
~~~yaml
items:
- key: work
  citation: Hosgood SA et al. Nat Med. 2023.
  doi: 10.1038/s41591-023-02376-7
  url: https://doi.org/10.1038/s41591-023-02376-7
~~~

Hosgood SA et al. Nat Med. 2023.
