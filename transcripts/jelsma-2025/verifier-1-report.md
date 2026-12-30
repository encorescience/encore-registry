**A. Outcomes**

All 20 claims in the claims file were tested and none was blocked. My outcome is "reproduced" for all 20. This means the paper's statistics follow from the authors' deposited networks. It does not mean the tractography or the CCEP detection was reproduced.

| Claim | Outcome | Reason |
|---|---|---|
| network-density | reproduced | Medians are 0.2004 and 0.2400, both within tolerance, with structural lower (cell 21). This holds only under the median reading; the mean effective density is 0.276, outside tolerance. |
| ji-median | reproduced | Median 0.252. Quartiles are 0.214/0.284 (R) and 0.207/0.288 (MATLAB), all within tolerance (cell 23). |
| fig4a-ji-above-chance | reproduced | The observed index exceeds the expected one in 13/13 patients. The largest adjusted p is 1.3e-20, or 1.5e-10 with each pair counted once (cell 25). The median expected index is 0.103 (IQR 0.07 to 0.16 or 0.17), against the abstract's 0.1 (0.07 to 0.17). |
| fig4b-seeg-more-effective | reproduced | The log ratio is below zero in 8/8 patients (cell 27). Patient 8 is marginal: 184 structural-only against 199 effective-only, ratio -0.034. |
| fig4b-ecog-ratio-varies | reproduced | Three ratios are positive and two negative, from -0.403 to 0.232 (cell 29). |
| fig5-example-patients | reproduced | The indices are 0.365 and 0.213. The ratio is -0.033 for patient 5 and +0.232 for patient 4 (cell 31). |
| fig6-degree-correlation | reproduced | 9/13 are significant and positive. The exceptions are patients 1, 4, 10 and 12, as the Discussion names them (cell 35). |
| figs5-betweenness-correlation | reproduced | Four patients before correction and three after (cell 37). Signs are -0.25, 0.39 and 0.39 for patients 1, 2 and 5, matching the values printed in Figure S5. |
| fig7-icc | reproduced | 0.3724 for 13 patients; the eleven-patient variant, 0.351, is also within tolerance (cell 49). |
| fig7b-ecd-predicts-scd | reproduced | β = 0.125, CI 0.037 to 0.214, t(852) = 2.78, p = 0.0055 (cell 51). |
| fig7b-np-predicts-scd | reproduced | β = -0.133, t = -3.47, p = 0.00055 (cell 53). The paper's printed p < 0.0001 is not supported, but the criterion excludes it from the decision. |
| fig7b-model-r2 | reproduced | Marginal 0.0362 and conditional 0.4211, both within tolerance (cell 55). This rests on the claims file's assumed variance-ratio definition. |
| fig7a-soz-vea-not-predictors | reproduced | VEA is removed first (t = -0.05, p = 0.96), then SOZ (t = -0.85, p = 0.40), in the paper's order (cell 57). This is non-significance, not evidence of no effect. |
| fig7a-final-model-eleven-patients | reproduced | ECD 0.144 (p = 0.012) and NP -0.133 (p = 0.002) (cell 59). |
| figs1-np-structural-degree | reproduced | 10 negative, 1 positive (patient 1), none in patients 6 and 11. Every rho is within 0.005 of the printed value (cell 39). |
| figs2-np-effective-degree | reproduced | 12 negative, none in patient 6. Every rho is within 0.004 of the printed value (cell 41). |
| figs3-vea-distribution | reproduced | 690/857 (80.5%) are in the 48 to 64 bin, and more than half in every patient (cell 43). |
| figs4-vea-structural-degree | reproduced | 11 patients show no correlation; patient 2 is -0.53 and patient 9 is 0.29 (cell 45). |
| soz-share-of-nodes | reproduced | With patients 9 and 13 at zero, the median is 18.0% and the quartiles are within tolerance under both definitions (cell 62). With eleven patients, one quartile falls outside under each definition. |
| soz-low-node-proximity | reproduced | Both readings hold: 8/11 patients, and 92/134 SOZ nodes (69%) (cell 64). The criterion is the registry's own, as the paper gives no measure. |

**B. Problems**

I found none that affects a conclusion.

1. [does not affect a conclusion] **Scope (cells 0, 3).** The structural matrices are the authors' own output, with no images or tractography to check them. The notebook says so. Any summary should say the claims were recomputed from the authors' derivatives.
2. [does not affect a conclusion] **Structural node order (cells 7 to 9).** The structural files carry no electrode names, so the order is assumed.
   - The proximity shuffle test supports the assumption, but the notebook rightly says it cannot exclude small swaps.
   - Stronger evidence is in cell 39 and not used for this: rho between coordinates and structural degree matches Figure S1 in all 13 patients.
3. [does not affect a conclusion] **Outcomes that depend on a reading (cells 21, 62).** `network-density` passes only with medians. `soz-share-of-nodes` passes only with the two undetermined patients set to zero. The conclusions should state this.
4. [does not affect a conclusion] **SOZ share (cells 11, 62).** The reading that passes treats "not determined" as 0% SOZ. It matches the authors' code but is a questionable description of those patients.
5. [does not affect a conclusion] **Detector-only variant (cells 19 to 29).** It is shown for density, Jaccard index and ratio, but not for the degree, betweenness or multilevel claims. It changes density a lot (median 0.363 against 0.240), so the visual check matters. The claims file makes the checked CCEPs primary.
6. [does not affect a conclusion] **Baseline and reference variants.** The claims file lists the Methods' baseline and reference as differing from the code's. `evoked` implements only the code's version, and the notebook does not say the other was not run.
7. [does not affect a conclusion] **Recording check (cell 6).** It covers one stimulated pair per run, chosen for having the most CCEPs. It confirms amplitudes and timing, not the detection thresholds or the visual ratings.
8. [does not affect a conclusion] **Jaccard test (cell 25, `jaccard_test`).**
   - The package p-values print as 0, which means "below the 1e-5 truncation", not zero.
   - The whole-matrix test counts each pair twice. The each-pair-once variant covers this.
   - `covered` is computed but never printed.
   - The null ignores distance and degree structure, so "above chance" means only above random placement at equal density.
9. [does not affect a conclusion] **Unremarked data details (cells 3, 4).** Patient 7 has a median of 12 pulses per pair, against the paper's ten. Patient 1 has 89 stimulated pairs in the events (56 + 33) but 88 in the CCEP files.
10. [does not affect a conclusion] **Figure S3 comparison (cell 43).** The per-patient shares are not compared with the figure. I compared them by eye, and they agree if the SOZ and non-SOZ bars are overlaid rather than stacked. The top axis labels for patients 4 and 6 look misprinted.

**Checks that passed**
- **Mixed model:** `lmm` agrees with statsmodels on synthetic data and returns the deposited t-values to within 1e-7 (cell 47).
- **Jaccard test:** `jaccard_test` matches a brute-force multinomial calculation, and its logic matches the R package source.
- **Other helpers:** `bh` matches statsmodels. Betweenness, density, proximity, ratio and quartiles are correct on small examples.
- **Authors' code:** The linked code confirms the model formulas, the whole-matrix Jaccard call, the N² density variant, the own-rank FDR rule and node proximity without self-distance.
- **Hard-coded values:** The typed-in paper values are used only for comparison. There is no training/test split, so leakage does not arise.

**Claims file:** I found no misreading of the paper that changes a test. It correctly flags the inconsistent p-value for node proximity and the contradictory legend of Figure S5.

**Archive:** The API lists one snapshot (1.0.0) with 239 files and no NIfTI images, as the notebook states.

**C. What I could not check**

1. **Structural networks and contact volumes.** These need the diffusion MRI, T1 and CT images, which are not in the archive. No notebook output could settle this.
2. **Structural row order, directly.** Electrode names are not deposited. A printed comparison of each patient's Figure S1 rho with its distribution under small local swaps would show how sensitive the match is.
3. **CCEP detection.** Rerunning the detector on all pairs of at least one ECoG and one sEEG patient, and printing agreement with `n1_peak_sample`, would allow a check.
4. **Effect of the visual check on the topology claims.** The degree correlations and final model rerun on the detector-only networks would show it.
5. **Main-figure values per patient (Figures 4, 6 and 7A).** The images were not supplied. The deposited t-values stand in for Figure 7A, and cell 47 matches them.
6. **Loaded values themselves.** I did not download the data or re-run the notebook, so I relied on its printed outputs.
