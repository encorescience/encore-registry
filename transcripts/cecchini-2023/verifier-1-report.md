I checked the files supplied, the paper's figures, the public MATLAB code and the EBRAINS file list. I also ran the helper functions on synthetic inputs and made new model simulations from the public stimulus lists. I did not download the dataset or re-run the notebooks. `docs/protocol.md` and `docs/archives/` were not in my materials.

## A. Outcomes

There are 38 claims: 32 reproduced, 3 partially reproduced, 1 not reproduced, 2 blocked.

Reading codes (hard episodes / error episodes):
- **aa:** removed first / counted as not optimal
- **ab (adopted):** removed first / left out
- **ba:** kept in place / counted as not optimal
- **bb:** kept in place / left out

"b", "m", "f" and "p" are cells of `behaviour`, `model`, `fits` and `all-participants`.

| Claim | Outcome | Reason |
|---|---|---|
| learned-nh0 | reproduced | 25 or 26 of 28 in all four readings (b15); the tolerance is 26 ± 2.6. |
| learned-nh12 | reproduced | 22 under ab and bb, 20 under aa and ba (b17); all are within 2.2. The six non-learners under ab match those in Supplementary Figure 2. |
| figs2-nested-learning | reproduced | 2 learned nothing and 4 learned nH 0 only, under ab and bb (b19). Counting error episodes as not optimal gives 3 and 5, outside tolerance. |
| fig2a-learning-times | reproduced | [7, 11, 2] against (7, 12, 3) for nH 1 and 2 episodes (b21). It fails the margin of 2 if nH 0 episodes count. |
| fig2b-visual-discrimination | reproduced | 68.9 to 71.8% against 71 ± 7.1% (b23). Chance is 50%. |
| fig2c-performance-difficulty | reproduced | Positive slope and lowest performance at dS 0.01 in every reading (b25). With recomputed PF, F(1,108) = 59.7 (paper: 59). |
| fig2d-rt-difficulty | reproduced | The slope is negative everywhere. The random-intercept model gives F = 160.1, p = 7.7e-25 (paper: 160, 1e-25) (b27). |
| fig2e-optimal-choice-trial | reproduced | Holds in 24 of 24 readings; t = -16.96 and 7.00 (paper: -16.9 and 6.97) (b29, b33). |
| fig2e-optimal-choice-horizon | reproduced | Negative in both groups in 48 of 48 rows (b35). |
| fig2e-optimal-choice-time | reproduced | Holds in all 8 within-horizon readings, the numbering the claims file favours. It fails in 10 of the 16 others, where the group difference is lost (b37). |
| fig2e-optimal-choice-ds | reproduced | Holds in 24 of 24 readings (b39). |
| fig2e-groups-differ | reproduced | L1 has t = -4.92 (paper: -4.90) with the last trial coded 1, the coding Table 2 supports. It mostly disappears with coding 0 (p = 0.4 adopted) (b29, b41). |
| fig2f-rt-trial | reproduced | t = -7.04 and 11.89, exactly as printed. The learners' part holds in all 12 readings, the non-learners' in 8 (b29, b43). |
| rt-longer-with-consequence | reproduced | Longer by 183 ms (26 of 28 participants) or 156 ms (23 of 28) (b45). |
| fig2f-rt-horizon | reproduced | t = -8.36 and 9.48 as printed, learners' slope +0.071, with coding 1. The adopted reading is only partial with coding 0 (b47). |
| fig2f-rt-ds | reproduced | Holds in 12 of 12 readings (b49). |
| fig2f-rt-time | reproduced | Learners p = 0.0008, non-learners p = 0.2. Four session or block numberings fail (b51). |
| fig2f-groups-differ | reproduced | p = 9e-12 with coding 1; p = 0.2 with coding 0 (b53). t is -6.84, not the printed -8.42 (see B1). |
| figs1a-size-before-learning | reproduced | Size is largest in 5 of 5 conditions in all 16 combinations (b55). The margin for nH 1, trial 1 is only 0.41 against 0.38 under ab, session learning time, longest run. |
| figs1b-nonlearners-order | blocked (metadata_insufficient) | The side shown first is unknown for P1 (subj_069), and P1 alone decides one of the two assignments (b6, b57). See B4. |
| figs1-nonlearners-choose-larger | reproduced | 4 of 6 at both 75% and 90% (b59). |
| questionnaire-strategies | blocked (data_missing) | The archive lists 28 `.mat` files, a licence, a descriptor and `participants.tsv`. That table holds only id, gender and age range (b11). |
| figs3a-nh0-order | reproduced (weak) | Holds in 3 of 4 readings, by the tie-break on means in ab and bb. It fails in aa (2.00 against 2.06). All p are at least 0.26 (b61). |
| figs3b-nh1-faster-after-nh2 | reproduced | Medians 53 and 7 (paper: about 53 and 7); the direction holds in all four readings (b64). |
| figs3c-nh2-faster-after-nh1 | reproduced | Medians 74 and 18 (paper: about 74 and 19); the direction holds in all four readings (b65). |
| fig3-sample-participants | reproduced | Block orders match Figure 3D, and the pattern holds in all four readings (b67). |
| fig3c-negative-rts | reproduced | 26.1, 6.0 and 3.1% of trials are negative (b69). Participant 1's share comes almost entirely from floored nH 1 blocks (see B5). |
| table1-learning-times | reproduced | 8, 15 and not learned, under exactly one of eight readings (ab, episode number) (b71). |
| fig9b-initial-bias | reproduced | All six values match when error episodes are skipped (b73). |
| fig5b-initial-condition | reproduced | 77 to 79% of trajectories end at 0 over five seeds (m5). |
| fig7a-rt-tau-threshold | reproduced | Mean and SD rise in 4 of 4 series with the code's scaling, over five seeds. With stimuli "as shown", SD rises in 3 of 4 (m7). |
| figs4-rt-noise | reproduced | The range over sigma is 111 and 115 ms, against at least 315 ms for tau and Delta (m9). RT still falls by 20 to 29%. |
| fig7b-learning-time-parameters | reproduced | Falls with k at 5 of 5 uncertainties and rises with uncertainty. This uses the author's own definition of "falls" (see B6) (m11). |
| fig8-example-simulation | reproduced | 81% of runs learn, median episode 17, central 95% 7 to 24, lowest PF at dS 0.01. All six readings hold (m13). |
| table1-model-parameters | not_reproduced | 1 to 3 of 9 values match in 64 readings. Participant 1 always has the highest k, but at least five matches are needed (f7). See B2 and B3. |
| fig9d-fit-quality | partially_reproduced | 6 to 8 of 9 values match. Participant 2's initial performance (0.62) never does (0.782 adopted) (f9). |
| fig10-fit-all-participants | partially_reproduced | First block: 2 of 3 medians, with PFi 0.852 against a limit of 0.864. The second block gives 3 of 3, but only by 0.002 and under one seed (p7). |
| figs5-parameter-recovery | partially_reproduced | Joint refit: tau 0.912 passes, beta 0.869 fails, k 0.792 fails (Spearman 0.838 passes) (f11). All three pass only if tau and beta are each refitted with the other known. |

## B. Problems

1. **[does not affect a conclusion] The claims file misreads the scale of the RT model (`fig2f-*`, MIXED MODELS).**
   - It says RT is in seconds and dS is divided by 0.2. Table 2 instead fits RT, E and dS all standardised.
   - Multiplying b29's coefficients by 1/SD(RT) ≈ 1.92, SD(dS) = 0.0686 and SD(E) gives every printed slope to rounding. Examples are TE -0.582, dS -0.238, E -0.048 and TE:nH:L1 -0.513.
   - Evaluated at mean E and dS, L1 becomes -1.44 (paper: -1.45). This explains the t mismatch, which b30 prints without comment.
   - The slope tests do not change. The L1 test with coding 0 could.

2. **[affects a conclusion] One reading of the stimulus scaling was not run in the fits (`fits.fit`, `model.rt_grid`, `recover_rt`, `recover_k`).**
   - The MATLAB code ties the two parameters together: beta = 0.055 - 2.5 alpha. The claims file lists this scaling. The fits call their scaling "as in the linked code" but hold alpha at -0.018 while beta varies.
   - With alpha fixed, 83 to 100% of trials have no decision when beta is below 0.03 (f11), yet Supplementary Figure 5b shows near-perfect recovery down to 0.0075.
   - I simulated the tied version with two seeds. Undecided trials fell to 0 to 1%. Joint recovery was tau 0.997 to 0.999, with beta 0.96 for stimuli as shown and 0.84 when centred.
   - Recovery of k did not improve: about 0.78 centred, at most 0.21 as shown. No joint setup I ran passed all three, so "partial" stands for figs5.
   - The table1, fig9d and fig10 fits were never run this way, so those outcomes are provisional.

3. **[affects a conclusion] Step 1 of the fit is unstable (`rt_grid`, `runs=1`).** One 100-trial simulation per grid point follows the paper, but participant 1's tau moves between 39 and 67 across seeds (f7). Matches range from 1 to 3 of 9, always below five.

4. **[does not affect a conclusion] The block on figs1b is only partly due to metadata.**
   - Under the longest-run assignment, which the claims file prefers, all five other non-learners already exceed zero. That reading fails whatever P1 did.
   - Only the one-feature variant depends on P1.
   - "Above zero" hardly discriminates under longest run, so methods_underspecified applies as well.

5. **[does not affect a conclusion] The floored RTs are not followed through (b8, b9, p7).**
   - Table 2's t values are matched using all blocks, so the paper's statistics very likely included these RTs. Figure 3C shows none for participant 1 in nH 1.
   - Subjects 83, 88, 90 and 92 have floored nH 0 blocks and RT fits of 0.651, 0.590, 0.717 and 0.822. The first three are below Figure 10's lowest point of about 0.82.
   - The notebook does not make this link or re-run fig10 without them.

6. **[does not affect a conclusion] "Falls with k" is the author's own definition (m10, m11).** It is stated as an assumption. The strict form holds at 4 of 5 uncertainties, with two upward steps of at most 0.7 episodes, which is within sampling error. That it was fixed beforehand cannot be checked.

7. **[does not affect a conclusion] Block learning times differ from Supplementary Figure 2, and this is not reported (b13, b17).**
   - Only the list of non-learners is compared. Under ab, P3's two nH 1 blocks are swapped (figure: 2, then not learned; notebook: not learned, then 2).
   - P2, P7, P8, P11, P12, P18, P21 and P28 also differ in at least one block.
   - The set of learners agrees. Moving P3 to the fast group would keep fig2a within its margin.

8. **[does not affect a conclusion] Learning time is one higher than the criterion says (b21, b61, b63).** The criterion counts episodes before the learning point; the code adds 1. Without it, 115 drops to 114 and the slow count under ab becomes 1, still within 2.

9. **[does not affect a conclusion] An initial bias of 1 for nH 0 is not stated (`model.simulate`).** The MATLAB code only accepts 0.3 to 0.7. I ran 0.5, 0.7 and 1.0 and the RT curves were the same within noise.

10. **[does not affect a conclusion] Simulated RTs are longer than the paper's (m7, m9).** At tau 67 and Delta 22 Hz the notebook gives about 511 ms; Supplementary Figure 4 shows about 400 ms with a narrower band. This suggests an undocumented setup difference and is not mentioned.

11. **[does not affect a conclusion] The fig8 test is lenient.** The rule needs 10 further easy episodes, so in 36 episodes learning cannot be detected after about episode 24. Episode 17 falls inside the interval easily.

**Checks that passed**
- `learn_point` matched a brute-force version on 3,000 random blocks in all four readings, and `learn_times` agreed with it.
- `_ks_shift` matched SciPy at zero shift.
- `lmm` matched statsmodels in coefficients, standard errors and likelihood.
- `glmm` recovered known coefficients on one synthetic data set, all within about 2.2 SE.
- The update equations in `model.py` match the MATLAB code.
- Test simulations use separate random streams from the fitting grids, so I found no leakage in the recovery analysis.

## C. What I could not check

- **Fits with alpha tied to beta.** Needed: table1, fig9d and fig10 output with alpha = (0.055 - beta)/2.5, centred and as shown.
- **The L1 test on the paper's scale.** Needed: the RT model refitted with RT, E and dS standardised, with both TE codings.
- **How firm the second-block fig10 result is.** Needed: the second block under the four further seeds, and fig10 without the participants whose nH 0 block is floored.
- **Why block learning times differ from Supplementary Figure 2.** Needed: a block-by-block comparison, with the episode-level choices of P3, P7, P8 and P21.
- **Presentation order in subj_069.** The file has no eye data. Only the authors, or the original task log, could settle it.
- **Values computed from the recordings.** I relied on the printed outputs. The EBRAINS metadata page timed out, so my archive check rests on the file list alone.
