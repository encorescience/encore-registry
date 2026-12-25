# Verifier report, round 2

I checked the printed outputs, the new code cells, `fits.py`, `model.py` and the supplement's figures. I did not download the data or re-run anything. `docs/protocol.md` was not in my materials. Cell indices are those of the current notebooks: b = `behaviour`, m = `model`, f = `fits`, p = `all-participants`, c = `all-participants-checks`.

## 1. Outcomes and assumptions

The claims file has 38 claims and the attempt record has 38 outcomes: 32 reproduced, 3 partially reproduced, 1 not reproduced and 2 blocked. **I agree with all 38.**

- **learned-nh0, learned-nh12, figs2-nested-learning:** agree (b18, b21, b24).
- **fig2a, 2b, 2c, 2d:** agree (b27, b30, b33, b36).
- **fig2e (five claims):** agree (b46, b49, b52, b55, b58).
- **fig2f (five claims) and rt-longer-with-consequence:** agree (b61, b64, b67, b70, b73, b76). All 12 RT rows of Table 2 are now matched (b42).
- **figs1a, figs1-nonlearners-choose-larger:** agree (b79, b85).
- **figs1b:** agree with blocked, and with the change to `methods_underspecified` (b82).
- **questionnaire-strategies:** agree with blocked, `data_missing` (b11).
- **figs3a:** agree, but it is weak: 1.71 against 1.63, p = 0.95, and one of four readings reverses it (b88).
- **figs3b, figs3c, fig3-sample-participants, fig3c, table1-learning-times, fig9b:** agree (b92, b94, b97, b100, b103, b106).
- **fig5b, fig7a, figs4, fig7b, fig8:** agree (m6, m9, m12, m15, m18).
- **table1-model-parameters:** agree with not reproduced. At most 3 of 9 values match in each set of 64 readings. One of eight further tied seeds reaches 5 (f7).
- **fig9d:** agree with partial. Participant 2's initial performance matches in none of the 128 readings (f10).
- **figs5:** agree with partial under the claim's seed (f13).
- **fig10:** agree with partial (p7, c7). It is close to the limit, as set out in section 3.

**Assumptions.** Twelve outcomes carry `assumed: true`, and the README's count of 12 is right. All twelve state their assumption, and all are reasonable:

| Assumption | Claims | Support |
|---|---|---|
| Learning-rule reading | figs2-nested-learning, figs3a | It alone gives 8 and 15 (b103). It also matches 150 of 168 blocks (b15). |
| nH 1 and 2 episodes only | fig2a | Favoured by the claims file |
| Episode number within horizon | fig2e-time, fig2f-time | Table 2 is matched with it (b42) |
| Last trial coded 1 | fig2e-groups, fig2f-horizon, fig2f-groups | Well supported by b42 |
| 22 learners | fig2f-rt-trial | The paper's own number |
| Scaling of the linked code | fig7a | The direction of the means holds in all scalings |
| Recovery design | figs5 | Open; the record says it was settled after other designs had been tried |
| First nH 1 block | fig10 | Follows the sample participants; the second block is shown |

**Places where the claims file misreads the paper:**
- It takes RT in seconds and dS divided by 0.2. Table 2 uses standardised RT, E and dS (b42). The record reports this.
- It defines learning time as the episodes before the point. Supplementary Figures 2 and 3 show no value below 1, so they plot the number of the episode. The notebook reports this (b16).

Neither changes an outcome.

## 2. Text against outputs

Apart from the following, the sentences I checked agree with the outputs. None of these changes an outcome.

1. **f14 and the figs5 note.**
   - Quotes: "in one of them (+1000) all three pass, by Spearman's correlation"; the note says "by Spearman's correlation only".
   - f13 prints Pearson 0.992, 0.895 and 0.838 for that seed, against printed limits of 0.895, 0.895 and 0.819. The exact beta limit is 0.89469.
   - At the printed precision Pearson passes too, so "only" is not supported. Print more decimals or drop it.
2. **c8.** "with 0.8644 against a limit of 0.864". c7 prints 0.864 and "3 of 3"; the fourth decimal is not in any output.
3. **m10.** "with an SD two to three times the half width of the figure's band". From m9 the ratios for the code's scaling are about 2.7 to 3.3. "About three times" would be right.
4. **b77 and the fig2f-groups-differ note.**
   - Quotes: "The result rests on the coding of the trial number"; the note says "so the result rests on the coding of the trial number".
   - This holds for the model in seconds. On Table 2's scale the adopted reading is significant under both codings (p = 4e-17 and 0.01, b76).
   - Only the other readings lose it: 4 of 12 are significant with coding 0. The sentence should be limited to the scale in seconds.
5. **p8.** "so the paper's fits of these participants seem to rest on other RTs".
   - This is an inference, not an output.
   - subj_077 also falls below 0.82 (0.800, p5) without a floored nH 0 block.
   - b43 concludes that the paper's RT model did include the floored blocks.
6. **README, Main results.** "so do the statistics on difficulty (F = 59.7 for performance". This is with recomputed performance; the stored values give 51.0 (b33). The README says so only further down.
7. **README, Main results.** "The fit of the sample participants is as good as printed (8 of 9 values)". Eight values are within 10%, but participant 1's initial performance is lower (0.888 against 0.96, f10).
8. **Finding 14 (Supplementary Figure 2).** "Eight blocks differ for other reasons". With 157 matching, 11 differ. Eight remain only after also requiring episodes after the 10 (160 match, b15). The learned-nh12 note has this right.
9. **fig10 note, omission.** It gives the tied scaling as "two of three (0.855 centred, 0.796 as shown)". It leaves out that the centred version reaches 3 of 3 without the four floored participants (c7). c8 does say this.

**My round-1 reasons.** They are stated in my own words. The table reasons are verbatim. The added B-items are extracts, lightly condensed for figs1b, fig9d, figs5 and fig10, with the meaning kept. The cell numbers in them are those of the round-1 notebooks and no longer match (b15 is now b18, for example). The `reviewed` text implies this but should say it plainly.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, RT scale | Resolved (b42, b76) |
| B2, alpha tied to beta | Resolved. Run for table1, fig9d, figs5 and fig10; no outcome changes (f7, f10, f13, c7) |
| B3, unstable step 1 | Disclosed with seeds. The instability itself remains |
| B4, block on figs1b | Resolved. The shuffle control is a good addition (b82) |
| B5, floored RTs | Resolved (b42, p7, c7) |
| B6, "falls with k" | Resolved. With 500 runs it falls at every step (m15) |
| B7, block learning times | Resolved. 18 differences are listed; 8 remain unexplained and are reported (b15) |
| B8, learning time one higher | Resolved (b27) |
| B9, initial bias of nH 0 | Resolved. Mean RTs are within 2 ms (m3) |
| B10, longer simulated RTs | Disclosed and quantified; the cause is unknown (m9) |
| B11, lenient fig8 test | Resolved (m18) |

**What remains that bears on a conclusion:**
- **fig10.** Partial or reproduced depends on small margins.
  - The first block misses the limit under all five seeds (0.849 to 0.861, limit 0.864).
  - The second block passes under three of five seeds.
  - Without the four floored participants the first block passes under three of five.
  - Partial is the fair reading for all 28 participants and the first block.
- **figs5.** The centred, tied scaling passes under one seed of five, so the result depends on scaling and seed.
- **table1-model-parameters.** Tau and beta are poorly determined by one simulated block per grid point. The failure reflects this as well as any difference from the paper.
- **figs1b.** Only the authors can supply the assignment rule and the presentation order in subj_069.

## 4. Critical findings

**No finding is rated `critical`.** The six findings about the data are rated major (1 to 3) and minor (4 to 6). I would not raise any of them:

- **Finding 1, event labels (b6): major is right.** The onset times in the same files contradict the labels in 27 participants, so the error can be seen.
- **Finding 2, onsets at the end of the second stimulus (b8): major is right.** The pile-up at one RT value is visible. The statement about Table 2 is shown in b42, not in the cell the finding names.
- **Finding 3, performance of 0 (b4): major is right.** It can be checked by recomputing from the stimuli. The F values are in b33, not in the named cell.
- **Findings 4 to 6 (b10, b11): minor is right.**
