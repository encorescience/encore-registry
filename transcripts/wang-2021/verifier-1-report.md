**A. Outcomes (23 claims in the claims file; none blocked)**

| Claim | My outcome | Reason |
|---|---|---|
| sec22-cohort | partially_reproduced | 6 of 8 counts are exact (cell 17). IRT-2 has 1009 subjects against the paper's 1010, and IRT-2 Group 1 has 539 against 540. The archive's file list (checked) has no excluded subjects and no individual oral readings. |
| table1-demographics | partially_reproduced | IRT-1 counts are exact (606, 966). IRT-2 has 600 against 601 and 955 against 956 (cell 19), which fits one missing IRT-2 subject. |
| table3-correlation-groups | reproduced | 16 of 16 values are within tolerance under both round readings. The largest Group 1 to Group 2 gap is 0.094 over all locations under "first" (cell 21). |
| table4-auc-groups | reproduced | 16 of 16 values are within tolerance. TCEmax and Tmax exceed TFC everywhere, and the largest gap is 0.045 under "first" (cell 23). |
| sec31-pearson-r-all | reproduced | 8 of 8 values are within tolerance under both readings (cell 25). All are 0.01 to 0.04 below the paper's values. |
| fig4-fig5-concurrency | partially_reproduced | Density peaks: 8 of 8 within 0.3 C. Concurrency points: 7 of 8. IRT-2 TFC is at 34.19 C against 34.5, under both readings and all seeds (cell 27). The criterion has no partial rule, so strictly it is not met. |
| sec31-quadratic-nonmonotonic | reproduced | The turning point lies inside the training range in 8 of 8 cases (cell 30). |
| table5-6-segmented-full-range | reproduced | Segmented is smallest in 16 of 16 comparisons, and 10 of 10 values are within tolerance under every reading and seed (cell 34). |
| table5-6-diagnostic-zone | partially_reproduced | 3 of 4 cases are met under bins of Tskin and under bins of Tref at 0.1 and 0.2 C. IRT-2 TCEmax offset fails on SD 0.412 > 0.4 (cell 36). With Tref bins of 0.5 C only 2 of 4 are met. |
| sec32-repeatability | reproduced | Mean 0.133, minimum 0.068, maximum 0.219 C under Tref bins, all within tolerance (cell 38). |
| table7-best-diagnostic-methods | partially_reproduced | In 4 of 4 cases the best method is offset, weighted or binning. Only 7 of 9 values are within tolerance: IRT-2 Tmax offset and weighted dSeSp are 0.158 and 0.154 against 0.20 (cell 40). |
| table7-segmented-worst | partially_reproduced | Segmented is worst in 4 of 4 cases under 3terc and 2ls, and 3 of 4 under 3ls. Segmented Se is 0.66 to 0.75 against 0.55 to 0.66, so only 1 or 2 of 5 values are within tolerance (cell 42). Under r1 and 3 of 5 seeds the 3terc reading drops below 3 cases. |
| sec34-zone-metrics-predict-diagnosis | not_reproduced | Zone bias correlates strongly with dSeSp (rho 0.77 to 0.92), but full-range SD correlates more strongly than zone SD (0.45 against 0.17) in every combination (cell 44). The rule also fails on the paper's own tables. |
| fig8-optimal-cutoff | reproduced | Offset 0.048 and weighted 0.062 C, both below 0.1. Average 0.084 to 0.108 under reading (a) and 0.064 to 0.077 under (b), within 0.08 ± 0.04 (cell 46). |
| sec41-inverse-regression | reproduced | At most 4 of 16 cases improve under every reading. The count is exactly 4 with Tref bins of 0.1 C (cell 48). |
| fig6-scatter-trend | reproduced | All four parts of the rule hold under bins of Tref and fail under bins of Tskin, where offset is most dispersed (cell 50). Tref bins are the reading Table 5's binning row supports (see B3). |
| fig7-proportional-bias | reproduced | The Bland-Altman slope is about -0.19 with p of about 1e-10 for all three segmented readings (cell 53). |
| fig9-difference-vs-reference | partially_reproduced | Under Tref bins, 3 of 4 methods are negative and significant; binning gives r of about 0 (cell 55). Under Tskin bins it is 4 of 4. No single binning reading reproduces both fig6 and fig9. |
| sec351-irt-vs-ncit-accuracy | reproduced, resting on Tref bins of 0.2 or 0.5 C | Under those readings, 4 of 4 values are within tolerance and reading (a) holds (cell 57). Under Tref bins of 0.1 C it is 3 of 4 (bias -0.034 against -0.09 ± 0.05), and under Tskin bins 2 of 4. The notebook's "partially" comes from requiring every reading to pass (B1, B2). |
| sec351-irt-vs-ncit-diagnosis | reproduced | IRT-1 weighted dSeSp is 0.181 and 0.182, below 0.34, under both readings and all seeds (cell 59). |
| sec352-forehead-vs-canthus-bias | partially_reproduced | The Tukey pattern holds under readings (a) and (b): A–B p 0.84, C–D p 0.98, the other pairs p < 0.001. One expected value misses: IRT-1 TFCmax zone bias is 0.309 against 0.18 ± 0.1 (cell 61). |
| sec352-forehead-diagnosis | partially_reproduced | Under "first", the forehead minima are always larger than the canthus and whole-face minima, but IRT-2 TFCmax is 0.275, just below the 0.279 lower bound (cell 63). The claim is reproduced under r1 and under 1 of 5 seeds, so the result is borderline. |
| sec42-performance-requirements | not_reproduced | No case that meets the four requirements has dSeSp above 0.2. But IRT-1 weighted zone bias is 0.132 (TCEmax) and 0.145 (Tmax), above 0.1, so the weighted cases do not meet the requirements for both IRTs, under every reading (cells 36 and 65). |

**B. Problems**

1. [affects a conclusion] The decide functions combine the readings inconsistently. `decide_ncit`, `decide_zone` and `decide_t7best` require every combination to pass (`.all()`, or `mets == {4}`). `decide_t56seg` and `decide_rep` accept any combination (`.any()`). The claims file's opening comment says a claim is reproduced when it holds under a reading, with the outcome then resting on that reading. This changes sec351-irt-vs-ncit-accuracy from partially to reproduced.
2. [affects a conclusion] Cell 31 breaks ties between bin widths by taking 0.1 C. That is the author's own assumption, and the paper gives no width. The paper's Table 5 binning values for IRT-1 Tmax (bias -0.09, SD 0.41) match 0.2 C (-0.064/0.399) and 0.5 C (-0.059/0.403) better than 0.1 C (-0.034/0.382). This tie-break decides sec351-irt-vs-ncit-accuracy.
3. [does not affect a conclusion] Cell 31 adopts bins of Tref partly because of fig6's own outcome, which is circular. The Table 5/6 binning rows support the same choice independently: negative bias and the largest SD. fig9 holds fully only under bins of Tskin, and the notebook does not point out this conflict between claims.
4. [does not affect a conclusion] In `TABLE3_SITES`, TFL and TFR are swapped relative to the paper. T_FHLC gives the paper's TFR values and T_FHRC gives its TFL values, in all four group and IRT rows (cell 21). This only affects the 13 unjudged locations, and probably 4 of the 56 printed mismatches.
5. [does not affect a conclusion] `decide_segworst` judges ties with `np.isclose` at full precision. The paper reports two decimals, and the criterion counts ties as worst. IRT-1 TCEmax segmented_3ls (0.291) and ordinary (0.293) would then tie, giving 4 of 4 under 3ls too. The outcome stays partial because the Se values fail.
6. [does not affect a conclusion] In `inverse_fitters`, `inv_binning_ref_*` bins Tskin and `inv_binning_*` bins Tref. Each forward fit that bins Tref is therefore paired with an inverse fit that bins Tskin. Either pairing gives at most 4 improved cases.
7. [does not affect a conclusion] These are issues with the claims file, which I report and do not correct:
   - sec41: the rule needs dSeSp and Arms to improve together. That hides that inverse ordinary fits halve dSeSp in 4 of 4 cases (0.29 to 0.145, cell 48), which bears on the paper's "no improvement in terms of these metrics".
   - sec34: the Spearman rule fails on the paper's own tables (zone SD rho 0.05 against full-range 0.22), so the criterion is stricter than the paper's reading of its tables.
8. [does not affect a conclusion] `decide_sec352` combines splits for the Tukey readings as "rule holds in more than 50% of splits", not as a median. Reading (a) holds in only 64% of splits.
9. [does not affect a conclusion] Reading "first" replaces round 1 with a later round for 17 IRT-1 and 54 IRT-2 subjects. The paper says it used round 1 only, but its 1020 subjects and 612 training subjects support this reading, and it is stated as an assumption with r1 also run. It decides sec352-forehead-diagnosis, which is reproduced under r1 and partial under first.
10. [does not affect a conclusion] `decide_zone`, `decide_segworst`, `decide_fig6` and `decide_fig9` return "differs over readings", which is not a protocol outcome. The claims they cover were resolved above.

What checked out: fits use only training data (including the KDE weights and the Deming variance-ratio variant), so there is no train/test leakage. Units are degrees C throughout. On synthetic data:
- Deming with ratio 1 equals orthogonal regression, and with a very large ratio it equals ordinary least squares.
- `segmented_knots` recovers true breakpoints of 35.0 and 36.5 C.
- `auc` matches the rank AUC (0.8884 against 0.8883).
- `pooled_repeatability` recovers an SD of 0.2.
- The inverse ordinary fit equals 1 / (slope of Tskin on Tref).

**C. What I could not check**

- I could not confirm the site-to-column mapping or the left/right convention against `_Table1.pdf`. A notebook cell printing its definitions of T_FHLC and T_FHRC would settle B4.
- For the borderline results (fig4 IRT-2 TFC at 34.19 C, sec352-forehead-diagnosis IRT-2 TFCmax at 0.275, the 3terc reading of table7-segmented-worst), the notebook gives only medians. A per-split fraction meeting each threshold would show how stable they are.
- There is no single table of outcomes under one fixed binning reading (variable and width) across all claims that involve binning. That table would make the conflict in B1 to B3 visible and settle it in one place.
- `_one_split` is not tested for consistency between `tables()` and `sec352_run`. They use the same seed, so the splits should match, but a printed check that the test indices match would confirm the Tukey sets come from the same splits as the medians.
