## A. Outcomes

No claim is treated as blocked, and I agree. That makes 30 claims: 25 reproduced, 4 partially reproduced, 1 not reproduced. Five letters such as RRPRR are the notebook's outcomes over its five seeds.

| Claim | My outcome | Reason |
|---|---|---|
| electrodes-visually-responsive | reproduced | With the z-score over trials (the code's reading), 74 atlas-labelled electrodes pass against 73. With the six hand-assigned ones the total is 80 = 17/15/48. The Methods' literal "across time samples" gives 97 to 121 and fails. The criterion needs only one reading. |
| electrodes-category-selective | partially_reproduced | The best Methods reading gives 26/8/1 against 26/12/6, so one count is in tolerance. Only the code's rule, a variant, gives 26/12/6. |
| fig3c-category-scaling | reproduced | Median R2 is higher with scaling in all three areas, under both residuals and all seeds (0.363→0.516, 0.111→0.314, 0.303→0.428). |
| s1a-dn-against-two-channel | partially_reproduced | DN beats L+Q in V1-V3 and LOTC (p ≤ 0.005). DN does not beat A+S in V1-V3 (p 0.41 vector, 0.11 sum). "On par" in VOTC and LOTC holds. |
| fig4a-transient-sustained | reproduced | The level at 267 to 533 ms is 0.29/0.58/0.59 of peak. Both readings give RRRRR. |
| fig4b-time-to-peak | reproduced | 0.106/0.131/0.168 s, with both starred pairs at p ≤ 0.002. |
| fig4c-fwhm | reproduced | Wider at 6 of 6 durations in both areas, with 6 significant in LOTC and 2 to 4 in VOTC. Atlas-only gives PPPRR. |
| fig4c-fwhm-grows-with-duration | reproduced (criterion only) | Growth is positive in both areas and LOTC's mean difference is larger. "To a lesser degree for VOTC" is not supported; see B3. |
| fig4c-lotc-more-sustained-than-votc | reproduced | RPRRR. At 67 ms p is 0.003 to 0.011, around the 0.008 threshold; at 267 ms p = 0. |
| fig4-dn-predicts-response-shape | reproduced | Time-to-peak and all six widths are in order, and LOTC is significant at 6 of 6, under both residuals. |
| s2-single-stimulus-independent-of-preference | reproduced | Holds for preferred and non-preferred stimuli, in data and model, under every definition of preference. |
| fig5a-repetition-suppression | reproduced | Maximum recovery is 85/70/72%, and slopes are positive with intervals above zero. |
| fig5b-second-response-shape | partially_reproduced | The peak is higher in V1-V3 (0.83/0.77/0.75). Reading (b) of the decay fails for LOTC (1.12 against 1.09), and reading (a) is confounded; see B1. |
| fig6a-recovery-at-longest-isi | reproduced | 84.8/69.8/71.9% against 88/71/73%, all in tolerance. |
| fig6b-average-recovery | reproduced, fragile | 60.0/51.2/47.5%. V1-V3 against VOTC has p 0.003 to 0.008 (RRPRR); atlas-only gives PPPPP (p 0.016). |
| fig6c-long-term-recovery | reproduced | 91.4/74.9/74.5%, both p = 0. |
| fig6-dn-predicts-recovery | reproduced | All three starred comparisons are significant under both residuals. Atlas-only slips to P on some seeds. |
| fig6b-dn-underestimates-suppression | reproduced | Model minus data is +5.3 (VOTC) and +8.1 (LOTC) points. V1-V3 is also overpredicted (+1.8 vector, +4.8 sum). |
| s4-s5-area-differences-by-preference | reproduced | All four differences are larger for preferred stimuli, in data and model. |
| fig7ab-slower-normalization | reproduced | Rises are later in VOTC and LOTC. The lingering pool is 0.07/0.56/0.58 (vector) and 0.03/0.34/0.45 (sum). |
| fig7c-tau1 | reproduced | 0.026/0.038/0.047 (vector) and 0.016/0.048/0.080 (sum); 68% intervals do not overlap V1-V3. |
| fig7c-exponent | not_reproduced | The vector residual gives 1.06/0.77/0.70, lower in both areas. The sum residual gives 1.03/1.05/0.96, P only through a 0.014 VOTC excess with overlapping intervals. No reading supports the claim for LOTC. |
| fig8-preferred-long-term-recovery | reproduced | 59.7 against 77.4%, p = 0; also holds in the own selection. |
| fig8c-difference-at-long-isi | reproduced | 15.4 against 5.8 points in reading (a), 11.3 against 6.8 in (b). |
| fig8-dn-predicts-preference-effect | reproduced | 68.4 against 81.5% (vector), p = 0. The variant scaling the prediction gives only P. |
| fig8c-dn-overestimates-nonpreferred-recovery | reproduced | +12.0 and +10.1 points in the two readings; both residuals agree. |
| s7-s8-preference-effect-by-threshold | reproduced | Data differences are 17.4/16.9/24.0 points and model 13.1/15.2/21.0, all p = 0. The data meet reading (a) only. |
| fig9-lingering-normalization-preferred | reproduced | The ratio is 2.71 against 0.79 (vector) and 2.36 against 0.70 (sum), with the difference interval above zero. |
| s1bc-two-channel-response-shape | partially_reproduced | The width part holds. After 533 ms, the main reading, the offset test fails because the data also show tiny local maxima; see B4. |
| s1d-two-channel-recovery | reproduced | A+S recovery is 83/78/79% against 60/51/47%. The range narrows from 17 to 533 ms: 4.8→3.8 (vector), 22.4→1.1 (sum). Atlas-only vector gives P. |

## B. Problems

1. **[affects a conclusion] Cell 34, `shape`, fig5b reading (a).** The area after the peak is not divided by peak height, so a lower peak alone lowers this "decay" measure.
   - Dividing the printed medians by the peak ratios gives about 1.04 (V1-V3), 0.88 (VOTC) and 1.06 (LOTC).
   - LOTC then shows no faster decay, which agrees with reading (b). The RRRRR rows should not count as independent evidence of decay. The claims file defines this reading, so the weakness starts there.

2. **[affects a conclusion] Cell 54, fig7c-exponent.** The table is re-sorted to put "residual sum" first ("the reading adopted here first").
   - Every other model claim leads with "vector", and claims file (M) lists that first as the usual least squares. No reason is given in what I was shown.
   - The switch turns NNNNN into PPPPP, although "vector" fits 76 of 79 electrodes better. "Sum" is the authors' actual objective, but adopting it for one claim needs a stated reason.
   - According to the claims file, the published panel shows n at about 1.5/0.7/0.5. That is close to the stored *scale* medians (1.66/0.76/0.54), not the stored n (1.00/1.03/0.97). `mkFigure/Fig7.png` in the authors' repository plots n at about 1.00/1.03/0.97.
   - The published panel may therefore be mislabelled, so "agrees with the figure" would be weak support.

3. **[affects a conclusion] Cell 23 and the claims file, fig4c-fwhm-grows.** The paper says the *growth* is smaller in VOTC. The criterion tests the *mean difference* instead.
   - Measured growth is larger in VOTC (0.201 against 0.150 s), and LOTC grows more in only 17.7% of resamples. Rank correlation does favour LOTC (0.94 against 0.70).
   - The outcome should carry this caveat.

4. **[affects a conclusion] Cell 70, `offset_peak`, s1bc.** Any local maximum above the offset value counts, at any time up to the end of the epoch, with no noise margin.
   - At 533 ms the data "have" offset responses of 0.029/0.009/0.016 of peak, while the model has 0.217 in LOTC. A real contrast is scored as absent.
   - At 267 ms the vector R rests on a model bump of 0.012. The authors' stored fits give P under both readings.

5. **[affects a conclusion] Cell 11, category-selective counts.**
   - The electrode pool (79, all atlas-labelled, every electrode) is an extra choice not in claims file (C). P depends on it; the other pools give N.
   - The match at 26 is partly coincidental, since only 14 electrodes are shared with the authors' 26.
   - The claims file says d' has no stated time range, but only the whole epoch was run. A post-onset window could change the counts.

6. **[does not affect a conclusion] Area and patient are confounded.** 14 of 17 V1-V3 electrodes are from p14, and 34 of 47 LOTC electrodes are from p11.
   - Within p14, V1-V3 and LOTC barely differ: time-to-peak 0.100 and 0.100 s, FWHM at 533 ms 0.111 and 0.104 s, average recovery 59 and 58%. Long-term recovery is higher in LOTC (102 against 93%).
   - p13 does show the time-to-peak, width and recovery differences, with three electrodes per area.
   - The bootstrap follows the paper but treats electrodes as independent. This limits every area claim.

7. **[does not affect a conclusion] Borderline p-values.** fig6b-average-recovery and fig4c-lotc-more-sustained sit on the 0.008 threshold and change with the seed. They should be reported as fragile.

8. **[does not affect a conclusion] Cell 13, convergence.** 78 of 81 DN "sum" fits and 28 of 81 A+S "sum" fits stop at the 500-evaluation cap, so their parameters depend on the stopping point. The A+S "sum" fits have about 9% lower error than the authors' stored fits, which may help explain the smaller DN advantage in S1A.

9. **[does not affect a conclusion] `cross_validation.ipynb`, cells 6 and 8.** The "sum" residual uses one draw of the folds. Its five letters vary only the bootstrap.

10. **[does not affect a conclusion] Cell 9.** The six hand-assigned electrodes are added from the authors' list, which the notebook discloses. The atlas-only count passes without them.

**What I checked and found correct**
- DN predictions match an independent brute-force version to 1e-14, and A+S to 3e-8 in both decay variants. I wrote the A+S check from the authors' `Models_TTC19.py`.
- Analytic gradients agree with finite differences for all three models (within 0.1%).
- `fwhm`, `time_to_peak`, `first_response` with `recovery`, `log_fit` and `onset` return the expected values on synthetic input.
- Equation 1 in the article XML has the 2 outside the square root, as implemented.
- Held-out conditions are excluded from each fit, so I found no train/test leakage.
- Epochs, exclusions and trial counts match the authors' files in the notebook's data check.

## C. What I could not check

- **Protocol and archive page.** `docs/protocol.md` and `docs/archives/` were not among my files. Where readings differ, I used the claims file's main reading and the authors' 79 electrodes.
- **Raw-data steps.** I did not download data or re-run the notebook. The broadband recipe was checked on one run and three electrodes of p14. The same correlation for one run per patient would settle it.
- **Decay in fig5b.** A bootstrap of area after the peak divided by peak height would settle B1.
- **d' time window.** Counts with d' computed from stimulus onset, or from 0 to 533 ms, would settle B5.
- **Offset response.** Offset size with a 68% interval, limited to a short window after offset, would settle B4.
- **Figure 7C.** The archive listing shows stored values in `data_figures/Fig7/` (`*_n_avg.npy`, `*_tau_avg.npy` and others). The notebook does not compare them. Printing them beside the fitted n and scale would test the mislabelling.
- **S1A fits.** The cross-validation notebook prints no evaluation counts or bound hits per fold, so I could not judge convergence there.
- **Published figures.** I relied on the claims file for values read by eye. I viewed only the repository's Figure 7, which differs from its description of the published one.
