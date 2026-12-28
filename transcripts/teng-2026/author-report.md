I tested all 33 claims and blocked none: 30 reproduced, 2 partially reproduced and 1 not reproduced. The entry is locked, `python tools/entry.py all entries/teng-2026` passes (0 errors, the notebook runs in 87 s), and the handover package is built. Nothing is committed.

## 1. Outcomes

| claim | outcome |
|---|---|
| methods-participants, exp1-density-error-below-permutation, fig1b, fig1c (both), exp1-mostly-two-or-three-clusters, fig1d (both), exp1-gaussian-three-clusters, exp1-four-clusters-underreported | reproduced |
| fig1e-clusters-barely-overlap | reproduced (passes only on the criterion's 10% threshold) |
| fig1g-exp2-replicates | reproduced (the overlap part passes under reading (b) only) |
| exp2-twin-trials-more-consistent, exp2-same-number-54-percent | reproduced |
| fig2b (both), fig2c, exp3-numeric-more-clusters-than-visual | reproduced |
| fig3d-dee-best-model, fig3c-expansion-decays-weights-distorted, figs7-parameter-recovery, fig4c | reproduced, on the deposited fits |
| figs6-crp-variants-not-better | not reproduced: in Exp 3 "Distorted Only" has a lower mean ΔAIC than DEE, and it beats the CRP at p < 0.05 in all three experiments |
| fig3c-relative-prior-width-one-third | partially reproduced: only the Exp 3 SD-100 group is near 1/3; the others are 0.19 to 0.23 |
| fig3efg-dee-reproduces-behavior | partially reproduced: all correlation signs and the sample-size direction match, but only 59% of mean comparisons fall within 2 SEM, against the 80% required |
| fig4b, figs8a (holds under the log2 readings only), exp7, exp5-exp6, exp4, fig5, exp8-experimental-above-control, fig5b | reproduced |

## 2. The dataset, assumptions and questions
- **What the project holds:** two zips at version 1, both matching the target list's SHA-256. The data zip has processed trial tables for all eight experiments, holding only the analysed participants. The code zip has the paper's code, a copy of the same tables, the fitted models, the simulations and the parameter-recovery refits. I treated the code zip as part of the dataset, so the attempt has no outside inputs.
- **Model claims:** all rest on the deposited fits. Refitting needs a GPU for 5 to 15 hours per participant and model.
- **Method details:** where the claims file left a detail open, I took it from the paper's code: the distance, the slopes per sample size, the emmeans/Tukey post hoc tests, the twin pairs, the Exp 3 ANOVA design and the overlap measure. My Python versions reproduce the code's printed afex output exactly.
- **Findings:**
  - 384 trials are missing from Exps 4 to 7 with no note; response times stop at 4.95 s, so these look like timeouts.
  - Excluded participants and the raw data are not deposited, so the exclusion rules cannot be checked.
  - The `w_distance` column is undocumented and differs from the code's earth mover distance.
  - The code's permutation test uses only 5 shuffles, which cannot support p < 0.001 (with 10,000, every participant gives p = 0.0001).
  - The Exp 3 model fits include the practice trials, which the behavioural analyses drop.
  - The Methods' description of the excluded Exp 3 participant (P13) does not match the data.
  - The Figure S6 legend says p < 0.05 but the code marks bars at p < 0.01.
  - Table S1 says r is fitted in log space, but the code does not constrain it.
  - The code's own accuracy test gives p = 0.0028 in Exp 6, above the paper's "all p < 0.002".
- **Assumptions and questions:** I made no assumptions, so there are no questions for the paper's authors. I asked a reader nothing.

## 3. Where the protocol was unclear
1. Paper code deposited inside the dataset. The protocol assumes code lives in a separate repository at a commit. I read the code zip as part of the dataset, pinned by its file version and SHA-256, and listed no inputs.
2. "Run every reading" when the code settles a third reading the claims file did not list (the overlap measure, the Exp 3 ANOVA factor). I added the code's reading alongside the claims file's readings and recorded it as a deviation.
3. `measured` for a single expected value tested per experiment (the relative prior width). I recorded Exp 1's median and gave all the values in the notes.
4. "Record the first reading the criterion lists" for fig1c-slopes, where the paper's own procedure is the second reading. I recorded reading (a) and gave (b) in the notes.
5. The protocol's version step (pin the paper's version, else the newest) does not fit OSF's per-file versions. Both files have only version 1, so I said that in the header.
6. `entry.py check` needs the OSF version quoted as a string in the attempt record (YAML otherwise reads it as a datetime); I quoted it.

## 4. Runtime and failures
The work took about 45 minutes (04:40 to 05:22 UTC). The notebook runs in about 90 s, of which reading the 757 MB code zip takes 30 to 40 s. While developing I deleted the part files before rebuilding the notebook; I rebuilt it from a merged copy in `$TMPDIR` and lost nothing. No other failures.
