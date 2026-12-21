# Verifier report: Li et al. 2021 (eLife 10:e67638), Dryad 8931zcrq7 v124618, round 1

The claims file has 47 claims: 40 tested, 7 blocked. My outcomes: 37 reproduced, 2 partially reproduced, 1 not reproduced, 7 blocked.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| figs1-1-ctb-dr-acc-projection | blocked (data_missing) | The deposit has no images or counts (cell 15). I confirmed this on Dryad: 17 files, all per-figure behaviour or photometry workbooks plus one readme. |
| figs1-2-opsin-expression-specificity | blocked (data_missing) | No colocalisation counts anywhere in the deposit, so no part can be tested. |
| fig1ef-light-responses | blocked (data_missing) | No slice recordings in the deposit. |
| fig1g-chr2-dr-no-allogrooming-change | reproduced | Cell 19: t(14) = ∓0.340, p = 0.739 and t = 0.279, p = 0.785; both p ≥ 0.05. |
| fig1h-enphr-dr-allogrooming-reduced | reproduced | Cell 21, reading G1: t = 7.293 and 6.327, exactly as printed, both p < 1e-4. |
| fig1i-chr2-dr-no-sociability-change | reproduced | Cell 23: interaction F = 0.246 and 0.233 (as printed); light effect p = 0.48 and 0.68. |
| fig1j-enphr-dr-sociability-reduced | reproduced | Cell 25: interaction F = 22.959 and 33.771 (exact). eNpHR on < off with Tukey p < 1e-4; mCherry Tukey p = 0.981 and 0.879 (exact). |
| fig1k-chr2-dr-no-open-field-change | reproduced | Cell 27: all light and interaction p ≥ 0.155. |
| fig1l-enphr-dr-open-field-inconclusive | reproduced | Cell 29: all light and interaction p ≥ 0.087; male eNpHR Tukey p = 0.785 (exact). |
| figs1-4-chr2-dr-control-behaviours | reproduced | Cell 31: none of the six tests or two light effects has p < 0.05. |
| figs1-4b-enphr-dr-chasing-reduced | reproduced | Cell 33, G1: male t = 8.086 (exact). Female t = 9.022, p < 1e-6, which fits the printed BF of 53961 and not the printed t of −1.092. |
| figs1-4d-enphr-dr-selfgrooming-unchanged | reproduced | Cell 35: no test has p < 0.05. |
| figs1-5-dr-inhibition-not-lasting | reproduced | Cell 37: all 8 tests significant; all 6 expected t within tolerance (e.g. −11.702 against −11.707). |
| fig2c-chr2-acc-terminals-no-allogrooming-change | reproduced | Cell 39: p = 0.992 and 0.539. |
| figs2-1a-chr2-acc-terminals-chasing-selfgrooming | not_reproduced | Cell 41: female chasing t(14) = 2.458, p = 0.0276, as the paper itself printed. The claims file says in advance that this absence claim then fails. |
| fig2d-enphr-acc-terminals-allogrooming-reduced | reproduced | Cell 43, G1: t = 8.441 and 12.174. |
| figs2-1b-enphr-acc-terminals-chasing-reduced | reproduced | Cell 45: t = 14.635 and 9.384 (exact). |
| figs2-1d-enphr-acc-terminals-control-behaviours | reproduced | Cell 47: no judged test has p < 0.05; male centre-time Tukey p = 0.086 (exact). The female data are compromised (problem 1). |
| fig2e-chr2-acc-terminals-female-sociability | reproduced | Cell 49: female interaction F = 6.297, p = 0.025; ChR2 Tukey p = 0.033 (pooled); mCherry p = 0.975. Male interaction F = 3.556, p = 0.080. |
| fig2f-enphr-acc-terminals-sociability-reduced | reproduced | Cell 51: F = 10.843 and 65.062 (exact); eNpHR Tukey significant; mCherry not. |
| fig2g-chr2-acc-terminals-no-open-field-change | reproduced | Cell 53: all p ≥ 0.37. |
| figs2-2-acc-inhibition-not-lasting | reproduced | Cell 55: all 8 significant; 5 expected t within tolerance. The male 24 h data are compromised (problem 1). |
| figs3-1-dreadd-expression-specificity | blocked (data_missing) | No counts in the deposit. |
| fig3d-gq-cno-increases-firing | blocked (data_missing) | No recordings. |
| fig3f-gi-cno-reduces-excitability | blocked (data_missing) | The Figure 3 workbook has only sheets 3G, 3H and 3I; no rheobase or spike-count values. |
| fig3g-gi-cno-allogrooming-reduced | reproduced | Cell 59: interaction F(2, 19) = 8.433 and F(2, 20) = 10.778 (exact). Gi Tukey p = 0.0019 and 0.0007; Gq and Dio p ≥ 0.97. |
| fig3h-gi-cno-sociability-reduced | reproduced | Cell 61: F = 2.990 and 8.923 (exact). Gi Tukey p = 0.046 and 0.0008; Gq and Dio p ≥ 0.31. |
| fig3i-dreadd-open-field-inconclusive | reproduced | Cell 63: no judged p < 0.05; male treatment p = 0.052. |
| figs3-2-dreadd-control-behaviours | reproduced | Cell 65: no judged p < 0.05. |
| figs4-1-gcamp-specificity | blocked (data_missing) | No counts in the deposit. |
| fig4e-dr-activity-allogrooming | reproduced | Cell 69: t = −5.967 and −7.420 (exact). |
| fig4f-dr-activity-approaching | reproduced | Cell 71: t = −19.871 and −8.448 (exact). The female values are compromised (problem 1). |
| fig4g-dr-activity-sniffing | reproduced | Cell 73: male p = 0.0109 (printed 0.011); female t = −3.698, within tolerance. |
| fig4hi-dr-activity-not-selfgrooming-running | reproduced | Cell 75: all four p ≥ 0.35. |
| fig4-gfp-controls-no-change | reproduced | Cell 77: all ten p ≥ 0.14. |
| figs4-2-dr-activity-falls-before-end | reproduced | Cell 79: four t exact; sniffing not significant under both tail readings. |
| fig5e-acc-5ht-release-allogrooming | reproduced | Cell 81: t exact. |
| fig5f-acc-5ht-release-approaching | reproduced | Cell 83: t exact. |
| fig5g-acc-5ht-release-sniffing | reproduced | Cell 85: t exact. |
| fig5hi-acc-5ht-not-selfgrooming-running | reproduced | Cell 87: all p ≥ 0.49. |
| fig5-gfp-controls-no-change | reproduced | Cell 89: smallest p = 0.0549 (male sniffing, printed 0.055). |
| figs5-1-acc-5ht-falls-before-end | reproduced | Cell 91, reading T1: all six significant and within tolerance. Under T2, female sniffing p = 0.084. |
| figs5-2-metergoline-blocks-sensor | partially_reproduced | Cell 93: F = 40.427 and 31.760 (exact). Veh-after exceeds every other cell (Tukey p < 0.003). In males, Veh-before vs Met-before has Tukey p = 0.043, so "the other three do not differ" fails. The criterion has no case for this (problem 5). |
| fig6cd-dpat-rescues-consolation-sociability | partially_reproduced | Cell 97: the post hoc pattern holds in all four cases under A1 and A2. Male sociability interaction F = 8.12 (A1) against 12.622 ± 1.262, out of tolerance; A2 is worse, with three of four F out. |
| figs6-1ab-dpat-reduces-cno-impact | reproduced | Cell 99, reading D2 (differences as deposited): t = 2.375, 2.638, 2.727 and 2.273, all p < 0.05. |
| fig6fg-mdl-no-rescue | reproduced | Cell 101: no interaction (A1 or A2) and no difference test has p < 0.05. A1 F values match exactly. |
| fig6eh-pharmacology-control-behaviours | reproduced | Cell 103: 0 of 36 effects significant under A1, the design whose F values match the legends exactly. Under A2, MDL male centre-time treatment p = 0.044 (problem 4). |

## B. Problems

1. **[affects a conclusion]** Cells 8–12 find deposited values that cannot be independent measurements. The verdict code never takes them into account, so those claims are marked reproduced on values that are copied or edited.
   - **Fig 2H, female centre time.** The eNpHR column repeats the mCherry column in 6 of 8 OFF and 4 of 8 ON cells. The cells that differ do so by whole numbers (1, 4, 10).
   - **Fig 2 S1F, female distance.** Same pattern; the differences are 1000, 2000 and 3000. Affects figs2-1d.
   - **Fig 2 S2, male 24 h allogrooming.** All 7 values equal the Fig 2D female mCherry light-on values in order. Affects figs2-2.
   - **Fig 4, female approaching.** "After" equals sniffing "after" plus 0, 1 or 2 for 4 of 6 animals; "before" equals sniffing "before" divided by 10 or 100. Affects fig4f.
   - **Fig 5, female selfgrooming.** It repeats Fig 4 female selfgrooming (a different sensor, region and set of animals), with sign flips and shifted digits. Affects fig4hi and fig5hi.
   - **Open field and Figure 3.** (OFF, ON) pairs are shared between different animals across experiments in 1K, 1L, S1-4E and S2-1E (fig1k, fig1l, figs1-4, figs1-4d, figs2-1a). Figure 3 values with 9–10 significant digits are shared between animals (fig3g, fig3i, figs3-2).

   The statistics still match the paper, so the criteria are met. But a "reproduced" here means the deposit matches the printed numbers, not that independent data support the claim. Each affected claim should say so.
2. **[does not affect a conclusion]** Claims-file misreading, fig6cd. In the Figure 6D legend the male "treatment 1" F and the interaction F are both printed as 12.622 (with different BFs). The claims file uses 12.622 as the expected interaction F without noting the possible copy error, as it did for similar repeats elsewhere. The deposit also does not match the other male 6D statistics:
   - drug F: 2.47 (printed 4.993)
   - treatment F: 16.30 (printed 12.622)
   - Veh + Saline vs 8-OH-DPAT + CNO Tukey: p = 0.335 (printed 0.788)

   So the partial outcome reflects a real mismatch whichever printed value is right.
3. **[does not affect a conclusion]** Fig 6 S2B, female distance (cell 103). The printed F values are 0.121, 0.017 and 0.238; the deposit gives 0.272, 0.007 and 0.059 under A1. It is an absence claim and nothing is significant, but the notebook does not record the mismatch.
4. **[does not affect a conclusion]** Cells 101 and 103. For fig6eh and fig6fg the verdict counts only reading A1, while the claims file says to judge under A1 and A2. The code comment cites the printed df as the reason. The stronger reason, which the outputs show, is that A1 reproduces every printed F in 6E–6H and Fig 6 S2 A, C and D exactly. With A1 so supported, I accept that reading. Under A2 alone, fig6eh would be not_reproduced (MDL male centre-time treatment p = 0.044).
5. **[does not affect a conclusion]** Cell 93, figs5-2. The verdict code labels "interaction plus Veh-after above all others" as partial. The criterion defines partial only as "pattern holds with an F outside tolerance", so this is the author's own rule. I reach the same outcome on the claim's substance: in males Met-before vs Met-after has p = 1, and the failing contrast is a 0.005 dF/F difference at baseline.
6. **[does not affect a conclusion]** `L.drug` and cell 95. Reading A2 pairs saline and CNO rows by their order in the sheet. Cell 6 shows that this pairing reproduces all 16 per-animal difference lists in Fig 6 S1, so the pairing comes from the data and is not invented.
7. **[does not affect a conclusion]** Cell 10. The chance-coincidence estimate assumes values are spread uniformly over their range. For centre time (9.86 expected) that understates chance collisions in a concentrated distribution. The distance estimate (0.08 expected, 43 repeated values observed) is robust. The paper states no chance level, so there is nothing to compare against.
8. **[does not affect a conclusion]** I tested the helpers on synthetic data. `mixed_anova` matches pingouin for the group effect, the interaction, and the within effect with equal groups. With unequal groups the helper uses type III for the within effect and pingouin does not; the type III choice is confirmed by the exact match to the printed Figure 3I treatment F(1, 19) = 4.305. `between_anova` and `between_tukey` match statsmodels' type III ANOVA and Tukey HSD. The pooled-covariance Tukey in `mixed_posthoc` reproduces the printed post hoc p values in 1J, 1L, 2E, 3G and 3H.

## C. Not checked

- **Whether the values were parsed correctly.** I could not re-read the workbooks, so cell-by-cell parsing is unverified (for example, `groups()` reads every numeric cell below the header). A per-group listing of animal IDs and values, at least for the sheets in problem 1, would have allowed it.
- **SHA-256 digests.** Dryad's file listing did not give digests in what I parsed. An output in cell 3 comparing each digest to the API value would have confirmed the files.
- **Photometry windows and baseline (W1, W2, B1, B2).** These could not be checked because the deposit holds only per-animal before and after means.
- **How the author interpreted the integrity checks (cells 8–12).** The conclusion cells were removed. A per-claim flag naming which tested claims rest on the anomalous panels would have made the effect on each verdict explicit.
