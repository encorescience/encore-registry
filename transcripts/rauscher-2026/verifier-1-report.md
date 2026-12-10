**Verifier report, round 1: Rauscher et al. 2026 (DANDI:001543 @ 0.260130.1715)**

The claims file has 28 claims. All of them are tested in `reproduce_rauscher_2026.ipynb`, except ext6-blocker-irf, which is in `blocker_rauscher_2026.ipynb`. The main notebook uses **one run per mouse** (16 of 164 runs), binned 2×2. The blocker notebook uses all 23 blocker runs. Outcomes below are judged on those outputs.

### A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| methods-cohorts-sessions | reproduced | Cell 18: 8 ACh and 8 NE mice. Runs are 164 / 114 / 50, and the NE runs per mouse are exactly [7, 9, 31, 18, 16, 14, 10, 9]. I checked this against the archive: 196 files, 19 subjects. |
| fig1c-global-irf-poor | not_reproduced | Cell 20: 0.374 ± 0.040 against 0.32 ± 0.02. |
| fig1d-ssp-irf-tradeoff | not_reproduced | Cell 22: part (1) is 0.332 against 0.29 ± 0.03, so it fails. Parts (2) and (3) hold. The criterion only allows "partial" when (1) holds. |
| fig1ef-variant-irf-modest | not_reproduced | Cell 24: 0.471 against 0.39 ± 0.02. Variant beats Global in 16/16 mice (signrank p = 4e-4), but the value is out of tolerance. |
| fig1g-performance-falls-with-ne | not_reproduced | Cell 26: MOs r is −0.097 (Methods NE) or −0.100 (code NE), against −0.23 ± 0.07. Thy1_332 is −0.06 against −0.47, from 1 run where the paper uses 31 or 36. Per-mouse values run from +0.60 to −0.66. |
| fig1h-anterior-and-barrel | not_reproduced | Cell 28: MOs is the most negative region, but SSp-bfd is +0.156 (the criterion needs it negative). Every region except MOs is positive. |
| ext2c-ne-pupil-and-behavior | partially_reproduced | Cell 30: NE–pupil is 0.579 (within 0.56 ± 0.04). 6 of 12 values are within tolerance, which is the criterion's "6 to 9" partial band. |
| ext2dh-ach-collinear-with-ca | partially_reproduced | Cell 32: ACh 0.702 is within tolerance and ACh > NE. NE is 0.532, which misses 0.47 ± 0.06 by 0.002. The criterion has no partial clause, so this is my call. |
| ext2ei-ach-coherence-higher | reproduced | Cell 34: mean coherence below 0.5 Hz is 0.707 for ACh and 0.584 for NE. KS p = 0.0098. |
| ext2j-ne-predicted-from-ca | reproduced | Cell 36: 0.627 ± 0.064, within 0.61 ± 0.04. |
| ext2k-ne-uniform | reproduced | Cell 38: mean off-diagonal r is 0.916 (detrended), minimum 0.827. |
| fig2b-weights-dilation-constriction | partially_reproduced | Cell 40: reading (a) fails only because Thy1_280 has mean B = +0.44 (only 0.7% of its pixels have B < 0). The other 7 mice have A > 0 and B < 0. The criterion has no partial clause, so this is my call. |
| fig2c-lr-lags | reproduced | Cell 42: tA = 0.686 s and tB = −0.058 s, both within tolerance. |
| fig2de-lr-improves-accuracy | partially_reproduced | Cell 44: 0.601 is within 0.60 ± 0.03. The KS test against Variant gives p = 0.041, above the required 0.005. Against Global and SSp, p = 6e-4. |
| fig2fi-double-irf-improves-accuracy | partially_reproduced | Cell 46: 0.596 is within tolerance. KS p against Variant is 0.041, above 0.005. |
| fig2g-irf-ca-positive-ne-negative | partially_reproduced | Cell 48: Thy1_280 again has B > 0 (+0.051). The other 7 mice have A > 0 and B < 0. |
| fig2bf-weights-match-ca-irf-failures | reproduced | Cell 50, reading (b) only: across region means, r(A) = 0.94 / 0.94 and r(B) = 0.69 / 0.67 against the Global map, for LR / Double IRF. Reading (a) was not run (see B9). |
| ext3-hbo-hbr-similar | partially_reproduced | Cell 52: all 4 performances are within tolerance but only 1 of 4 lags is. The criterion calls that partial. |
| ext5-unfiltered-similar | partially_reproduced | Cell 54: LR 0.539 is within tolerance, Double IRF 0.562 is outside (0.53 ± 0.02). Both are above the Ca²⁺-only means, but 5 of 6 KS tests have p ≥ 0.01, and against Variant p = 0.35 and 0.19. No partial clause, so this is my call. |
| fig2jk-shuffled-ne-reverts | partially_reproduced | Cell 56: Double IRF 0.390 is within tolerance, LR 0.408 is not. KS against unshuffled gives p = 0.0098 and 0.0497, both above 0.005. Both values sit in the 0.26–0.41 range. |
| ext6-blocker-irf | not_reproduced | Blocker cell 5: pre 0.320 (against 0.30 ± 0.01) and post 0.572 (against 0.53 ± 0.04) are both outside. KS p = 0.033 matches. An undershoot is present under both readings in both regions; the "slow kinetics" part holds. |
| ext4-ne-negative-with-hbt-and-diameter | partially_reproduced | Cell 58: the mesoscopic mean extreme is −0.103 at 0.2 s. Three of 8 mice have positive extremes. The 2-photon part is missing from the data (I confirmed this; see the note after B). |
| fig3def-fc-diverges-with-ne | partially_reproduced | Cell 60, Methods NE reading: FC Ca 0.411 is within tolerance. FC HbT is −0.275 and the matrix similarity is −0.108, both outside, but all signs match. The Thy1_288 example misses on all three values. |
| fig3g-ca-fc-increases-everywhere | reproduced | Cell 62: all 66 of 66 pairs increase, under both readings. |
| fig3h-hbt-fc-region-specific | not_reproduced | Cell 64: MOs–VISp goes down (−0.074, p = 0.18) instead of up. MOs–SSp-ll goes down as stated (p = 0.024). |
| ext7-8-low-frequency-drives-hbt-fc | not_reproduced | Cell 66: in the band below 0.1 Hz, neither example pair is significant (p = 0.52 and 0.11), and MOs–VISp has the wrong sign. The spectral peak is at 0.114 Hz by reading (a) and 0.364 Hz by reading (b). |
| ext9-ne-regression-removes-divergence | reproduced | Cell 68, main (lagged) reading: negative pairs go from 11 to 0, but the new minimum is only +0.008. The unlagged variant leaves 3 negative pairs. |
| discussion-ach-adds-nothing | partially_reproduced | The criterion judges this claim on ext2dh's outcome. The uncounted variant (cell 70) has LR with ACh beating the Variant IRF (0.544 against 0.472, p = 0.023), but that comparison is confounded by model structure. |

### B. Problems

1. **[affects a conclusion]** Cells 12–14: only one run per mouse (16 of 164) is analysed. The claims average over all runs. As a result:
   - fig1g's example mouse is 1 run where the claims use 31 or 36.
   - fig2b and fig2g fail on a single Thy1_280 run (Run02), which is anomalous in every NE measure: LR B > 0 in 99% of pixels, NE–HbT cross-correlation +0.58, MOs r +0.60. Nobody looked into it, and no other run of Thy1_280 was tried.
   - SEMs are about twice the paper's.

   The tolerance-based outcomes of fig1c through fig1h, fig2b, fig2g, fig3def and fig3h are provisional for this reason.
2. **[affects a conclusion]** `BIN = 2` and `read_series`: performance is evaluated on 2×2-binned file pixels. The Methods say "original (not spatially binned)". Spatial averaging raises r. Most of the out-of-tolerance values are too high: fig1c +0.054, fig1d +0.042, fig1ef +0.081, ext6 pre +0.020 and post +0.042, ext5 Double IRF +0.032, fig2jk LR +0.038, ext2dh NE +0.062. That pattern fits an upward bias, though the size of the effect was never measured.
3. **[affects a conclusion]** `fit_global_irf`, `fit_variant_irf`: the code (f_1xIRF.m) fits from a single start, (1, 5, 5.3); the notebook runs a multi-start search and keeps the best fit. That choice is labelled [A], but the code's single-start version was never run. The multi-start lands on degenerate near-delta kernels: Thy1_207 has A = 2e15 with tauD = 0.01, and Thy1_280 has B = 1e29 with tauC = 0.012 (cell 20). A better in-sample fit can push the Ca²⁺-only performance (fig1c, fig1d, fig1ef) above the paper's. It also feeds into the KS comparisons in fig2de, fig2fi and ext5.
4. **[does not affect a conclusion]** `lme_group`: statsmodels MixedLM reports Wald-z p values, while MATLAB fitlme uses t with residual degrees of freedom. On a synthetic 8-mouse design, z gave p = 2.5e-5, t(14) gave 8.6e-4, and a paired t test gave 0.004. So the significant-pair counts in cells 62, 64 and 66 are overstated. No outcome changes: fig3g's test counts are only reported, and fig3h and ext7-8 already fail on sign.
5. **[does not affect a conclusion]** `morlet`: the Gaussian width scales with 1/f, so the FWHM is 5 s only at 1 Hz. At 0.02 Hz it is 250 s and the kernel (637 s) is longer than the 600-s run. The Methods say "FWHM of 5 s". The ext7-8 peak readings are therefore edge-dominated, and reading (b)'s ±20-s event windows cannot resolve 0.02 Hz. The outcome stands because the band part fails anyway.
6. **[does not affect a conclusion]** `process_run`, Extended Data Fig. 9 block: the "lagged" and "unlagged" variants differ in two ways, not one. Lagged subtracts low-passed, normalised NE; unlagged subtracts unfiltered NE. So the 0-against-3 negative-pair difference cannot be attributed to the lag (mean tB is only −0.06 s).
7. **[does not affect a conclusion]** `process_run`, band FC: HbT region means use `allen_nov` (vessels excluded), while the main FC and the NE-regression FC use `allen` (vessels included). The two are not directly comparable.
8. **[does not affect a conclusion]** `hemisphere_split` and `std_fov`: the docstring infers that image-right is the right hemisphere from Thy1_296's midline gap. But Thy1_296 is reported as "single" (cell 15), so the function found no gap for it. The orientation is unverified. The whole-brain-mask variant moves Global by only −0.007.
9. **[does not affect a conclusion]** Cell 49 says reading (a) cannot be run because the files hold no registration. The files do hold the 12 Allen masks per run, and the Methods register runs "using the Allen atlas regions as landmarks", so an approximate common-frame registration was possible. Reading (b) passes, so the outcome is unaffected.
10. **[does not affect a conclusion]** Cell 13: the selection rule ("first run with 6000 frames") is the author's own. It is disclosed.
11. Cell 5's label check is sound: the files' `region` strings disagree with the Methods order, and the centroid positions support the Methods order the notebook uses.

On synthetic inputs, these helpers behaved correctly: `gram` matches the brute-force normal equations (error 3e-13), `conv_win`/`delta`/`alpha` put lags in the right direction, `fit_global_irf` recovers a known kernel, and `kstest2` gives 0.0326 for 3 against 3, as MATLAB does. `signrank` is close to MATLAB.

**Blocked part checked on the archive (ext4, 2-photon).** No file in the published version or the draft belongs to Thy1_215. The assets summary lists only one-photon microscopy, so the 2-photon part cannot be tested (data_missing). No claim is fully blocked.

### C. What I could not check, and which output would have let me

- **Effect of binning:** one NE mouse and one ACh mouse run at full resolution, comparing r for Global, Variant and LR at 2×2 bins and at 1×1.
- **Effect of the optimizer:** Global and Variant fits from the code's single start, (1, 5, 5.3), shown next to the multi-start results, plus the SSp IRF parameters per mouse. These were not printed, and Thy1_288's SSp performance of −0.106 is unexplained.
- **Thy1_280:** a plot of its global GRAB, HbT and Ca²⁺ traces, and the LR B sign and NE–HbT cross-correlation for its other 6 runs.
- **Sampling error:** fig1g for all of Thy1_332's runs, and the per-mouse spread across runs for any one mouse.
- **Morlet and orientation:** the f_morlet.m width definition (I had no access to the MATLAB code), and the image orientation in a bilateral file (for example the anterior-posterior and left-right axes of the masks against the atlas).
- **LME p values** recomputed with t and residual degrees of freedom.
