## A. Outcomes

The claims file has 32 claims: 23 are tested and 9 are blocked. "All readings agree" refers to F2b, F3b, F4b and F7b plus the two extra variants, "deposited" and "no de-weighting".

| Claim | My outcome | Reason |
|---|---|---|
| table1-pumps-by-balloon | blocked: data_missing | No column, trial type or side file gives balloon colour. I confirmed this in the archive (see below). |
| table1-adjusted-pumps-by-balloon | blocked: data_missing | Same. |
| adjusted-pumps-below-tolerance | blocked: data_missing | The criterion is per colour. Only a pooled comparison is possible (4.15 adjusted pumps, against about 6.3 for tolerance weighted by Table 1 cash-outs), and it does not decide the claim. |
| table1-number-of-trials | blocked: data_missing | Only the total can be checked, and it matches (72.38 against 72.38). |
| table1-cashout-trials | blocked: data_missing | Only the total can be checked, and it matches (41.88 against 41.88). |
| table1-trial-win | blocked: data_missing | Needs colour. |
| rt-no-balloon-effect | blocked: data_missing | Needs colour. |
| no-balloon-run-interaction | blocked: data_missing | Needs colour. |
| no-difference-between-balloons | blocked: data_missing | Needs separate regressors per colour. |
| rt-run-effect | reproduced (colours pooled) | Cash-out RT: F(2,30)=16.9, p<0.0001, falling from 1.15 to 0.78 s. Adjusted pump RT: F=6.40, p=0.005. Both stay below 0.05 for every choice of two participants left out, and in 100% and 93–97% of made-up colourings. |
| no-run-effect | partially_reproduced (rests on pooling) | Pumps show no RUN effect (F=2.64, p=0.088; F=2.21, p=0.13 under B1b), nor do four other variables. Pump RT does (F=4.14, p=0.026; paper 1.925, p=0.16). |
| fig3a-parametric-risk-regions | reproduced | All four peaks lie in significant clusters, and all readings agree. |
| fig3a-vmpfc-decrease | reproduced | Cluster of 1625 voxels, Z 3.92 within 10 mm. All readings agree. Pumps Parametric is negative in 15/16 participants, with a smaller positive control slope. |
| fig3a-temporal-decrease | reproduced, resting on an assumption | The main model finds both poles, but the right cluster has p=0.044. F2b and F3b lose it and give partially_reproduced. |
| vmpfc-decrease-vs-baseline | reproduced, resting on an assumption | The main model finds vmPFC (431 voxels, p=0.011) and posterior cingulate (167 left, 6 right). With motion regressors (F2b), vmPFC has 0 voxels and the outcome is not_reproduced. |
| fig3b-average-pumps | reproduced | The R frontal peak (Z 5.27) and all seven regions are found. All readings agree. |
| fig3b-average-control-dmn | reproduced | Both peaks, posterior cingulate and all three lobes are found. All readings agree. |
| pumps-rt-occipital | reproduced | Both poles found (Z 4.79 and 4.77). All readings agree. |
| pumps-rt-no-negative | reproduced | No significant cluster, largest Z 2.83. |
| cash-parametric | reproduced | Three peaks and both regions are found. The planum temporale is right only (0 left, 167 right), and the criterion does not ask for both sides. |
| cash-parametric-no-negative | reproduced | No cluster, largest Z 2.44. |
| fig4a-cash-average | reproduced | Cingulate, both insulae and striatum found. Peak at the printed coordinate, Z 6.65 (paper 6.73). |
| cash-average-no-negative | reproduced | No cluster, largest Z 3.26. |
| fig4b-cash-rt | reproduced | Both occipital peaks, the hippocampal peak and all three risk regions are found. |
| cash-rt-no-negative | reproduced | No cluster, largest Z 2.88. |
| fig5a-explosion-parametric | reproduced | The ACC peak, plus the posterior cingulate and right IFG under both readings. |
| explosion-parametric-no-negative | reproduced | No cluster, largest Z 3.15. |
| fig5b-explosion-average | reproduced | All four regions found. All four positive Table 2 peaks are also found. |
| fig5b-explosion-vmpfc-negative | not_reproduced | No significant negative cluster in any model. Largest Z within 10 mm is 3.22, in 135 voxels at Z>2.3 (paper 504). The smallest corrected p anywhere is 0.93, and only 9/16 participants share the sign. |
| explosion-no-ventral-striatum | reproduced | 0 significant accumbens voxels in either direction, Z from −1.56 to 1.36. The wider variant has 16 positive voxels. |
| table2-peak-z | partially_reproduced | 24 of 33 are within 10%. The other readings give 23–24, and "deposited" gives 22. Three rows have no significant voxel. |
| neurosynth-vmpfc-terms | reproduced by the criterion, weak evidence | Release 0.2: 0.913, 0.798 and 0.733, all within tolerance, with "resting state" lowest. See problem 4. |

The paper states no chance level for a selection, so that comparison does not apply.

**Blocked claims, checked in the archive**
- The API shows five snapshots and 136 files in 1.0.0. The events file I opened has no colour field, and neither do the README, CHANGES or JSON sidecar.
- In the original OpenfMRI deposit, the raw file list has 16 `behav/` folders, all empty. It has only the 11 pooled condition files per run, and no file name mentions a colour.
- None of the nine claims can be tested as its criterion requires.

## B. Problems

1. **[affects a conclusion]** `no-run-effect`, behaviour cell 21. The partial outcome depends on one variable, pump RT, tested with colours pooled rather than in the paper's run × colour cells.
   - Leaving out two participants gives p<0.05 in only 57.5% of cases. Made-up colourings give 80–93%.
   - The lowest F in any made-up colouring is 2.48, still above the paper's 1.925. Pooling may therefore not explain the whole difference.
   - The conclusion should say that the paper's exact test was not run for the averaged variables. For the two counts it was: F=1.383 and 2.272, against 1.386 and 2.272.

2. **[affects a conclusion]** `fig3a-temporal-decrease`, imaging cell 23. The right temporal cluster is at threshold (318 voxels, p=0.044). It disappears under F2b, F3b and the dataset's own 0.772 s duration. By the claims file's rule, the outcome must be marked as resting on an assumption.

3. **[affects a conclusion]** `vmpfc-decrease-vs-baseline`, imaging cell 25. The outcome reverses to not_reproduced when motion parameters are added. The paper is ambiguous on this point (F2), so this also needs the assumption mark.

4. **[does not affect a conclusion]** `neurosynth-vmpfc-terms`, behaviour cell 23. The criterion is met, but the support is thin.
   - No "losses" study is active at the voxel (0/32). The value 0.798 comes entirely from the added counts, as the cell's last line shows. With plain counts it is 0.
   - "Resting state" rests on 1 of 97 studies.
   - No later release puts all three values within tolerance, although the order holds there under NeuroSynth's own method.
   - Any write-up should say this result does not show an association with "losses".

5. **[does not affect a conclusion]** Onset timing (F5), imaging cell 9. The −4 s choice is reasonable and is settled from the data, as the claims file asks. The margin is small, though: 7.05% against 6.86% of variance, with −4 s better than 0 s in 32 of 48 runs. No group result is shown at 0 s.

6. **[does not affect a conclusion]** F1(a) could not be run, because the exploding press and the explosion are one event. The claims file allows F1(b) alone in that case, and the notebook says so. It is still an untested possible cause of the explosion vmPFC failure.

7. **[does not affect a conclusion]** Region matching under detail R needs only one significant voxel, so it is lenient for very large clusters. In cell 27 the insula counts as found with 208 and 211 of 2341 voxels, while its regional mean has the effect's sign in only 5/16 participants. Frontal orbital cortex is also 5/16. This comes from the claims file, not from an analysis error.

8. **[does not affect a conclusion]** Coverage, imaging cells 5, 7 and 14.
   - The sub-08 EPI visibly lacks anterior frontal signal, and the notebook does not comment on it.
   - The group mask keeps 216,029 of 228,483 voxels.
   - Sub-15 slightly exceeds the paper's 2 mm motion limit (2.06 mm). This is printed but not discussed.

9. **[does not affect a conclusion]** `ev.response_time`, behaviour cell 3. RTs range from 0.007 to 16.883 s. These extremes feed the RT regressors, the fixed durations and the RT ANOVAs without comment. The paper states no exclusion, so keeping them is right, but their influence on pump RT was not examined.

10. **[does not affect a conclusion]** Labels. In imaging cell 23, "cluster p at the right pole's side" actually lists every negative cluster. In `absence`, "1.07% expected without any effect" is a voxelwise reference, not evidence for absence.

**Checked, no fault found**
- I found no place where the claims file misreads the paper. All 33 Table 2 rows and the coordinates in `TABLE2` match.
- `evaluate` follows each criterion.
- On synthetic inputs:
  - `rm_anova` equals an explicit least-squares fit and the two-way RUN test.
  - `build_trials` rebuilt 400 of 400 trials.
  - The F4b contrast algebra is exact.
  - `peak` and the MNI grid are correct.
  - `flame1` is calibrated under the null (about 1% of voxels above 2.3) and down-weights an outlier.
- `posterior` matches NeuroSynth's code at the cited commit (6 mm, 0.001, added counts, prior 0.5).
- The notebook's own comparisons with `film_gls`, `flirt` and `flameo` are close (largest differences 0.002 in t and 0.029 in z).
- There is no train/test split, so leakage does not arise.

## C. What I could not check

- **Rerun of the imaging fits.** I did not rerun them, as instructed. The FSL replacements are shown for one run (six slices for FILM) and 1,000 voxels in each of three contrasts.
- **Sensitivity to F5.** Group outcomes with onsets shifted by 0 s would show whether any result depends on the −4 s choice, especially the vmPFC and right temporal clusters.
- **Pump RT and outliers.** The `no-run-effect` ANOVA with the longest RTs removed, or on participant medians, would show whether the pump RT effect depends on a few slow presses.
- **Why F2b removes the baseline vmPFC cluster.** The Z at (4, 20, −16) and the uncorrected cluster size under F2b would separate a near miss from a lost effect.
- **Explosion vmPFC.** The group mask around (−6, 38, −12) and each participant's coverage there would help rule out signal dropout as the cause of the failure.
- **The paper's figures.** I had text only, so the maps could not be compared with Figures 3–5.
