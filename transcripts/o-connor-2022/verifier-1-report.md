**Basis for section A.** The claims file lists 29 claims. The notebook tests all of them and treats none as blocked. My count is 8 reproduced, 10 partially reproduced, 11 not reproduced and 0 blocked. I take the claims file's (a) readings as the main analysis, and say so where another reading changes the outcome. "[n]" is a notebook cell index.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig3-within-above-between | partially_reproduced | Within exceeds between (T = 13.1, p = 1e-23). T is outside 26.73 ± 2.67 under every reading: (a) 12.6 to 13.3, (b) 41 to 51, (c) at most 6.1 [21]. |
| fig3-connectomes-similar | reproduced | All 25 correlations are positive at p < 0.05. The smallest r is 0.69 and the median 0.93 [23]. |
| fig3-somatosensory-visual-lower-within | reproduced | Both networks are lower in 10 of 10 combinations. This falls to 9 with the order-2 filter and 7 with hemispheres averaged [25]. |
| suppfig1-within-higher-infraslow | reproduced | Under (a), the best supported reading, it holds in 5 of 5 groups. Under (b) it holds in 5 of 7 comparisons, which is partial [27]. |
| fig4-range-greater-infraslow | reproduced | 15 of 15 maps by both range measures and under every reading [32]. |
| fig4-seed-maps-bilateral | reproduced | 18 of 18 maps. It is 17 of 18 with the frame mask or with SLC03 and SLC08 included [34]. |
| fig4-retrosplenial-anesthesia | partially_reproduced | All three signs hold in delta. In infra-slow the anterior difference has the wrong sign (-0.038) and the seed difference is about 0 (+0.002) [36, 38]. |
| fig4-somatosensory-anesthesia-infraslow | not_reproduced | All three signs are opposite to the paper (+0.165, +0.164, -0.101), in 7 of 8 mice each and under every reading [36, 40]. |
| fig4-somatosensory-anesthesia-delta | partially_reproduced | The criterion is met to the letter in the main reading, but by -0.003 (anterior) and +0.001 (visual), against a between-mouse SD of about 0.08. The result is "not reproduced" in 4 of 10 readings. I downgrade it because the signs cannot be told from zero [36, 42]. |
| fig4-visual-anesthesia | not_reproduced | None of the three delta signs holds in the main reading, and no reading gives all three [44]. |
| suppfig2-covariance | partially_reproduced | The two kinds of difference map agree in 6 of 6 cases. The inversion is absent because the correlation difference is already positive (+0.165). The order-2 filter gives not reproduced [46]. |
| fig5-seed-maps-bilateral | reproduced | 24 of 24 maps under every reading [49]. |
| fig5-interneurons-differ-alike-infraslow | not_reproduced | No cell type has both the posterior and anterior signs in the main reading, and at most VIP does in others [52]. |
| fig5-interneurons-delta | partially_reproduced | "Remote" read as (a) gives reproduced. Read as (b) it gives partial, because the VIP anterior difference is -0.009. The SOM posterior difference is only +0.011 [50, 54]. |
| fig5-som-distinct-from-pv-vip | not_reproduced | In the infra-slow band SOM and VIP are the closest pair (r = 0.89, against 0.56 for PV and VIP). The ordering fails in at least one band in every reading except rms with the order-2 filter [56]. |
| suppfig3-4-som-distinct | not_reproduced | PV and VIP are closest in 1 of 4 cases by rms and 0 of 4 by correlation [58]. |
| fig6-differ-from-random | partially_reproduced | 38 of 40 comparisons are significant, with 24 or 1000 random graphs. The exceptions are PV infra-slow efficiency and VIP delta modularity [62]. |
| fig6-wakefulness-infraslow-no-change | not_reproduced | Efficiency (corrected p = 0.0012) and transitivity (0.00036) differ, with the same direction in 8 of 8 mice. Only the one-graph-per-mouse reading gives no difference [64]. |
| fig6-wakefulness-delta | partially_reproduced | Efficiency, transitivity and CPL differ as stated. Modularity does not (+0.009, p = 0.36) [66]. |
| fig6-som-distinct | not_reproduced | All 6 directions against SLC hold but only 2 are significant, and 3 are needed for partial. This is borderline: delta CPL has corrected p = 0.0508, and two other readings give partial [68]. |
| fig6-pv-vip-lower-modularity | not_reproduced | 5 of 8 are lower. PV is significantly higher than SLC and SOM in infra-slow. No reading of O10 gives 8 [70]. |
| fig6-pv-vip-similar | not_reproduced | Infra-slow modularity differs (corrected p = 0.0011). Four readings give no difference: own regions, per mouse, pooled threshold and Allen communities [72]. |
| fig6-pv-vip-transitivity-trend | not_reproduced | 3 of 6 are lower. Both comparisons with SLC in delta go the other way in every reading. Six of 19 readings reach 4 of 6, which is partial [74]. |
| fig6-pv-vip-band-dependent | reproduced | Three comparisons are significant in infra-slow, all with PV, and none in delta. Four readings give none in either band [76]. |
| suppfig6-7-threshold-trends | reproduced | 13 of 13 significant differences keep their sign. Only signed strength gives partial (5 of 6) [78]. |
| suppfig8-disjoint-above-60 | partially_reproduced | Under (a), 2 of 10 group connectomes are already split at the 60th percentile. Under (b) the median graph gives reproduced, but 29% of runs are split at the 60th [80]. |
| fig7a-wakefulness-infraslow | not_reproduced | Anesthetized power is higher (0.281 against 0.253, p = 0.42) and is lower in only 3 of 8 mice. The sign reverses if SLC03 and SLC08 are included [84]. |
| fig7a-wakefulness-delta-biphasic | partially_reproduced | Anesthetized power is higher from 0.4 to 4.0 Hz with no return at any smoothing width. The "reproduced" labels in other readings rest on negative stretches of 0.05 Hz or less [86]. |
| fig7b-cell-types | partially_reproduced | The delta ordering holds. SLC is more than 1 SD from SOM and VIP in infra-slow [89]. |

## B. Problems

1. **[affects a conclusion] Only 99 of 226 runs are used (cell 3).**
   - Reading O16 (a) is every spontaneous run. The notebook takes the first three full runs per session and states this, but never tests whether the choice matters.
   - It lowers power for the Figure 6 claims judged on significance. fig6-som-distinct misses "partial" by one comparison at p = 0.0508.
2. **[affects a conclusion] The tissue mask appears to admit bone or cement in PV mice (`tissue_masks`, cells 9 and 30).**
   - The PV reference images show bright lateral-posterior wedges under visual, auditory and lateral somatosensory areas. The PV maps show sharp negative strips in the same place.
   - The 0.25 to 2.5 brightness bounds are the author's own, stated as an assumption. The only variant run ("frame") is looser, not stricter.
   - This could affect every claim involving PV: PV posterior differences, PV likeness, PV modularity and transitivity.
3. **[affects a conclusion] Graphs have 40 nodes, not 56 (`Study.nodes`, cell 9).**
   - Temporal association and auditory areas are absent, and visual falls to 8 nodes. The paper had 56 regions.
   - It is stated as an assumption. The "own regions" variant changes fig6-pv-vip-similar, fig6-pv-vip-band-dependent and fig6-pv-vip-transitivity-trend, but it confounds node count with group.
4. **[affects a conclusion] Runs are treated as independent (O6 a, `test`).**
   - This follows the claims file. In my simulation, three runs per mouse with an intraclass correlation of 0.5 gave false positives at 17 to 18% for a nominal 5%.
   - With one graph per mouse, almost nothing in Figure 6 is significant (1 of 30 in cell 78), so the significant Figure 6 results rest on this reading.
5. **[affects a conclusion] SLC03 and SLC08 are left out of the main analysis (`Study.sets`).**
   - O16 (a) says every run deposited. The exclusion is reasonable: the paper has 8 SLC mice, and the Figure 4 legend says "the same SLC mice" in both states.
   - It decides the sign of fig7a-wakefulness-infraslow, and it changes fig6-som-distinct and fig4-seed-maps-bilateral. Those outcomes depend on an assumption.
6. **[affects a conclusion] Sign-only criteria are graded on negligible differences (cells 42 and 54).** fig4-somatosensory-anesthesia-delta prints "reproduced" on differences of 0.003 and 0.001. The seed region itself goes against the claim (+0.068), and only 49% of pixels are negative.
7. **[affects a conclusion] PV results rest on few, dissimilar mice (cells 50 and 89).**
   - PV02 has an anterior infra-slow correlation of +0.46, against -0.06 to -0.19 in the other three.
   - PV delta power is 0.013 and 0.025 in two mice, but 0.0004 and 0.00013 in PV04 and PV05, below every SOM and VIP mouse. The PV part of the fig7b ordering therefore comes from 2 of 4 mice.
   - Normalizing by the group mean lets high-power runs dominate.
8. **[does not affect a conclusion] `biphasic` has no minimum stretch length (cell 86).** It prints "reproduced" for a negative stretch 0.02 Hz wide, and in one case for a stretch shorter than that. The main reading is unaffected.
9. **[does not affect a conclusion] The bleach fit uses the wrong mask (`process`, `regress`).** It averages every unsaturated frame pixel, including bone, where M1 and `expRegression` use the brain mask. Bleaching is small (median 4%), but the effect was not checked.
10. **[does not affect a conclusion] The low-motion variant is limited (`most_motion`).** It drops the four worst of the runs loaded, not of the dandiset. Three are PV04, so it mostly removes one mouse.
11. **[does not affect a conclusion] Cyan and violet can be misaligned within a run (cell 13, `regress`).** Frame counts differ by up to 10 in files that were used. Only the end of the run is padded, so later parts can be offset. The paper's pipeline also joins files this way.
12. **[does not affect a conclusion] Preprocessing substitutions are stated but not tested.**
    - They are a two-landmark similarity transform for the manual affine, least-squares motion for mutual information, a 5-pixel median filter for 4, and 0.08 mm pixels.
    - The atlas overlay looks plausible at the midline and front. Lateral fit is not measured.
13. **[does not affect a conclusion] Region count departs from O2 (a) (`SMALLEST`).** The claims file reads 56 per hemisphere, and the notebook uses 56 over both. Its projection has only 30 areas per hemisphere, and the paper's "56 total" allows this.
14. **[does not affect a conclusion] Points on the claims file.**
    - I found no misquotation in the passages I compared.
    - The fig4-somatosensory-anesthesia-delta criterion is lenient. It omits the seed region, although "more widespread increases in synchrony" suggests local increases too.
    - fig6-pv-vip-similar is strict, since one significant result in eight fails a claim of overall similarity.

**Checks that passed**
- On synthetic data, `regress` matched the formula in the linked code. `Rigid` recovered a known shift to within 0.005 pixels and 0.001 rad. `to_image` kept left and right for upright and rotated sessions.
- Efficiency, transitivity and CPL matched independent calculations. The order-10 filters were stable with the intended band edges.
- The Bonferroni counts (6, 20 and 104) are correct for the stated families.
- The random control has the same 0.4 density as the data.
- No claim involves a train and test split, so leakage does not arise.
- The archive API confirms 33 files, 1.07 TB and one published version. The files comprise 10 SLC, 4 PV, 5 SOM and 6 VIP mice, with SLC03 and SLC08 in one state only.

## C. What I could not check

- **Effect of using three runs per session.** Needed: Figure 6 and 7 results on all runs, or on a different set of three.
- **PV mask contamination.** Needed: the tissue mask drawn on each PV image, and PV results with a stricter upper bound (for example 1.5) or hand-drawn masks.
- **Registration away from the midline.** Needed: a lateral landmark error per session, or results after shifting and scaling the landmarks.
- **Motion and violet correction on real data.** Needed: motion traces, and variance before and after correction for a few runs. I tested the helpers on synthetic data only.
- **Whether the not-reproduced Figure 6 results reflect low power.** Needed: a mixed model with mouse as a random effect, and paired tests by mouse for the SLC comparison.
- **Interactions between open details.** Readings were changed one at a time, so combinations are untested.
- **The paper's own Figure 6 statistics and supplementary figures.** The supplement was not supplied, so those claims rest on sentences in the main text.
- **Stated chance levels.** The paper gives none for any selection, so there was nothing to compare.
