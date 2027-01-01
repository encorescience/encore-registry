## A. Outcomes

All 35 claims are tested and none is treated as blocked. My tally is 20 reproduced, 6 partially reproduced and 9 not reproduced. "Main" is the notebook's main reading.

| Claim | Outcome | Reason |
|---|---|---|
| learning-above-chance | reproduced | Means are 0.725, 0.758 and 0.622, all p ≤ 2.6e-5 against 0.5 (cell 20). |
| learning-decreases-with-uncertainty | reproduced | F = 13.49 (tolerance 12.37–15.11), p = 8.3e-6, and EF is lowest. |
| fig3a-delta-value-by-pair | reproduced | F = 39.78 with the event files' values. The fresh fit from 0.5 gives 42.57, also inside tolerance. Only a start at 0 falls outside (47.11), and the event files rule that start out. |
| fig3a-ef-smallest | reproduced | EF is below AB (p = 3e-17) and below CD (p = 3e-10), Bonferroni adjusted. |
| fig3ce-model-captures-choices | not_reproduced | The criterion is that no bin differs. Between 1 and 6 of 18 bins differ under every seed and reading. CD4 differs every time (0.82 observed, about 0.72 simulated). |
| fig4a-dorsal-striatum-ab-value | partially_reproduced | The putamen is significant (p = 0.0031). The caudate is not (minimum p = 0.016). |
| fig4a-accumbens-no-ab-value | not_reproduced | The accumbens is significant at 4.5–5.8 s (p = 0.0009), under every reading. |
| fig4b-visual-ab-value | partially_reproduced | The FFA is significant (p = 0.0009). OC is not (p = 0.016). |
| fig4-no-value-modulation-cd-ef | reproduced | None of the ten courses is significant in the main reading. One point (putamen CD) appears under O3 b with O4 b. |
| fig5a-striatum-signed-rpe | reproduced | All three regions are positive, t 4.7–5.4, under every reading. |
| fig5a-accumbens-unsigned-rpe | reproduced, fragile | Two negative points at 10.9–11.2 s (p = 0.0089), after the signed peak. It fails with O3 b, with the own fit from 0.5, in 9 of 43 leave-one-out runs, and in the cluster test. |
| fig5b-visual-signed-rpe | reproduced | FFA p = 0.0017 and OC p = 0.0033. It fails only with signed localizer weights (see B4). |
| fig5b-ffa-unsigned-rpe | not_reproduced | The effect is positive but minimum p = 0.0186 in 0–8 s (0.0167 in 0–16 s), under every reading. |
| fig5-unsigned-rpe-only-accumbens-ffa | not_reproduced | The putamen is negative at 4.1–6.2 s (p = 0.0016), under every reading. |
| figs1-m1-ab-value | reproduced | M1 p = 0.0024, and the other three regions are not significant. |
| figs12-presma-no-learning-modulation | not_reproduced | The CD differential is negative at 6.5–7.8 s (p = 0.0049), under every reading. |
| figs2-cortical-rpe | partially_reproduced | Three of four statements hold. The M1 unsigned effect misses (p = 0.056). |
| good-learners-34 | partially_reproduced | M10 (b) gives 31 or 32, and (a) gives 19. None gives 34. |
| fig6b-accuracy-all | reproduced | 68.9%, AUC 0.742 (OOB 0.729). See B1. |
| fig6b-accuracy-good | reproduced | 71.3%, AUC 0.749 (OOB 0.763). See B1. |
| rf-better-for-good-learners | reproduced | +2.4 points, and positive in 20 of 20 other splits. Always answering "optimal" gains 6.3 points. |
| rf-shuffled-labels | reproduced | 54.4% and 57.6%. The 200-permutation means (54.9 and 59.4) are also inside tolerance. One of five seeds misses by rounding. |
| rf-oob-matches-validation | partially_reproduced | Validation error for all participants is 31.1, below the 31.5 bound. The gaps are 0.5 and 1.1 points. |
| fig6c-uncertainty-tracks-delta-value | reproduced | Slope is positive and adjusted R² = 0.350 (tolerance 0.342–0.418), on all five seeds. Under O5 b it is 0.304, which is partial. |
| figs3a-uncertainty-all | reproduced | R² = 0.425 (tolerance 0.369–0.451). |
| fig6d-ranking-good | not_reproduced | The order is putamen, M1, accumbens, caudate, preSMA, FFA. One of five seeds reaches partial. |
| figs3b-ranking-all | not_reproduced, unstable | On the claim's own seed OC (8) ranks below the FFA (7), though their importances are almost tied (1.45 and 1.52). The four other seeds all give partial. |
| fig6d-random-region-last | partially_reproduced | The variable ranks last in both groups on the own seed. Its sign is not stable: good learners give −0.10 in one forest and +0.05 over five. |
| figs5a-removal-no-effect | reproduced | 8 of 8 comparisons are within 1 point, on all five seeds. |
| figs5b-isolated-sets-lower | reproduced | Regions only gives 6 of 6 lower. Keeping subject_id and Trial Sign gives 4 of 6, which is partial. See B2. |
| figs6a-accuracy-easy-hard | reproduced | Easy 72.9%, AUC 0.765. Hard 58.9%, AUC 0.630. One of five seeds exceeds the easy bound. |
| figs6b-ranking-easy | not_reproduced | DLPFC and putamen are last, and the FFA and OC are not both in the last three. OC is negative. |
| figs6c-ranking-hard | not_reproduced | M1 is first, the caudate is fifth and OC is sixth. One of five seeds gives partial. |
| figs4-single-trial-correlations | reproduced | 0.75, 0.77, 0.75 and 0.65, with all 36 positive. This holds only for the adopted estimate (see B3). |
| figs4-no-delta-value-correlation | reproduced | The largest \|r\| is 0.049 for M10 (b). M10 (a) gives −0.070, which fails. |

## B. Problems

1. **[affects a conclusion] Cell 64: the decoding accuracy does not show decoding from BOLD.**
   - Always answering "optimal" scores 70.7% for all participants and 76.9% for good learners. Both beat the forest (68.9% and 71.3%).
   - A forest given only subject_id and Trial Sign has AUC 0.756 in both groups, at least as high as the full model (0.742 and 0.749). Its accuracy is lower (66.2% and 66.3%).
   - The criterion makes these figures context only, so the outcomes stand. Any conclusion on fig6b or rf-better-for-good-learners must say this.

2. **[affects a conclusion] Cell 85: `keep()` records only the regions-only reading of figs5b.**
   - The stated ground is distance to the paper's bars, 3.0 against 6.3 points. That comes entirely from the good learners. For all participants the two readings are about equally far off (roughly 5 points each).
   - Better evidence exists. The authors' `RF_evalR2Rcontrolregions.R` loads `R2Rcheck_…` and has an `R2RcheckID_…` file commented out. By its name, the plotted version has no subject ID.
   - I accept regions only, but the partial result of reading (a) must be reported. Regions only also removes two strong predictors, so the drop is not due to the missing regions alone.

3. **[affects a conclusion] Cells 9, 10 and 92: the O2 reading was chosen by agreement with the authors' published matrix.**
   - It is stated as an assumption and is reasonable, with mean r = 0.89.
   - For figs4-single-trial-correlations it is partly circular, because the paper's values come from that matrix. The other three estimates all give not_reproduced.
   - The main accuracy claims do not depend on it.

4. **[does not affect a conclusion] `process`, O3 b weights for OC.** Signed localizer t-values are divided by the sum of their absolute values. Median OC t is negative, so the OC signal flips (r = −0.64 with the published matrix). The negative OC effects under O3 b are artefacts of this and should not count as evidence against fig4b or fig5b.

5. **[does not affect a conclusion] `deconvolve` and `test`, time axis.**
   - 54 samples spaced 1/3 s are labelled with `linspace(-2, 16, 54)`. Labels therefore run late by up to 0.33 s, and the true 8.0 s sample (labelled 8.2) is left out of the 0–8 s window.
   - The package labels its axis the same way.
   - This could have mattered for OC in fig4b, where t is still 2.52 at the last included point. The cell 34 figure shows no significant OC point there, so the main outcome holds. I could not check the other readings.

6. **[does not affect a conclusion] Forest rankings (cells 78, 79, 81, 89 and 90) vary strongly with the split.** Spread between forests on one split is small, but the order changes across seeds. The printed standard deviations understate the uncertainty. Each ranking conclusion should give the five-seed results.

7. **[does not affect a conclusion] Sample sizes differ from the paper.**
   - sub-032 has no transfer BOLD, one learning run and no localizer. sub-031 has one transfer run.
   - The forests therefore use 42 participants, not 43. The FFA and OC courses use 40 and 41.
   - "n 43" in the other regions includes sub-032 with a single run. The notebook prints the missing files but does not discuss the effect.

8. **[does not affect a conclusion] `qlearning.fit`.** It uses 750 draws per chain, against 50,000 iterations in the authors' code. R-hat exceeds 1.1 for sub-040. sub-046 is not in the fit because it has no events. The main results use the event files' own values, which replay to within 0.001 in learning and 0.0043 in transfer.

9. **[does not affect a conclusion] Templates and preprocessing.**
   - The accumbens, vmPFC and M1 masks are rebuilt with assumed thresholds, which is stated.
   - The accumbens centre is \|x\| = 10 mm, against 19 in the paper. This is printed but not discussed. Agreement with the published accumbens values is still 0.85.
   - Median vmPFC coverage is only 61%.

10. **[does not affect a conclusion] Claims file.** I found no misreading of the paper in the passages I checked. It leaves no rule for choosing between the two figs5b readings, or for seeds that disagree.

**Code checks that passed**
- The FIR design block matches the package's algorithm exactly (difference 0), and the ridge recovered a planted response (r = 0.997).
- The forest port found planted signal (81%, against 78% for scikit-learn) and was near chance on random labels (55% on 80 test rows).
- Single-trial estimates recovered planted amplitudes (r = 0.79–0.99).
- The tie rule for thirds matches `R2R_splitdifficulty.R`.
- Training and validation rows do not overlap. Trials of one participant fall in both sets, as in the paper's design.

**Archive check.** The API lists 1001 files. It confirms the missing BOLD for sub-031 and sub-032, and the missing task events for sub-012, 017, 018 and 046. No claim is blocked, and I agree that none should be.

## C. What I could not check

- **OC at the true 8.0 s sample in the other readings and at 4 Hz.** Printing t and p for the first sample labelled after 8 s would settle it.
- **Registration quality by eye.** The notebook gives only mutual information and coverage. Overlays for a few participants would help, above all those with T1 shifts over 20 mm (sub-023, 031, 038 and 045).
- **Direction of `Q_choice` in the transfer files.** Cell 5 checks only the absolute difference. Its sign agrees with the scheme label on 94% of trials, which is reassuring. A direct comparison with the replayed Q of the chosen face would confirm it.
- **Stability of the rankings beyond five splits.** Rank distributions over about 20 splits would show whether any printed order is distinguishable from noise.
- **Why the good-learner count is 31 or 32, not 34.** The authors' published label marks 32, and their assignment script is not in the repository.
- **`docs/protocol.md` and `docs/archives/`.** They were not among the supplied files, so I followed the instructions in the task message.
