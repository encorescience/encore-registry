# Verifier report, round 2: doi:10.1101/2024.10.28.620563, EBRAINS 6B00-3N8 v1

I counted 53 claims and 53 outcomes in the claims file and the attempt record: 27 reproduced, 11 partially reproduced, 11 not reproduced and 4 blocked. The README table and counts match. Cell indices count from 0 over all cells: B = `behavior.ipynb`, L = `lfp.ipynb`, I = `imaging.ipynb`, C = `checks.ipynb`.

## 1. Outcomes and assumptions

I agree with 52 outcomes and disagree with one.

**Disagree: figs8a-hm4di-relative-rate.** The record says reproduced; I would say partially_reproduced (I89).
- The claim is one of absence. It holds only for the main reading under the claim's own seed (minus against neutral, p = 0.118).
- By session with session normalization, 12 of the 16 readings give a significant difference over all hM4Di sessions: all four with the SD over rest and the 3-s cue (minus, p = 0.025 to 0.032), and all eight with the response window (plus, p = 0.003 to 0.017).
- All four other seeds and the first 30 trees also do (p = 0.010 to 0.025), as does the mouse-mean normalization (p = 0.022).
- The conclusion names the seeds and the normalization, but not the span and window readings.

**Agree, with reservations**

| Claim | Reservation |
|---|---|
| fig4e-activity-ratio | One printed row meets the full criterion and is not reported (section 2, item 1). |
| fig4e-reactivation-rate | At the limit (p = 0.057). Two of four other seeds, 5 of 8 per-rest readings, 5 s around running and half pitch are below 0.05 (I65). |
| fig5a-learning-peak | Absent under three of four other seeds, the first 30 trees and the deposited units, but present in 10 of 16 readings and all six phase assignments (I80). |
| fig5d-fidelity | Three of four other seeds would make it partial. The record says so. |
| fig5f-reactivation-generalization | Meets the partial criterion, but depends on division by F0, two mice, all cells and events as the unit. All are stated. |
| fig3f-single-cells | Meets the criterion, but the share equals chance (0.305 against 0.299, I46). The criterion ignores the "stable in hM4Di" half, which is not found. |
| figs2-no-epileptiform | The test could hardly fail. Even the four sessions reaching 1000 µV are clipped at exactly that value, so only an offset of the median could exceed it (L31). |
| figs1i-spindle-rate-higher | Rests on rule (b), whose events are no more frequent than in matched noise (L8). |
| figs1d-saline-like-naive | p = 0.060 and 0.061. The deposited d' column gives 0.044 over session pairs under the same reading (B33), which is not mentioned. |

**Assumptions**
- Every outcome with `assumed: true` states its assumption, and I find each reasonable.
- figs8b-participation-cue-stage should also carry `assumed: true`. With participation as the authors' notebook measures it, the mRuby3 phase effect has p = 0.146 and the outcome would be partial (I95).
- Division by F0 is supported by one session of one control mouse (C6), and was adopted after round 1.

**Claims file.** I found no misreading of the paper that changes an outcome. Two criteria are weak tests, as noted above: fig3f and figs2.

## 2. Sentences the outputs do not support

**These bear on a conclusion**

1. **I59**, and the record's fig4e-activity-ratio notes: "no rise in hM4Di mice is seen. The other choices for rest do not change this."
   - The I58 row "as the authors' notebook" (run 9, negative baselines kept, 5 s around running) gives cell means of -0.20 in mRuby3 and +0.42 in hM4Di, with p printed as 0.
   - That row meets the claim's test and both signs, though it uses run 9 alone where the criterion uses runs 9 and 10. Neither text mentions it.
   - Both medians are negative and the session test has p = 0.88, so I keep partially_reproduced.
2. **L32**: "In the worst channels (KKL190 and KKL191, day 4) about a quarter of the samples lie at a limit." **L33** ("for up to about a quarter of the samples") and finding 23 repeat it.
   - L31 shows 83.9% at the limit in KKL197 day 8 channel 4, and 57.4% and 17.2% in KKL197 day 3 channels 5 and 6.
   - Channel 5 of KKL197 day 3 is the main-reading visPOR channel for that session.
3. **Record, response on figs8a-hm4di-relative-rate**: "With the traces divided by F0 the comparison ... has p = 0.118 ... (0.031 before)."
   - The "deposited units" row of I89 gives p = 0.105 without that division, so division by F0 does not explain the change.
   - The resting frames also changed between rounds (pitch 0.06 to 0.25 cm) and are the likelier cause.
4. **L9**: "Rule (a) fits the paper's ripples."
   - L8 marks rule (a) ripple durations (59 and 52 ms) as off the paper's 50 ms axis, while rule (b) durations are on it.
   - The record's deviations say this; the notebook text does not.

**Smaller errors**

5. **C10**: "within 0.0005." C9 prints 0.0009. Finding 24 corrects this, but the notebook does not.
6. **L24**: "about 10 spindles per session." L6 gives medians of 8 to 21, and about 20 in mRuby3 mice.
7. **I44** and the record: "Every source of d' gives p of 0.545 or more." I43 prints 0.5443.
8. **I108** and the record: "So the data do not separate the groups on this measure." Seed +4000 gives Kruskal-Wallis p = 0.022 (I107). The paper's order under the authors' measure also appears in only one of the four other seeds.
9. **I66** and the record list the readings below 0.05 but omit half pitch (p = 0.045, I65).
10. **I111** and the record: the Results' own version is given as p = 0.051. With the SD over rest it is 0.006, with mRuby3 above CNO (I110), which would be partial.
11. **Record, deconvolution deviation (repeated under many claims)**: "returns the deposited traces of two other sessions exactly." It omits the third session checked, KKL442, with median r = 0.918 (I3).

**Stated but not printed in any output**
- I2: KKL442's traces "fit a shorter decay time", and that exactly two runs have too few frames.
- B28: the imaging files list the injection "as given after training".
- I105: the first-round p of 0.107.
- README: the comparisons with statsmodels and with synthetic ripples.

**README.** "The effect of the manipulation on learning ... [is] found" is fair for the learning curves. It should add that the next-day effect of CNO (fig1e-hm4di-cno-decrease) was not reproduced. The other README sentences, the outcome tables and the remaining conclusions agree with the outputs.

**My round-1 reasons.** They are stated in my words. The only changes are added "Problem N:" labels and moved qualifiers such as "On an assumption". My remark on frame-level leakage is not quoted, though the response to fig4b-classifier-accuracy answers it.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. LFP event rule | Resolved in method. Weak spindle evidence remains and is stated. |
| 2. Seizure check and clipping | Resolved, except for the wrong extent (item 2 above). |
| 3. Cell matching | Resolved. Chance levels are printed. |
| 4. Activity ratio | Partly resolved. The authors'-notebook row is unreported. |
| 5. Similarity scale | Partly resolved. Fig. 5E is explained by F0; Figs. 5D and 5F are still off the axis, as stated. |
| 6. Running speed | Resolved. Half and double pitch and 5 s are shown. |
| 7. Dropped mice | Resolved. |
| 8. Phase assignment | Cannot be resolved from the data. Disclosed. |
| 9. Sparse hM4Di phases | Cannot be resolved from the data. Disclosed. |
| 10. LFP channel | Resolved. |
| 11. Forest size | Resolved by the first-30-trees rows. |
| 12. Deconvolution | Resolved in the notebook. The record omits KKL442. |
| 13. Mouse identity | Resolved. Raised as a question in finding 25. |
| 14. KKL415 hit rates | Resolved. |
| 15. figs1h half tested | Resolved. |

My nine requests in section C of round 1 were all answered. The dataset holds no event detection code, so the authors' rule stays unknown.

**What remains that bears on a conclusion**
1. The outcome of figs8a-hm4di-relative-rate, and the stated cause of its change.
2. The unreported authors'-notebook row for fig4e-activity-ratio.
3. The extent of LFP clipping. No LFP outcome lists clipping as a deviation, and no variant leaves out heavily clipped sessions. The spindle claims and fig2f use KKL197 day 3, with 57% of its visPOR samples at the limit. KKL196 day 2, only 1.6 minutes long (L3), also counts as a full session without comment.
4. The missing `assumed: true` on figs8b-participation-cue-stage.

## 4. Critical findings

Three findings are rated `critical`. None gives `versions` or `fixed_in`, so there is nothing to check between versions.

**Finding 1, LFP runs 09 and 10 duplicated** (`finding-lfp-run-duplicated`, L4)
- **Shown:** yes, in substance. All 39 sessions match over one whole CA1 channel and over five 20 s stretches of all eight channels.
- **Not shown:** equal file size "in all 39 sessions". L4 prints sizes for KKL190 day 1 only.
- **Rating:** `critical` is right. It is one recording deposited as two.

**Finding 2, d' column of KKL421 shifted** (`finding-dprime-inconsistent`, B5)
- **Shown:** yes. Nine rows equal the d' of the next row's rates, and the tenth has no match. The rows of IS25 and IS26 are also shown. Agreement of the rates with the licks is in B4, not in the named cell.
- **Rating:** I would give `minor`. The hit and false alarm rates in the same rows expose the error (day 9 has d' = 1.07 with more false alarms than hits), and d' can be recomputed from them. No outcome changes with the deposited column.

**Finding 3, KKL415 hit rates** (`finding-kkl415-hit-rate`, B7)
- **Shown:** yes, all quoted values match. Day 5 also disagrees (0.39 against 0.26). Day 6 rests on one deposited training run, so it is weaker evidence alone. Day 4 cannot be explained by its missing run.
- **Rating:** `critical` is right. The rates look plausible, and only the imaging files' lick signal shows which column is wrong. Taken as given, they make a non-learning mouse appear to improve (late d' of 0.75, B12).
