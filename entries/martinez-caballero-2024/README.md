# Martinez-Caballero et al. (2024) from Zenodo record 23646193

Tests the findings of [Martinez-Caballero et al. (2024)](https://doi.org/10.3390/ph17091203) on
[Zenodo record 23646193](https://zenodo.org/records/23646193), one table with the behavioural
measures of 44 mice in four groups: controls, and mice exposed to intermittent social defeat after
vehicle or one of two doses of 7-nitroindazole.

| Claim | Outcome |
|---|---|
| `defeat-threat-declines` | Reproduced |
| `defeat-threat-lower-7ni12` | Reproduced |
| `defeat-avoid-latency-shorter-7ni12` | Reproduced |
| `defeat-welch-latencies-ns` | Reproduced |
| `defeat-coping-times-no-difference` | Reproduced |
| `fig1a-open-arm-entries` | Partially reproduced |
| `fig1b-open-arm-entries-percent` | Partially reproduced (assumption) |
| `fig1c-open-arm-time` | Reproduced |
| `fig1d-open-arm-time-percent` | Reproduced |
| `epm-latency-total-entries-ns` | Reproduced (assumption) |
| `fig2-social-interaction` | Partially reproduced (assumption) |
| `fig3a-tst-immobility` | Reproduced |
| `fig3b-tst-latency` | Reproduced |
| `short-term-7ni-no-rescue` | Reproduced |
| `ort-no-effect` | Reproduced |
| `fig4b-cpp-score` | Reproduced |
| `cpp-score-7ni-vs-vehicle-ns` | Reproduced |
| `fig4a-cpp-time-anova` | Reproduced |
| `fig4a-cpp-only-vehicle-defeated` | Reproduced |
| `table3-open-arm-time-defeat-behaviour` | Reproduced |
| `table3-isi-defeat-behaviour` | Partially reproduced |
| `table3-defence-immobility-cpp` | Reproduced |
| `table3-immobility-isi` | Reproduced |
| `cpp-open-arm-latency` | Reproduced |
| `table3-open-arm-entries-isi` | Reproduced |
| `table3-open-arm-measures-intercorrelated` | Reproduced (assumption) |
| `table2-defeat-behaviours-correlated` | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The outcomes marked as resting on an assumption depend on which pairs the Bonferroni correction
covers, which the paper does not state, or on the percentage of open arm entries and the total
entries being used as deposited, though the two disagree in two mice. With the totals that the
percentage implies, `epm-latency-total-entries-ns` would not be reproduced. Over the three pairs with
control, `fig2-social-interaction` would be reproduced.

Checks made on the data: group sizes; the ranges of all 34 measures; CPP score against post-C minus
pre-C; times against the lengths of the tests; the 48 means of Table 1; repeated rows, repeated
measures, and measures repeated between groups; the SEMs of Table 1; the readme's list of columns; %EOA
against the entries. The problems found, the reasons for each outcome and the differences from
the paper's method are in
[`attempts/martinez-caballero-2024-01.yaml`](../../attempts/martinez-caballero-2024-01.yaml).

- `reproduce_martinez_caballero_2024.ipynb`: the analysis. It takes under a minute.
- `isd.py`: loading the table, and the ANOVAs, post-hoc comparisons and correlations.
