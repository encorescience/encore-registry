**Verifier report, round 1: doi:10.7554/elife.67387, Dryad w3r2280qf v134318**

Of the 20 claims in the claims file, my outcomes are 17 reproduced, 1 partially reproduced and 2 blocked.

I did not download the dataset or re-run the notebook. I recomputed the subjective-value (SV) claims by running the helper module on the SVs in `paper/…fig3-figsupp1-data1.xlsx`. The AuC, inconsistent-choice, R2, Bayes and non-monotonic results I printed match the notebook. I also compared the notebook with the paper's Source data 1 (`…data1.doc`).

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| sample-matching | reproduced | Cell 14: 12/41 participants, 8/35 men, education 13.42/13.20, chi2 = 2.12. Mid-decade ages of 56.17/60.84 are within 10%, and all three p ≥ 0.05. Age is only known by decade, so its t (1.95, p = 0.057) is approximate. |
| r2-condition | partially_reproduced | Cell 16: under the allowed reading "7 points, R2 a", Condition has p = 0.002 with EFT lower, and the patients' drop is larger. The means (0.39/−0.20) and F values (10.6, 5.1) are out of tolerance. Under R2 b, Condition is not significant (p = 0.12). The deposited R2 column gives the paper's F = 7.20 and 4.00, but it is not a recomputation under a permitted reading. |
| fig3-nonmonotonic-curves | reproduced | Cell 18: 23/24 patient EFT curves rise somewhere (0.96), against 0.83, 0.88 and 0.76 in the other cells. I found patients' EFT share still highest when only rises above 0.1%–10% of the amount count. |
| auc-magnitude-effect | reproduced | F = 13.17, p = 0.00066, partial eta2 = 0.205, large higher (cells 20, 22). |
| auc-group-by-magnitude | reproduced | F = 9.49, p = 0.0033, partial eta2 = 0.157; difference 0.141 in controls, 0.011 in patients. |
| auc-controls-magnitude | reproduced | Fisher p = 4.5e-9, paired t-test p = 3.6e-8, large higher. |
| auc-patients-no-magnitude | reproduced | Fisher p = 0.757 (paper 0.76); difference 0.011. |
| auc-group-large | reproduced | Patients are lower by 0.162. p = 0.007 (pooled error), 0.009 (t-test), 0.040 (between-subject error, the paper's value). |
| auc-group-small-none | reproduced | p = 0.57 (pooled), 0.56 (t-test), 0.669 (between-subject error; paper 0.67). |
| auc-eft-effect | reproduced | F = 54.33, p = 1.4e-9, partial eta2 = 0.516; EFT effect +0.261 in controls, +0.174 in patients. |
| auc-no-group-by-condition | reproduced | Interaction F = 2.18, p = 0.146. The other three effects have p = 0.079, 0.39 and 0.72. |
| bayes-eft-effect | reproduced | BF10 = 0.742 at scale 0.707; means and SDs are within tolerance (cell 38). |
| bayes-magnitude-effect | reproduced | BF10 = 11.46; patients 0.0115 (SD 0.108), controls 0.1405 (SD 0.132) (cell 40). |
| auc-without-lateral | reproduced | Cell 42: F = 4.80, 13.32, 33.84 and 2.89. Means are 0.527/0.387 and 0.359/0.394; post hoc p = 3.7e-9 and 0.43. All other effects have p ≥ 0.23. |
| lateral-vs-confined-magnitude | reproduced | −0.035 against 0.105, t(10) = −2.60, p = 0.026 (cell 44). |
| inconsistent-preferences | reproduced | Cell 46: F = 5.01, p = 0.030. Reading (a) means are 0.75/0.94/1.125/0.61. The EFT post hoc is p < 0.05 and the Standard one p > 0.3 under every error term. All other effects have p ≥ 0.137. |
| site-control | reproduced | Cell 48, type III: F = 12.93, 7.97, 45.84 and 1.44; every site term has p ≥ 0.14. Raw and least squares means are both within tolerance. |
| eft-ability-italy | blocked (data_missing) | See the archive check below. |
| eft-ability-canada | blocked (data_missing) | As above. |
| lesion-overlap | reproduced on the criterion | Cell 50: 12.50/5.70/3.71 cc, with SDs also equal to the paper's. Peak overlap is 9, 8 and 7 patients in BAs 11, 10 and 32. Ten lesions are bilateral if any voxel on each side counts. The statement's "left-lateralized in 2" is not reproduced (B2). |

**Archive check for the blocked claims.** Dryad's API lists three files for version 134318: the workbook, the README and the lesion zip. The abstract mentions only SVs, AuC and inconsistent choices. The notebook's keyword search (cell 11) finds no cue-word or detail scores. Table 2's group means and SDs, and the patients' z-scores in Table 1, cannot supply the within-subject ANOVA. No part can be tested from the dataset.

## B. Problems

1. **[affects a conclusion] r2-condition, cell 16, `fit_r2`.** The paper's values are approached only by adding the point (0, 1) and flooring R2 at 0. That recipe was found by matching the deposited R2 column.
   - The notebook says openly that the paper does not describe it, so it should not lift the outcome above partial.
   - Even then, the recomputed interaction p is 0.062, outside the 0.04–0.06 window.
2. **[affects a conclusion] lesion-overlap, cells 9 and 50.**
   - The bilateral count of 10 depends on the notebook's any-voxel definition. It falls to 9 at a 1% minor-side share, 8 at 2% and 7 at 10%.
   - The two unilateral lesions are P5 (left only) and P3 (right only, 42,330 voxels). The paper says both are left-lateralized. A left-right flip would still give one of each.
   - The conclusion should state this mismatch.
3. **[does not affect a conclusion] Delay reading not run, cell 16.** The paper's figure source data list delays as 1, 4, 14, 28, 52, 156 and 520 weeks. The notebook ran only the two readings in the claims file.
   - I ran the weeks version. The seven-point readings still give partial.
   - With (0, 1) and the floor, it gives F = 7.72 and 3.71 with interaction p = 0.0598, and every value is in tolerance. That still relies on the undescribed recipe in item 1.
4. **[does not affect a conclusion] Claims file, Fisher reading (a).** It says Statistica uses a pooled between and within error for group comparisons. Source data 1 shows the paper used the between-subject error alone (p = .040143, .669291, .312151, .007542). The notebook adds this as `p_between_error` and cites its source. Every verdict holds under all three versions.
5. **[does not affect a conclusion] Claims file, lesion-overlap.** The statement includes "left-lateralized in 2", but the criterion never tests it.
6. **[does not affect a conclusion] Claims file, opening comment.**
   - It says the source data files were not supplied, but they are in `paper/`.
   - It repeats the paper's age range of 49 to 78, while Table 1 lists P2 as 46. That inconsistency is the paper's own.
7. **[does not affect a conclusion] sample-matching, cell 14.** The age p of 0.057 is close to the threshold because of decade coding. The exact patient ages in Table 1 (mean 57.42, SD 8.21), with the paper's printed control mean and SD, give t = 1.61, p = 0.11. The notebook could have shown this.
8. **[does not affect a conclusion] site-control, cell 48.** Fisher tests were run on raw means only; least squares means are printed without a test. The differences are 0.144 in controls and 0.017 in patients, so the pattern would not change.
9. **[does not affect a conclusion] Deposited data anomalies, cells 6, 8 and 10.**
   - Five deposited R2 values are square roots, and one (C35, EFT, large) is unexplained.
   - P1 to P4 lesions are offset by 1 mm from the overlap map.
   - Three Standard SVs are off the task grid.
   - All are disclosed. The R2 and lesion variants give the same outcomes.
10. **[does not affect a conclusion] BA 25, cell 50.** It also reaches an overlap of 7, equal to BA 32, but in 2 voxels against 422.

**Helper checks that passed**
- `fit_r2` was never worse than a brute-force search over k on all 212 curves, and it recovered a synthetic k.
- `decode_roi` round-tripped a synthetic lesion.
- `anova` matches the Source data 1 F values I compared.
- The error terms in `posthoc` are algebraically correct.
- Testing site inferred from currency gives the same group-by-site counts (4/8 patients, 27/14 controls) as the explicit site labels in the source data.
- There is no train/test split, so leakage does not apply.

## C. What I could not check

- **Protocol and archive notes.** `docs/protocol.md` and `docs/archives/` are not in my directory. I worked from your instructions and Dryad's public API.
- **Raw workbook parsing.** I did not open the workbook, so the "extending into LPFC" labels for P3, P6, P7 and P8 rest on cell 3. Cell 50 supports them: lateral shares are 4.6–7.0% in those four, against the paper's ~5%. Printing the label cells would settle it.
- **Lesion orientation and atlas alignment.** The notebook does not print the affines of `overlap.nii` and the Brodmann template. The exact match on volumes and SDs argues for alignment, but the left/right labels rest on the header. Printing both affines would settle it.
- **Absence of cue-word data.** I confirmed the file list but not the cell contents. Printing the full README and the contents of `Sheet1` would let a reader confirm it.
- **Exact control ages.** They are not deposited, so the age t-test cannot be reproduced exactly.
- **The six choices behind each SV.** They are not deposited, so the SVs cannot be rederived.
