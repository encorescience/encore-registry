# Verification report, round 1: Pagan et al. 2025 on DANDI:001550 v0.261214.1353

I did not download the dataset or re-run the notebook. Checks marked **[my check]** were run on the paper's own GitHub files at the pinned commits, using the notebook's helper functions. `docs/protocol.md` and `docs/archives/` were not in my materials.

## A. Outcomes

The claims file has 23 claims. My outcomes are 17 reproduced, 3 partially reproduced, 2 not reproduced and 1 blocked.

| Claim | Outcome | Reason |
|---|---|---|
| session-link | reproduced | All 15,278 published sessions with valid trials are found, with equal trial counts and fraction correct. In the 20 sampled sessions the lowest agreement is 1.0 per trial and 0.99983 for pulse bins (cell 15). |
| subjects | partially_reproduced | There are 26 male Long Evans rats, but only 91.3% of selected sessions fall in 5.4 to 26.4 months (cell 18). The criterion wants all for reproduced and at least 90% for partial. |
| trials-per-session | reproduced | The mean is 551.8 (reading b) and 493.8 (reading d), against 542 ± 54.2 (cell 20). |
| blocks-per-session | reproduced | The mean is 13.89 blocks over all task sessions and 15.97 switches over selected sessions, against 14.6 ± 1.46 (cell 22). |
| session-duration | reproduced | The medians are 2.50 h and 2.57 h (cell 24). Only about 56% of sessions last 2 to 4 h, so "sessions lasted 2–4 h" holds for the median only. |
| block-min-30 | reproduced | 100.0% of blocks have at least 30 trials counting all trials, and 81.7% counting valid trials (cell 26). The 80% correct part does not decide: 60% of blocks reach it. |
| fig1c-20-rats | reproduced | Exactly 20 rats exceed 120,000 valid trials (cell 28). |
| fig1c-context-selection | reproduced | Both relative weights exceed 0.5 in 20 of 20 rats; the lowest is 0.724 (cell 30). |
| ed1e-switch-four-trials | reproduced | At position 4 the weight is 92.2% (to LOC) and 96.3% (to FRQ) of plateau (cell 32). Only 14 of 26 rats individually reach 90% to LOC. |
| ed2g-learning-2-5-months | reproduced | Three of four pairings exceed half of the rats: 0.615, 0.692 and 0.615 (cell 34). See B6. |
| fig4-converging | reproduced | 36 of 36 indices are negative with median -0.425, and this holds in every seed and variant (cell 38). |
| fig4-loc-frq-uncorrelated | reproduced | r = 0.085, p = 0.74. No seed or variant has p below 0.47 (cell 40). The interval is wide (-0.40 to 0.53). |
| ed3g-halfsplit | reproduced | r = 0.599, p = 6.8e-6, inside 0.522 to 0.638. All seeds and penalty 200 (0.578) agree (cell 42). See B1. |
| ed4-bilateral-fof-impairs | partially_reproduced | Accuracy is lower with p < 0.05 in P116 and P131. It is not lower in P124 (+0.025, p = 0.17 for full trial), under either epoch reading (cell 44). |
| neural-link | not_reproduced | Under the criterion's contiguous-run rule, 67.8% of cells match one session, over 177 sessions (cell 46). The rule causes this, not the data; see B3. |
| units-per-rat | reproduced | All seven per-rat counts and regions match (cell 49). |
| fig3h-neural-uncorrelated | reproduced | r = -0.18, p = 0.70 (cell 51). With n = 7 this is weak evidence of absence (interval -0.82 to 0.66). |
| fig5d-behaviour-neural | reproduced | r = -0.741, p = 0.0024, within -0.73 ± 0.073 (cell 53). The result is fragile; see B1 and B2. |
| fig1e-choice-axis | reproduced (low confidence) | The kernel reading gives 78.3% and 76.9%, both in tolerance. The TDR reading gives 98.8% and 88.3%, both outside (cell 55). See B5. |
| choice-axes-parallel | not_reproduced | The average angle is 4.73°, against 1.6 ± 0.16. The full-space variant is 29.4° (cell 57). The function matches `ExtDataFigure5ag.m` line by line. |
| fig1f-irrelevant-encoded | reproduced | Held-out slopes are positive with p < 0.05 for both features in both contexts, in all five seeds (cell 59). See B4. |
| fig5c-engineered-rnn | partially_reproduced | In the code's base network, location gives r = -0.916 and frequency gives r = 0.112, p = 0.55 (cell 61). See B7. |
| fig3a-trained-rnn-svm | blocked (data_missing) | The claim concerns 1,000 trained networks and the repository holds three. See B8. |

**Archive check for blocked and "elsewhere" claims.** The API lists 16,116 NWB assets, all behavioural sessions of the 11 protocols. No path contains "ephys" and there is no RNN file. Cell 7 finds units, electrodes or an ElectricalSeries in none of them. The dandiset therefore cannot test any part of fig3a.

## B. Problems

1. **[affects a conclusion]** `rat_kernels`, cells 42 and 53. The Methods say "ridge regression" with a cross-validated regulariser. The main fit uses the code's smoothness penalty, as the claims file directs. The plain ridge is fitted, but shown only for the two Figure 4 claims, not for ed3g or fig5d, where it changes the outcome.
   - **fig5d [my check]:** plain ridge gives r = -0.59 with cross-validated weights and about -0.62 at fixed weights from 0.001 to 10, with p from 0.017 to 0.028. That is partially reproduced. Frequency alone falls to about -0.2 to -0.28. The code's penalty of 200 gives -0.73 on the same trials.
   - **ed3g [my check]:** plain ridge gives r = 0.643 to 0.659 over 24 rats. That is just above the tolerance, so partially reproduced. Penalty 200 gives 0.584.

2. **[affects a conclusion]** Cell 53. The fig5d outcome depends on the fold seed. Seed + 2000 gives r = -0.567, p = 0.034, which is partially reproduced; the other four seeds are in tolerance. Frequency alone ranges from -0.82 to +0.18. The cause is the three-value penalty grid, whose choice changes between seeds in 22 of 26 rats (cell 36). The conclusion should state this.

3. **[affects a conclusion]** Claims file, neural-link; `match_cells`. The contiguous-run rule has no source in the paper, and it fails because 1,073 cells skip valid trials (median 9).
   - Matching by centre-poke time links 97.7% of cells to one session (194 sessions). With TaskSwitch4repeat added it links 100% (197 sessions). Context, strengths and choice agree on every trial.
   - "Not reproduced" should be reported as a failure of the rule, not of the link.
   - fig5d matches by rat only, so it is unaffected.

4. **[does not affect a conclusion]** `heldout_separation`, cell 59. The claim is about FOF, but the test pools 163 sessions that include the mPFC rats P101 and P102. P055 is absent from the array file, and this is not stated.
   - **FOF only [my check]:** 118 sessions, three seeds. Three of the four tests stay at p < 0.0001. Location in LOC gives p = 0.002, 0.018 and 0.069.
   - **FOF without P100 [my check]:** location in LOC is not significant (p = 0.08 to 0.49). The result rests largely on one rat.
   - The test and its decision rule are the author's own, and the notebook says so.

5. **[affects a conclusion]** Cell 54. The notebook says the paper does not say what the percentages are of. The paper attributes the 81.3% subspace to "model-based TDR analysis", and that reading is outside tolerance. The 98.8% is a share of an already rank-3 fit, so it is not a clean test either. The outcome depends on accepting the kernel reading, and the claims file gives no criterion to decide it.

6. **[does not affect a conclusion]** Claims file, ed2g; cell 34. The paper's code averages the index over about 14 sessions before comparing it with 0.7. The criterion takes the first single session, which one noisy session can trigger.
   - **[my check]** With smoothing, the median rises from 2.0 to 3.6 months from the first session, and from 1.8 to 3.4 from the first TaskSwitch session. The fractions in range are 0.654 and 0.577, so the claim still holds.

7. **[affects a conclusion]** `network_indices`, cell 61.
   - The paper does not say whether Figure 5c pools features. The notebook tests each separately and never pools. **[my check]** One 30-network set pooled over features gives r = -0.55, p = 5e-6. That is negative and significant, though not "tight".
   - `pulse_response` starts from the original network's fixed point. The code re-selects it with the engineered read-out. **[my check]** This shifts single neural indices by up to 1.35, but r stays at -0.95 (location) and 0.29 (frequency), so the outcome holds.
   - The decision rule is the author's own, and the notebook says so.

8. **[does not affect a conclusion]** Cells 62 and 63. "Shown not to fit" is argued only for all 1,000 networks. The notebook's own figure (9 ms per batch, 120,000 batches) is about 18 minutes of forward passes per network. A smaller sample could have tested the direction of the claim. The three public networks do not settle it: SVM is the largest share in only 3 of 6 network-feature pairs.

9. **[does not affect a conclusion]** `RIDGE_LAMBDAS`, cell 38. All 36 plain-ridge choices sit at the top of the grid (0.01). **[my check]** The cross-validated optimum in the seven recorded rats is 1 to 10. The kernels barely change, and the full-stimulus slopes of the four Figure 4 rats among them stay negative.

10. **[does not affect a conclusion]** Cell 44. `read_session` loads the epochs' `stimulation_on` and `power_in_mW`, but neither is printed or used. The legend specifies 25 mW. Epochs with the laser off or at another power would be counted as silencing, which could matter for P124.

11. **[does not affect a conclusion]** Cell 51. The Methods say differential pulse responses had only positive or zero slope indices. The port gives -0.221 for P049 location, plus -0.045 and -0.007. The notebook does not mention this.

12. **[does not affect a conclusion]** Cell 53. The 14-point correlation treats two features of one rat as independent, as the paper does. Its p value is therefore optimistic.

13. **[does not affect a conclusion]** Claims file header. It says 16,115 sessions, which is the count of version 0.260916.0811. The pinned version has 16,116.

**No fault found in:**
- `logit_newton`, `smoothness_penalty`, `slope_index`, `relative_weights`, `position_in_block`, `pulse_counts` and `epoch_types`, all tested on synthetic inputs.
- `neural_slopes`, `context_axis_angles`, `engineer` and `components`, read against the MATLAB code.
- Units and cross-validation leakage.

The paper states no chance level for a selection that would need comparing.

## C. What I could not check

1. **Optogenetic epochs.** I could not tell whether every epoch had the laser on at 25 mW. Counts of epochs by `stimulation_on` and power, per rat, and accuracy restricted to 25 mW would settle it.
2. **Which three rats the paper used for ed4.** The paper does not name them in its text. Extended Data Figure 3 colours the optogenetic rats' labels, which the text file does not show.
3. **Plain ridge on the dandiset's own trials.** My check used the paper's tables, which session-link shows to be equivalent. Plain-ridge rows in cells 42 and 53, on a grid reaching at least 10, would settle B1.
4. **The 1.6° angle.** Neither the code's reading nor the full-space reading gives it. Per-rat angles from the panels of Extended Data Figure 5a–g, set beside cell 57, would show whether the published kernels differ from those in the figure.
5. **The test of each angle against 0.** This is the "6 of 7 rats" part of choice-axes-parallel. It needs per-neuron refits on shuffled labels and was not run.
6. **First-half pulses for the neural index.** The paper says the neural measure in Figure 5d uses pulses from the first half of the stimulus. The notebook takes the published kernels as given and does not confirm this.
