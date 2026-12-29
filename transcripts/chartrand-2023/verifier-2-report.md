# Verification report, round 2: chartrand-2023 on DANDI:000630

I worked from the files in the directory and did not re-run the notebook or download data. `docs/protocol.md` and `questions/chartrand-2023.yaml` are not among my files. Where I accept an outcome because of a protocol definition, I rely on the attempt record's wording of it.

The claims file has 41 claims and the attempt record has 41 outcomes: 17 reproduced, 17 partially reproduced, 1 not reproduced and 6 blocked. The notebook Summary and the README give the same outcome for every claim.

## 1. Outcomes and assumptions

**I agree with all 41 outcomes.** That includes the four I disputed in round 1:

| Claim | Attempt | My view now |
|---|---|---|
| figs3a-sag-adaptation | partially | **Agree.** The slope is negative (p = 3e-10) but R² is 0.273 against 0.74. This fits "present but weaker". |
| fig1b-three-subclasses | partially | **Agree, but one stated reason is wrong (section 2).** The human count of ten holds. The mouse count is 9, not 8, and the main list gives 1–2 groups, not 3. |
| fig4d-mouse-no-rosehip-ephys | partially | **Agree, only under the "holds in part" rule.** Sag holds, but the distinguishing part fails. Cell 56 gives irregular firing in 4 of 18 MC4R cells (22%) against 15 of 163 LAMP5 cells (9%), the reverse of the claim. The conclusion should say so. |
| fig5c-cacna1g | partially | **Agree.** The joint signature is in 42 or 43 of 85 PAX6 CDH12 nuclei (cell 130). In patch-seq, 70% of these cells express NDNF, which also counts against a full match. The "most nuclei" rule is the attempt's own. |

**Assumptions.** Nineteen outcomes have `assumed: true`. Each states its assumption or its own rule, and each is reasonable. Four points:
- **Sweep QC (fig2c-subclass, fig4b-mc4r-sag, fig6a).** Well supported: the fork's thresholds match the published values better (95% against 91%, cell 10), and both results are shown (cells 72 and 152).
- **Marker list (fig1a, fig1b, figs1d, fig6b, fig6c).** Reasonable for human (715 genes against the paper's 747). For mouse it is 613 genes against the 4,020 that cell 107 gives for the paper. The record's deviations do not mention this gap, which bears on the species comparisons in fig1a and fig6c.
- **fig1e-subclass-proportions should also be `assumed: true`.** All its mouse cells are a substitute, and the authors' saved output passes where this test misses.
- **fig6d-gmm-subclass-f1 is rightly `seed_sensitive`.** It is reproduced at the criterion's seed 0. Two of the claim's five seeds, including the first, put "all others" at 0.588, out of tolerance.

**Claims file, points to report:**
- fig3d-ephys-species names two outcomes for the same result.
- figs3c omits the legend's own rule.
- fig6c omits the N<10 exclusion.
- fig5c omits that the paper also matches SST BAGE2 to the α7 signature.

## 2. Sentences the outputs do not support

**Wrong numbers or facts**
1. **Cell 141, and the fig6b notes and response:** "0.484 (log, 4 folds)". Cell 140 prints **0.504** for both spline and kernel. The outcome does not change, as 0.504 is also outside 0.531–0.649.
2. **Cell 141, and the fig6b notes:** "Spline and kernel curves give nearly the same r (at most 0.021 apart)". The largest difference in cell 140 is 0.016 (0.579 against 0.563), and 0.004 on the main list. Items 1 and 2 may be left over from an earlier run.
3. **fig1b notes:** "one subclass always forms", and the response "One of the three subclasses (LAMP5) forms under every seed". In cell 112 the full LAMP5 group forms in only 2 of 5 seeds with the main list. The other three join only DBP and LCP2. One repository-list seed lacks LCP2.
4. **Cell 128, and the fig4c notes:** "The patch-seq cells show the same." This is only partly true. In cell 127, VIP PCDH20 (6.34) exceeds ADARB2 MC4R (5.66), but VIP TSPAN12 (5.20) does not. The outcome stands.
5. **README:** "It takes about 17 minutes". Cell 158 prints 27.1 minutes.

**Imprecise wording**

6. **Cell 157, Summary:** "most pairs have an AUC of 1", said of Figs. 1A, 6B and 6C. For mouse in Fig. 6C it is 2–3 of 6 pairs (cell 143).
7. **Cell 157, Summary:** "the deeper mouse types of Fig. 1E come from the Allen Institute's metadata". In the main test all 278 mouse cells do (cell 118).
8. **Cell 57, and the fig4d notes:** "The paper's own values give the same picture." Nearly: there LAMP5 is exactly half (15 of 30), not 47%.
9. **Cell 5:** recording dates are said to be "compared one by one in the next section". Cell 10 compares age, sex, donor and cell name, not dates.

I found no other unsupported sentence. Values quoted from the authors' notebooks, such as the fig1e p-values and the 152 against 42 cells, are not printed here, so the outputs cannot confirm them.

**My round-1 reasons** are stated faithfully, with the correct outcomes and the correct four disagreements. Some entries merge my table reason with a point from section B, and those are attributed. The four "The verifier would give…" sentences (figs3a, fig1b, fig4d, fig5c) now need updating.

## 3. Round-1 points

**Resolved**
- **B1:** saturation is now counted and a measure without a ceiling is shown.
- **B3:** markers chosen within folds give the same result.
- **B4:** the curves are refitted with a spline and 2,000 genes, with kernel regression as a variant.
- **B5:** the N<10 rule is now the main reading.
- **B9:** both partial tests were run, and both support the paper.
- **B10, B11, B13, B14:** stated or tested.
- **B12:** all electrophysiology claims were rerun with the Methods' thresholds.
- **Section C:** the per-cell table, saturation counts and fitted curves were added.

**Disclosed, but still open**
- **B2:** the reason for the derived list is given, but figs1d and the fig1b group count still depend on it.
- **B6:** the conflict in the criterion is stated and needs the reader's decision.
- **B7:** the substitute mouse cells are described but not marked as an assumption.
- **B8:** low power is now quantified. Donor condition is still unknown for 108 cells.
- **B15:** the record says a reader was asked about figs3c, fig6c and fig5c. I cannot see those questions.

**What remains that bears on a conclusion**
1. Correct 0.484 and 0.021 in fig6b.
2. Correct the "always forms" reason in fig1b.
3. Mark fig1e as `assumed: true`.
4. State the 613 against 4,020 mouse gene gap for fig1a and fig6c.
5. Add the 22% against 9% comparison to fig4d.
6. Get the reader's decision on fig3d-ephys-species.
7. Treat fig1a and the first part of fig6c as unsettled. The d′ is saturated, and measures without a ceiling do not agree with it.

None of these changes an outcome now.

## 4. Critical findings

**No finding is rated `critical`.** Of the 18 findings, 3 are `major` (numbers 1–3), 5 are `minor` (4–8) and 10 have no severity (9–18). None gives `versions` or `fixed_in`.

I see none that should be `critical`. The outputs show no duplicated recording (cell 4), no file matched to the wrong table row (cell 10) and no stimulus and response on different clocks (cell 4). The three `major` ratings fit: missing sites (cell 25), missing patch size (cell 27) and missing donor condition (cell 26) each block or limit an analysis in a way a user would notice.
