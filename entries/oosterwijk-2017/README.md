# Oosterwijk et al. (2017) from OpenNeuro ds002547

Tests the findings of [Oosterwijk, Snoek, Rotteveel, Barrett and Scholte (2017)](https://doi.org/10.1093/scan/nsx037)
on [ds002547](https://openneuro.org/datasets/ds002547/versions/1.1.0), snapshot 1.1.0. Subjects imagined
emotional actions, interoceptive sensations and situations (self-focused task), and judged the same three
aspects in pictures of other people (other-focused task).

12 claims are reproduced, 13 partially reproduced, 6 not reproduced and 2 blocked.

| Claim | Outcome | Rests on an assumption | Seed sensitive |
|---|---|---|---|
| `fig3-self-above-chance` | Reproduced |  |  |
| `fig3-self-precision-values` | Reproduced |  |  |
| `fig3-cross-above-chance` | Reproduced |  |  |
| `fig3-cross-precision-values` | Not reproduced |  |  |
| `figs5-self-recall` | Reproduced | yes |  |
| `figs5-cross-recall-action-situation` | Partially reproduced |  |  |
| `figs5-cross-interoception-rarely-predicted` | Partially reproduced |  |  |
| `figs6-self-cross-uncorrelated` | Not reproduced | yes |  |
| `figs6-cross-scores-two-groups` | Partially reproduced | yes |  |
| `tables3-all-subjects-above-chance-self` | Not reproduced | yes | yes |
| `tables3-no-session-effect` | Not reproduced | yes |  |
| `tables3-no-optimization-set-effect` | Not reproduced | yes |  |
| `figs7-other-to-self-precision` | Partially reproduced | yes |  |
| `figs7-other-to-self-recall` | Partially reproduced | yes |  |
| `figs8-condition-average-self` | Reproduced | yes | yes |
| `figs8-condition-average-cross` | Partially reproduced | yes |  |
| `figs3-optimization-self` | Reproduced | yes |  |
| `figs3-optimization-cross` | Partially reproduced | yes |  |
| `figs2-optimal-parameters` | Not reproduced | yes | yes |
| `figs1-self-success-no-difference` | Blocked: data missing |  |  |
| `figs1-other-success-interoception-lower` | Blocked: data missing |  |  |
| `fig4-weight-regions` | Partially reproduced | yes |  |
| `fig5-self-action-vs-interoception` | Partially reproduced | yes |  |
| `fig5-self-action-vs-situation` | Partially reproduced | yes |  |
| `fig5-self-interoception-vs-action` | Partially reproduced | yes |  |
| `fig5-self-interoception-vs-situation` | Reproduced | yes |  |
| `fig5-self-situation-vs-others` | Partially reproduced | yes |  |
| `fig5-other-action-vs-interoception` | Reproduced | yes |  |
| `fig5-other-action-vs-situation` | Reproduced | yes |  |
| `fig5-other-interoception-vs-action` | Reproduced |  |  |
| `fig5-other-interoception-vs-situation` | Reproduced |  |  |
| `fig5-other-situation-vs-others` | Partially reproduced |  |  |
| `fig5-other-interoception-no-insula` | Reproduced |  |  |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The assumptions are about details of the first-level model that the paper does not give: a high-pass filter
at FEAT's default of 100 s, no confound regressors and no temporal derivatives. The notebooks show the other
readings. The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/oosterwijk-2017-01.yaml`](../../attempts/oosterwijk-2017-01.yaml).

Checks of the data that were made: volumes, slices and repetition time of every run used against the paper;
trials per class and durations in every events file; the clock shared by events and volumes, by moving the
events in time; and, for all 115 runs, whether a run's own event file explains it better than every other
session's.

- `within_subject_decoding.ipynb`: Figure 3, Supplementary Figures 5 to 7, Supplementary Table 3, and the
  problems found in the dataset. About 32 minutes.
- `optimization_set.ipynb`: Supplementary Figures 2 and 3. About 20 minutes.
- `standard_space_maps.ipynb`: Figures 4 and 5 and Supplementary Figure 8. About 20 minutes.
- `sharedstates.py`: loading, slice timing correction, single-trial and condition models with prewhitening,
  normalization, the bagged decoding, FLAME stage 1 and the cluster correction. Other notebooks on this
  dataset can import it.
