## A. Outcomes

My tally over the 41 claims in the claims file is 32 reproduced, 2 partially reproduced, 4 not reproduced and 3 blocked. "Code" means the authors' deposited Matlab. I did not open it, because my access was the file list and metadata only. Where I accept a code setting, it is because the notebook's numbers match the paper under it (see B1).

| Claim | Outcome | Reason |
|---|---|---|
| prbt-human-breakpoint | reproduced | Means are 7.23 (all, n 56) and 7.33 (EEG sample, n 52), both within 7 ± 0.7 (cell 39). |
| prbt-mouse-breakpoint | not_reproduced | By the Methods rule the mean is 23.77 and the mode 16. The code's formula gives mode 4, but its mean of 4.45 is also just outside ± 0.4 (cell 41). |
| prbt-behavior-no-sex-difference | reproduced | No test is significant in either species. The lowest p is 0.086, for human feedback events (cell 43). |
| prbt-human-alpha-late-early | reproduced | +1.66 dB, t(51) 6.04, F 34.8. All 72 combinations agree (cell 47). |
| prbt-mouse-alpha-late-early | reproduced | +4.60 dB, t 2.33, p 0.030; F 5.70, p 0.028, n 21. All variants hold (cell 51). |
| prbt-alpha-no-sex-effect | reproduced | All p ≥ 0.056 in both species (cell 53). |
| prbt-human-alpha-breakpoint-correlation | not_reproduced | rho −0.085, p 0.55, more than 0.1 from −0.28 in every variant (cell 55). The paper's value appears only with the misaligned table (cell 13). |
| prbt-human-time-breakpoint-no-correlation | not_reproduced | rho 0.645, p 2e-7. Without the reward screens it is still 0.287, p 0.039 (cell 57). |
| prbt-human-regression-breakpoint-not-time | partially_reproduced | Step 1 is not significant (p 0.141), but the second test fails under both readings (p 0.055 and 0.053) (cell 59). |
| prbt-mouse-alpha-epochs-no-correlation | reproduced | rho −0.029, p 0.90 (cell 61). |
| prbt-mouse-alpha-breakpoint-groups | blocked (other) | By the Methods rule there are 0 mice at four and 2 at seven. It is testable with the code's labels (B5). |
| plt-human-accuracy-above-chance | reproduced | 65.2%, t(53) 9.90. Both denominators agree (cell 66). |
| plt-human-accuracy-no-sex-difference | reproduced | F(1,52) 1.22, p 0.275 (cell 68). |
| plt-mouse-accuracy-chance | reproduced | 49.7%, p 0.72 (cell 72). |
| plt-mouse-eeg-cohort-above-chance | reproduced | Reading (b) gives t(13) 2.26, p 0.042, d 0.60, exactly the paper's values. Reading (a) gives p 0.082 (cell 74). |
| plt-human-delta-low-high | reproduced | +0.54 dB, t p 0.005, F p 0.004, n 20 against 18 in the paper (cell 78). Fragile (B2, B3). |
| plt-human-delta-sex-effect | reproduced | F 11.0, p 0.004, M > F; interaction p 0.38. Every reading at 20 epochs holds (cell 80). |
| plt-mouse-delta-low-high | reproduced | +0.53 dB, p 0.027, n 13. It holds only with the own-condition, pre-feedback baseline (cell 82, B1). |
| plt-mouse-delta-no-sex-effect | reproduced | Sex p 0.51, interaction p 0.53 (cell 84). |
| plt-mouse-cohort2-accuracy | not_reproduced | The share of all trials is 67.1%, outside 80 ± 8, though above chance. 80.3% appears only when unrewarded choices are left out (cell 88). |
| plt-mouse-cohort2-delta-same-size | reproduced | +0.63 dB, p 0.41 (cell 90). Depends on a rejection rule (B4). |
| cpt-human-hit-rate-lower-hard | reproduced | 0.935 to 0.839, F 23.0. Reading (b) agrees (cell 94). |
| cpt-human-rt-longer-hard | reproduced | 528 to 622 ms, F 183. The median agrees (cell 96). |
| cpt-human-dprime-lower-hard | reproduced | 3.36 to 2.66, F 31.5. Both corrections agree (cell 98). |
| cpt-human-fa-bias-unchanged | partially_reproduced | False alarms rise from 1.5% to 7.0%, p 0.0007. Bias c is unchanged, p 0.34 and 0.16 (cell 100). |
| cpt-human-behavior-no-sex-effect | reproduced | None of the ten effects is significant under correction (a) or the code's. Borderline (B6). |
| cpt-mouse-behavior-difficulty | reproduced | RT is faster in hard, p 0.013. The other four measures have p ≥ 0.051 (cell 106). Fragile (B7). |
| cpt-mouse-behavior-no-sex-effect | reproduced | All sex p ≥ 0.083 (cell 108). |
| cpt-human-theta-target-nontarget | reproduced | F 26.6, n 55. It holds in 60 of 60 combinations with a common baseline (cell 112). |
| cpt-human-theta-difficulty-main | reproduced | F 6.01, p 0.018, hard > easy (cell 114). |
| cpt-human-theta-interaction | reproduced | F 20.3, with the means in the claimed order (cell 116). It holds in 0 of 60 with own-condition baselines (B1). |
| cpt-human-theta-hard-easy-hits | reproduced | +0.56 dB, t 6.24, d 1.10 (cell 118). |
| cpt-mouse-theta-target-nontarget | blocked (other) | Only 2 of 18 mice have 30 epochs in each condition (cell 122). |
| cpt-mouse-theta-no-difficulty | reproduced, hits-only sample | The test uses hits only, and 9 mice have ≥ 30 of each: +1.18 dB, t 1.24, p 0.25 (cell 124). The notebook calls it blocked (B5). |
| cpt-theta-no-sex-effect | reproduced for humans; mouse part blocked | No sex effect in 180 of 180 human combinations (cell 126). The notebook calls the whole claim blocked (B5). |
| plt-human-punishment-theta | reproduced | +0.66 dB, t p 0.003, F p 0.004, n 37 against 32 (cell 128). |
| plt-mouse-punishment-theta-absent | reproduced | p 0.40, and p ≥ 0.35 in every variant (cell 130). |
| plt-mouse-punishment-theta-sex | reproduced | F 6.59, p 0.025, F > M (cell 132). See B8. |
| plt-mouse-accuracy-theta-correlation | reproduced | rho 0.552, p 0.041. With a pooled baseline p is 0.126 (cell 136). |
| plt-mouse-accuracy-delta-correlation | reproduced | rho 0.214, p 0.48. The sign flips to −0.209 with a pooled or pre-stimulus baseline (cell 138). |
| srt-mouse-hit-rate-duration | blocked (data_missing) | See below. |

**Archive check**
- Version 1.0.0 is the only snapshot, and it lists 796 files. None is named for SRT or pre-training, and the mouse folders are only PRBP, PSD, 5CCPT and C2. The srt block is correct.
- No 5C-CPT recordings exist beyond the 116 files read, so no further data can rescue the mouse theta claims.
- Six mouse .mat files were not read: five in `PSD/3Pair/Fractionated` and one in `PRBP/too few trials`. By name, the first five are parts of sessions already read as merged files.

## B. Problems

1. **[affects a conclusion] The baseline choice (E2, E3) decides several outcomes, and the evidence for it is not shown** (`MAIN` in `uh2.py`; `CODE` in cell 70).
   - The claims file says the outcome is the one all readings give, unless the deposited code settles the detail. The readings disagree for these claims:
     - human and mouse delta
     - human punishment theta
     - all four human theta contrasts
     - the mouse punishment sex effect
     - both mouse accuracy correlations
   - The notebook says the code settles it but prints no line of that code.
   - For mice, the outputs support it. With the repeats kept, delta gives 0.644 dB (0.139 to 1.148), t 2.781 and F 7.010 / 0.745 / 0.050. The paper has 0.65 (0.14 to 1.15), 2.78 and 7.01 / 0.74 / 0.05. Punishment theta matches as closely.
   - For human theta and delta there is no such exact match. The "all trials of the task" baseline rests on the notebook's word.

2. **[affects a conclusion] The human delta result depends on who passes the 20-epoch threshold** (cell 78).
   - It fails at minimums of 15, 19, 22 and 25 epochs and holds at 18, 20 and 21.
   - Four of the 20 subjects have exactly 20 low-probability epochs.
   - 20 subjects are kept against 18 in the paper, and the difference is not explained.

3. **[affects a conclusion] Two selections in the human PLT EEG are the author's own and are not labelled as assumptions** (`human_eeg`).
   - Feedback later than 4.2 s is dropped, which removes 80 trials in 23 subjects.
   - The 50/50 block is left out of the conditions but stays in the baseline.
   - The first is printed in cell 9, the second appears only in the code, and neither has a variant. Given problem 2, either could change the sample. I cannot say that they change the outcome.

4. **[affects a conclusion] The second cohort's epoch rejection has no source** (cell 86, `reject=1`).
   - Epochs beyond ±1 are dropped: 207 of 2327 high and 55 of 560 low. The first cohort gets no such step.
   - No text cites the paper or a code file for this, and it is not called an assumption.
   - Without it the difference is −1.32 dB, which is not_reproduced.
   - With it and the repeats kept, the result is 0.652 (−0.967 to 2.271), t 0.887. The paper has 0.65 (−0.97 to 2.27), t 0.89, so it is very probably the authors' rule.

5. **[affects a conclusion] Three claims marked blocked are at least partly testable from the notebook's own outputs** (cell 0 table).
   - `cpt-mouse-theta-no-difficulty`: the deciding test needs only hits, and 9 mice qualify. Only the own-condition baseline was run on that sample. E3 to E5 were not.
   - `cpt-theta-no-sex-effect`: the human half is fully tested.
   - `prbt-mouse-alpha-breakpoint-groups`: the code's labels give 17 mice at four and 4 at seven. The differences are 5.50 against 0.80 dB, t 0.93, p 0.36. That agrees with the paper and should be reported beside the block.

6. **[affects a conclusion] The human "no sex effect" outcome is borderline** (cell 102).
   - Bias c with correction (b), a listed reading, gives p 0.049, which would be not_reproduced.
   - Without ID 29 (n 55), the effects of sex on RT (p 0.037), d prime (0.027) and bias (0.038) are all significant.
   - ln beta shows a sex effect under every correction for scored hits.
   - I accept the code's correction because in mice it returns the paper's bias F values: 3.478, 3.515 and 1.975 against 3.48, 3.52 and 1.98. ID 29 is in the authors' behaviour sheet.

7. **[affects a conclusion] The mouse behaviour outcome is fragile** (cell 106).
   - Under type II sums of squares, false alarms (p 0.042) and bias under correction (b) or the code's (p 0.047) change with difficulty.
   - With at least 10 target trials, false alarms (p 0.013) and d prime (p 0.021) change.
   - Either case would be partially_reproduced. The type III false alarm F of 4.325 matches the paper's 4.33, so I keep reproduced.

8. **[does not affect a conclusion] The mouse punishment sex effect rests on railed leads.** All four LEC2 females have a clipped frontal lead in at least 99% of epochs. Without them F is 1.93, p 0.20 (cells 19 and 132). The conclusion should say so.

9. **[does not affect a conclusion] "All combinations" is not a full crossing** (cells 47, 76 and 110). E1 (b), the blink rules and linear width are varied one at a time, and E6 is not crossed.

10. **[does not affect a conclusion] The PRBT sample excludes ID 38 because it is absent from the authors' table** (cell 37). This is stated. Including it changes the regression to step 1 p 0.042 and model p 0.020, which is still partially_reproduced.

11. **[does not affect a conclusion] LEC2 mice had 2 and 4 s windows, pooled with 1.5 and 3 s as hard and easy** (`_event`). This is disclosed in cell 20, but no variant without them is shown.

12. **[does not affect a conclusion] Claims file: I found no misreading that changes a test.** It misses one inconsistency in the paper. Several Table 2 effect sizes do not fit the printed df. Mouse hit RT (F 9.29, 0.38) fits 15 error df, not 13. Human hit rate (F 23.07, 0.31) fits 51, not 53.

**Helper checks on synthetic data, all passed**
- `anova` equals regression for types III and II on unbalanced groups, with a false positive rate near 5%.
- `paired` matches scipy.
- `power` finds the right frequency and time.
- The band rows are those nearest the band edges.
- `zrates`, `ratios`, `hurst` and `cpt_trials` behave as described.
- Joining 3 s mouse epochs leaks little into the delta windows: about 3% of peak power in the baseline and almost none in the tf-ROI.

No chance level other than 50% applies, and the notebook uses it. There is no training and test split, so no leakage of that kind.

## C. What I could not check

- **The deposited Matlab code.** Printing the relevant lines would settle problems 1, 3, 4 and 6:
  - the baseline lines of `Step2_Process_UH2.m` and `Step3_Aggregate_UH2_*.m`
  - the rejection line of `UH3_PST_C2.m`
  - the bias formula in `Step3b_UH2_5CCPT_BEH.m`
  - the breakpoint rule in `UH2_PRBP_LEC1234.m`
- **Human PLT sample.** A table of delta and punishment theta with late feedback kept (on a longer epoch) and with the 50/50 block included would show whether n becomes 18 and 32.
- **The ICA and channel cleaning on real data.** I did not test `ica`, `blinks`, `interpolator` or `bad_channels`. Before and after traces, and the removed component maps for the 6 subjects with |r| below 0.5 and for sub-026 (39 channels interpolated), would allow it. The outcomes do not depend on the blink rule in the variants shown.
- **Order of the mouse PRBT rewards.** First and last five are taken in file order. A printed check that the timestamps increase would confirm it.
- **Mouse hits-only theta.** The t test under E3 (b), E4 (a) and E5 (b) for the 9 mice with at least 30 hits of each kind is missing.
- **The paper's 11 mice (8 M, 3 F).** All eight males would have to be included, and one has only 3 epochs in three of the four conditions. The 30-epoch rule therefore cannot give that sample from these files, and I could not find what rule did.
