---
ohf: '2.0'
id: fibroblast-lmnb1
version: 1
status: conjecture
title: Does the late-life decline in fibroblast LMNB1 RNA persist across collections?
short: LMNB1 across donor age groups
abstract: Cultured fibroblasts from the oldest donors show lower median LMNB1 expression than
  those from young adults. Platform composition complicates the pattern in middle age.
topics:
- Aging
- Dermal fibroblasts
- RNA abundance
contributors:
- id: editor
  type: model
  model: GPT
  version: '6.3'
files:
- path: age-concept.svg
  media_type: image/svg+xml
  rights: CC BY 4.0 · OHF example contributors
  sha256: 090e1ae14db3e5fde356f051905e30ee41667064aabb4ede049fac63368e6004
- path: lmnb1.svg
  media_type: image/svg+xml
  rights: CC BY 4.0 · original chart by OHF example contributors, data from Fleischer et al.,
    GSE113957
  sha256: efab2ac1c267aa004ed786dd4645a6e87c7395e245b63b5d025c94fed49709e2
content_sha256: 3e8f9624ac6625806eb8e620abc9e4ebb0abb32897871e39e64ba83917d748e0
---

## claim difference
~~~yaml
scope: Cross-sectional donor groups with comparable culture and sequencing conditions.
~~~

Median LMNB1 transcript abundance in cultured dermal fibroblasts will be lower among donors aged 80–99 than among donors aged 20–39 in an independent collection.

## significance value

A reproducible age contrast could help distinguish changes retained in culture from differences introduced by sample handling.

## figure concept
~~~yaml
file: age-concept.svg
figure_kind: concept
caption: Competing explanations for the observed age contrast.
alt: Donor age, platform mix and culture history may influence measured RNA abundance.
targets:
- '#difference'
~~~

A comparison across age groups can reflect several influences.

## evidence pooled
~~~yaml
heading: The largest median difference separates the youngest and oldest groups
direction: supports
targets:
- '#difference'
sources:
- '#refs/study'
analysis:
  data:
  - '#series'
  plan: exploratory
  inputs: GSE113957_fpkm.txt.gz, row NM_001198557. Match all 143 expression column titles exactly
    to Sample_title in both GEO series matrices. Select disease Normal and ages 20 through 99
    inclusive (107 samples).
  method: Compare candidate transcripts including LMNB1, CDKN1A and five others. Group the LMNB1
    row by donor age in years using half-open intervals [20,40), [40,60), [60,80), [80,100). Compute
    the unweighted median FPKM per group, then repeat on GPL18573 alone.
  outputs: Pooled n = 31, 20, 23, 33. Medians 23.467, 20.4415, 16.139, 6.935. GPL18573 n = 28,
    10, 23, 33. Medians 23.440, 25.6465, 16.139, 6.935.
limitations: Exploratory selection after inspecting seven transcripts. Donors differ across groups.
  These data cannot establish change within an individual.
~~~

Median FPKM by increasing age band was 23.467, 20.4415, 16.139 and 6.935. The oldest group had about 70% lower median abundance than the youngest adult group.

## evidence platform
~~~yaml
heading: The middle-age pattern changes on one platform
direction: mixed
analysis_ref: '#pooled'
targets:
- '#difference'
sources:
- '#refs/study'
limitations: The same 94 samples contribute to both summaries. The platform subset provides a
  sensitivity check.
~~~

The oldest-to-youngest contrast persists on GPL18573. Its 40–59 median exceeds the 20–39 median. The pooled decline at every transition therefore depends on the platform mix.

## figure chart
~~~yaml
file: lmnb1.svg
figure_kind: data_plot
caption: Group medians for the pooled and restricted sets. Counts below each band follow the legend
  order.
alt: Pooled medians decrease from 23.47 to 6.94 FPKM. On GPL18573 the second group rises to 25.65
  before declining.
generated_from:
- '#series'
targets:
- '#pooled'
- '#platform'
~~~

GPL16791 contributes 13 younger observations and none from age 60 onward.

## question prognosis
~~~yaml
rationale: The donor series records chronological age at sampling.
stakes: Prospective associations in other tissues would motivate direct follow-up of skin markers.
  A blood marker alone cannot validate LMNB1.
spawned:
- blood-age-mortality
targets:
- '#difference'
status: open
~~~

Do molecular age differences also predict subsequent outcomes among people of the same age?

## references refs
~~~yaml
items:
- key: study
  pmid: '30567591'
  doi: 10.1186/s13059-018-1599-6
  citation: Fleischer et al. Genome Biology 19, 201 (2018).
~~~

Original collection and processed expression matrix.

## data series
~~~yaml
items:
- scheme: GEO
  id: GSE113957
  description: Processed FPKM matrix
- scheme: GEO
  id: GPL18573
- scheme: GEO
  id: GPL16791
- scheme: RefSeq
  id: NM_001198557
  description: Transcript label in the deposited matrix
~~~

NCBI GEO expression matrix and both platform-specific series matrices.
