# Uhlmann et al. (2020) from Zenodo record 2621302

Tests the findings of [Uhlmann et al. (2020)](https://doi.org/10.1002/hbm.24958) on
[Zenodo 2621302](https://zenodo.org/records/2621302). The record holds the delay detection answers of 24
participants in two sessions, the psychometric thresholds and slopes of the 23 analysed, a questionnaire, five
thresholded group T maps and the eigenvariates of the eight interaction clusters.

The claims about brain maps compare the authors' own thresholded maps with the paper's tables. The images of the
participants are not in the record, so the group model could not be rerun, and these outcomes do not test it.

| Claim | Outcome |
|---|---|
| fig3b-threshold-agency | Reproduced |
| fig3b-threshold-agency-self | Reproduced |
| fig3b-threshold-agency-other | Reproduced |
| threshold-no-hand-identity-effect | Reproduced |
| threshold-no-interaction | Reproduced |
| slope-no-effects | Reproduced |
| movement-duration-no-difference | Reproduced |
| ownership-rating-self-higher | Reproduced |
| tables1-hands-distinguishable | Reproduced |
| prep-threshold-no-effects | Reproduced |
| prep-slope-no-effects | Reproduced |
| figs1-prep-threshold-direction | Reproduced |
| table1-passive-over-active | Reproduced |
| passive-over-active-visual-areas | Reproduced |
| table1-active-over-passive-none | Blocked: data missing, tested in part |
| table1-other-over-self | Reproduced |
| table1-self-over-other | Blocked: data missing |
| table2-interaction-parietal | Reproduced |
| table2-interaction-frontal | Reproduced |
| table2-interaction-temporal | Reproduced |
| interaction-not-in-sensory-areas | Reproduced |
| fig5b-interaction-pattern | Reproduced |
| figs2-overlap-with-agency | Reproduced |
| figs2-no-overlap-with-other-over-self | Reproduced |
| tables2-precentral-over-baseline | Reproduced |

Two of the reproduced claims need a caveat. The absence of a hand identity effect on slopes holds for the deposited
slopes, but one of two refits finds an effect (p = .048) on the standard deviation, which is how the paper defines the
slope. The cover of 14 visual regions rests on one voxel in the left cuneus. For active over passive, the T map can be
computed exactly from the two baseline maps where both have values, and no voxel there passes the threshold; the other
parts of the brain cannot be tested.

Checks made on the files, in the notebook's data check: the design and trial counts against the paper, the share of
excluded trials, participants deposited twice, the ranges of all variables, the threshold in the map headers
against the degrees of freedom, every row of Tables 1, 2 and S2 for which a map is deposited (73 rows, all but the
self over other row of Table 1) against the maps and the AAL atlas,
and two releases of that atlas against each other.

The attempt record, with the numbers, the differences from the paper's method and the problems found, is
[`attempts/uhlmann-2020-01.yaml`](../../attempts/uhlmann-2020-01.yaml).

- `reproduce_uhlmann_2020.ipynb`: the analysis. It takes three to four minutes, most of it the 188 refits.
- `uhlmann.py`: loading the record, the ANOVAs, the psychometric fits, and the clusters and atlas labels of the maps.
