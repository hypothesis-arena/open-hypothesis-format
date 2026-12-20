---
ohf: '2.0'
id: h_intermittent-rapamycin-mtorc2
version: 1
status: conjecture
contributors:
- id: editor
  type: model
  model: GPT
  version: '6.3'
title: Rapamycin schedules and metabolic effects in mice
short: Timing and glucose tolerance
abstract: A mouse study suggests that metabolic effects depend on the schedule. The link to differential
  mTOR complex inhibition remains a separate question.
content_sha256: cccc9f12452653516894b5139b2530bae2ef7ddd28f06b35ef6ccd84164e4040
---

## claim claim
~~~yaml
statement: Intermittent rapamycin may preserve glucose tolerance better than daily exposure in
  mice while still inhibiting mTORC1.
source:
  ref: '#refs/work'
  locator: XML .//p[24] (1-based document order)
scope: Mice under the conditions of the cited studies.
atoms:
- id: glucose
  text: The intermittent group retains better glucose tolerance.
  role: primary
- id: pathway
  text: mTORC1 inhibition persists.
  role: mechanistic
~~~

In mice, intermittent exposure may spare glucose tolerance relative to daily exposure while retaining mTORC1 inhibition.

## significance value

Separating metabolic effects from pathway inhibition would clarify how to interpret longevity studies.

## evidence tolerance
~~~yaml
heading: The glucose response depended on schedule
direction: supports
source:
  ref: '#refs/mouse'
  locator: Results, glucose tolerance
targets:
- '#claim/glucose'
limitations: This contrast alone cannot establish a mechanism or longer lifespan.
~~~

The study reported impaired glucose tolerance with daily exposure and no detectable impairment with the intermittent schedule.

## prediction area
~~~yaml
endpoint: Glucose area under the curve relative to daily exposure
direction: lower
targets:
- '#claim/glucose'
epistemic_status: retrodicted
~~~

A repeat comparison should show lower glucose excursion in the intermittent group.

## falsification against
~~~yaml
targets:
- '#claim/glucose'
~~~

A precisely estimated increase in glucose excursion under intermittent exposure in a comparable replication would contradict the metabolic claim.

## references refs
~~~yaml
items:
- key: work
  citation: 'Lamming DW. Rapamycin: the beginning of the end of aging? GeroScience. 2026'
  doi: 10.1007/s11357-026-02306-8
  url: https://doi.org/10.1007/s11357-026-02306-8
- key: mouse
  doi: 10.1111/acel.12405
  pmid: '26463117'
  citation: Arriola Apelo et al. Aging Cell 15 (2016), 28–38.
~~~

The review motivates the hypothesis. The primary mouse study supplies the observation.
