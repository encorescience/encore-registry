**Verifier report: zhu-2026, round 1**

I tested the helpers `ccg`, `asymmetry`, `peak_sd`, `anova` and `sign_test` on synthetic inputs, and they behaved correctly. A 3 ms lead of x over y gives a lag of +3 and a positive asymmetry. `anova` matches statsmodels. I also read the authors' code at the cited commit, and the CCG, jitter, flank and GLM code agrees with the helper module. I queried the Dryad API for version 414567.

## A. Outcomes

The claims file holds 28 claims; the notebook tests 23 and treats 5 as blocked.

| Claim | My outcome | Reason |
|---|---|---|
| fig1c-crfs-overlap | blocked (data_missing) | The archive has no CRF-mapping spikes. The criterion also names no measure of overlap. |
| fig1d-orientation-column | blocked (data_missing) | The archive has no grating spikes or tuning values. |
| fig2cd-example-neurons | reproduced (existence only) | Four sets of four different neurons meet every printed value [20]. This shows such neurons exist, not that they are the ones drawn. |
| fig2e-bown-fraction | reproduced | 133/621 (21.4%); pens 1 to 3 give 28.2, 27.9 and 18.4%. Pen4 matches only under reading (b): 15/179 = 8.4%, while its true share is 15/148 = 10.1% [22]. |
| bown-all-compartments | reproduced | All four fractions match, and chi2(3) = 4.78, p = 0.19 [24]. |
| bown-local-contrast-dependence | reproduced | 96 dependent and 37 independent [26]. The interaction variant gives 79 and 54. |
| fig2e-unimodal-continuum | partially_reproduced | (b) holds in all four pens. (a) holds only in pens 2 and 3, if tail bumps of 2 to 3 neurons are ignored. Pen1 and pen4 have further peaks (see B1) [28]. |
| fig2e-shared-side-preference | reproduced | Medians 0.137, 0.075, -0.175 and 0.102 are within tolerance. All sign tests have p < 0.05, though pen2 is marginal at 0.049 [30]. |
| fig3ab-lag-distance-and-order | blocked (data_missing) | Part (2) holds, from [34]. Part (1) needs depths and all 1099 significant CRF pairs of pen1. The file has 434, without depths. See B2. |
| significant-ccg-fraction | blocked (data_missing) | Only significant pairs of four combinations are deposited, with no CRF spikes. nCRF spikes stop at 0.5 s of a 0.25 to 1 s window. |
| fig3d-pl-crf | reproduced | Medians 2, 2, 0, 0 ms; p = 2e-8, 2e-33, 0.52, 0.64 [34]. |
| fig3d-pl-ncrf | reproduced | Medians 0, 0, -2.5, 0 ms; p = 0.80, 0.70, 0.11, 0.56 [36]. |
| fig3d-asymmetry-pen1 | reproduced | All eight medians are within tolerance. All four shifts are downward, with p ≤ 0.0015 [38]. |
| fig4-interlaminar-pair-counts | reproduced, reading (a) only | Totals are 2573 and 2118. CRF counts per pen are 434, 820, 899, 420, against the printed 274, 1187, 560, 302, so reading (b) fails in every pen [40]. |
| fig4-asymmetry-4c-23 | reproduced | 0.0278 to 0.0121, p = 2.5e-10 [44]. |
| fig4-asymmetry-4ab-23 | reproduced | 0.0380 to 0.0220, p = 3.3e-10 [46]. The effect is carried by pen1: pen2 has p = 0.066 and pen3 shows no shift. |
| fig4-asymmetry-4c-56 | reproduced | -0.0327 to -0.0466, p = 5.1e-6 [48]. |
| fig4-asymmetry-4ab-56 | reproduced | -0.0176 to -0.0498, p = 3.4e-21 [50]. |
| asymmetry-shift-each-recording | reproduced, reading (b) only | The pooled shift is negative in all four pens. Reading (a) fails: 12 of 14 possible comparisons are lower, and both pen3 pairings with 2/3 go the other way [52]. |
| fig4s1a-peak-lag-shift | reproduced | All four p ≤ 2.2e-5. The 4A/B-2/3 medians tie at 1 ms, so its direction rests on the criterion's mean-rank rule [54]. |
| fig4s1b-all-pairs-shift | blocked (data_missing) | It needs the non-significant pairs or CRF spikes, and neither is deposited. |
| fig4s1cd-stricter-criterion | reproduced | All eight tests have p < 0.05 with nCRF lower. The weakest is 4A/B-2/3 peak lag: p = 0.036, medians tied [56]. |
| fig5a-bown-vs-asymmetry | reproduced | Slope -0.315, p = 1.4e-28 [60]. |
| fig5a-bown-vs-asymmetry-sessions | reproduced | Slopes -0.517, -0.064, -0.247, -0.197; only pen2 is not significant [62]. |
| fig5b-lc-vs-asymmetry | reproduced | Slope 0.465, p = 2.6e-29 [64]. |
| fig5b-lc-inconsistent-sessions | reproduced | Slopes -0.299, 0.333, 0.230, 0.137; only pen1 is not significant [66]. |
| glm-bown-asymmetry | reproduced | Coefficient -0.1575, p = 1.1e-6, R2 0.110, adjusted 0.107 [68]. |
| glm-lc-asymmetry | reproduced | Coefficient -0.044, p = 0.30, R2 0.265 [70]. |

**Blocked claims, checked against the archive.** The API lists six .mat files (four `data_BO_session`, two `data_ccg`) and a README, and only one version. No file is named for gratings, mapping or non-significant pairs, which agrees with the field lists printed in [11].
- **significant-ccg-fraction, fig4s1b:** an nCRF-only approximation from 0.25 to 0.5 s was possible. It could not decide either claim, because the CRF side is absent.
- **fig3ab:** part (2) is testable and holds.
- **fig1c, fig1d:** nothing is testable.

## B. Problems

1. **[affects a conclusion] Cells 27 and 28, fig2e-unimodal-continuum.** The notebook replaces the criterion's reading (a), one peak with no second peak formed by selective neurons, with Hartigan's dip test.
   - It states this as an assumption, but the choice can change the outcome.
   - The strict version printed beside it finds more than one local maximum in every pen. Read strictly, (a) holds in none.
   - In pen1 the second peak, at 0.3 (22 neurons, 10 selective), is formed by the selective neurons. Subtracting them leaves 31, 24, 14, 12, 5, a steady fall.
   - Pen4 has maxima of 16, 24 and 24.
   - The dip test is weak here. In my simulation of two equal Gaussians (SD 0.15, n = 142), it detected a separation of 0.4 in about 5% of runs and 0.5 in about 47%. Its p-values of 0.15 to 0.99 are therefore not evidence of unimodality.

2. **[affects a conclusion] Cell 71, fig3ab.** The criterion says "partially reproduced when one does", and part (2) holds. Read literally, the outcome is at least partially_reproduced.
   - I keep it blocked because the new content, part (1), cannot be tested. The write-up should say that part (2) held.
   - The proxies in [72] disagree in sign: +0.18 for nCRF with real depths, -0.12 for CRF with compartment medians. The notebook is right not to decide on them.

3. **[does not affect a conclusion] Cells 5, 18 and 30, optimal orientation (O1).** Judging on the stored orientation is justified, because the stored indices match the spikes at exactly one code per pen. The choice still matters:
   - At the orientation with the largest population response, pen3's median flips from -0.175 to +0.294.
   - Selective shares become 20.4% in pen1 and 33.6% in pen3.
   - The pen1 slope in Figure 5A becomes 0.000.
   - The ownership GLM coefficient falls to -0.072 (p = 0.022).
   
   The conclusions should say that the per-recording results depend on an orientation rule the paper does not give.

4. **[does not affect a conclusion] Cell 52.** Pooling combinations within a recording mixes a change of composition with a shift. In pen3 the share of 2/3 pairs falls from 50% to 29%. The notebook shows this, and pen3's equally weighted mean shift is still negative (-0.0175). "Consistent" holds only in this pooled sense.

5. **[does not affect a conclusion] Cells 38 to 70.** Pairs are treated as independent although each neuron enters many pairs, so p-values are too small. This follows the paper and the criteria, but the notebook text I was given never says so. Marginal results are the most exposed: pen4 LC slope p = 0.042, and 10 SD 4A/B-2/3 lag p = 0.036.

6. **[does not affect a conclusion] Cells 14 to 16.** Ten unit pairs share more than half of the smaller unit's spikes, and three of those pairs lie within the 50 µm range the Methods say was cleaned. The exclusion check covers the selective share, the medians and the pooled Figure 5A slope. It does not cover the per-pen slopes, the GLMs or the CRF/nCRF comparisons.

7. **[does not affect a conclusion] Cell 8.** Recomputed nCRF CCGs fit the stored ones better with all trials (0.83 to 0.90) than with 8x8 dva trials only (0.61 to 0.73). This favours reading O3 (b), but the notebook does not remark on it.

8. **[does not affect a conclusion] Cell 4.** `layer_depth` is called undescribed in the README. The authors' `bo_modulation_index.m` shows its use: borders start at the second value in pens 1 and 2, and at the first in pens 3 and 4.

9. **[does not affect a conclusion] Claims file.** I found no misreading of the paper that changes an outcome. The 16 comparisons in asymmetry-shift-each-recording cannot all be made, because pen4 has no neurons in 2/3; at most 14 exist.

No hard-coded result stands in for a computed one. Typed-in numbers are the paper's values and tolerances. There is no train/test split, so leakage does not arise. Units and windows follow the claims file.

## C. What I could not check

1. **README text.** The API refused the download without a token, so statements citing it are unverified. Printing the README in the notebook would fix this.
2. **CRF pair labels, direction and recording number.** The CRF file has no neuron numbers, depths or spikes. The match to Figure 3D supports pen1. The mismatch with the printed per-pen counts cannot be resolved from the deposit.
3. **Stored CCG values against spikes.** Only the direction was checked, on 25 high-peak nCRF pairs per pen, over a third of the window. A peak-lag and asymmetry comparison for all 1974 identified pairs would show more.
4. **Robustness to shared neurons.** A bootstrap over neurons, or a neuron-level permutation, for the Figure 4, Figure 5 and GLM tests would let me judge B5.
5. **Supplementary files 1 to 3 and the figure images.** I could not compare per-recording asymmetries or the Figure 4 supplement medians.
6. **The author's conclusions and summary.** They were removed, so I could not check whether they mark the fig2cd match as existence only, or state which reading decided the pen4 fraction, the pair counts and the per-recording shift.
