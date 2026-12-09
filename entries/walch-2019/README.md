# Walch, Huang, Forger & Goldstein (2019) on PhysioNet sleep-accel

Tests the findings of [Walch et al. (2019)](https://doi.org/10.1093/sleep/zsz180) on
[PhysioNet sleep-accel 1.0.0](https://physionet.org/content/sleep-accel/1.0.0/), which holds Apple Watch
acceleration, heart rate and steps and the PSG stages of 31 subjects. The features (activity counts, heart rate
variation and the circadian clock proxy) and the classifiers follow the paper and its code
(github.com/ojwalch/sleep_classifiers at commit 7f2b521).

| Claim | Outcome |
|---|---|
| 31 subjects (sex and age not in the dataset) | Reproduced |
| Table 1 PSG summary | Partially reproduced |
| Sleep/wake AUC and wake correct, Tables 2 to 5 | Reproduced (assumed) |
| All features best for every classifier | Reproduced (assumed) |
| HR alone weakest; ranges of wake correct | Reproduced |
| Adding HR to motion adds little | Not reproduced |
| Clock proxy adds about 14 points of wake correct | Partially reproduced (assumed) |
| Neural net with all features has the highest AUC | Reproduced (assumed) |
| Classifiers differ less than feature sets | Reproduced |
| Neural net at 93% sleep correct: 90% accuracy, 60% wake correct | Reproduced (assumed) |
| Table 6 wake/NREM/REM | Partially reproduced (assumed) |
| HR improves balanced NREM/REM accuracy by 15% to 25% | Partially reproduced |
| Motion alone weakest for NREM/REM | Reproduced |
| Leave-one-out: per-subject wake correct falls as sleep correct rises | Reproduced (assumed) |
| Bland-Altman errors (leave-one-out, three classes) | Reproduced (assumed) |
| MESA tests (four claims) | Blocked: MESA needs an access request |

"Assumed": the files give times in seconds from the PSG start, so the clock time of day the circadian model
needs is not in the dataset; these outcomes assume the PSG started at 23:00. Refitting under 22:00, 00:00 and
01:00 (`clock_variants.ipynb`, 6 splits paired with 23:00) suggests that the clock proxy gain would be
reproduced under 00:00 and Table 6 under each of the three other hours, and that under 01:00 another classifier
would have a higher AUC than the neural net, so these outcomes depend on the assumed hour. The neural net fits are
not identical from run to run with the same seeds and environment (mean values move by up to about 0.01), so
outcomes close to a threshold are fragile. The Bland-Altman outcome is one: its weak negative SE correlation
rests on one run, and were its sign to flip the outcome would be partially reproduced.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

Checks made (`data_check.ipynb`): the files against `SHA256SUMS.txt`; subject ids across folders; units and
ranges of acceleration, heart rate and stages; repeated rows; recordings deposited twice (none); the alignment
of activity counts with the PSG stages by shifting the labels; the circadian model's independence from its
initial conditions; why the logistic regression ignores heart rate (the grid search picks an l1 penalty that
sets the HR coefficient to 0). The record is [`attempts/walch-2019-01.yaml`](../../attempts/walch-2019-01.yaml).

- `data_check.ipynb`: what the files hold, the problems found, the cohort and Table 1 (about 4 minutes).
- `sleep_wake.ipynb`: 50 Monte Carlo splits, four classifiers, four feature sets (about 56 minutes).
- `three_class.ipynb`: 20 Monte Carlo splits for wake/NREM/REM (about 32 minutes).
- `clock_variants.ipynb`: the all-features models refitted under assumed PSG starts of 22:00, 00:00 and 01:00,
  paired with 23:00 on the first 6 splits, and with the cosine time feature (about 37 minutes).
- `leave_one_out.ipynb`: leave-one-out sleep/wake neural net (Figures 6 and 7) (about 19 minutes).
- `bland_altman.ipynb` and `bland_altman_hr.ipynb`: leave-one-out three-class neural nets and the sleep metrics
  of Figure 5, motion and all features in the first, HR and motion HR in the second (about 30 and 38 minutes).
- `walch.py`: loading, features (with a Python port of the paper's MATLAB circadian model), classifiers and
  the paper's performance measures.
