# Verifier report, round 1: chandak-2023

The claims file has 37 claims. The notebook tests 36 and blocks 1. My outcomes are 25 reproduced, 9 partially reproduced, 2 not reproduced and 1 blocked.

I treat success that needs only the authors' code, against an explicit or plain reading of the Methods, as partial.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1c-preference-classes | reproduced | Reading (b), the mean, gives indices 0.311, 0.311, -0.112 and -0.227. It also gives the exact 5 appetitive and 4 unappetitive odorants, with hex10 highest and lin lowest (cell 15). The median reading fails. |
| supp1a-no-sex-difference | not_reproduced | Linalool gives P = 0.070 (0 vs 3 of 13). The other 21 odorants have P > 0.1 (cell 17). This repeats the paper's own drawn counts, as the criterion foresaw. |
| fig1d-vapor-pressure | reproduced | R2 is 0.101 for 17 odorants and 0.010 for 18 (cell 19). |
| fig1e-no-fatigue | reproduced | R2 is 0.2355 with a positive slope (cell 21). |
| fig1f-monte-carlo-converges | reproduced (weak) | Only reading (b) passes, with R2 ≥ 0.998 for n > 18. Reading (a) is 0.914 to 0.921 at n = 18 and passes only from n = 21 (cell 23). Reading (b) is close to unfailable (B2). |
| supp1d-repeated-presentation | blocked (data_missing) | No 20 by 6 array was found in the `.mat` files. The search was incomplete (B1). |
| fig2d-responses-follow-valence | partially_reproduced | Baselines (a) and (b) both give rising ON and OFF counts (r = 0.51 to 0.70). Inhibition also rises (+0.30, +0.24), which is the wrong sign. All three trends hold only in the code variant (cell 27), which departs from the Methods. |
| fig2f-pn-selectivity | partially_reproduced | (a) gives 66/7/56/2 and (b) gives 57/15/55/9, against 84/11/70/3. OFF is below ON at two or more odorants in both. The code variant (85/16/69/3) also misses one count (cell 29). |
| fig2c-on-off-switching | partially_reproduced | PN B is 7 under baseline (b), "at least one", which is within tolerance. PN C is at most 6 under the criterion's readings. It is 11 only in the code variant (cell 31). |
| fig2e-single-pn-valence-correlation | partially_reproduced | With the legend's mean response, ON is 4 (match) and OFF is 0 (paper 2 ± 1). The authors' peak-bin variant gives 4 and 2 (cell 33). The criterion has no partial clause, so read strictly this is not_reproduced. |
| fig3a-pca-on-trajectories | reproduced | Variance is 32.0%. All five net angles are positive and all four are negative, and a separating plane exists (cell 37). |
| fig3b-dendrogram-on | partially_reproduced | As the Methods and criterion are written (summed ON spikes), 3 of 9 are misplaced. Subtracting the 4 s baseline, as only the code does, gives 0 misplaced. A 2 s baseline gives 2 (cell 39). If the author treats the baseline as an open detail, this becomes reproduced. |
| fig4b-on-regressor | reproduced | R2 is 0.725 at convergence. The squared-error gradient gives 0.741 (cell 53). |
| fig4c-off-regressor | reproduced | R2 is 0.490, below ON. The squared-error gradient gives 0.515 (cell 55). |
| fig4bc-shuffled-control | reproduced | Mean prediction is 0.386 (ON) and 0.383 (OFF). Real R2 of 0.725 and 0.490 exceed every 95th percentile, at most 0.302 (cell 57). |
| fig4d-weights-stable | reproduced | The lowest within-period r is 0.774, above the highest ON-OFF r of 0.448. Both medians are 0.942 (cell 59). |
| fig4e-on-off-weights-differ | reproduced | Mean ON-OFF r is 0.278, below 0.32, and the order holds (cell 61). |
| supp2a-error-falls-with-pns | reproduced | Rank correlation is -1.000 for both. At 89 PNs, ON is 0.0087 and OFF is 0.0188 (cell 65). See B4. |
| supp2bc-cross-period-prediction | partially_reproduced | Converged values are 0.298 (within tolerance) and 0.278 (paper 0.156). Both are below the same-period R2. No displayed setting matches both (cell 63). |
| fig5b-on-conditioning | reproduced | The 8 s window gives 0.632, 0.625, 0 and 0 (cell 69). The 4 s window gives 2 of 4. |
| fig5d-off-conditioning | reproduced | The 8 s window gives 0.60 (12/20) and 0 (cell 71). |
| supp4-off-training-slower | reproduced | 8 s window, baseline-subtracted: P = 0.044 (hexanol) and 0.024 (IAA), and both variance assumptions pass (cell 73). It depends on the reading (B6). |
| fig6a-no-learning-4s | reproduced | The 8 s window gives 0.048, 0, 0.136 and 0.045, all within tolerance "or lower". Benzaldehyde and citral are zero (cell 75). |
| fig6b-cross-learning | reproduced | The onset-to-end window gives 6 of 6, with at most one locust responding to benzaldehyde or citral. The criterion's own 8 s window gives 5 of 6 (cell 77). The window is open in the paper and the code settles it. |
| fig6cd-reward-timing | reproduced | The onset-to-end window gives 7 of 7, each above the 4 s gap. The 8 s window gives 6 of 7 (cell 79). |
| fig7-pn-activity-predicts-por-dynamics | reproduced | Hz with baseline-subtracted palps gives 12 of 12 (cell 83). |
| fig8ab-weights-similar | partially_reproduced | The correlation part holds (minimum 0.681 for unit (c), 0.780 for Hz). The counts are 24 and 22 at best, against 21 ± 2.1 and 19 ± 1.9 (cell 85). |
| fig8c-weights-follow-tuning | reproduced | Unit (c), baseline-subtracted: +1.71 and -0.12 Hz, P = 0.019 for ON. ON and OFF together give P = 0.00009 (cell 87). |
| fig9ab-four-clusters | partially_reproduced | The two-cluster cut has at least 9 of 44 on the wrong side, and no four-cluster majority pattern holds. Within-group distance is smallest in all four rows (cell 41). |
| fig9c-on-similarity | reproduced | Both readings meet every sign condition (cell 43). |
| fig9d-off-similarity | reproduced | Reading (b) has all five appetitive odorants positive, mean 13.2 against 0.69. The raw reading fails for two odorants (cell 45). |
| supp5a-on-off-strength | reproduced (weak) | Only the mean of three signed scores gives R = 0.418. Its R2 is 0.174. See B3. |
| supp6-manifolds-in-behaving-locusts | partially_reproduced | All four variances match exactly with the code's baseline. Separation rises for ON (-1.2 to +10.1°) but falls for OFF (+2.5 to -10.7°) (cell 49). |
| fig10c-odor-ensembles | reproduced | It is met with the 10 s baseline under both rankings. With 2 s, citral ties 6 to 6 (cell 92). |
| fig10de-hebbian-model | reproduced | Mean update with counts per bin gives 0000/1100/1100 in all 24 combinations. The other three update and unit pairs give 1111 after learning (cell 94). |
| supp7-chemical-features | reproduced | NMR R2 is 0.045 to 0.056 and infrared R2 is at most 0.0013. All are below 0.1 (cell 97). |
| supp8-por-follows-neural-similarity | not_reproduced | Only the first panel is positive and significant. The second is negative in every variant, and the last two are near zero or negative (cell 89). |

## B. Problems

1. **[affects a conclusion] Cell 12, supp1d.** The search for a 20 by 6 array covers only `.mat` files.
   - `POR_data.xlsx`, `por_data.xlsx`, `Odor_details.xlsx` and `alldata.pkl` are not searched.
   - `Deposit.por` and `Deposit.vapor` read only the first sheet, at fixed ranges. This is the workbook where such data would most likely sit.
   - The paper also says "Source data are provided with this paper". That journal file is separate from the archive, and the notebook does not mention it.
   - The Figshare API lists one version and one file (`Figure_Codes.zip`, id 40248628, matching MD5), so nothing else is in the archive.
   - "Data missing" is plausible but not shown.

2. **[affects a conclusion] Cell 23 and the criterion, fig1f.** Averaging the index over 100 subsets before one R2 converges to the full-sample index by construction.
   - On synthetic scores with similar counts, reading (b) already exceeds 0.95 at n = 3. It therefore does not test stability at 18 locusts.
   - The informative reading (a) fails until n = 21.
   - Mean R, not R2, is 0.956 to 0.960 at n = 18. The paper's 0.95 may be an R. The conclusion should say this.

3. **[affects a conclusion] Cell 47, supp5a.** The match rests on several choices at once.
   - It reads the printed R2 as an R, uses a signed mean of three components, and uses MATLAB's sign convention.
   - Other sign choices give 0.215, -0.022 and -0.002. Subtracting the first bin gives -0.605.
   - The norm, which the authors' reply describes, gives R = 0.138.
   - The match is P = 0.053. The paper's statement that R2 = 0.42 is not supported.

4. **[does not affect a conclusion, but unchecked] Cell 65, supp2a.** The fits stop at 100 steps from zero weights.
   - The criterion asks for the fig4b regression, run until the error stops falling. The script itself starts from weights between 0 and 1.
   - Left-out R2 changes with steps (ON 0.826 at 100 steps, 0.725 at 10,000), so monotonic decline at convergence is not shown.
   - The authors' stored errors also fall with n, which supports the outcome. They are about 7 to 8 times smaller than the left-out errors at 89 PNs, and this is not explained.

5. **[affects a conclusion] Cells 25 to 31 and 39, code variants.** The outcomes of fig2d, fig3b and PN C change with the authors' code.
   - `get_in_ex.m` contradicts the Methods: more than five trials instead of at least five, plus smoothing and an extra test on the average. It should not decide an outcome.
   - For fig3b the baseline subtraction is absent from the Methods and the criterion. The conclusion must state that the plain reading fails.

6. **[does not affect a conclusion] Cells 67 to 79, palp window.** No single setting is used across claims.
   - Fig6b and fig6cd need the onset-to-end window. With that window and the exact threshold, supp4 fails for IAA (P = 0.064).
   - Only the line-by-line "code" reading passes all of them. For supp4 it needs equal variances (IAA 0.0468, or 0.0513 with unequal variances).
   - That reading gives 0.0437 for hexanol and 0.0468 for IAA. The paper prints 0.047 and 0.043, so its labels may be exchanged.

7. **[does not affect a conclusion] Cell 75.** `judge` prints "3 of 4" for fig6a because it ignores the criterion's "or lower". The 8 s window and the onset-to-end window both meet the criterion.

8. **[does not affect a conclusion] Cells 8 and 99, PNs 53 to 60.** Near-identical hexanol and IAA spike trains are a real data problem, and it is well documented.
   - The rerun omits fig2c, fig2d, fig2e, fig2f, fig3a, fig9ab, supp5a, fig4bc, fig4d, fig4e, supp2a, supp2bc and supp8.
   - Without these PNs, the baseline-subtracted fig3b tree misplaces 2 of 9 (IAA and 2-octanol).
   - OFF R2 falls to 0.441, just inside tolerance.
   - For unit (c), the lowest fig8ab correlation falls to 0.638, below 0.65. Hz still passes at 0.783.

9. **[does not affect a conclusion] Cells 51 to 55, regression inputs.** The match needs single trials as samples and z-scored inputs, both taken from the script.
   - The Methods say "mean odor-evoked activity". With 21 trial averages, ON R2 is 0.474 to 0.836 and OFF is 0.309 to 0.353, all outside tolerance.
   - This should be stated beside the result. I found no leakage: whole odorants are held out and scaling uses training data only.

10. **[does not affect a conclusion] `locust.smooth`.** With n = 3 it filters forwards and backwards. That gives a five-point triangular kernel, not the three-point moving average of the Methods (cells 37 and 89).

11. **[does not affect a conclusion] `classify`.** A baseline s.d. of 0 is used as is, so one spike in a silent-baseline trial counts as a response. I confirmed this on synthetic input. It is stated in the docstring, but its share of the (a) counts is not reported.

12. **[does not affect a conclusion] Cell 97, supp7.** The NMR rows have no labels. The odorant order comes from the authors' script, which itself pairs 14 rows with another odorant's score. Both orders stay below 0.1. The deposit has 18 NMR spectra, while the paper says 16.

13. **[does not affect a conclusion] Cell 10.** Only 2 of 89 PNs meet the 15% baseline rule as written. This is a discrepancy with the paper's stated selection and belongs in the summary.

14. **[does not affect a conclusion] Claims file.** The header says "eight training paradigms" but lists four ON and six OFF, which is ten, as in the deposit. I found no misreading that changes a test.

**Helper checks.** I ran these on synthetic data and they behaved as documented: `classify`, `responsive`, `longest_run`, `net_angle`, `pca`, `gd_fit` (with and without mask), `separable`, `latency` and `jcamp`. `hebbian` ran and gave no response before learning.

## C. What I could not check

- **Protocol and archive notes.** `docs/protocol.md` and `docs/archives/` are not in my materials. I used the instructions in the task and the public Figshare API.
- **Supp1d data.** Printing every sheet name, its dimensions and any labels in all `.xlsx` files, plus the structure of `alldata.pkl`, would settle this.
- **Statements about the authors' code.** The notebook paraphrases the scripts. Printing the cited lines would let me confirm them, above all `get_in_ex.m`, `Figure_3_code.m`, `Fig_code.m`, `Fig10.m` and `Get_responsive_locusts.ipynb`.
- **Supp2a at convergence.** Left-out error at n = 10, 40, 80 and 89 with 10,000 steps would show it.
- **Repeated spike trains.** The omitted claims in B8, rerun with 81 PNs, would show whether they hold.
- **Published main figures.** They were not supplied. Values for fig5b, fig6a, fig6b, fig6cd and fig7 come from the peer review file and may differ from the published panels.
