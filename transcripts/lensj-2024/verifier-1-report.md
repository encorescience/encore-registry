# Verifier report, round 1: doi:10.1101/2024.10.28.620563, EBRAINS 6B00-3N8 v1

The claims file has 53 claims. My outcomes are 26 reproduced, 11 partially_reproduced, 12 not_reproduced and 4 blocked. Cell indices count from 0 over all cells: B = `behavior.ipynb`, L = `lfp.ipynb`, I = `imaging.ipynb`.

## A. Outcomes

### Behaviour

| Claim | Outcome | Reason |
|---|---|---|
| fig1c-group-difference | reproduced | B12: group p = 0.00001 and interaction p < 0.00001. Mean d' over the last two sessions is 2.23 against 0.06. |
| fig1c-mruby3-learn | reproduced | B14: best-session hit rate is 95.1%, and d' goes from -0.02 to 2.01. Session 10 has only 2 mice, but d' rises to the last session in 7 of 7. Reading (a) stays at 86.6% or below. |
| fig1c-hm4di-no-improvement | reproduced | B16: session p = 0.23 (factor) and 0.12 (number), slope 0.015 per session. |
| fig1d-hit-fa-rates | reproduced | B20: mRuby3 hits 0.53 to 0.81 and false alarms 0.52 to 0.19. The late hM4Di gap is 0.02 against 0.62. |
| fig1e-hm4di-cno-decrease | not_reproduced | B22: p = 0.12 and 0.08, and both signs are reversed (after saline -0.04, after CNO +0.08). |
| fig1e-mruby3-no-cno-effect | reproduced | B24: p = 0.99 and 0.93. |
| figs1d-saline-like-naive | reproduced, on an assumption | B26: reading (a) gives p = 0.060 and 0.061, reading (b) 0.013 and 0.006. The legend's "training day 1-3" favours (a). The margin is thin, and the hM4Di change after saline is negative. |
| figs1c-within-session | not_reproduced, low confidence | B28: gains in 4 of 12 run-to-run changes and 0 of 3 run 1 to 3 changes, from only 2 mice (problem 7). |
| figs1e-extended-training | blocked, data_missing | No mouse has more than 10 sessions in the spreadsheet or the file list. |
| figs1f-unilateral | blocked, data_missing | The 13 recorded mice are described as bilateral in their file headers, and the descriptor lists no unilateral mouse. |
| figs1g-two-labs | partially_reproduced | B18: holds at BIDMC (p = 0.76 and 0.21). Oslo rises with session as a number (p = 0.0036, slope +0.057). As a factor Oslo gives 0.059, but 0.0065 and 0.023 once KKL415 is corrected or dropped. |
| figs1h-licks-and-weight | blocked, data_missing | Body weight is not deposited. The lick half was testable and shows no difference (B30: p = 0.96 and 0.45, 2 against 4 mice). |

### LFP

| Claim | Outcome | Reason |
|---|---|---|
| fig2c-psd-coherence | reproduced | L8: no frequency bin and no mean is below p = 0.05 in any of 12 variants. The lowest is p = 0.081, for mean coherence. |
| fig2d-event-rates-saline-cno | reproduced | L10: all eight tests have p of at least 0.10. |
| figs1i-spindle-rate-higher | reproduced, on an assumption | L12: rule (b) gives hM4Di higher (0.087 against 0.057, p = 0.0225). Rule (a) gives a significant opposite result (p = 0.0071). The paper's axes favour (b) for spindles (problem 1). |
| figs1i-other-event-measures | partially_reproduced | L14: SWR rate does not differ. SWR duration depends on the channel (p = 0.036 or 0.49). Spindle duration differs in every variant (p of 0.0084 or less). |
| fig2e-joint-occurrence | reproduced, on an assumption | L16: ripples (a) with spindles (b) give p = 0.11 to 0.75, and rule (b) for both gives no difference. Rule (a) for both gives p = 0.003 to 0.040. |
| fig2f-crosscorrelation | partially_reproduced, on an assumption | L18: with spindles by rule (b), only mRuby3 is significant (p = 0.006 to 0.018). Rule (a) on the largest-power channel is significant in no group. |
| figs2-no-epileptiform | reproduced, weak evidence | L20: no excursion over 1000 µV longer than 10 ms. All 39 sessions exceed 200 µV, against the paper (problem 2). |

### Cue responses

| Claim | Outcome | Reason |
|---|---|---|
| cell-count | partially_reproduced | I15: the mean of 613 is within 529 to 647. The total of 31,882 is outside, with 52 sessions against about 73 implied. |
| figs4b-responsive-fraction-groups | reproduced | I18: uncorrected p = 0.76, 0.16 and 0.21. |
| figs4b-responsive-fraction-stable | reproduced | I20: every p is at least 0.16. |
| fig3c-mruby3-plus-bias | reproduced | I22, main phase assignment: p = 0.008, 0.001, 0.004 and 0.001, naive not significant. Two of the six assignments miss plus against minus in learning (0.052 and 0.075). |
| fig3c-hm4di-no-bias | reproduced | I24: every p is at least 0.28, and the plus share goes from 0.308 to 0.312. |
| figs4d-bias-whole-population | reproduced, on an assumption | I26, main assignment: p = 0.022, 0.007, 0.037 and 0.020, with no hM4Di difference. It fails in four of the other five assignments. |
| figs4e-bias-before-lick | partially_reproduced | I28: the trend is present, but late plus against neutral is significant (p = 0.032). |
| figs5a-shift-each-mouse | partially_reproduced | I30: rises in all four mRuby3 mice. KKL109 and KKL404 rise more (0.067 and 0.072) than the smallest mRuby3 rise (0.041). Reading (b) agrees. |
| fig3e-mruby3-bias-performance | partially_reproduced | I32: positive slope, p < 0.0001. R² is 0.69 to 0.71, outside 0.526 to 0.643. |
| fig3e-hm4di-no-relation | reproduced | I34: p = 0.545, R² = 0.022. |
| fig3f-single-cells | reproduced, on an assumption, weak | I36: share becoming plus is 0.39 against 0.11, or 0.25 against 0.09 over all pairs (problem 3). |

### Classifier and reactivations

| Claim | Outcome | Reason |
|---|---|---|
| fig4b-classifier-accuracy | reproduced | I38: accuracy 98.84%, false positives 0.012% and 0.005%. |
| fig4b-shuffled | partially_reproduced | I40: 35.9% over all frames and 10.4% over cue frames, both above 5.5%. The test holds. |
| figs6a-random-forest-best | not_reproduced | I42: QDA is more accurate (99.39% against 98.84%). Fewer false positives holds against QDA (p = 0.020) but not logistic regression (p = 0.069). One of four extra seeds would give partial. |
| fig4c-pupil | blocked, data_missing | The archive has no pupil or video file, and no pupil object appears in the headers I opened. |
| fig4e-activity-ratio | partially_reproduced, low confidence | I44: over cells p = 1e-11 with mRuby3 lower, but the mRuby3 mean is +0.96. Over sessions p = 0.93 (problem 4). |
| fig4e-reactivation-rate | not_reproduced | I49: p = 0.21 and 0.34 in the main reading. No variant is below 0.05. |
| figs6b-time-resting | reproduced | I51: every p is at least 0.30. |
| figs6d-reactivations-persist | reproduced | I53: every p is at least 0.17, with events in run 10 in 36 of 37 sessions. |
| figs6e-ratio-by-cell-class | not_reproduced | I46: no between-group contrast survives Tukey. Uncorrected, one of eight is below 0.05. |
| fig5a-plus-reactivations | not_reproduced | I55: time p = 0.62, group p = 0.41, and the hM4Di mean is higher. |
| fig5a-minus-reactivations | not_reproduced | I57: group p = 0.58, with no variant below 0.27. |
| fig5a-learning-peak | partially_reproduced, fragile | I59: learning 0.0130 against 0.0070 and 0.0122 (p = 0.73 and 0.99). Only KKL366 peaks in learning (I55). |
| fig5a-hm4di-flat | reproduced, low power | I61: smallest p is 0.22 in the main reading and 0.085 anywhere. |
| figs8a-mruby3-relative-rate | not_reproduced | I63: plus against neutral p = 0.16. Minus is the one that differs (p = 0.002). |
| figs8a-hm4di-relative-rate | partially_reproduced | I65, by session: minus differs over all sessions (p = 0.031), but not within saline (0.089) or CNO (0.112). Nothing differs by mouse. |
| hm4di-rate-saline-cno | reproduced | I67: injection p = 0.27, interaction p = 0.61. Three of 16 readings give an injection effect. |
| figs8b-participation-cue-stage | not_reproduced | I69: no cue effect, but phase p = 0.0038 (mRuby3) and 0.0029 (hM4Di). |
| figs8c-cue-cells-participate-more | reproduced | I71: 0.137 against 0.079 and 0.116 against 0.065, p of about 0.001 or less in all variants. |
| figs8c-participation-groups | reproduced, on an assumption | I73, main reading: group p = 0.38 and 0.13, saline against CNO 0.25 and 0.26. Some other spans and seeds give a saline against CNO difference. |
| figs8d-influential-cells | reproduced | I75: no Tukey-corrected group difference per cue, cue p = 0.11 and 0.86, phase p of at least 0.079. The legend's overall group effect is absent (p = 0.34 and 0.10). |
| fig5d-fidelity | not_reproduced | I77: 0.39, 0.34 and 0.47, so CNO is highest. Kruskal-Wallis p = 0.93. |
| fig5e-stimulus-similarity | not_reproduced | I79: 0.327, 0.398 and 0.322, so saline is highest. mRuby3 against CNO p = 0.37. |
| fig5f-reactivation-generalization | not_reproduced | I81: 0.566, 0.573 and 0.502, so CNO is lowest, the reverse of the claim. |

## B. Problems

1. **[affects a conclusion]** LFP event rule (`lfp.events`, L6 to L18). Rules (a) and (b) give opposite answers for figs1i-spindle-rate-higher and fig2e, and the notebook never argues which fits the paper.
   - The axis labels in the paper text for Figs. 2D and S1I run to 0.3 s⁻¹ for SWRs, 0.15 s⁻¹ for spindles and 600 ms for spindle duration.
   - Rule (a) fits ripples (median rates 0.16 to 0.26). Rule (b) gives 0.55 to 0.93, off the axis.
   - Rule (b) fits spindles (0.05 to 0.09, about 300 ms). Rule (a) gives 0.004 to 0.017, and an mRuby3 mean duration of 672 ms, off the axis.
   - L16 runs this mixed reading without explaining it, and L12 to L18 do not run it for fig2f.
   - The claims file ranks (a) first from `bz_FindRipples.m` and does not mention the axes.
   - Caution: on synthetic 1/f noise, rule (b) gave 0.07 to 0.09 spindles/s of about 280 ms. The rule (b) spindles in the data are hard to tell from filtered noise.

2. **[affects a conclusion]** Seizure check (L20). Channel maxima cluster near 546, 795 and 1027 µV, which suggests amplifier limits. If so, 1000 µV could not be exceeded in most sessions. The paper says nothing passed 200 µV, yet every session does, so the stated conversion may not match the paper's scale. Only the chosen and first channels were checked.

3. **[affects a conclusion]** Cell matching (`imaging.match`, I36) has no chance level.
   - Only 5 of 17 session pairs have an image correlation above 0.3. That cut-off is the notebook's own.
   - Pairs with r of 0.04 to 0.06 still "match" 36 to 141 cells. In my synthetic test, two unrelated fields of 150 cells gave 29 matches.
   - The share becoming plus may only reflect the late plus share of all cells.
   - Among matched cells responsive on both days, the same cue is kept in 9 of 49 (mRuby3) and 16 of 53 (hM4Di), no better than one in three. The "stable in hM4Di" half is not supported.
   - After the image filter, hM4Di is one mouse (KKL415).

4. **[affects a conclusion]** Per-cell activity ratio (`ratios`, I44 and I46). Cells with a baseline at or below zero are dropped (2,275 of 19,355), and small positive baselines remain. In a simulation with no true change, this gave a mean of +0.69 and a median of -0.58, so the sign of the mean is uninformative. The notebook's means (+0.96 and +1.21) are far off the paper's axis (-0.3 to 0.1). Only 33 of 52 sessions enter.

5. **[affects a conclusion]** Similarity measures (I77 to I81) are not on the paper's scale. Fig. 5E's axis ends at 0.20, against 0.32 to 0.40 here. Fig. 5F's ends at 0.15, against 0.50 to 0.57. Fig. 5D's ends at 0.20, against 0.34 to 0.47. The computed quantity probably differs from the authors', so these three failures are weaker evidence against the paper than they look. The notebook does not say so. Event-level p values also treat events within a session as independent. No session-level comparison is significant.

6. **[affects a conclusion]** Running speed (`PITCH`, `running`, I10 to I12). The distance per pulse is an assumption, tuned to three resting fractions from one session of KKL365. It decides which frames count as rest and which sessions are dropped, but no other value was tried. A single pulse peaks at 0.062 cm/s, so slow movement is never removed.

7. **[affects a conclusion]** KKL109 and ING127 are dropped from figs1c and figs1h (B28, B30) without a reason. The descriptor gives one for KKL109 (faulty lick port, scored from the reward valve) and says ING127 has no behavioural data. But both have lick signals in B4, and KKL109's rates agree with the spreadsheet. Including them could move figs1c past one half.

8. **[affects a conclusion]** Phase assignment (I16). All four mice favour days 5 and 6, by -0.06 to -0.36, so giving days 7 and 8 to KKL366 and KKL442 rests on small differences. figs4d and part of fig3c depend on it.

9. **[affects a conclusion]** hM4Di phases are nearly empty (I16). Only KKL415 has all three, and the naive reactivation mean is driven by ING127 (0.058, against 0.004 and 0.026). "No change" results in hM4Di mice have little power.

10. **[does not affect a conclusion]** LFP channel. The descriptor says the authors mostly used channels 1 and 5. That is the notebook's "first" variant, so it should be the main reading, with the source cited.

11. **[does not affect a conclusion]** Forest settings. The extra seeds use 40 trees and the main fit 100, so seed and forest size are confounded. The paper's grid search was replaced by settings from the authors' notebook, which is stated.

12. **[does not affect a conclusion]** Deconvolution. Eleven sessions have all-zero deposited traces and were recomputed with an assumed 0.7 s decay. The check gives r = 1.00 in two mice and 0.92 in KKL442. Eight of the sessions are KKL365. The "no regenerated" rows change no reactivation-rate outcome.

13. **[does not affect a conclusion]** Mouse identity. KKL109 expresses GCaMP6f according to the descriptor, while the paper reports RiboL1-jGCaMP8s. ING127 stops at day 5 and has the largest field-wide peaks, like the mouse excluded in fig. S2C, but its 9 weeks from surgery do not match that mouse's 12. The notebook raises neither point as a sample question. The variants without them do not change the outcomes where shown.

14. **[does not affect a conclusion]** KKL415's deposited hit rates disagree with its licks (B7), yet stay in the main d'. The corrected variants are shown.

15. **[does not affect a conclusion]** figs1h is listed as blocked, although B30 tests half of it.

Helper checks that passed on synthetic data:
- `Mixed` matches statsmodels REML, with type I error of 3 to 5%.
- Tukey's test and the repeated measures F match statsmodels. Dunnett's familywise error is 4%.
- `two_way` has 27 error degrees of freedom, as in the paper.
- `_oasis`, `_series`, `rest_mask`, `_signed_rank` and `reactivations` recover planted signals.
- `match` recovers a known shift (148 of 148 correct).
- `LogisticRegression(alpha=100)` is valid in scikit-learn 1.10 and equals C = 0.01.

On leakage, the frame-by-frame random split puts neighbouring, max-filtered frames in both training and test sets. This is the paper's own method, but it means 98.8% does not measure generalisation across trials.

Claims file: apart from the LFP axes in problem 1, I found no misreading of the paper that changes an outcome.

Archive check: the API lists 366 files, 353 of them NWB, matching the notebook's sessions and runs. I also read the data descriptor and the header of one run 9 file for each of the 13 mice, but no recordings. The repository named in the descriptor (https://github.com/CINPLA/2photon-analysis) returns 404, consistent with the notebook's statement that the code is not public.

## C. What I could not check

1. Whether the spreadsheet holds unilateral or longer-trained mice under another heading. `load_table` labels any sheet without "hM4Di" in its title as mRuby3. Printing the sheet titles and all header cells would settle it.
2. figs1c with all hM4Di mice. Print d' per run for KKL109 and ING127, and the gain counts with and without them.
3. Which event rule the authors used. Print the relevant detection or plotting code from `scripts/`, if any, and add fig2f under the mixed rule.
4. Amplifier limits. Print, per channel, the share of samples at the maximum value, and run the 1000 µV check on all channels with signal.
5. Sensitivity to `PITCH`. Repeat fig4e, fig5a and figs6b with the pitch halved and doubled.
6. Chance level for fig3f. Print the share becoming plus with matched identities shuffled, and the match count between different mice.
7. Why the correlations exceed the paper's axes. Print the authors' correlation code beside `corr`, and the notebook's values for one session the authors also print.
8. How the authors' settings and readings were taken from `scripts/`. I did not open those notebooks. Quoting the cells used would let a reader check the "authors' notebook" choices in `imaging.py`.
9. Trial-level leakage. Print accuracy with whole trials held out.
