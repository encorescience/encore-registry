# Ihmig et al. (2020) from PhysioNet ecg-spider-clip 1.0.0

Tests the findings of [Ihmig et al. (2020)](https://doi.org/10.1371/journal.pone.0231517) on
[PhysioNet ecg-spider-clip 1.0.0](https://physionet.org/content/ecg-spider-clip/1.0.0/)
(DOI 10.13026/sq6q-zg04). The dataset holds the ECG, skin conductance and respiration of 57
spider-fearful subjects watching 16 one-minute spider clips. The arousal ratings that the paper's
subjective (SB) labels need are not in it.

| Claim | Outcome |
|---|---|
| 57 records of groups 2 to 4, about 35 min each | Reproduced |
| Observation counts of Table 1, clip-based and subject-based | Reproduced (assumed rest) |
| HR1 two-level, 10 s, Bagged Trees (Table 5) | Partially reproduced |
| EDA2 two-level and HR2 three-level, 10 s (Table 5) | Not reproduced |
| HR1 and HR2 two-level, 60 s, Bagged Trees (Table 3) | Reproduced (HR2 seed-sensitive) |
| HR1 two-level, 60 s, quadratic SVM (Table 3) | Partially reproduced |
| ROC curves of Figures 6 and 7 | Not reproduced |
| Kappa in the Landis and Koch bands | Not reproduced |
| Every claim on the SB labels, and those that depend on them (10) | Blocked: data missing |
| Most relevant features by sequential selection; Bagged Trees the most suitable classifier | Blocked: undecided without the SB settings |
| On-line playback in the authors' application | Blocked: other (the application is not published) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Every classification result rests on one assumption. The paper takes its 'low' class and its
baselines from the rest that began the biofeedback training session, a week before the exposure.
The dataset has no recording of that session. The rest it labels `BIOFEEDBACK-REST` comes at the
end of the exposure recording, and this attempt uses that rest, as the project page's description
of `Triggers.txt` ("BIOFEEDBACK-REST for the resting phase") supports. The clips stand close to this
rest: mean clip HR is below it in 15 of 56 subjects, and mean clip skin conductance lies inside its
range in 45 of 56. The outcomes of the classification claims are conditional on this choice. Each open method detail was run
under every reading the claims file lists. The record, with the reasons and the differences from
the paper's method, is [`attempts/ihmig-2020-01.yaml`](../../attempts/ihmig-2020-01.yaml).

Checks made: counts of subjects, groups, clips and triggers; record lengths; samples per second
of the timestamps against the stated 100 Hz; value ranges against the documented ranges; and the
clock, with the skin conductance response to clip onset under shifted triggers. Pooled over
subjects, that response is largest 2 s after the trigger, which is consistent with a shared
clock. Per subject it could not be established: the maximum is within 3 s of the trigger in only
18 of 57 subjects. Also shown per subject: how far the clips stand from the rest, the share of
beat-to-beat HR outside 40 to 180 bpm, and each ECG file's samples per second (VP70's is 92.5).

- `reproduce_ihmig_2020.ipynb`: the analysis. It takes about 55 minutes. Most of the time goes to
  sequential feature selection and to running every combination of readings.
- `spider.py`: loading the files with checksums, R-peak, skin conductance and breath processing,
  the windows, the 25 features of Table 2, the labels and the classifiers. Other notebooks on this
  dataset can import it.
