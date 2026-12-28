## Verifier report, round 1: Quarta et al., EBRAINS:C8P7-6X0

- **Scope:** all 34 claims in the claims file are covered, 31 tested and 3 blocked.
- **Data behind every tested claim:** 30 of the paper's 78 movements and 3 of its 6 mice. gcamp31 contributes only 4 movements.
- **Term:** "main" means the notebook's `rules / zero / both` processing.

### A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig1d-motor-cortex-each-rtg | reproduced | 7 of 8 recordings cross at every attempt (29 of 30 overall). The criterion hardly discriminates: the same rule fires at 0.68 of other times (cell 18). |
| fig2ab-bilateral-increase | reproduced | Both hemispheres are above rest in all three later windows, in 12/12 variants and in each mouse. |
| fig2d-premovement-medial-to-lateral | partially_reproduced | Left: medial leads (-0.44 against -0.40 s, pixel r 0.20). Right: tied at -0.52 s, r -0.03. |
| fig2ab-late-rostrolateral-increase | reproduced, marginal | Left is 1.61 against 1.59%, carried by SSp-n_L alone; right is 2.27 against 1.68%. It holds in 6/12 variants and 1 of 3 mice. |
| fig2e-contralateral-bias | partially_reproduced | All four areas are positive but rank 18, 8, 13 and 5. VISpm, VISp and RSPagl are largest, and 21 of 22 areas are positive, against "only a small part". |
| fig2g-errors-diverge | blocked (metadata_insufficient) | No error movement is timed or labelled. |
| fig2g-errors-no-lateral-spread | blocked (metadata_insufficient) | Same reason. |
| fig3cd-vigorous-and-modest-areas | partially_reproduced | RSPd_L is below SSp-bfd_L in the move window (1.04 against 1.23%), and RSPd_R is below on PeakMax. The other four areas exceed it. |
| fig3-homologous-areas-comparable | reproduced, uninformative | No pair differs (all p about 1). A difference of 1.54% was needed, against mean activity of 1.63%. |
| fig3cd-gfp-control | blocked (data_missing) | There are no GFP recordings. |
| fig4a-all-areas-movement-associated | reproduced | 44/44 pass, also using only samples after -1 s, at 4.1 to 21.4 times threshold. |
| fig4a-motor-highest-peakmax | not_reproduced | SSp-ul_R, SSp-un_R and SSp-ll_R lead; MOp and MOs rank 14 to 27. This matches the paper's own Figure 4A, not its sentence. |
| fig4b-half-peak-before-onset | reproduced | The mean over areas is -0.151 s, which meets reading (b). On the mean trace, 5 areas are at or after 0. |
| fig4-threshold-crossing-time | reproduced, marginal | 485 and 476 ms on the mean trace, against a lower limit of 467. Single-movement readings give 288 and 112, and the causal filter fails at 457. |
| fig4b-peak-after-onset | partially_reproduced | Somatosensory areas (0.59 s) and CFA_R (0.48 s) are later than the others (0.28 s), but VISal_R peaks at 0.00 s. See B2. |
| fig4b-latency-variability | reproduced | SD 83 against 285 ms (mean trace) and 234 against 265 ms (single movements). |
| fig4c-anova-window-area | partially_reproduced | Window p = 1e-166; interaction F = 1.20, p = 0.10. |
| fig4c-rest-to-move-increase | partially_reproduced | 11 of 22 named areas are significant (34-area family), 12 with 44 areas. |
| fig4c-rest-to-premove-increase | not_reproduced | 0 of 34 and 0 of 44 are significant. All 44 differences are positive, so low power is a plausible cause. |
| fig4c-no-premove-increase-few-areas | reproduced, uninformative | None of the six differs, but neither does any of the 34 areas, so the paper's contrast is absent. |
| fig5-ward-distance-lowest-at-onset | not_reproduced | The minimum is at -1.64 or 1.48 s under every reading, and there is no dip at -0.28 s. |
| fig5-correlation-rise-and-fall | partially_reproduced | Mean r is 0.805, 0.775 and 0.514: the fall holds, the rise does not. |
| fig5-four-clusters-in-grasp | partially_reproduced | Four clusters at a cut of 4 under one reading (mean, rows), with different and largely one-sided membership. |
| fig5-snout-anticorrelation | reproduced, very weak | 2 of 160 pairs are negative (lowest -0.02), with none negative at onset. It fails with the causal filter and with raw data. |
| fig5-seed-pixel-agrees | not_reproduced | All four seeds fall from baseline to onset with averaged matrices. See B1. |
| fig5-seed-anticorrelated-networks | reproduced, weak | Negative pixels are 0.6% left and 13.6% right, against 0 at onset. The median r is +0.26, so these are hardly two networks across both hemispheres. |
| fig6-kinematics | reproduced | 56.03 mm, 0.72 s and 16.7 peaks with 5-frame speed smoothing. Unsmoothed, peaks are 32.4 and fail. |
| fig7a-only-eight-areas | not_reproduced | No reading with the peak sought to 1.5 s gives a majority of the 8 areas. |
| fig7b-peakmax-speed-peaks-ipsilateral | not_reproduced | Coefficients are -0.13, +0.27, -0.07 and -0.09; lowest adjusted p is 0.31. Only CFA_L's interval excludes the paper's value. |
| fig7d-peakmax-pathlength-cfa-ipsilateral | not_reproduced | r = 0.09 [-0.28, 0.43], which excludes -0.39. |
| fig7cd-slope-rfa-contralateral | not_reproduced | r = 0.17 and 0.08; both intervals exclude the paper's values. |
| fig7d-peak-latency-rfa-contralateral | not_reproduced | r = 0.19 (interval includes 0.46) and -0.08 (interval just excludes 0.43). |
| fig7c-peak-latency-speed-contralateral | not_reproduced | MOp_R -0.32, p 0.086 uncorrected, compatible with the paper. CFA_R is -0.02. |
| fig7c-peak-latency-ssp-ll-contralateral | not_reproduced | r = 0.09 [-0.28, 0.44], not significant but compatible with 0.41. |

### B. Problems

1. **[affects a conclusion] Seed-pixel claim scored on one reading (cell 64, `fn`).** It uses only the area seed with averaged matrices. The claims file allows Fisher's z too, and that gives partially_reproduced in the main processing. Other claims take the best reading. The choice is not stated as an assumption. Cell 58 also hard-codes one reading, but there all readings agree.
2. **[affects a conclusion] Filter phase (D3) is treated as a variant, though the claims file lists it as a reading.** With the causal filter:
   - fig4b-peak-after-onset becomes reproduced.
   - fig5-snout-anticorrelation and fig4-threshold-crossing-time become not_reproduced.

   Each flip rests on about one frame or on correlations of about 0.02. These outcomes should be marked as resting on an assumption.
3. **[affects a conclusion] Component removal (D1) drives many outcomes (`judge_components`, cell 14).** The 50% share, top 2% of pixels, 15% vessel map and 0.3 mm edge are the author's. They are stated as assumptions and reasonable, but 14 to 18 of 40 components are removed.
   - With no removal, the outcome changes for late-rostrolateral, contralateral-bias, vigorous-areas, motor-highest, ANOVA, rest-to-premove, correlation-rise, snout and seed-pixel. Four-clusters changes only with the causal filter.
   - The raw ANOVA interaction (F = 7.38) is close to the paper's 7.786.
   - Changing only the share (0.4 or 0.6) also flips several.
4. **[affects a conclusion] The paper's third removal rule never acts.** "noisy 0" is printed for all three mice. The measure needs a component to be both widespread and below the median peak, and the notebook does not comment that it selects nothing.
5. **[may affect a conclusion] NMF did not converge.** All three mice stop at the 200-iteration cap. The gcamp30 residual is 24%, with ΔF/F0 from -45 to 57%, and that mouse holds 11 of 30 movements. The warning is suppressed, and no longer run or other start was tried.
6. **[may affect a conclusion] NMF input differs from the Methods without being stated.** The paper factorizes all 40,000 pixels. Cell 14 uses only the 17,672 pixels in the 44 areas, which also changes each trial's minimum offset and the edge components.
7. **[affects interpretation] Two claims of absence pass through low power.** These are homologous-areas and no-premove-increase. The notebook prints the 1.54% detectable difference for the first only.
8. **[affects interpretation] fig1d would pass by chance.** At the notebook's 0.68 reference rate, I calculate about a 96% chance that at least one of the eight recordings crosses at every attempt, assuming independence. The reference uses the deposited trace without NMF and may include unlisted attempts.
9. **[affects interpretation] Figure 7 has little power.** By the notebook's own figures, passing Bonferroni needs |r| of 0.57, with a 12 to 43% chance if the paper's values are true. A non-significant result alone is not evidence against the paper; the intervals are more informative.
10. **[may affect a conclusion] Weak clock evidence for `gcamp31_0228_4`.** Its step at lag 0 is 0.05% (rank 79 of 151). It is kept with a stated reason, but no result is shown without it. It is half of gcamp31's movements.
11. **[does not affect a conclusion] Larger undershoot than the paper.** Main traces fall to about -2.5 to -3.5% at 2 s (cell 15), against roughly 0 to -1% in Figure 3C and 3D. The notebook does not mention it; residual haemodynamics or the subset could explain it.
12. **[does not affect a conclusion] Noisy single-movement half-peak latency.** Its mean of -0.70 s comes from first crossings sought from -2 s, probably baseline excursions. The mean trace already decides both claims that use it.
13. **[does not affect a conclusion] The 1.1 s variant is pooled with the readings in `kin_verdict` (cell 72).** It is excluded for fig7a. No Figure 7B to 7D outcome changes.
14. **[does not affect a conclusion] SSp-m and SSp-n labels.** The PNG and the tables disagree, and the tables' names are used with a good reason. The SSp-m seed claims were not run with the labels swapped.
15. **Claims file, reported and not corrected.**
    - I found no misreading of the paper in the passages I checked.
    - fig2d defines no outcome for mixed results.
    - The snout and anticorrelated-network criteria set no minimum size, so trivial negatives pass.
    - Reading (b) of fig4b-half-peak is lenient for "across all responsive areas".

**Checks that passed:**
- **Statistics:** on synthetic data, `mixed_anova` matched pingouin (F, epsilon, corrected p), `tukey` matched SciPy, and `correlate` matched SciPy's Spearman.
- **Measures:** `response`, `crossing_time`, `kinematics` and the window lengths gave the expected values.
- **Data handling:** I found no hard-coded results, unit errors or train/test leakage. The duplicated coordinate files are correctly counted once.

**Blocked claims, checked on the archive:**
- The listing has 96 objects: nine recordings, all named gcamp30, gcamp31 or gcamp39, and one descriptor.
- The descriptor describes only GCaMP6f mice and gives coordinates for "selected successful movements". Unlisted attempts therefore cannot be assumed to be errors.
- Error trials might be scored by eye from the videos. That would be new annotation, not a test of the deposited data.
- For the GFP claim only the GCaMP half exists, so no part of the comparison can be tested.

### C. What I could not check

- **Component choice.** Maps of the 40 components per mouse, with the vessel map, the rule each met and the variance removed, would show whether the rules match the paper's by-eye criteria.
- **NMF stability.** Main outcomes at 1,000 or more iterations, from another start, and on all 40,000 pixels.
- **Influence of the doubtful recording.** Main outcomes without `gcamp31_0228_4`.
- **Uncertainty of marginal results.** Bootstrap intervals over movements for the left late-phase difference, the snout correlations, the negative-pixel shares and the crossing time.
- **Seed-pixel detail.** Per-seed values under Fisher's z; only the verdicts are printed.
- **Video scale.** The 96 pixels per 10 mm is read from Figure 6A, and no file confirms it. My rough reading of the figure agrees.
- **Missing materials.** `docs/protocol.md` and `docs/archives/` were not in the directory, so I followed the task text. I saw no attempt record. I did not search EBRAINS for a separate GFP dataset, and I did not re-run the notebook.
