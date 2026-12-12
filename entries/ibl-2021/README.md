# The International Brain Laboratory (2021) from dandiset 000045

Tests the findings of [The International Brain Laboratory (2021)](https://doi.org/10.7554/eLife.63711),
"Standardized and reproducible measurement of decision-making in mice", on
[DANDI:000045](https://dandiarchive.org/dandiset/000045/0.211209.1413) at version 0.211209.1413. The
dataset holds one NWB file per behavioural session: 6615 sessions of 178 mice from seven
laboratories, from 2019-06-11 to 2020-03-23.

| Claim | Outcome |
|---|---|
| Cohort counts (206 started, 140 and 98 proficient) | Not reproduced |
| Days to basic proficiency (18.4 +- 13.0) | Partially reproduced |
| Days to proficiency differ across labs | Not reproduced |
| Trials to basic proficiency (10.8 +- 8.6 thousand) | Partially reproduced |
| 80% of mice proficient within 40 days | Reproduced |
| Threshold and bias interquartile ranges during training | Not reproduced |
| Absolute bias 9.8 and threshold 17.8 during training | Reproduced |
| Variability across mice falls with training | Partially reproduced (change to reproduced proposed) |
| Early sessions predict slow learners (53%) | Blocked: methods underspecified |
| Easy-trial errors at proficiency (9.5%) | Partially reproduced |
| Threshold and bias at proficiency | Reproduced (rests on an assumption) |
| No lab difference in medians, basic task | Reproduced |
| No lab difference in variances, basic task | Reproduced |
| Trial duration 468 ms | Not reproduced |
| Trials per session 719 | Partially reproduced |
| Naive Bayes cannot identify the lab | Reproduced |
| Positive control with time zone | Reproduced |
| Random Forest and Logistic Regression | Reproduced |
| Institutions link to the code's labs | Reproduced |
| Choice consistency within labs, basic task | Reproduced |
| Choice and bias-shift consistency, full task | Partially reproduced |
| Looser proficiency criterion | Partially reproduced |
| First full-task sessions similar across labs | Not reproduced |
| Block prior used from the first full sessions | Reproduced |
| Training time to full proficiency | Partially reproduced |
| Bias shift largest at 0% (28.5%) | Reproduced |
| Bias shift does not differ across labs | Reproduced |
| Threshold unchanged by block | Reproduced |
| Lapses change with block | Partially reproduced |
| Bias shifts with block | Partially reproduced |
| Per-block parameters similar across labs | Reproduced |
| Classifier on full-task parameters at chance | Reproduced |
| Choice model weights | Reproduced |
| History weights higher in the full task | Reproduced |
| Choice model accuracy | Reproduced |
| Model weights similar across labs | Not reproduced |
| Win-stay lose-switch | Reproduced |
| Updating largest after low contrast | Reproduced |
| Session-end criterion | Not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The files carry no training status, so proficiency is recomputed from the trials by the criteria
of the paper's Appendix 1. Two mice outside the paper's project are left out, leaving 176. The
dataset begins on 2019-06-11, so training time is counted only for the 136 mice whose history
starts at the first training stage. The same mice are used for the analyses
at proficiency. Problems found in the data:

- one session is deposited under two mice (it is CSHL_015's, not CSHL_013's);
- the sessions before 2019-06-11 are missing;
- there is no training status;
- start times hold local clocks labelled UTC;
- `probabilityLeft` in basic-task sessions is not a block probability;
- some trial stop times are not in seconds;
- stimulus onset times are missing on 5.9% of the trials of the paper's mice, and on 14.9% of
  Lab 4's trials at basic proficiency.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/ibl-2021-02.yaml`](../../attempts/ibl-2021-02.yaml).

Checks made in the notebook:

- counts of mice, sessions and trials by lab and protocol;
- the coding of choices against stimulus side and feedback;
- the contrast and block values by protocol;
- the clock of the trial events, from the order of stimulus onset, go cue and response, and from
  choices following the stimulus side on easy trials;
- start times against the rig's own clock and against the labs' time zones;
- session durations;
- a search for sessions deposited twice, and which mouse the twice-deposited one belongs to;
- gaps in each mouse's dates before proficiency, and mice whose recomputed proficiency falls after
  their first full-task session, and the training-time results without those mice;
- missing stimulus onset times by lab.

- `ibl_2021.ipynb`: the analysis. It took 51 to 57 minutes in the runs made so far, 14 to 21 of them
  streaming the 6615 files and 13 to 19 fitting the Random Forest and Logistic Regression lab
  classifiers; both times are printed.
- `ibl_behavior.py`: streaming the sessions, the trial coding, the psychometric fit, the
  recomputed training status, the lab tests and the lab classifier. Other notebooks on this
  dandiset can import it.
