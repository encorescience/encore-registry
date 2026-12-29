## 1. Outcomes and assumptions

The claims file has 21 claims and the attempt record has 21 outcomes: 9 reproduced, 8 partially reproduced, 3 not reproduced and 1 blocked. **I agree with all 21.** Each follows from its criterion and the printed output.

| Claims | Basis (cell) |
|---|---|
| table1-sex-by-age, table1-bmi | 21, 24. The result is the same with no selection of subjects, so leaving out `assumed` is right. |
| fig2-surrogate-similarity (blocked) | The criterion requires it. |
| fig3-hr-no-age-difference, fig3-sdnn-rmssd-lower, fig3-few-sex-differences | 33, 36, 39: 0 of 10, 15 of 20, 8 of 24. |
| table2-age-main-effect, table2-sex-main-effect, table2-no-interaction | 42, 45, 48: 5 of 6, 6 of 6, 3 of 6 significant. |
| fig4-det-few-differences, fig4-lam-higher-older, fig4-lam-higher-males | 51, 54, 57: 8 of 16, 5 of 6, 4 of 4. |
| fig5-more-nonlinear-females, fig6-lower-hr-nonlinear, fig7-female-sex, fig7-det-bmi-hr, fig7-lam-bmi-hr | 65, 68, 78, 81. The outcome is the same under all five seeds. |
| fig5-fewer-nonlinear-older (not reproduced) | 71: 5 of 10 with p < 0.05, where 6 are needed. Three of five seeds give partial. No run gives reproduced. |
| fig6-lower-bmi-nonlinear (partial) | 75: LAM p = 0.073. Two of five seeds give reproduced. |
| fig7-det-age (reproduced) | 83: 70+ has p = 0.046. One of five seeds gives partial, as does leaving out 0505 and 0686. |
| fig7-lam-age (partial) | 92: only 50-59 passes, p = 0.048. One of five seeds gives not reproduced. |

The last four are correctly marked `seed_sensitive`. Letting the claim's own seed decide is a stated rule, and the spread over seeds is shown.

**Assumptions.** The 18 outcomes marked `assumed: true` all state their assumptions, and I find them reasonable:
- The segment rule was fixed on counts of recordings only.
- Bonferroni reading (a), the beat series, the Euclidean norm and the two-sided test are the criteria's first or best supported readings.
- The 32-tap wavelet follows Keylock (2010).
- The Theiler window of 1 is fixed by the criterion. It is listed under `deviations` only for fig4-det-few-differences. For table2-sex-main-effect it appears in the notes.

**Misreading of the paper in the claims file (new; I missed it in round 1).** The criterion of fig4-lam-higher-older says the Discussion "speaks of a progressive reduction of DET and LAM values". The last entry of `checks` says the same. The paper's sentence is "a progressive reduction in the **statistical dispersion** of HRV data and nonlinear measures values (DET and LAM)", followed by "this constriction". The natural reading is that the spread shrinks, not the values, so it does not contradict the Results. No outcome changes, because the criterion follows the Results.

## 2. Sentences the outputs do not support

**Wrong**
1. Record, table1-bmi notes: "All twelve means are within 0.5 kg/m2 of the paper's printed ones". Men of 70+ are 25.43 against 26, a difference of 0.57 (cell 24). Eleven of twelve are within 0.5. The outcome is unaffected.
2. Cell 55: "against its Discussion, which speaks of a reduction". Finding 15 in the record says "a progressive reduction of DET and LAM values". Both repeat the misreading above. Finding 15 should be withdrawn or reworded.
3. Cell 66: "on which side of a threshold three claims fall". The same paragraph then names four claims, and cell 65 shows four changing with the seed. The README and the Summary correctly mark four.

**Incomplete or overstated**

4. Cell 31: "for DET it does not without 0505 and 0686 (p = 0.083)". Cell 30 shows the DET interaction losing significance under four of the six alternative selections: this one, without the subjects of 50+ over a tenth (0.124), without the adaptive rule (0.084), and the stricter rule (0.074). The record's note also names only the first.
5. Cell 97: "the numbers per group agree closely with the paper's Table 1". Women of 70+ are 26 against 17 and men 7 against 5 (cell 13). The same Summary says there are "more women over 70". Cell 14's "in most groups" is accurate.
6. Cell 79: "It holds for one statistic only with the maximum norm or when each surrogate has its own embedding". It is also partial under both one-sided tests (cell 64) and for the 3 Hz series (`surrogate_variants.ipynb`, cell 3). The record's note lists these.
7. Record, table2-sex-main-effect: "DET is not (p = 0.08)" with a Theiler window equal to the delay. No output prints this p-value. Cell 30 shows only "5 of 6 as the paper".
8. Record deviations and finding 7 describe 0686 as irregular throughout. Cell 18 says it has "early beats throughout, on a regular background", and the figure in cell 17 fits that. The likely exclusion as arrhythmia still stands.
9. Record, response on fig5-fewer-nonlinear-older: "the difference seen in round 1 is the size of random variation". Cell 65 shows this for the class of single series (6.1 and 7.9% against 4.7 to 7.6%), not for the group counts. In round 1 the 16-tap run gave 6 of 10 on all five seeds, and BMI was reproduced on all five. The 32-tap run gives 5, 6, 7, 5 and 6, and reproduces BMI on two. A small wavelet effect is not excluded. Cell 66's wording, "cannot be told apart by this", is acceptable.

I found no other unsupported number in the Result conclusions, the Summary, the README or the notes. I could not check the README's run times against a printed total.

**Round-1 reasons in the record.** They are close to my wording and the `agrees` values are right, with these omissions:
- My word "provisional" is missing for fig5-fewer-nonlinear-older and fig6-lower-bmi-nonlinear.
- Problem 5 (high false-positive rate for DET) appears only in a response, never as my reason.
- From problem 4, the point that the 3 Hz series removes most effects is missing.
- From problem 6, the synthetic test (10 of 200 random-RR records kept) and the count of 1053 against 1026 are missing.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Wavelet | Resolved. The 32-tap filter is the main run over five seeds, and two outcomes changed. |
| 2. Theiler window | Disclosed and still open. The record says it is put to a reader in `questions/calderon-juarez-2023.yaml`, which I was not given. |
| 3. Fig. 5 on its threshold; selections not run | Resolved. The count is 5 under every selection, and the seed dependence is stated. |
| 4. Test direction and input series | Disclosed. Only the paper's authors can settle it. |
| 5. DET false positives | Resolved. Plain IAAFT gives 59.5% against 58.0% (cell 62), and the consequence is stated in cell 63. |
| 6. Irregular rhythms | Resolved as disclosure. The ECGs are shown, and every tested claim on Figures 3 to 7 and Table 2 is rerun without 0505 and 0686. |
| 7. LAM axis | Resolved. No Figure 4 or Table 2 outcome changes. Fig5-fewer-nonlinear-older becomes partial (6 of 10). |
| 8. 3 Hz iterations | Disclosed. It decides no outcome. |
| 9. Wording on the norm | Resolved. |

**What remains that bears on a conclusion**
- **Theiler window equal to the delay:** it would make fig4-det-few-differences reproduced, table2-sex-main-effect partial and fig6-lower-bmi-nonlinear reproduced.
- **Random draw:** four outcomes depend on the seed. For fig5-fewer-nonlinear-older most seeds give partial, so "not reproduced" should always be quoted with that caveat.
- **Unstated methods:** test direction, input series, Bonferroni family, type of sums of squares and form of the regression each move at least one outcome.
- **Kept recordings of 70+ years:** they decide fig7-det-age and the DET interaction. Table2-no-interaction stays not reproduced under every selection.

## 4. Critical findings

One finding is rated `critical`, **number 1** (two recordings each deposited as two subjects of opposite sex).

- **Shown by its cell:** yes. The output `finding-duplicate-recordings` is cell 6. All 15.1 min of 0093 match 0157, and all 15.0 min of 0467 match 0704, with ECG and blood pressure correlations of 1.000000. Each pair has age code 4, BMI 22 and opposite sex codes. Cell 7 supports it independently, with 927 and 920 shared runs of RR intervals at the same offsets.
- **Small gap:** the cell prints codes (Sex 1.0 and 0.0, Age_group 4.0), not "female", "male" or "30-34 years". The sex decoding is in `hrv_aging.py`. The 30-34 label comes from the project page and is not printed.
- **Rating:** `critical` is right. One recording counts as two subjects, at least one sex label in each pair is wrong, and nothing in the files shows it. The effect on this paper's claims is nil: leaving out both records of each pair changes no outcome (cells 30 and 64).
- **Versions:** the finding gives no `versions` or `fixed_in`, so there is nothing to compare. The outputs cover version 1.0.0 only.

I would keep `minor` for the other four data findings (2 to 5). Their named cells (5, 8, 9 and 10) show the problems in the files. The project page's silence on missing values and on the second lead is not printed.
