# Taswell, Costa, Murray & Averbeck (2018) from dandiset 002098

Tests the findings of [Taswell et al. (2018)](https://doi.org/10.1073/pnas.1809833115) on
[DANDI:002098](https://dandiarchive.org/dandiset/002098/0.261126.1721), which holds the behaviour of its four control macaques and three macaques with
ventral striatum (VS) lesions on four token bandit tasks. The analysis uses 528 sessions. Of 53 claims, 30 are reproduced, 12 partially reproduced,
10 not reproduced and 1 blocked. 12 outcomes, marked "assumption", rest on a choice of method the paper leaves open.

The blocked claim is inverse-temperature-by-task-not-group. Its test was run, but the outcome turns on the upper bound of the inverse temperature, which the paper does not give,
and no value has a defensible basis. In reading (a) of the ANOVA, on which the criterion judges the absences, the criterion gives reproduced for bounds from 30 to 100, partially reproduced
from 2 to 20 and not reproduced from 200 to 1000. In reading (b) it gives reproduced from 2 to 200 and partially reproduced at 500 and 1000.

| Claim | Finding | Outcome |
|---|---|---|
| fig2-condition-effect | Task 1, accuracy differs by condition, and its course too | Reproduced |
| fig2-best-conditions | Task 1, best performance on 2 vs. -1 and 2 vs. -2 | Reproduced |
| fig2-no-group-difference | Task 1, no group difference | Reproduced |
| fig2-loss-loss-learning | Task 1, learning between losses, in all animals and each group | Partially reproduced |
| fig3-condition-effect | Task 2, accuracy differs by condition, and its course too | Reproduced |
| fig3-no-group-difference | Task 2, no group difference | Reproduced |
| fig3-2v1-no-group-difference | Task 2, no group difference in 2 vs. 1 | Reproduced |
| fig3-loss-loss-learning | Task 2, learning between losses over all animals, in neither group alone | Reproduced |
| fig3-null-vs-minus1-learning | Task 2, learning of 0 over -1 over all animals, in neither group alone | Partially reproduced (assumption) |
| fig3-null-vs-minus2-learning | Task 2, learning of 0 over -2 over all animals, alone only in controls | Partially reproduced |
| fig4-condition-effect | Task 3, accuracy differs by condition, and its course too | Reproduced |
| fig4-group-effect | Task 3, the VS group is impaired overall | Not reproduced |
| fig4-2v1-group-uncorrected | Task 3, the 2 vs. 1 group difference does not survive correction | Partially reproduced |
| fig4-loss-loss-learning | Task 3, learning between losses over all animals, alone only in controls | Reproduced (assumption) |
| fig5-condition-effect | Task 4, accuracy differs by condition, and its course too | Reproduced |
| fig5-group-effect | Task 4, the VS group is impaired overall | Not reproduced |
| fig5-no-single-condition-group-effect | Task 4, no single condition has a corrected group effect | Reproduced |
| fig5-loss-loss-learning | Task 4, learning between losses, in all animals and each group | Reproduced (assumption) |
| deficit-specific-to-gain-pairs | The VS deficits in tasks 3 and 4 are in 2 vs. 1, not with losses | Reproduced |
| zero-token-loss-choices | Loss cues chosen with no tokens, 12.5, 17.5, 13.2 and 2.6% in tasks 1 to 4 | Partially reproduced |
| figs5-valence-overpredicts-task3 | Task 3, VALENCE overpredicts 2 vs. 1, most in VS | Reproduced |
| figs5-other-fits-unbiased | Task 3, VALENCE fits the other conditions, CUE is unbiased everywhere | Not reproduced (assumption) |
| fig6ab-valence-overpredicts | VALENCE overpredicts 2 vs. 1 over tasks, in both groups | Reproduced |
| fig6ab-valence-overpredicts-vs-more | VALENCE overpredicts more in VS | Not reproduced |
| fig6ab-cue-matches-behavior | CUE does not differ from behaviour in 2 vs. 1 over tasks | Reproduced (assumption) |
| fig6ab-cue-fit-by-group | The CUE fit differs by group, closer in VS | Not reproduced |
| bic-prefers-cue-model | CUE has the lower BIC in 57% of sessions, in every animal | Not reproduced |
| other-models-no-better | A separate inverse temperature for loss choices does not help | Reproduced |
| fig6c-learning-rates-by-cue-and-task | CUE learning rates vary across cues and tasks | Partially reproduced (assumption) |
| fig6c-lower-learning-rates-vs | CUE learning rates are lower in VS | Not reproduced |
| fig6c-no-group-interactions | Group differences in learning rate do not vary by cue or task | Reproduced |
| fig6c-gain-cue-learning-rates | For gain cues, learning rates are lower in VS, by cue | Not reproduced |
| fig6c-loss-cue-learning-rates | For loss cues, no overall group difference, but one by cue | Partially reproduced (assumption) |
| fig6d-task3-group-by-cue | Learning rates differ by group and cue in task 3 only | Not reproduced |
| inverse-temperature-by-task-not-group | Inverse temperature differs by task, not by group | Blocked (methods underspecified) |
| autocorrelation-no-group-difference | Choice autocorrelation does not differ by group | Reproduced |
| fig7ab-aborts-by-condition-and-task | Aborts differ by condition and task | Partially reproduced (assumption) |
| fig7ab-loss-loss-most-aborted | Loss-loss trials are aborted most, in both groups | Reproduced (assumption) |
| fig7ab-aborts-no-group-effect | Aborts do not differ by group, nor by group and task | Reproduced |
| fig7-loss-loss-aborts-familiar-higher | Loss-loss trials are aborted more in familiar blocks | Not reproduced |
| fig7cd-rt-by-condition-and-task | Reaction times differ by condition and, marginally, task | Partially reproduced (assumption) |
| fig7cd-loss-loss-slowest | Both groups are slowest between losses | Reproduced (assumption) |
| fig7cd-rt-no-group-effect | Reaction times do not differ by group | Reproduced |
| figs1-familiar-condition-effects | Task 1 familiar, conditions differ, and groups differ across them | Reproduced |
| figs1-familiar-group-difference-loss-loss | Task 1 familiar, groups differ only between losses | Reproduced |
| figs1-familiar-loss-loss-chance | Task 1 familiar, no choice of the smaller loss above chance | Reproduced |
| figs2-familiar-effects | Task 2 familiar, effects of condition and group, no interaction | Partially reproduced |
| figs2-familiar-loss-loss | Task 2 familiar, smaller loss chosen above chance, alone only in VS | Reproduced |
| figs2-familiar-null-vs-loss | Task 2 familiar, null cue chosen over both losses | Reproduced |
| figs3-familiar-effects | Task 3 familiar, effects of condition and group, no interaction | Partially reproduced |
| figs3-familiar-loss-loss | Task 3 familiar, learning between losses over all animals, in neither group alone | Reproduced (assumption) |
| figs4-familiar-effects | Task 4 familiar, effects of condition and group, no interaction | Partially reproduced |
| figs4-familiar-loss-loss | Task 4 familiar, smaller loss chosen above chance in each group | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The overall group effects of tasks 3 and 4 are not found when the animal is the unit of the test, as it is for a random Monkey factor.
The degrees of freedom the paper prints for these effects do not fit that test, nor any of the other sets of random terms tried. The learning rates of the fitted models are a quarter
to a half of those in Figure 6C for the gain cues, so the claims on learning rates that fail here are weak evidence against the paper. The attempt record, with the
reasons, the differences from the paper's method and the questions for its authors, is
[`attempts/taswell-2018-01.yaml`](../../attempts/taswell-2018-01.yaml).

## Checks made

- Data: groups, animals and tasks against the paper; duplicate files and sessions (none); token bookkeeping on every completed trial; the omission rate of task 3 and the
  four starting tokens of task 4; block lengths; the order of gaze and event markers, which is less clear in 50 sessions named in the notebook.
- Methods: the ANOVA against hand calculation on balanced synthetic data, and on an unbalanced design against explicit model comparisons and simulated data; it was not compared with
  output of MATLAB. The model fits on simulated sessions with known parameters, where recovery is only fair, and against a heavier search.
- Sensitivity: reaction times, aborted trials and accuracy without the sessions of one animal with short hold times; learning rates without fits at a bound, on medians and with other bounds;
  the inverse temperature with eleven upper bounds, under one seed; aborted trials counted only where no image was reached.

## Files

- `reproduce_taswell_2018.ipynb`: the analysis. It takes about 15 minutes, most of it model fits, which are repeated under five seeds.
- `tokenbandit.py`: loading the sessions, the accuracy measures, the ANOVA with random effects, the reinforcement learning models, and the abort and reaction time
  measures. Other notebooks on this dandiset can import it.
