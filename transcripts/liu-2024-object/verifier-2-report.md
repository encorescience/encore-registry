**Verifier report, round 2: Liu, Ayzenberg & Lourenco (2024), OSF:q4yce**

The claims file has 24 claims, and the attempt record has 24 outcomes:
- 12 reproduced
- 6 partially reproduced
- 3 not reproduced
- 3 blocked (data_missing)

Cell numbers below are those of the re-executed notebook. They are shifted from round 1.

### 1. Outcomes and assumptions

I agree with every stated outcome.

- **fig2-humans-underestimate, fig2-adults-more-accurate-than-children, fig3b-exp2a, sfig1, si-exp1a, si-exp1b, si-exp2b-children-lower-both:** agree (cells 25, 28, 40, 46, 49, 52, 55).
- **fig2-models-closer-and-above, not reproduced:** agree (cell 34). Even when the readings are mixed, at most two models (Centroid, ResNet50) are both above the ground truth and closer to it than humans.
- **fig3b-exp1a and fig3b-exp1b, partially reproduced:** agree (cell 37). Under the paper-ratio variant the coefficients match. That scale is not a claims reading, and this is a gap in the claims file.
- **fig3b-exp2b-object-by-age, reproduced, `assumed: true`:** agree. The assumption (type III, unweighted means) is stated. It is reasonable because it gives the paper's within-subject F values of 140.60, 72.68, 0.83 and 4.58 (cells 40, 43, 49, 52).
- **Blocked claims:** agree. Cell 15 prints every column of all nine tables, and cell 16 shows that the knitted html files hold no age, order or height-check analysis.
- **fig3c-exp1a, not reproduced:** agree (cell 59). The base trend is p < 1e-9 under every seed.
- **fig3c-exp1b, partially reproduced:** agree (cell 59). T/B ratio is out of tolerance under both units.
- **fig3c-exp2a, partially reproduced, seed sensitive:** agree (cell 62). Under seed +2000 all five values fall within tolerance (ResNet 9.23 against ≤ 9.24).
- **fig3c-exp2b, partially reproduced, `assumed: true`:** agree. The assumption (the retrained resample means govern) is stated.
  - It is defensible, because the criterion says "under one model-PSE reading".
  - However, the claims file's opening comment says the model claims "rest on the dataset's model outputs if it holds them". The deposited `qp_thresholds.csv` differences give wrong signs for height (0) and T/B ratio (−0.52), so on the dataset's own outputs this claim would be not reproduced.
  - The evidence that the paper used resample means is mixed. ResNet-50 is closer to the deposited values in both 2A (10.10 against 10.39, paper 8.40) and 2B (8.85 against 10.00, paper 8.8).
- **geometric-regression, fig5-resnet-geometry-correlation:** agree (cells 65, 74).
- **fig4ab-vpa-centroid-height, reproduced, seed sensitive:** agree (cell 68). The children's p is below 0.05 under 2 of the 5 seeds.
- **resnet-regression-vpa, reproduced:** agree (cell 71), but the outcome rests on an assumption that is not marked.
  - The `fall` column is taken as an SVM input because `ob_feats` is "never defined" in the script (cell 20, line 643). That is an inference.
  - Without the column, R² is 0.22.
  - This should carry `assumed: true`.
- **si-rt-no-simulation-effect, partially reproduced; si-rt-proportion-of-falling, not reproduced:** agree (cells 77, 80).

### 2. Statements against the outputs

Nearly every number in the "Result:" cells, the Summary, the README and the record notes matches the printed outputs. These do not:

- **Record, finding 5:** "It gives base_r 0.6 and top_r 1.0 for both … and the .Rmd and its knitted output print the same". Cell 16 prints the knitted output as "AS=2. Top radius = 1 Bottom radius =0.8" for object four. The labels file's 0.6 for object four therefore matches neither the knitted output nor the images.
- **Summary (cell 82):** "The labels file swaps the base and top radii of 1A objects three and four (base 0.6, top 1)". **README:** "the labels file's radii of objects three and four are swapped". For object four this is not a swap: the images give base 1 and top 0.8, and the file gives base 0.6 and top 1 (cells 16, 18).
- **Cell 69 and the record's fig4ab notes:** "0.061, 0.047, 0.056, 0.050 and 0.050". Cell 68 prints 0.04995 twice. Under the paper code's choices (adjusted R², 130 rows), the children's p is therefore below 0.05 under 3 of the 5 seeds. "Straddles 0.05" remains true, but the rounding hides which side.
- **Record, si-children-age-no-difference notes:** the statement about `Raw data/Individual plots.pdf` ("whose only text … is the caption …") is supported by no notebook output. The record says so itself.
- **README:** "as the script and the Methods do". The script's use of `fall` is inferred, not shown. Cell 20 shows `ob_feats` is never assigned, and finding 6 correctly says "as far as the deposited files show".
- **Cell 63:** "The paper's differences follow the means of the resample PSEs". This holds for height, base and T/B ratio. For ResNet-50 the deposited values are closer in both 2A and 2B (cell 62).

The record states my round-1 reasons in my own words: the `reason` fields reproduce my table entries, with my problem text added. The record now disagrees with me only on si-rt-proportion-of-falling, where it adopted my outcome, so `agrees: false` is correct there.

### 3. Round-1 points

**Resolved:**
- Problem 1: all raw columns are printed, and `participant_recode` is explained (cell 15).
- Problem 2: the knitted html files are read (cell 16).
- Problem 5: tolerances are checked on every source, and the 2B outcome is marked assumed (cell 62).
- Problem 9: the 1A ground truth is settled from the images (cell 18). This produced finding 5.
- Problem 8, evidence part: the script's fitting lines and the C values are printed (cell 20).
- Section C items on the `fall` column and C values, the full columns, the html files, the paper-scale trend variant, the model differences and the 1A ground truth: all addressed.
- Problems 10–14: answered and do not bear on a conclusion.

**What remains that bears on a conclusion:**
1. **Contrast scale (problem 3):** fig3b-exp1a and 1b are partial only under the claims file's scales. Under the paper's implied scale both would be reproduced in 1A, and in 1B under the point readings. This is a gap in the claims file, asked of a reader.
2. **Model-trend p-values (problem 4):** with 1000 or more resample PSEs per object, the paper's base p = 0.092 cannot be reached. fig3c-exp1a's not reproduced comes partly from the reading.
3. **Type III means (problem 6):** the fig3b-exp2b object part holds only with unweighted means. It is marked assumed.
4. **Seed sensitivity (problem 7):** fig4ab depends on the seed (2 of 5 seeds fail; 3 of 5 under the paper code's variant). fig3c-exp2a is reproduced under one other seed.
5. **The `fall` column (problem 8):** resnet-regression-vpa is reproduced only with the label column as an input, and the outcome is not marked `assumed`.
6. **fig3c-exp2b:** the outcome rests on resample PSEs where the claims file says the dataset's own outputs come first. On those outputs it would be not reproduced.
7. **Fig5 component count:** the 15 components are taken from the file, not recomputed.

### 4. Critical findings

Only one finding is rated `critical`: **finding 5** (`metadata_error`, labels_adjusted.csv radii for 1A objects three and four).

- **What the outputs show:** the named cell is `finding-object-geometry`, which is cell 18. It shows what the finding states:
  - The labels give base_r 0.6 and top_r 1 for both objects.
  - In the stimulus images, top over bottom width is 0.59 and 0.80, and height over bottom width is 1.56 and 2.09. This matches the wide end down.
  - Objects one and two check out (0.06 and 0.31).
  - The critical angles in the file (38.55, 28.36) are the wide-end-down ones. The human PSE means (31.3–39.5) agree with them, not with the narrow-end-down 18.98 and 20.43.
  - The 2A cylinder's radius 1.41 against the critical angle's radius 1 is shown in cell 7.
- **One inaccuracy:** the claim that the knitted output "prints the same" is wrong for object four (cell 16 shows bottom radius 0.8; see section 2).
- **Versions:** the finding gives no `versions` and no `fixed_in`.
- **Rating:** `critical` is right. The values are wrong, and nothing in the CSV shows it: they look plausible, and finding the error takes a frustum-centroid recomputation or measuring the images. Any analysis that takes `base_r` and `top_r` as given, including the paper's base and T/B ratio models, is trained on wrong inputs for these two objects.
