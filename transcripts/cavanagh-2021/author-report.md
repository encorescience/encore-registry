The cavanagh-2021 attempt is finished: of 41 claims, **30 are reproduced, 2 partially reproduced, 4 not reproduced and 5 blocked**. The entry passes its checks and ran from a clean environment. The verifier's package is built, and nothing is committed. A failure to reproduce here may be a failure of this attempt, not of the paper.

## 1. Outcomes

(A) means the outcome rests on an assumption.

| Claim | Outcome | Key numbers |
|---|---|---|
| prbt-human-breakpoint | reproduced | 7.23 |
| prbt-mouse-breakpoint | **not reproduced** | 23.77 by the Methods; about 4 only by the authors' code |
| prbt-behavior-no-sex-difference | reproduced | all p ≥ 0.09 |
| prbt-human-alpha-late-early | reproduced (A) | +1.66 dB, t = 6.04 |
| prbt-mouse-alpha-late-early | reproduced | +4.60 dB, p = 0.030 |
| prbt-alpha-no-sex-effect | reproduced (A) | closest p = 0.070 (mice) |
| prbt-human-alpha-breakpoint-correlation | **not reproduced** (A) | rho = -0.085, p = 0.55 |
| prbt-human-time-breakpoint-no-correlation | **not reproduced** | rho = 0.645, p = 2.5e-07 |
| prbt-human-regression-breakpoint-not-time | partial (A) | adding breakpoint p = 0.055 |
| prbt-mouse-alpha-epochs-no-correlation | reproduced | rho = -0.03 |
| prbt-mouse-alpha-breakpoint-groups | blocked (other) | no mouse has breakpoint 4 |
| plt-human-accuracy-above-chance | reproduced | 65.2%, t = 9.90 |
| plt-human-accuracy-no-sex-difference | reproduced | p = 0.28 |
| plt-mouse-accuracy-chance | reproduced | 49.7%, p = 0.72 |
| plt-mouse-eeg-cohort-above-chance | reproduced | t(13) = 2.26, p = 0.042 |
| plt-human-delta-low-high | reproduced (A) | +0.54 dB, p = 0.005 |
| plt-human-delta-sex-effect | reproduced (A) | F = 11.00, p = 0.004 |
| plt-mouse-delta-low-high | reproduced | +0.53 dB, p = 0.027 |
| plt-mouse-delta-no-sex-effect | reproduced | p = 0.51 and 0.53 |
| plt-mouse-cohort2-accuracy | **not reproduced** | 67.1% against 80% |
| plt-mouse-cohort2-delta-same-size | reproduced | 0.63 dB, p = 0.41 |
| cpt-human-hit-rate-lower-hard | reproduced | F = 23.02 |
| cpt-human-rt-longer-hard | reproduced | F = 182.86 |
| cpt-human-dprime-lower-hard | reproduced | F = 31.49 |
| cpt-human-fa-bias-unchanged | partial | false alarms rise, p = 0.0007; bias does not |
| cpt-human-behavior-no-sex-effect | reproduced | bias p = 0.09; one other reading gives 0.049 |
| cpt-mouse-behavior-difficulty | reproduced (A) | reaction time p = 0.013; false alarms p = 0.056 |
| cpt-mouse-behavior-no-sex-effect | reproduced | all p ≥ 0.08 |
| cpt-human-theta-target-nontarget | reproduced (A) | F = 26.62 |
| cpt-human-theta-difficulty-main | reproduced (A) | F = 6.01, p = 0.018 |
| cpt-human-theta-interaction | reproduced (A) | F = 20.31 |
| cpt-human-theta-hard-easy-hits | reproduced (A) | +0.56 dB, t = 6.24 |
| cpt-mouse-theta-target-nontarget | blocked (other) | 2 of 18 mice meet the 30-epoch rule |
| cpt-mouse-theta-no-difficulty | blocked (other) | depends on the claim above |
| cpt-theta-no-sex-effect | blocked (other) | mouse half blocked; the human half holds |
| plt-human-punishment-theta | reproduced (A) | +0.66 dB, p = 0.003 |
| plt-mouse-punishment-theta-absent | reproduced | p = 0.40 |
| plt-mouse-punishment-theta-sex | reproduced | p = 0.025; p = 0.20 without clipped leads |
| plt-mouse-accuracy-theta-correlation | reproduced | rho = 0.55, p = 0.041 |
| plt-mouse-accuracy-delta-correlation | reproduced | rho = 0.21, p = 0.48 |
| srt-mouse-hit-rate-duration | blocked (data missing) | no pre-training files |

## 2. Dataset, assumptions and questions

**Critical findings about the data**
- **Misaligned table:** `UH2DATA.xlsx`, sheet ForCorrelation, joins measures of different people. As deposited it gives the paper's two breakpoint correlations and its regression. Once realigned, the alpha correlation disappears (rho = 0.002) and time correlates with breakpoint (rho = 0.539).
- **Duplicate sessions:** two mouse sessions are deposited twice under different dates.
- **Repeated epochs:** in 13 mouse files, single epochs are filed up to 30 times under events that exclude each other.

**Major findings about the data**
- Several mouse leads are clipped at the largest value in the files in nearly every epoch.
- The sheet's false alarm rates amount to about 11 false alarms, where the triggers show 81.
- The learning task has four blocks of 50 trials, not three of 80.
- Two mice lack the false alarm events, and three people lack the progressive ratio markers.
- The pre-training data are absent, and the mice are described only in code comments.

Three minor findings and six about the paper or its code are in the record.

**Assumptions**
- **Blink components:** the authors' lists of removed components are not deposited. I removed those matching the vertical eye channel. The two alternatives I ran gave the same outcomes.
- **Mouse 5C-CPT behaviour:** I used type III sums of squares, which match the paper's own F values. Type II would make this claim partial.

**The baseline matters:** I followed the authors' code, which uses a different baseline for people and for mice. The mouse delta effect vanishes with the human-style baseline, and the human theta interaction vanishes with the mouse-style one.

**Questions for the paper's authors**
1. Which components were removed from each recording?
2. Should the mouse breakpoint follow the Methods or the code?
3. Was the difference in baselines intended?
4. Why were mouse LEC4_3.0, the person with ID 38 and six female mice left out?

I asked a reader no questions, as I found no misreading in the claims file.

## 3. Protocol points

1. **Code inside the dataset.** The protocol doesn't say whether code deposited with the data counts as the paper's code. I treated it as such and cited it in the deviations.
2. **Details only the code settles.** It is unclear whether these need `assumed: true`. I marked only choices that neither the paper nor the code fixes.
3. **Criterion readings that disagree while the code uses a third.** This happened for the human bias test. I used the code's version and reported all three.
4. **Dependent claims covering two species.** The rule "blocked if it depends on a blocked claim" conflicts with a criterion that allows a one-species outcome. I blocked `cpt-theta-no-sex-effect` and gave the human result in its notes.
5. **Too few units under the paper's own rule.** The only fitting block reason is `other`. I used it.
6. **Duplicated data.** The protocol doesn't say whether to remove it for the main result. I removed it and showed the result with it kept.
7. **No finding kind for wrong or duplicated signals.** I used `other`, about the data.
8. **Finding texts can reveal outcomes to the first verifier.** `handover` strips only the result cells and the summary. I moved the claim results out of the notebook's finding texts, but the printed outputs still show some.
9. **Small numerical differences between environments.** The five-seed rule doesn't cover a solver that stops at a tolerance. I noted it in the header; no outcome changed between my two environments.
10. **Any notebook edit forces a full rerun.** Fixing wording cost 32 minutes each time.

## 4. Runtime and failures

- The notebook takes about 32 minutes. I ran it in full three times and all passed; the second and third runs followed edits to the notebook.
- During development, 23 people's data first failed because some feedback came too late for the 5 s epoch. Those 80 trials are left out and counted.
- Nothing was blocked for size or time. The run ended at 12:28 UTC, before the 13:21 limit.
