## A. Outcomes

Of the 25 claims in the claims file, 23 were tested and 2 are blocked. My outcomes: 17 reproduced, 3 partially reproduced, 3 not reproduced, 2 blocked. "Main reading" means `readings.MAIN`.

| Claim | Outcome | Reason |
|---|---|---|
| `demographics-groups-matched` | reproduced | Cell 23: no variable differs under any test (smallest p 0.152, education). Means and sex counts match Table S1. The p-values for tobacco (0.413, paper 0.638), race (0.344, paper 0.231) and age (0.655, paper 0.741) differ. |
| `audit-bdi-group-difference` | reproduced | Cell 25: means 1.308, 10.593, 4.615 and 11.444 are all within tolerance. Both differences have p < 0.05 under all three tests. |
| `bdi-audit-correlation` | partially_reproduced | Cell 27: rho 0.388, p 0.0455. It is positive and significant, but below the tolerance floor of 0.4005. |
| `alcohol-image-ratings` | blocked (data_missing) | I checked the archive listing myself; no ratings file exists (see below). |
| `alcohol-ratings-audit-correlation` | blocked (data_missing) | Same reason. |
| `fig2a-exploration-peaks-post-insertion` | reproduced | Cell 29: 0.264 to 0.403 in controls and 0.282 to 0.420 in hazardous drinkers. Both denominators agree. |
| `fig2a-exploit-more-than-explore` | not_reproduced | Cell 31: positive under all 10 readings but never significant (smallest p 0.110). Tie readings c and d give 0.061, close to 0.063, but the SE is 0.038 against about 0.023 implied by the paper. |
| `fig2a-explore-more-than-worst` | partially_reproduced | Cell 31: positive with p < 0.001 in every reading. The closest values, 0.119 and 0.116, are outside 0.064 ± 0.017. |
| `fig2b-group-cue-interaction` | reproduced | Cell 33: −0.424 (0.092), p < 0.001. Every inserted-cue reading is within tolerance and significant; every chosen-cue reading is null. |
| `fig2b-hd-explore-alcohol` | reproduced | Cell 33: −0.237 (0.087), p 0.006, FDR p 0.012. It holds in all inserted-cue readings. |
| `fig2b-controls-explore-nonalcohol` | reproduced | Cell 33: 0.186 (0.087), p and FDR p 0.032. This is fragile: leaving one participant out gives p up to 0.055. |
| `pomdp-fit-choice-correlation` | reproduced | Cell 37, reading (a): mean 0.760 (Pearson) and 0.741 (Spearman), group p 0.77 and 0.84. Reading (b), about 0.46 to 0.48, is outside tolerance, but one reading suffices. |
| `bonus-iev-coefficient-correlation` | reproduced | Cell 39, joint fit: −0.1925 (p 0.167) and −0.2982 (p 0.030). Separate fits do not show the pattern. |
| `fig2c-bonus-group-cue-interaction` | reproduced | Cell 41: −0.126 (0.060), p 0.041. This depends on k_sigma 1.345; at 2.28, p is 0.055 (problem 1). |
| `fig2c-hd-higher-alcohol-bonus` | reproduced, only under reading (b) | Cell 41: −0.150 (0.070), uncorrected p 0.032, FDR p 0.064. It fails under the correction the Methods state (problem 2). |
| `fig2d-iev-no-difference` | reproduced | Cell 43, joint fit: cue p 0.861 in controls and 0.639 averaged, group p 0.72 for alcohol and 0.997 averaged, interaction p 0.475. |
| `fig3-p3a-three-way-choice` | not_reproduced | Cell 45: 0.099 (0.083), p 0.236. None of 47 readings is below 0.05 (smallest p 0.102). |
| `fig3-hd-p3a-alcohol-exploration` | not_reproduced | Cell 45: contrasts 0.071 (p 0.231) and −0.035 (p 0.558). No reading is positive with p < 0.05. |
| `p3b-not-related-to-choice` | reproduced | Cell 49: −0.082 (0.091), p 0.367. Five of 47 readings are significant, all with the −500 ms baseline, insertion trial as "pre" and inserted cue. |
| `fig4-bonus-p3a-stronger-alcohol` | reproduced | Cell 51: averaged 0.078 (0.033), p 0.017; hazardous-drinker reference 0.118. It is significant in 8 of 17 "before" readings and 0 of 16 "insertion" readings. |
| `fig4-bonus-p3a-hd-only` | reproduced | Cell 51: hazardous drinkers 0.118, FDR p 0.022; controls 0.038, p 0.407. It has the same dependence on readings. |
| `fig4-iev-p3a-three-way` | partially_reproduced (borderline) | Cell 53: −0.318 (0.093), p 0.001, just outside the −0.309 limit. The within-group contrast, −0.190 (FDR p 0.009), is within tolerance. Six of 34 readings meet the full criterion (problem 3). |
| `fig5-iev-p3b-three-way` | reproduced | Cell 55: 0.239 (0.101), p 0.020; contrast 0.189 (0.058), FDR p 0.002. Both are within tolerance. 15 of 34 readings pass, none with the insertion trial as "pre". |
| `fig5-bonus-p3b-no-relation` | reproduced | Cell 57: no P3b term is below 0.05 in the main reading (three-way p 0.063). Four of 34 readings have a significant term, but no slope within hazardous drinkers is significant in any. |
| `figs1-response-time-insertion` | reproduced | Cell 61: the insertion trial is longest in all four cells (778 to 838 ms). |

**Blocked claims, archive check.** The OpenNeuro API shows one snapshot (1.0.0) with 652 files.
- No file name suggests ratings, and there is no `phenotype/` or `derivatives/` folder.
- Per the notebook, no table has a 1 to 9 rating column. `alc_pref` runs from −0.83 to 0.28.
- No part of either claim can be tested.

## B. Problems

1. **[affects a conclusion]** `rlmm.py`, cells 11, 12 and 41. The scale constant k_sigma = 1.345 was chosen because it returns the paper's printed SEs on the authors' table.
   - That identifies the authors' setting but is not independent evidence. It decides whether `fig2c-bonus-group-cue-interaction` passes (p 0.041 or 0.055).
   - The assumption is stated and both values are shown. The result also falls below 0.05 in only 35 of 53 leave-one-out fits.

2. **[affects a conclusion]** Cell 41, `fig2c-hd-higher-alcohol-bonus`. The outcome depends on whether the p-value is FDR corrected.
   - Methods state the correction. The printed p and the deposited R code (cell 84) do not apply it.
   - The conclusion must say it holds only uncorrected.

3. **[affects a conclusion]** Cell 53, `fig4-iev-p3a-three-way`. The outlier rule decides between partial and full reproduction.
   - Trial-level removal gives −0.318. No removal gives −0.280, and row-level removal −0.270; both of these pass in full.
   - Cell 84 shows the deposited code overwrites its own outlier removal, so "none" is what that code does.

4. **[affects a conclusion]** `readings.MAIN`, cue type for the P3 models. The main reading uses the inserted image, following the code, but the paper's P3 results say "chosen cue type".
   - With the chosen cue, "before" and −200 ms baseline, the averaged BONUS by P3a contrast is null (p 0.110 to 0.255).
   - `fig4-iev-p3a-three-way` also weakens under it. The Figure 4 results are therefore conditional on this choice.

5. **[affects a conclusion]** `process_eeg`, cells 14 to 17. Automatic rejection replaces rejection by eye, which is a stated and reasonable assumption, but the measure that results is weak.
   - Rebuilt amplitudes correlate only 0.66 (P3a) and 0.60 (P3b) with the authors'.
   - No mean P3 change appears (all p above 0.27), and the cell 19 figure shows no clear P3 peak in the windows.
   - Cell 47 shows that the authors' P3a with rebuilt choices restores Figure 3 (0.156, p 0.041). The two Figure 3 failures therefore come from the EEG pipeline and are not strong evidence against the finding.

6. **[does not affect a conclusion]** `process_eeg`, component removal. If no component stands out, the most correlated one is removed anyway, even at r 0.29 (participant 10650). `code/BANDIT_ICAs.xlsx` lists the authors' removals per participant, but the number removed was not compared with it.

7. **[does not affect a conclusion]** `process_eeg`, bad channels. FCz is the reference for bad-channel detection, so the P3a electrode itself can never be flagged.

8. **[does not affect a conclusion]** Independence of the model claims. The trial table is the authors' own, and the rebuilt weights equal the deposited ones to 4e-05 (cell 8). The BONUS and IEV claims without EEG are therefore a recomputation on the same inputs. The table does match all 53 event files.

9. **[does not affect a conclusion]** `readings.grid`. Tie, denominator and "novel only" variants are run only at the main EEG setting, not crossed as the criteria ask. Tie reading e gives the Figure 3 term its smallest p (0.102), so crossing could matter there. The separate-fit weights are not run in the P3 models, but the deposited code settles on the joint fit.

10. **[does not affect a conclusion]** Cell 41. Separate fits reverse the BONUS interaction (+0.248, p 0.002). This deserves mention, even though the code settles the reading.

11. **[does not affect a conclusion]** Cells 69 and 70. The text says the exploit column cannot be derived "by any reading", but only readings a, b and c are tested; e is not.

12. **[does not affect a conclusion]** Cell 37. The code version of the fit matches the deposited `modelfit` in 47 of 53 participants. The other six are not explained.

13. **[does not affect a conclusion]** `rlmm.rlmer`. In 334 synthetic data sets I ran, it underestimated the participant SD (0.10 against a true 0.20) and slightly overestimated the residual SD (0.32 against 0.30). Interaction false positives were 3.3%. It matches the paper's printed SEs to about 0.002, so it appears to behave as the authors' software did.

**Claims file against the paper**

14. **[does not affect a conclusion]** `fig5-iev-p3b-three-way` assigns the printed 0.171 to hazardous drinkers minus controls, following the paper's words. On the authors' table (cell 11), 0.171 is alcohol minus non-alcohol within hazardous drinkers; the group contrast is 0.160. Both rebuilt contrasts (0.189 and 0.160) are within tolerance.

15. **[does not affect a conclusion]** Cell 11 settles two points the claims file left open. The BONUS by P3a difference of 0.117 belongs to hazardous drinkers, so the printed 0.04 is that of controls. The 0.133 of Figure 3 is the within-hazardous-drinker contrast.

**Checks that passed.** On synthetic data, these behaved correctly:
- insertion, lag and tie bookkeeping
- slope and contrast signs, including the reversal with the reference group
- immediate-value updating
- spline interpolation
- FDR correction
- the 13.82 cutoff on squared distance

No printed result is hard-coded into a computed one, and there is no train/test split to leak.

## C. What I could not check

- **Protocol.** `docs/protocol.md` and `docs/archives/` were not in my materials. How to combine conflicting readings is my judgement: I used the main reading unless the criterion says one reading suffices.
- **Supplement.** I could not open the PDF (no reader available), so Table S1 and Figure S1 values are taken from the claims file.
- **Deposited code.** I saw only the lines printed in cell 84. The discount, novelty rate, joint fit, −200 ms baseline, averaging by inserted cue and robust-t p-values are cited but not shown. Printing those lines would settle this.
- **robustlmm defaults.** The statement that the default changed from 1.345 to 2.28 has no source in the notebook. A package changelog citation, or a session record from the authors, would help.
- **Which P3 reading the authors used.** Cell 16 correlates the rebuilt amplitudes with the deposited columns only for inserted cue, "before" and −200 ms. The same correlation for all cue, pre-trial and baseline readings would show which one fits best, and would settle problem 4.
- **Quality of blink removal.** Fp1 or FCz blink-locked averages before and after ICA, and a comparison with `BANDIT_ICAs.xlsx`, would allow it.
- **Presence of a P3.** Separate pre, insertion and post waveforms (not only differences) would allow comparison with Figure 1B.
