# Verifier report, round 2: anjum-2024-01

I read both executed notebooks, `leapd.py`, the claims file, the attempt record, the README and the paper text. I did not re-run anything or download EEG. I also queried OpenNeuro metadata for the datasets named in the blocked notes.

## 1. Outcomes

**I agree with all 38 outcomes.** Counted from the attempt record, 17 are reproduced, 9 partially reproduced, 3 not reproduced and 9 blocked. The Summary table, the README table and the record agree on every outcome and flag.

**Assumptions.** Four outcomes carry `assumed: true`. Each assumption is stated.

| Outcome | Assumption | Reasonable? |
|---|---|---|
| fig2a-beta-power, fig2a-theta-power | S-a | Acceptable only because it was fixed beforehand. The outputs favour S-b (cells 27, 30, 33, 36, 39, 89), and the entry says so. |
| fig2d-frequency-ranges, table2-moca-pd-and-controls | H-a | Defensible but debatable. The Methods twice word the maximized quantity as "Spearman's rho correlation" without age. The Summary now gives both arguments. |

- No other outcome needs the flag. Where S or H readings apply elsewhere, they agree at the deciding seed.
- The five `seed_sensitive` flags outside fig2d and table2-moca-pd-and-controls, and those two, match the H-a rows of cells 48, 66, 74, 77, 92 and 101. That makes six flags in all: fig2d, moca-pd-and-controls, regression-fit, quadratic-better, detection-pd-and-controls and number-of-electrodes.

**Blocked claims.** All nine are justified.
- ds008875 has only `participant_id` and `group` in participants.tsv.
- ds007020 says it holds no clinical data beyond mortality.
- ds008768 refuses access.
- I did not check the deleted lab link.

**Claims file.** I found no misreading of the paper that changes an outcome. The S-a and H-a labels remain debatable.

## 2. Sentences against outputs

The numbers in the "**Result:" conclusions, the Summary, the README and the notes match the printed outputs, except for the points below. None changes an outcome.

**Overstated or not supported**

1. **filter_checks cell 9:** "the size of the correlations does not depend on these choices". The main notebook's Summary (cell 111) repeats it: "The size of the correlations stays".
   - filter_checks cells 7 and 8 contradict this for Yule-Walker. Its LOOCV rho under H-a is 0.554 to 0.601, against 0.621 to 0.707 with the main setting. The ranges do not overlap.
   - The first-seed value, 0.597, is below the LOOCV tolerance of table2-leapd-moca (0.63).
   - The record prints 0.597 without saying it misses the tolerance. The claims file calls Yule-Walker "the usual meaning of LPC", so this should be said.
   - The sentence holds for `butter(3)` and for the narrower bands.

2. **filter_checks cell 9:** "fig2d-frequency-ranges would therefore not be reproduced with `butter(3)`".
   - This holds for H-a. Under H-b at the first seed, `butter(3)` over 4 Hz puts 7 electrodes on their side, which is partially reproduced (cell 7).
   - The record's note states the H-a limit correctly.

3. **README:** "no sign of a recording deposited twice, in whole or in part".
   - Cell 5 tests one planted 30 s copy in one pair (0.173, against an observed maximum of 0.13). Shorter copies could be missed.
   - Cell 6 states the 30 s limit. The README should too.

4. **Cell 17:** the statement that two runs of the first-round code gave different numbers at the second seed is not shown in any output. The text admits "not run here". The record's "two full runs of the revised entry agree in every result" is also not shown.

5. **Record, fig2e note:** "Means of linear values and either scale of the LPC spectrum give the same".
   - The outcome is the same. The peaks are not: 8.35 to 8.40 and 10.00 to 10.15 Hz with linear means, against 9.55 and 10.75 Hz (cell 51).

6. **Record, fig2a-delta note:** it gives 0.221 for S-b with the mean removed, but not that this variant is only partially reproduced (cell 36).

7. **Cell 64 and the record:** "more than the 0.33 of the true scores in every one of 60 shuffles" is correct (cell 63).
   - Shuffling also removes beta power's real correlation, which widens the null difference, so p = 1.00 is not a fair test of the difference.
   - The conclusion still stands, because the LEAPD rho itself is no better than its null.

**My round-1 reasons.** They are in my words and faithful, but shortened. Three omissions are worth restoring:
- **Problem 1:** the nested accuracy of 53.7% was "below the 57% from calling everyone normal".
- **Problem 2:** the claims file takes its Welch settings from `display_psdB.m` but not the normalization that function calls.
- **Shuffled claims:** "it cannot detect this" no longer has anything for "this" to refer to. It meant overfitting from the parameter search.

The cell numbers in those reasons (15, 17, 49) refer to the first notebook. The same cells are now 19, 22 and 69.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Search-matched null | **Resolved.** 60 full searches give p = 0.61 for rho and 0.49 for AUC. Three nested splits give rho 0.20 to 0.23 (cells 45, 60, 86). The conclusions, Summary and README say the result is not evidence that the index measures cognition. |
| 2. S-a against S-b | **Resolved.** The outcomes are kept, and the text says the paper probably used S-b. |
| 3. Seed dependence | **Resolved.** It is flagged and counted. |
| 4. H-a debatable | **Resolved** by disclosure. |
| 5. The 0.671 correlation | **Resolved.** It is line noise between sub-121 and sub-133: -0.03 at 1 to 45 Hz and -0.78 at 55 to 65 Hz (cell 5). |
| 6. Filter form and order | **Resolved for the eight named electrodes.** The 2020 code lines are quoted, and 53 of 406 bands are unstable as a transfer function. |
| 7. Averaged and pooled p-values | **Resolved.** They are no longer printed. |
| 8. sub-087 | **Resolved.** LOOCV rho is 0.638 without it, and the spectral values move by at most 0.004 (cell 16). |

**What remains that bears on a conclusion**

- **Estimator.** With Yule-Walker, the combined correlation on the paper's electrodes falls below tolerance (section 2, item 1). It was not run on all 60 electrodes, so the effect on table2-leapd-moca is unknown.
- **Filter order.** `butter(3)` was not run on all 60 electrodes. It lifts all eight named electrodes above 0.369, so fig2c-single-electrode-leapd could change. The record says this.
- **Rounding.** The last-digit test covers one perturbation at the first seed. The first-round discrepancy was at the second seed. There, table2-detection-all passes on accuracy by only 0.1 point (72.50 against a bound of 72.40, cell 86). "All seeds agree" is therefore fragile at that seed. The deciding seed is not affected.
- **Evidence for a weaker real relation.** The single-electrode p of 0.016 is the smallest that 60 shuffles can give. The nested p-values (0.004 to 0.013) come from a standard t formula, not a shuffled null, and the three splits reuse the same participants. "Do point to a real relation" is fair as a hint, not as a test.
- **Unavailable from the archive.** The authors' code, the 32 out-of-sample participants and the NIH-Toolbox scores. The values read by eye from Figures 2 and 3 are still unchecked by me.

## 4. Critical findings

**No finding is rated `critical`.** The six findings about the data are two `major` and four `minor`. The four about the paper have no severity. None gives `versions` or `fixed_in`.

I would not raise any to `critical`. The outputs show no duplicated recording within the 30 s limit, and no mislabelled one. File names match participants.tsv, and the group demographics and recording lengths match Table 1 (cell 4). The sub-087 amplitude is evident from the values, so `minor` is right.

Two small points on the minor findings that name `finding-channel-metadata` (cell 9):
- That cell reads the ground and the electrode coordinates from sub-001 only, while the finding speaks of "the JSON files" in general.
- The microvolt-sized amplitudes and the 2.0 to 5.7 minute durations are shown in cell 4, not in cell 9.
