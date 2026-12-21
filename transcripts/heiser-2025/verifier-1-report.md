**Verifier report, round 1: Heiser et al. 2025 on DANDI:001184 (0.240829.1458)**

The claims file has 45 claims. The notebook tests 16, one of them only in part (fig1g, firing-rate part blocked), and marks 29 as blocked.

### A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig1e-expert-licking | reproduced | Cell 25: the mean over 20 mice is 88.8% of licks in zones, and 20 of 20 mice are above 60%. Anticipatory lickers average 84.3%. |
| fig1g-performance-neural-correlations | partially_reproduced | Cell 33, early phase: place cell ratio r = 0.75 [0.47, 0.90]; within-session stability r = 0.86 (all cells) and 0.51 [0.09, 0.78] (place cells). Two of three metrics hold. Firing rate was not computed. |
| figs2-no-licking-speed-change | reproduced | Cell 27: no between-group comparison reaches p < 0.05 under Tukey (either reading) or Bonferroni, for speed or licks. The closest is healthy speed, Tukey p = 0.052. |
| fig3a-outcome-groups | partially_reproduced | Cell 21: both readings give 4 No Recovery and 5 Recovery, matching Table S2. Mouse 108 (early 0.775, late 0.697) falls outside the rule's classes; the paper's own animal_groups.csv gives the same late value of 0.697. One mouse differs. |
| fig3a-performance-time-course | reproduced | Cell 23: interaction F(22, 181) = 5.87, p = 2e-12. On day 3, No Recovery vs Sham p = 0.0001 and Recovery vs Sham p = 0.0006. |
| fig3d-decoder-healthy-above-chance | partially_reproduced | Cell 37: sensitivity is above chance in all three groups. Accuracy is above chance in Sham and No Recovery, but not in Recovery (Bonferroni p = 0.089; 0.090 without mouse 89). The per-mouse test excludes no mouse, while the paper excluded one. |
| fig3de-decoder-early-loss | partially_reproduced | Cell 39: all three required comparisons hold under the within-phase Tukey reading (p = 0.004, 0.004, 0.004) but not under the all-cells reading (accuracy p = 0.062, 0.067). Only 1 of 6 values is within tolerance (Recovery accuracy 12.40); sensitivities are 3 to 6 points high (problem 2). |
| fig3de-decoder-recovery-late | partially_reproduced | Cell 39: late accuracy 22.19 is within tolerance; late sensitivity 88.10 is outside 83.5 ± 1.9. Late vs early holds for accuracy only, and only under paired Bonferroni (p = 0.018; Tukey all-cells 0.64). Sensitivity p = 0.075. |
| fig5b-mean-correlation-unchanged | reproduced | Cell 42: no early or late between-group comparison reaches p < 0.05 under either Tukey reading. |
| fig5c-synchronous-pairs-place-cells | partially_reproduced | Cell 44: part 2 holds under reading (b) (21.3% of place cell pairs above the percentile vs 4.36% of noncoding pairs) and fails under (a) (3.5% share). Part 1 fails: the largest CDF gap is at the 87.6th percentile, not near the 95th. |
| fig5d-synchronous-place-cell-pairs | partially_reproduced (weak) | Cell 46: with the Methods place cells, no comparison holds under any cut or measure. Only the code-parameter place cells give Sham vs No Recovery early p = 0.038 (within-phase Tukey), with values 17.34 and 8.81 in tolerance. Recovery early vs late fails everywhere. This is one pass among about 18 tries. |
| figs5b-noncoding-synchronous-pairs | partially_reproduced | Cell 48: all four values are within tolerance (4.35, 4.95, 4.22, 4.86). Early Sham vs No Recovery p = 0.040 (within-phase Tukey); late p = 0.054. Without mouse 63, neither holds. |
| fig5e-spatial-synchrony-decline | partially_reproduced | Cell 50: No Recovery early is below Sham early (p = 0.0003). No Recovery early vs its own healthy value fails (paired p = 0.071; Tukey 0.27). |
| fig5g-sham-reward-zones | reproduced | Cell 52, reading (c): far 22.85 and in 48.59 are both within tolerance, and in > far at p < 1e-4. Under reading (a), far = 15.9 is outside tolerance. |
| fig5g-recovery-close-fields | partially_reproduced | Cell 54, reading (a): close > in (p = 0.019), close > far (p = 0.005) and Recovery > Sham for close fields (p = 0.0045) all hold, and close is not the largest bin in Sham or No Recovery. Far = 20.41 is outside 16.1 ± 2.9. Under reading (c), which is the one that reproduces fig5g-sham, nothing holds. |
| figs5a-distance-synchrony | reproduced | Cell 56: pooled r = -0.032, within -0.04 ± 0.1 (reading b; reading a needs tracked cells). |
| figs1-spheres-under-window, figs1e, figs1f, fig1f, figs1h, figs1g, figs1d, figs1c | blocked (data_missing) | The archive's API lists 309 assets, all session NWB files with ophys and behaviour. There is no histology and no red channel; TwoPhotonSeries is empty (cell 16). |
| figs2-transient-motor-deficit, figs2c-open-field | blocked (data_missing) | No sensorimotor or open-field data in any asset. |
| fig1j, fig1l, fig1k, fig2b, fig2c-early, fig2c-late, fig2d-sham, fig2d-stroke, figs3, fig3b, fig3f, fig4a, figs4c, fig4b, fig4c, fig4g-similarity, fig4g-drift, figs6 | blocked (data_missing) | No cross-session cell matches: none in the one file walked (cell 16), none in the asset metadata. ROI masks and reference images are present, so new matching could be built, but that would replace the paper's hand-confirmed tracking with a different method. |
| figs8-no-sex-difference | blocked in the notebook; partly testable | Sex is in the DANDI asset metadata and matches Table S2 (males 33, 69, 91, 93, 116). The VR performance part (mixed model of sex and time on si_perf) could have been run. Sphere counts, stable place cells, PVC slope and similarity are blocked. |

### B. Problems

1. [affects a conclusion] Cells 3, 4 and 13: two sessions failed on network errors and were dropped without a retry (mouse 83 on 2021-07-24, mouse 90 on 2021-07-30). Cell 13 then reports them as Table S2 counts "not in the dataset" (661, 573), which reads as a data problem when the files exist in the archive. Mouse 83's lost session is early-phase: its day-3 value is NaN, its early mean is 0.865 against the code's 1.135, and Sham has n = 10 on day 3. Several Recovery comparisons are marginal (p = 0.056, 0.075), so the missing Recovery session may matter.
2. [affects a conclusion] `rz_bins_widened` and `within_session_decoder` mark 42 bins as reward zone, so chance is 52.5% (empirical 53.0%, cell 35) against the paper's 43.75%, which corresponds to 35 bins. The notebook prints the mismatch but runs no zone definition that matches the paper's chance; without widening it would be 32 to 34 bins. This inflates every sensitivity value and is why fig3de values fall outside tolerance. The claims file itself is inconsistent here: its header gives both widened zones and a 43.75% chance, which cannot both hold for the Methods zones. I am reporting this, not correcting it.
3. [affects a conclusion] `posthoc`: reading (b) of the Tukey family uses paired t-tests with Bonferroni for phases within a group, not Tukey-Kramer as the claims header's reading (b) says. The docstring states this. fig3de-recovery-late accuracy holds only under this test.
4. [affects a conclusion, possibly] Cell 18 finds ROIs with dF/F in the hundreds of thousands (mouse 85 on days -8, -6 and 26; mouse 41 on day 17). They stay in place-cell detection (`noise_sigma` bins over min to max), the decoder and correlations, and no run without them is shown. Mouse 85's low healthy accuracy (11.1%) contributes to Recovery failing fig3d.
5. [does not affect a conclusion] `within_session_decoder` picks the top-100 cells by stability computed on all trials, including the held-out trial. This is mild leakage between training and test data.
6. [does not affect a conclusion] Cell 6 prints `False` for both session_description checks and never explains it. The likely cause is the two failed rows: `phase_methods(NaN)` returns "late", so those rows are also counted as late in that table. The analysis set `df` excludes them.
7. [does not affect a conclusion] `posthoc`, `loc_tests` and cell 23 run Tukey tests one-way and treat cells as independent. `loc_tests` also ignores that in, close and far sum to 100% per mouse. `rm_anova` drops mice missing a phase, and a random-intercept mixed model stands in for Prism's GG model. All of these are stated as assumptions, and the decisive p-values are far from 0.05.
8. [affects a conclusion] figs8 is blocked although its VR-performance part is testable: sex is in the archive, and the helper defines `MALE` but never uses it.
9. [affects a conclusion] fig1g's firing-rate part is blocked as data missing. CASCADE is a public tool and could be run on the files' dF/F at 30 Hz, so this caps the claim at partial without need.
10. [does not affect a conclusion] fig5d and fig5g: the passing results come from picking among several readings and variants, and no single fig5g reading supports both the Sham and the Recovery claim.
11. [does not affect a conclusion] Rescaling the 18 short-position sessions (`rescale_position`) is an assumption, but cell 14 supports it: the zone entries match after scaling. The file's si_perf cannot be recomputed from the licks (cell 17), but it matches the code's per-mouse values (r = 0.989 and 0.999), so using it is sound.
12. Synthetic tests of `transient_mask`, `noise_sigma`, `detect_fields`, `within_session_stability`, `align_day` and `rz_category` gave the expected results.

### C. Not checked, and the output that would settle it

- The phase of mouse 90's lost session, and whether the decoder and Fig 5 Recovery results change with both lost sessions restored: a retry of the two assets.
- Which rows fail the cell 6 description checks: print the mismatching rows.
- Sensitivity values and fig3de comparisons with unwidened zones: print the chance level and the per-group values.
- The effect of the artefact ROIs: rerun mouse 85's and mouse 41's sessions without ROIs where |dF/F| > 50.
- Whether mouse 89's low healthy accuracy (5.0%) is tied to its five rescaled sessions: print accuracy split by rescaled vs not.
- Recovery early vs late under true Tukey-Kramer (RM error term): add that test.
- Absence of matching tables in all files, not one: list the `processing/` and `analysis/` groups of every file.
- Whether `reference_images` include a red channel showing microspheres (figs1-spheres): print their names and shapes.
- Whether the place-cell ratio (about 5 to 8% of imaged cells) fits the paper's Fig 1G: the text gives no value, so plot values would be needed.
