# Peterson, Galván, Hernández & Spies (2020) from OpenNeuro ds003810

Tests the findings of [Peterson et al. (2020)](https://doi.org/10.1016/j.heliyon.2020.e03425) on
[OPENNEURO:ds003810](https://openneuro.org/datasets/ds003810/versions/2.0.2), the EEG of the 10
subjects the paper analysed, who imagined grasping or rested while recorded with OpenBCI boards.

| Claim | Outcome |
|---|---|
| Subject 1 has 150 trials, the others 160, thresholds 56.66% and 56.25% | Reproduced |
| One subject has more than half of the trials contaminated by EMG | Blocked: metadata insufficient |
| A 1 to 40 Hz filter removes the 50 Hz noise | Reproduced |
| In some sessions 50 Hz noise is 2 to 4 times the EEG | Reproduced |
| CSP filters separate the conditions by variance | Reproduced, not under the adopted reading |
| CSP accuracy 73.15% | Not reproduced (75.59%) |
| PFBCSP accuracy 77.21% | Reproduced (75.63%) |
| PTFBCSP accuracy 83.80% | Not reproduced (74.07%) |
| Accuracy rises with several time and frequency bands | Not reproduced (13 of 32 readings show a rise, not the adopted one) |
| Subject 9 is below the threshold with CSP | Not reproduced |
| Noisy and clean signals give the same accuracy | Reproduced |
| Maps of Subject 2 point to the area around C3 | Partially reproduced, not under the adopted reading |
| Comparable to a clinical-grade system | Blocked: data missing |
| No correlation with the KVIQ-10 score | Blocked: data missing |
| Cost of 10 to 20% of a clinical-grade device | Blocked: data missing |
| Unstable wireless communication | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper leaves several method details open. The notebook runs every reading the claims file names,
and most outcomes rest on a stated assumption. The CSP accuracy and Subject 9 outcomes change with the
random seed of the folds. They also depend on what the paper means by 3 spatial filters, "as recommended in [28]", a reference not read here. The claims file takes 3 pairs. With three
filters in all, run as a variant, CSP comes within the paper's tolerance and Subject 9 below the threshold in many readings, and a
reader is asked about it in [`questions/peterson-2020.yaml`](../../questions/peterson-2020.yaml).

Checks made that found no problem: trial counts against the description, channel order, recordings
deposited twice, the cues against the signal (decoding before and after the cue), and the trials and
labels against the epochs the authors released elsewhere (equal within 0.35 uV, 21 of 1590 trials cut one sample apart).

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/peterson-2020-01.yaml`](../../attempts/peterson-2020-01.yaml).

- `reproduce_peterson_2020.ipynb`: the analysis. It takes about 25 minutes, most of it the
  cross-validation of PTFBCSP under 32 readings and five seeds, on filtered and unfiltered signals.
- `mibci.py`: reading the EDF files, the filters, CSP, a port of the first author's GSDA code, the
  cross-validation, and the EMG measures. Other notebooks on this dataset can import it.
