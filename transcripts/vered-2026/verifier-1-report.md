# Verifier report, round 1: vered-2026

**Independence caveat.** The author's conclusions were not fully removed. Summary tables with outcomes remain in `reproduce_vered_2026.ipynb` cell 82 and `robustness_vered_2026.ipynb` cell 24. I saw them while reading. The outcomes below come from applying the criteria to the printed numbers, but this round was not blind.

"Main" and "Rob" below are those two notebooks.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| table1-pd-older | reproduced | 66.13 vs 60.82 years, p = 0.006 (FDR 0.012). Both means are in tolerance (Main 16). |
| table1-pd-lower-cognition | partially_reproduced | MoCA p = 0.0004 and CTT2 p = 0.004, with means in tolerance. CTT1 is absent, so two of three tests hold (Main 18). |
| table1-pd-slower-gait | blocked (data_missing) | There is no gait speed in the archive. |
| table1-pd-higher-updrs | reproduced | Both p < 1e-15 and all four means are in tolerance (Main 20). |
| umap-best-reduction | reproduced | UMAP beats PCA and vanilla for all three algorithms (Main 27). For DBSCAN this is only because the Euclidean PCA and vanilla searches found no valid solution (−1). The cosine vanilla variant (0.443) is above UMAP (0.435). |
| kmeans-three-clusters | not_reproduced | K 2 scores above K 3 (0.489 vs 0.422, and in all five seeds). Sizes are 38/38/40, and 40 exceeds the 38.5 limit (Main 29). |
| gmm-three-clusters | partially_reproduced | Three components score higher in the main search (−2.60 vs −4.71). Sizes 31/40/45 fail. This is fragile (B4). |
| dbscan-two-clusters | not_reproduced | One cluster of 116, in all 100 seeds (Main 33). |
| table-s5-kmeans-best-validity | partially_reproduced | K-Means ranks best. Silhouette 0.417 and DBI 0.872 are just outside tolerance (Rob 5). DBSCAN has no value, so the ranking is only against GMM. |
| kmeans-most-stable | not_reproduced | DBSCAN 0.998 is above K-Means 0.743 and GMM 0.623. The DBSCAN value comes from one-cluster fits (Rob 7, 9). |
| model-agreement | partially_reproduced | K-Means and GMM agree most, 0.640 and in tolerance. Both DBSCAN pairs are 0.000 (Rob 11). |
| clusters-same-age-sex | reproduced | Corrected p = 0.272 and 0.468 (Main 37). |
| clusters-same-disease-characteristics | reproduced | Corrected p = 0.184, 0.277 and 0.184 (Main 39). |
| clusters-same-motor-severity | reproduced | Smallest corrected p is 0.120. Part III has raw p = 0.030, and 32 of 100 seeds fail (Main 41). |
| clusters-same-gait-speed | blocked (data_missing) | No gait speed. |
| clusters-differ-moca | not_reproduced | Raw and corrected p = 0.061 at seed 42. This is seed-dependent: 67 of 100 seeds reproduce it, as do the authors' labels (Main 43). |
| clusters-differ-ctt1 | blocked (data_missing) | There is one CTT column, and it is CTT2. |
| clusters-differ-ctt2 | reproduced | Corrected p = 0.005. Means 113.9/139.5/96.4 are in tolerance (Main 45). |
| clusters-differ-serial7 | blocked (data_missing) | No serial-7 count. |
| pd2-best-cognition | blocked (data_missing) | Two of four measures exist, and PD-2 is best on both. Even "partial" needs three. |
| pd0-pd1-same-cognition-distinct-eeg | blocked (data_missing) | MoCA (p = 0.98) and CTT2 (p = 0.093) do not differ. All seven EEG features do in at least one condition. CTT1 and serial-7 are unknown. |
| genetic-composition-differs | blocked (data_missing) | No genotype. |
| lrrk2-highest-in-pd2 | blocked (data_missing) | No genotype. |
| gba1-comparable | blocked (data_missing) | No genotype. |
| relative-power-differs | reproduced | Largest corrected p is 1.8e-8 over all readings (Main 52). |
| fig2a-pd1-slowing | partially_reproduced | Theta is highest and beta lowest, but alpha is lowest in PD-0, under both readings (Main 54). |
| fig2a-pd2-alpha | reproduced | Relative alpha is highest (0.548). Theta 0.175 is below PD-1 and HC (Main 56). |
| fig2a-pd0-beta-gamma | partially_reproduced | Relative beta and gamma are highest, but theta 0.272 is above HC 0.188 (Main 58). |
| fig2b-walking-relative-beta | reproduced | 0.409 and 0.420 are above HC 0.357, and 0.266 is below (Main 60). |
| fig2b-walking-absolute-same | reproduced | Linear corrected p = 0.39 in all bands. The result is not robust (B3). |
| fig3-power-shifts-global | partially_reproduced | 7 of 8 combinations hold. Theta at rest has a map correlation of −0.07 (Main 64). |
| exponent-differs | partially_reproduced | Corrected p < 1e-13, but PD-0 walking (0.328) is below the 0.333 limit (Main 66). |
| exponent-pd0-below-hc | reproduced | PD-0 is below HC in both conditions. PD-2 is not significantly below (p = 0.98 and 0.64). HC means are in tolerance (Main 68). |
| complexity-differs | reproduced | Largest corrected p is 4.5e-6 (Main 70). |
| complexity-order | reproduced | The order holds in 4 of 4 cases and all 12 means are in tolerance. 27 of 100 seeds fall short (Main 72). |
| complexity-effect-smaller-walking | reproduced | Eta squared falls from 0.434 to 0.206 (LZC) and from 0.586 to 0.466 (PermEn) (Main 74). |
| figs7-aperiodic-complexity-global | reproduced | 6 of 6 combinations hold (Main 76). |
| importance-higher-sitting | partially_reproduced | 0.0509 is above 0.0439, but both are out of tolerance (Rob 15). |
| importance-stability-similar | partially_reproduced | ARI 0.796 and 0.807 differ by 0.011, but both are out of tolerance (Rob 17). |
| importance-order-sitting | partially_reproduced | Gamma is third and beta fifth. The exponent is last at seed 42, but only in 2 of 5 seeds (Rob 19). |
| importance-order-walking | partially_reproduced | Beta is first, but PermEn edges out theta by 0.0002 (standard error about 0.002). The other four seeds meet the full criterion (Rob 21). |
| importance-same-across-regions | reproduced | SD is 0.00049 under reading (a). The test has little meaning here (B2). |
| gmm-clinical-profile | blocked (data_missing) | MoCA and CTT2 differ (both 0.012), and nothing else available does. The criterion also needs genetics and gait speed. |
| dbscan-clinical-profile | not_reproduced | See B1. |
| gmm-neurophysiology | reproduced | The order holds in both conditions (Main 78). |
| dbscan-neurophysiology | not_reproduced | There is only one cluster, so nothing to compare (Main 80). |

## B. Problems

1. **[affects a conclusion] `dbscan-clinical-profile` should not be "blocked"** (Main 0, 47).
   - The recomputed DBSCAN model gives one cluster in every seed, so none of the tests can be run. Both "reproduced" and "partially reproduced" are out of reach whatever data are missing.
   - `dbscan-neurophysiology` fails for the same reason and is scored not_reproduced. The two should be treated alike.

2. **[affects a conclusion] Permutation importance is dominated by a constant offset, and this is not disclosed** (`_importance_job`; Rob 13–23).
   - UMAP returns its stored embedding for the original data but re-projects any changed data. Re-projection alone costs silhouette.
   - I tested this on the authors' published feature table with 10 seeds. Shifting the standardised matrix by 0.0001, with nothing permuted, gave a drop of 0.052.
   - The notebook shows the same sign. Permuting one column costs 0.0465 on average, while permuting 13 costs 0.0439 (walking) to 0.0509 (rest).
   - The helper follows the authors' function, so this is a limit of the paper's method, not a coding error. The rest-against-walking order is unaffected.
   - The absolute drops, and so the tolerance checks, mostly reflect the offset. Walking features may have almost no importance. The evenness across regions is close to guaranteed. The conclusions must say this.

3. **[affects a conclusion] `fig2b-walking-absolute-same` holds only because of outliers** (Main 62).
   - Three patients have walking power 50 to 70,000 times the median, which leaves the linear ANOVA with almost no power.
   - On a log scale, theta and alpha differ (both 0.039; 0.003 and 0.009 with the authors' labels). Without the top six patients, gamma differs (0.005).
   - The criterion makes linear the main result, so the outcome stands. It should be reported as not robust.

4. **[affects a conclusion] The GMM choice of three components is not stable** (Main 25, 31).
   - The winning score is −2.60 with an SD of 23.9 over patients, against −4.71 for two components.
   - Two components win in three of the four extra seeds. Those seeds use only every eighth patient.
   - "Partially reproduced" rests on this one comparison.

5. **[does not affect a conclusion, if the supplied helper is what ran] The text misstates the imputation** (Main 21).
   - It says missing values are imputed "from the five nearest patients". `prepare` uses the column mean, as M3 and the paper require. The text must be corrected.
   - The choice matters. On the published table, median K-Means ARI with the authors' labels was 0.78 with the mean and 0.68 with five neighbours.
   - The notebook's PD-1 size range (25 to 40) resembles my mean-imputation runs (23 to 39) more than the neighbour runs (35 to 51). That is suggestive, not proof.

6. **[does not affect a conclusion] Only one UMAP version was run, although the paper leaves it open** (Main 21).
   - I ran 0.5.7 and 0.5.9.post2 on the published table with seven seeds. Cluster sizes and ARIs were identical, and DBSCAN gave one cluster every time.
   - Older versions remain untested, and all the DBSCAN failures depend on this assumption.

7. **[does not affect a conclusion] DBSCAN got 5 trials per subsample, not the 50 the criterion asks for** (Rob 6, 7). This is disclosed. The standard error is 0.002 and the fits are degenerate.

8. **[does not affect a conclusion] Seed 42 is unrepresentative for some claims.**
   - MoCA fails at seed 42 but passes in 67 of 100 seeds. `importance-order-walking` is partial at seed 42 but passes in the other four.
   - The claims file fixes seed 42, so the outcomes stand. The conclusions should state the spread.

**Checks that passed**
- The LZC helper equals antropy on two synthetic signals, and the band-pass gains are correct.
- The naming table matches Tables S9 to S11.
- The importance, stability and statistics helpers follow the authors' code.
- Recomputed features correlate at 0.995 or more per participant with the authors' table.
- There is no train/test leakage where a held-out score is used (GMM).
- I found no place where the claims file misreads the paper.

**Archive check for blocked claims**
- I queried the file lists of 1.0.0 and 1.0.2, and read the README, `participants.json` and the headers of the three clinical tables in 1.0.2.
- None holds genotype, gait speed, CTT1 or serial-7. The longitudinal table has only UPDRS, MoCA and LEDD.
- The "PDM" ID prefix cannot stand in for mutation status: 85 patients have it, against 43 carriers.
- The testable parts of the blocked claims are already shown in Main 47.

## C. What I could not check

- **Which imputation ran.** Printing the imputer, or a hash of the prepared matrix and of `subtypes.py`, would settle B5.
- **The true size of the importance values.** A no-permutation control (original data with a negligible shift, passed through `transform`), and drops with that control subtracted, would settle B2.
- **GMM selection.** The four extra seeds on all 116 patients, plus the median left-out log-likelihood, would settle B4.
- **The UMAP version inference.** The notebook says the authors' model files were inspected elsewhere. Printing their attribute list would let a reader confirm 0.5.7.
- **ICA and ICLabel in Python against EEGLAB.** I did not test these steps. The only evidence is the agreement with the authors' feature table.
- **Main Figures 1 to 4.** They were not supplied, so claims read from them rest on the text and legends.
