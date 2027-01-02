# Verifier report, round 2: doi:10.1162/netn_a_00454 on ds004100 v1.1.3

`docs/protocol.md` and `questions/karimi-rouzbahani-2025.yaml` were not among my materials. I used the definitions in the task and did not re-run anything.

## 1. Outcomes and assumptions

**I agree with all 35 outcomes: 14 reproduced, 6 partially reproduced, 15 not reproduced, none blocked.** I counted them from the claims file and the attempt record. They match the `OUTCOME` lines in the notebook, including the two `seed_sensitive` marks.

The least secure are:
- **figs4-no-demographic-effects (reproduced).** It fails under one seed, O3 (b), O1 (b) with weights as lengths for eccentricity, O1+O2+O3 (b), 5 folds, per recording, and class scores (cell 106).
- **fig5a-betweenness (not reproduced).** Two seeds reproduce it and one is partial. Without the filter edge it is partial (cells 80, 136).
- **fig4b-within-patient-correlation (reproduced).** It is decided by DCOH, with median r 0.060 and mean -0.001 (cell 65).

Eleven outcomes carry `assumed: true`, and each states its assumption.

| Assumption | Claims | Reasonable? |
|---|---|---|
| O1 (a), orientation | fig3a-sink, fig3b-source, figs2-in, figs2-out, figs3-interictal, fig4b-within, fig5a-eccentricity | Yes, as the claims file's main reading. Cell 141 suggests the authors used (b): 90 of 130 entries match, against 73. |
| O2 (a), lengths of 1/weight | fig5a-eccentricity, fig5b-betweenness | Yes. It fits the paper better for betweenness and worse for eccentricity. |
| O3 (a), time from the contact | figs4 | Yes. |
| AUC from predicted classes | figs4, figs5-epochs-above-chance, fig6-separate-windows-better | Yes, as it follows the code, but **its stated basis is incomplete**. |

**The claims file misreads the paper on the AUC.** It says "the Methods say only AUC", and the attempt record repeats this. The Methods (Multivariate Pattern Classification) actually call the AUC a metric for "comprehensive, threshold-free classification performance".
- That wording favours class scores and conflicts with the code.
- Under class scores figs4 is not reproduced (BF 470), and the other two claims are partial.
- The deviations of these three claims, and finding 12, should quote the wording.

All quotes in the claims file are in the paper's text. My two round-1 points on the claims file (the insular patient, and the column labels bearing on O1) still stand there.

## 2. Text against printed outputs

The numbers in the "**Result:" conclusions match the outputs. Each claim's notes repeat its conclusion, apart from the questions to the authors and the closing sentence on assumptions. The README's claim counts and its orientation paragraph are supported.

These sentences are not supported, or only partly:

1. **Cell 135:** "the duplicate seizure is counted twice, as the paper's count of files suggests". The paper counts 204 ictal recordings and its code 203. Cell 5 finds 207 in the 55 patients, or 206 without run 4. The counts do not suggest this, and the difference is not mentioned anywhere.
2. **Cell 142:** "The outcome of seven claims changes with O1, O2 or both", plus fig5b-betweenness with O2. Cells 106 and 139 show that figs4 also changes, under `1b 2b(ecc)`. The later sentence on what figs4 depends on leaves this out, along with the per-recording variant.
3. **Cell 142:** "for the classifier also the combinations of O1, O2 and O3". For single windows only O1+O2 and its eccentricity-only form were run (cell 109). Combinations with O3 were not.
4. **Record, finding 2:** "LB1 and LB2 are both seizure onset contacts". No output shows this.
5. **Record, finding 5:** "the outcome and Engel class of its other rows agree with the file". Cell 25 prints only HUP157 and the Engel I totals.
6. **Record, finding 1:** "50 samples (0.1 s) at the end". They are samples 120175 to 120224 of 120500, about 0.55 s before the end (cell 17).

Two omissions:
- **Cell 119 and the fig6-separate-windows notes** give only the paired BF of 135 for the interictal gain. The two-sample BF is 0.469 (cell 118).
- **The README** names orientation as the main dependence. It does not mention path lengths, the AUC form or the two seed-sensitive claims.

The record also says that DTF, DCOH and PDCOH once differed from the packages by up to 0.05, and that two runs differed slightly. The notebook does not show either, so I could not check them.

**Round-1 reasons.** All 35 are in my own words, matching my table exactly. The blinding quote is accurate.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Dependence on O1 and O2 | Resolved. The wording is as I asked, apart from figs4 (section 2, item 2). |
| 2. Betweenness decided by one seed | Resolved. It is marked, plotted and tested over 50 draws (ANM 7.52, CDS 9.86). |
| 3. Joint readings for the classifier | Resolved for the pooled claims. No outcome changes except figs4. |
| 4. Class scores | Resolved in the table. The "threshold-free" wording remains. |
| 5. Leakage in the pooled folds | Resolved. The conclusion now rests on folds split by contact (cells 95, 98). |
| 6. Contact spacing | Resolved as a stated limit: 5.7 against 13.5 mm (cells 5, 8). |
| 7. Data exclusions | Resolved. No outcome changes (cell 136). |
| 8. Filter edge | Resolved. Only fig5a-betweenness changes. |
| 9, 10. Kernel estimator not run, few repeats | Not done, but stated. |
| 11. Measures that cannot tell in from out | Resolved (cells 29, 142). |
| 12, 13. Claims file | Said to be passed on as questions. I could not check that file. |
| Agreement with the packages | Resolved for ten measures on one epoch of 7 contacts (cell 11). CCE, DI and LMFIT are not covered there. I checked DI and LMFIT by direct computation in round 1. |
| Blinding | Explained. The code cells still print outcomes by design. |

**What remains that bears on a conclusion:**
- The Methods' "threshold-free" AUC, for figs4, figs5-epochs-above-chance and fig6-separate-windows-better.
- The spacing difference, which could by itself raise SOZ strength and cannot be separated in this design.
- The open readings O1 to O3, which only the authors can settle.

## 4. Critical findings

**Finding 1, HUP111 ictal run-02 and run-04, is the only one rated `critical`.**
- **Shown:** yes, in cell 17, the cell it names. It prints 104 channels and 120500 samples, of which 50 differ. The difference before the last 2 s is 0.0 uV, and duration, onset and offset are the same. Run 5 differs in 120425 samples.
- **Less fully shown:** the "zeros against signal" statement is printed for four samples of one channel only.
- **Versions:** all 319 EDF files have the same content id in 1.1.0, 1.1.1 and 1.1.2 as in 1.1.3, so the problem is in all four versions named. No `fixed_in` is given, which is consistent.
- **Rating:** `critical` is right. One recording is deposited as two and nothing in the files says so.

On the two `major` findings:
- **Finding 3 (HUP180)** is close to `critical`, because an analysis reading only that file's table would go wrong unnoticed. I would keep `major`, since the other six tables and CHANGES reveal it.
- **Finding 2 (twin contacts)** is acceptable as `major`. The cause is unknown and no outcome changes without these patients.

## 5. Plots

I opened every image in the claims' cells and in the cells of the critical and major findings. Most agree with the printed numbers and are readable. The exceptions are:

- **Cell 44 misleads.** It plots log10(BF) times the sign of the difference, so the side flips whenever BF is below 1. Interictal DCOH (0.34-, SOZ lower) appears at about +0.5. Ictal SGC (0.375+, SOZ higher) appears at about -0.4. The upper-right region, and so the conclusion, is correct.
- **Cell 17, title.** "largest difference 0 uV over all channels" leaves out the last 2 s, where the runs differ by thousands of uV. The plot does not show that stretch.
- **Cell 47 is hard to read.** Labels overlap near the origin in the right panel (SGC, DI, GD) and around CDS and DTF/PDCOH in the left.

Every claim has a plot, as do the critical and major findings. The minor findings have none, and the printed lines are enough there.
