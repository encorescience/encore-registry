# Verifier report, round 1: doi:10.1016/j.isci.2025.112104 on DANDI:001349 (0.250604.1510)

**How I judged:** The claims file has 46 claims. Where readings differ, I judge on the Methods readings that its header calls main (O2 Methods, O3 100 runs, O4 95th percentile) and name the readings that disagree. "Code test" means the Modol_script.m participation threshold.

**What I ran:** I did not re-run the notebook or download the dataset. I tested the helpers on synthetic data. I also downloaded the paper's linked repository at the cited commit, compared its code, and ran the notebook's own test functions on its per-dataset tables. "Paper's table" below means those values. My "same subset" drops the subjects missing or unusable in the archive: exactly the notebook's 56 DREADD rows, but 391 developmental rows against its 387.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| quiescent-window-link | partially_reproduced | 399/455 (87.7%) and 56/96 (58.3%) rows match, below the 95% bound. Matched developmental records agree: Pearson r = 1.000, age 397/399, sex 387/399 with the other 12 "U" (cells 6, 11). See B7. |
| fig1d-event-frequency-decline | reproduced | P11−P21 is 0.617 (O6 a) and 0.621 (O6 b), p < 0.001, in all groups (cell 20). |
| fig1f-synchrony-decline | reproduced | 0.435 (Methods) and 0.389 (Step7), p < 0.001, in all groups (cell 22). |
| figs2f-pearson-decline-females | reproduced | Females 0.155 (p = 0.0002) and 0.096 (p = 0.010). Males p = 0.158 and 0.464 (cell 24). |
| figs2f-pearson-l23-above-l4-p11 | reproduced | L4−L2/3 is −0.033 (p = 0.048, marginal) in females and −0.052 (p < 0.001) in males (cell 26). |
| figs2g-mi-decline | blocked (methods_underspecified) | As run, 0 of 4 groups hold. The MI computed does not track the paper's (r = 0.089, about 10 times larger). See B2. |
| figs2g-mi-male-above-female-p21 | blocked (methods_underspecified) | Same reason; as run, 0 of 2 layers hold (cell 30). |
| figs2g-mi-l4-below-l23 | blocked (methods_underspecified) | Same reason; as run, 0 of 4 hold (cell 32). |
| fig2e-subnetworks-present-same-number | partially_reproduced | Presence holds in 100% of P11 datasets. Equal number fails in F L2/3 (p = 0.040) and M L4 (p = 0.047), but holds under both code-test readings (cell 34). See B5. |
| fig2d-silhouette-increase | reproduced | P21 exceeds P11 by 0.206 (100 runs) and 0.185 (10 runs), p < 0.001 (cell 36). |
| figs3c-tcc-inside-above-outside | reproduced | 8 of 8 groups and Wilcoxon p < 1e-12 at both ages, in all readings (cell 38). See B5. |
| fig2f-tcc-increase-l23 | not_reproduced | Main reading −0.009, p = 0.82. Only 100 runs with the code test reaches "partial" (cell 40). |
| figs3d-neuron-number-not-related | not_reproduced | Main rho is −0.253, outside −0.063 ± 0.08. Code-test readings are inside (−0.090, −0.119) (cell 42). |
| figs3e-time-interval-not-related | reproduced | Main rho is 0.177, inside 0.233 ± 0.08. One reading (10 runs, 95th) is outside (cell 42). |
| fig3a-single-cluster-decline | reproduced | 4 of 4 groups in all eight readings (cell 45). |
| fig3b-non-cluster-increase | partially_reproduced | Main with O5 a: 2 of 4 groups, females only. With O5 b: 0 of 4. Code test: 4 of 4 (cell 46). |
| fig3c-multiple-cluster-unchanged | reproduced | Main p = 0.103 and 0.077, but the estimates are −13 to −14 points. With 10 runs and the 95th percentile, p < 0.05 (cell 47). Weak evidence of absence. |
| fig3ef-subnetwork-size-unchanged | not_reproduced | Main neuron-to-neuron contrast is −15.0 px, p = 0.004. Holds under the code test (cell 49). |
| fig3g-centroid-distances-decrease | reproduced | 54 to 80 px, p < 0.001, in all readings (cell 51). |
| fig4a-event-frequency-trajectory | not_reproduced | The largest contrast is P11−P21 (0.617), not P11−P18 (0.579). They are close, as in the paper (cell 53). |
| fig4b-synchrony-gradual-decline | reproduced | Means fall at every step in both readings (cell 55). |
| figs4a-pearson-trajectory | reproduced | All three parts hold (cell 57). |
| figs4b-mi-trajectory | blocked (methods_underspecified) | As for the other MI claims. As run, both parts fail (cell 59). |
| figs4b-mi-sex-p21 | blocked (methods_underspecified) | As run, p = 0.33. The paper also contradicts itself here (cell 61). |
| fig4c-subnetwork-number-transient-p15 | not_reproduced | Main: 1 of 4 groups. Holds in 4 of 4 only with 10 runs and the code test (cell 63). |
| fig4d-silhouette-gradual-increase | partially_reproduced | The increase holds. The P15 sex difference does not (0.006, p = 0.81) (cell 65). |
| fig4e-tcc-maximum-earlier-l23 | not_reproduced | No reading holds in all groups. Main has no significant rise from P11 (cell 67). |
| fig4e-tcc-l4-below-l23-p15 | reproduced | Main −0.041, p = 0.003, in both sexes. Fails with 100 runs and the code test (p = 0.17) (cell 69). |
| fig4fgh-configuration-trajectory | not_reproduced | Main: only the single-cluster part holds; 16 of 40 multiple-cluster contrasts have p < 0.05 (cell 71). |
| figs4-distance-trajectory | partially_reproduced | Main: the size part holds. The L4 centroid maximum is P11−P21, not P11−P18 (cell 73). |
| fig5cd-cno-reduces-events-synchrony | reproduced | Events 0.337 (p = 0.002); synchrony 0.214 (p = 0.025) and 0.365 (p < 0.001) (cell 77). |
| figs6ab-cno-correlation-unchanged | not_reproduced | Pearson rises after CNO by 0.045, p = 0.004. This settles the claim without MI and matches the paper's own output (cell 79). |
| fig5e-cno-silhouette-increase | reproduced | After exceeds before by 0.092 and 0.077, p ≤ 0.004 (cell 81). |
| figs6c-cno-subnetwork-number-unchanged | not_reproduced | Males have p < 0.001 in every reading, but this rests on two male mice (cell 83). See B3. |
| figs6d-cno-tcc-females | reproduced | Females +0.127, p < 0.001, in both layers. Males rise equally here, unlike in the paper (cell 85). |
| fig5fgh-cno-configuration | partially_reproduced | Main: single and multiple hold; non-cluster falls by 7.8 points (p < 0.001), so "unchanged" fails. Other O3/O4 readings give not_reproduced (cell 87). |
| figs6efg-cno-topography-unchanged | not_reproduced | Main neuron-to-neuron contrast is 11.8 px, p < 0.001. Holds only with 100 runs and the code test (cell 89). |
| figs7a-events-clustered | not_reproduced | 13.5% against 25%, 0.26% against 1%, and 21.7% against 30% at P11. The repository table gives 13.46%, 0.35% and 21.62% on the same datasets (cell 91). |
| figs7-method-comparison | not_reproduced on the tested part | The k-means mean must be 4 ± 0.4. From cell 63 I get about 6.1, 4.7, 5.9 and 4.6 across the four readings. The orderings are untested. |
| figs7-silhouette-increase-all-methods | blocked (other: not run) | The archive has the data needed. Only k-means on covariance was run, and it holds. |
| figs7-subnetwork-number-stable | not_reproduced on the main reading | The criterion fails if any method has p < 0.05, and k-means does (cell 34). Under the code test it stays undecided. |
| figs8-configuration-all-methods | blocked (other: not run) | The data are available. On the main reading k-means already fails the non-cluster part, so at best this would be partial. |
| figs5e-mostly-glutamatergic | blocked (data_missing) | The archive's 422 assets are all NWB imaging files, with no histology. The Mendeley API returned "dataset not found". |
| figs5f-hm3dq-mostly-gabaergic | blocked (data_missing) | Same reason. |
| figs9-no-sex-difference-gabaergic-input | reproduced | 0 of 12 sex contrasts have p < 0.05; the smallest is 0.157 (histology cell 4). |
| figs9-layer-differences | partially_reproduced | Syt2, soma volume and perisomatic parts hold. VGAT is higher in L4 (0.956, p < 0.001), so the absence part fails (histology cell 6). |

## B. Problems

1. **[affects a conclusion] Four claims are blocked for run time, not for missing data** (cell 0: figs7-method-comparison, figs7-silhouette, figs7-subnetwork-number-stable, figs8).
   - The event rasters needed are in every file.
   - The cosine and Jaccard variants reuse the existing k-means code, and the Louvain and DBSCAN code is in the repository.
   - The notebook's own k-means output already bears on two of them (table A).

2. **[affects a conclusion] The MI mismatch was found but not explored** (`mi_mean`, cells 11 and 27 to 32).
   - `mi_mean` follows `calculate_mi_matrix_trace.m`, but the repository has no script that calls that function. The bin number and frame range the paper used therefore cannot be confirmed.
   - With 256 bins on short windows the estimate is mostly finite-sample bias. Independent Gaussian noise gives 5.0 bits at 500 frames and 2.4 bits at 4,572. The notebook's MI correlates −0.84 with window length.
   - No alternative was run, such as the whole recording or fewer bins.
   - On the paper's table, same subset, MI falls from P11 to P21 in all four groups (p ≤ 0.037). The failure is in the measure, not the subset. "Not reproduced" would be the wrong label.

3. **[affects a conclusion] DREADD sex-specific results rest on two male mice** (cells 83 and 89).
   - There are 7 subjects, against 10 in the paper. About 9 to 10% of bootstrap replicates are dropped as rank-deficient.
   - With two males, resampling has almost no spread, so p = 0.0000 is not meaningful.
   - On the paper's table, same 56 rows, the subnetwork-number contrast is 1.08 with p about 0.14 and no sex interaction is selected. The figs6c failure is therefore fragile.
   - The same applies to the male centroid contrasts in figs6efg.

4. **[affects a conclusion] Many clustering outcomes depend on the O3/O4 reading.**
   - Affected: fig2e, fig2f, figs3d, fig3b, fig3ef, fig4c, fig4e (L4 below L2/3), fig5fgh and figs6efg.
   - The code-test readings match the paper's non-cluster values much better (median 23.5 to 25.7% against 25.0%; main reading 9.1%, cell 11).
   - A main-reading failure here may show that the paper used its code's threshold, not that the finding is absent. Any conclusion should say so.

5. **[does not affect a conclusion] No chance level is given for subnetworks.**
   - I ran the helpers on rasters of independent cells. At a 5% event rate they gave 11 to 16 subnetworks with the 95th-percentile test and 4 to 8 with the code test.
   - tCC inside exceeded tCC outside in every run where both were defined.
   - So "presence at P11" (fig2e) and "inside above outside" (figs3c) meet their criteria but do not separate real structure from noise.
   - Mean silhouette also rose from about 0.10 to 0.41 when the event rate fell from 5% to 2%. The age-related rise in silhouette is confounded with falling event frequency.

6. **[does not affect a conclusion] An optimizer error is treated as a singular fit** (`select_model`, `histology_test`).
   - A `LinAlgError` from the subject-only mixed model sends the analysis to ordinary least squares, even when subject variance is large.
   - No imaging model printed in the notebook ever uses the "subject" structure: 38 are subject+location and 8 are OLS.
   - For DREADD Pearson on the paper's table, subject variance is 0.54 of the residual, yet OLS was chosen. With a working optimizer p is 0.002 instead of 0.004, so the conclusion stands.
   - I checked five DREADD measures this way, not all eight OLS cases.

7. **[does not affect a conclusion] The link check is incomplete** (cell 11).
   - The criterion asks that a 30 s shift worsen the Pearson agreement. The notebook shifts only event frequency (r falls from 0.93 to 0.82 and 0.79).
   - No agreement check is shown for the DREADD table, so the after-CNO windows are unverified.

8. **[does not affect a conclusion] Twelve P11 datasets are dropped for sex "U"** (cell 9).
   - The paper's table gives both animals as male, and the notebook already takes age from that table.
   - Dropping them removes 12 of 56 male P11 datasets.
   - On the paper's table, including or excluding these two animals left every P11−P21 decision I checked unchanged (11 measures).

9. **[does not affect a conclusion] One bootstrap deviation is not stated** (`case_bootstrap`).
   - For linear models the paper resamples rows (`lm.boot`, rows = TRUE). The helper always resamples subjects, which is the sounder choice for clustered data.
   - It matters at the margin: row resampling gives p about 0.07 for DREADD Pearson on the paper's table. Since item 6 shows OLS was the wrong model there, I keep the outcome.

10. **[does not affect a conclusion] The likelihood-ratio substitution can change the selected model** (stated in cell 15; T2 was never validated).
    - Only T1 was checked against the repository's output (cell 16).
    - On the full 96-row DREADD table the notebook's test picks a CNO-by-sex model for non-cluster neurons (females 10.9, p < 0.001). The repository prints 5.5, p = 0.175.
    - On the 56 rows available, the main-effects model is chosen and gives p about 0.01 to 0.015. The fig5fgh failure there comes from the subset, not the model choice.

11. **[does not affect a conclusion] Singleton clusters are handled differently** (`kmeans_opt`).
    - The helper averages silhouettes with `nanmean`. In MATLAB a singleton makes the mean NaN, so that run is never kept.
    - This explains the two datasets with no silhouette in cell 36. Their other 100-run cluster measures also come from runs the paper's code would reject.

12. **[does not affect a conclusion] Event frequency differs from the paper's by more than 5% in 29% of datasets**, with no explanation (cell 11). The Step2 check covers three files, and only 14 to 20% of ROIs match exactly (cell 13).

**Checked and sound:**
- Window slicing, tetrachoric correlation, silhouette, covariance, distances and the participation test match the MATLAB code.
- Planted assemblies are recovered.
- Imaging measures come from the loaded files. Windows, and the ages used in the tests, come from the repository tables, as stated.
- There is no train/test split, so leakage does not arise.

**Claims file:** I found no misreading that changes an outcome. figs9-layer-differences does not say which column "perisomatic GABAergic inputs" means. The notebook tests both candidates and they agree.

## C. What I could not check

- **After-CNO windows and values.** Needed: the cell 11 agreement table for the 56 DREADD datasets.
- **Whether another MI definition matches the paper's table.** Needed: MI on a few files with the whole recording and with fewer bins, compared with `MI_Z_allpair_mean`.
- **Effect of the 12 dropped datasets on recomputed values.** Needed: the T1 tables with those animals set to male.
- **How often the optimizer error triggered the OLS fallback.** Needed: the variance components and any exception for each fit.
- **Subset effect against recomputation effect.** Needed: T1 and T2 on the paper's table restricted to the matched rows, beside each result. I did this for the main measures only.
- **Louvain, DBSCAN, cosine and Jaccard results.** Needed: those runs, even on P11 and P21 only.
- **Monte Carlo stability of k-means.** Needed: a second seed. Several main-reading p-values are near 0.05 (fig2e 0.040 and 0.047).
