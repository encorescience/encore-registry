# Aubonnet et al. (2026) from OpenNeuro ds003944 and ds003947

Tests the findings of [Aubonnet et al. (2026)](https://doi.org/10.1007/s10548-026-01249-9) on the two
OpenNeuro datasets it pools, [ds003944](https://openneuro.org/datasets/ds003944/versions/1.0.1) and
[ds003947](https://openneuro.org/datasets/ds003947/versions/1.0.1), both at version 1.0.1: resting EEG of 78
people with first-episode psychosis (FEP) and 60 controls (CTR).

| Claim | Outcome |
|---|---|
| Sample of 78 FEP and 60 CTR, 51 medicated and 27 unmedicated | Reproduced |
| FEP lower on MCCB scores, IQ and matrix reasoning, not vocabulary | Reproduced |
| Symptoms do not differ with medication | Reproduced |
| GAS higher in medicated FEP | Reproduced |
| Channel array does not affect regional alpha power | Reproduced |
| Regional alpha power differs between groups | Reproduced |
| One network of lower connectivity in FEP | Partially reproduced (assumption) |
| Static strength lower in FEP | Not reproduced |
| Static clustering coefficient lower in FEP | Not reproduced |
| Edge-wise index lower in FEP | Reproduced (assumption) |
| Static path length does not differ | Reproduced |
| Five states by the meta-criterion | Reproduced (assumption) |
| Three visual and two default mode states | Not reproduced |
| CV of CPL lower in FEP in BNS 1 | Blocked: methods underspecified (no matching state) |
| No other group difference in the state metrics | Reproduced (assumption) |
| No static correlation with scores in the whole groups | Reproduced |
| Occurrence of BNS 1 and social cognition, CTR | Blocked: methods underspecified (no matching state) |
| Total explained variance and PFTD, all FEP | Not reproduced |
| No other state metric correlates with a score in the whole groups | Reproduced (assumption) |
| No static difference for the subgroups | Reproduced |
| Total explained variance lower in medicated FEP | Not reproduced (assumption) |
| CV of CPL lower in medicated FEP in BNS 2 | Blocked: methods underspecified (no matching state) |
| CV of CPL lower in unmedicated FEP in BNS 1 | Blocked: methods underspecified (no matching state) |
| Unmedicated FEP lack the differences of medicated FEP | Blocked: methods underspecified (no matching state) |
| Medicated and unmedicated FEP do not differ in the state metrics | Not reproduced (assumption) |
| No static correlation with cognition in the subgroups | Reproduced |
| Coverage of BNS 2 and social cognition, unmedicated FEP | Blocked: methods underspecified (no matching state) |
| Occurrence of BNS 5 and social cognition, unmedicated FEP | Blocked: methods underspecified (no matching state) |
| GCP and explained variance with cognition, subgroups | Blocked: methods underspecified (no matching state) |
| Static metrics and PFTD, medicated FEP | Not reproduced |
| Static metrics and BIZB, unmedicated FEP | Not reproduced |
| GCP and BIZB, unmedicated FEP | Blocked: methods underspecified (no matching state) |
| Graph metrics and BIZB, unmedicated FEP | Blocked: methods underspecified (no matching state) |
| CV of GCP in BNS 5 and hallucinations, unmedicated FEP | Blocked: methods underspecified (no matching state) |
| Total explained variance and PFTD, medicated FEP | Not reproduced |
| Static metrics and ANA, unmedicated FEP | Reproduced |
| Static metrics and AVA, unmedicated FEP | Reproduced |
| GCP, total explained variance and ANA, unmedicated FEP | Partially reproduced (assumption) |
| GCP, total explained variance and AVA, unmedicated FEP | Not reproduced (assumption) |
| Graph metrics and AVA, unmedicated FEP | Blocked: methods underspecified (no matching state) |
| Graph metrics of BNS 5 and alogia, unmedicated FEP | Blocked: methods underspecified (no matching state) |
| Graph metrics of BNS 5 and attention symptoms | Blocked: methods underspecified (no matching state) |
| Temporal measures of BNS 4 and attention symptoms, medicated FEP | Blocked: methods underspecified (no matching state) |
| First 5 and 10 components explain 62% and 79%, participation ratio 9.6 | Not reproduced (assumption) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

"Assumption" marks an outcome that would differ under another reading of a detail the paper leaves open. The
attempt record, with the reasons and the differences from the paper's method, is
[`attempts/aubonnet-2026-01.yaml`](../../attempts/aubonnet-2026-01.yaml).

Checks made on the data: counts by group, sex and age; sampling rates and durations; units and amplitude; channel
names against the distribution of alpha; copies among the recordings; missing scores; stretches of zeros. Checks
made on the method: the final gradient of every ICA (a few runs end just above the tolerance), simulated sources through the inverse operators, and the wPLI and
states that pure noise gives.

- `reproduce_aubonnet_2026.ipynb`: the analysis. It takes just under an hour, most of it cleaning the 143 recordings.
- `prep.py`: reading a snapshot, cleaning, source time series, wPLI and graph metrics of one recording. It also fixes
  the processor instructions of the linear algebra, as the results depend slightly on rounding.
- `source.py`: the head model and the inverse operators of the 68 regions.
- `states.py`: k-means, backfitting and the state metrics.
- `stats_tests.py`: permutation tests, NBS, the ANOVA and the meta-criterion.
- `plots.py`: two small plotting functions.
