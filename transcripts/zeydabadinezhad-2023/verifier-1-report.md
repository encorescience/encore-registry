# Verifier report, round 1: SPARC:537 v1, Zeydabadinezhad et al. (2023)

**Independence:** cell 0 of the notebook still holds the author's full outcome table, so I saw it before the outputs. The outcomes below come from the printed outputs and the claims file.

**Basis:**
- There are 22 claims, all tested and none blocked.
- I accept the deposited feature tables as input. They give 223 kept windows and the exact S1 and S3 means. They do not follow the claims file's P1/P2 (problem 1).
- Where the seeds disagree, I take the outcome that most of the five seeds give.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| `sample-counts` | partially_reproduced | Cell 18: 61/53/58/51 against 61/53/51/58, so 2 of 4 are in tolerance. The 30 Hz counts look exchanged in the paper: the authors' notebook also prints 58 baseline and 51 VNS (cell 15). The step-40 s and step-20 s readings give 0 of 4. |
| `discarded-samples` | not_reproduced | Cell 20: 26 at 10 Hz and 11 at 30 Hz, the reverse of the paper's order, with 14.2% of windows discarded. The order holds only under O3b, a degenerate reading (problem 9). 19.2% appears only if the 10 minutes after VNS are added, and the counts are then 53 and 22. |
| `figs7-vns-artifact-removed` | reproduced | Cell 22: pulses are visible in 7 of 14 raw VNS segments. After the 0.01–0.5 Hz filter the line is near background. This holds for the stated filter, not for the 40 Hz band of the deposited features. |
| `fig1-feature-clusters` | reproduced | Cell 26: all 12 named pairs have the expected sign at 10 Hz. The 30 Hz map has 52 pairs above 0.5 and 15 below −0.5. |
| `fig1a-removed-pct-amplitude` | reproduced | Cell 28: rho is 0.63 (variance) and 0.65 (RMS) on kept windows, and 0.67 and 0.77 on all finite windows. |
| `fig2-selected-set-10hz` | partially_reproduced | Cell 32: 17 features against 10, including 9 of the 10 named. The count fails under every seed's vote. |
| `fig2-top-features-10hz` | partially_reproduced | Cell 34: Hjorth complexity ranks first under every seed. SmEn and RMS are both selected, but not first and second. |
| `fig2-amplitude-features-10hz` | not_reproduced | Cell 36: 6 of 17 (35%) under both readings, and at most 39% for any seed. Only the code's 19 methods plus an extra filter pass half (54%, reading b), and that is not P4. |
| `fig4-selected-set-30hz` | partially_reproduced | Cell 38: 18 features against 11, including all 11 named. The count fails. |
| `fig4-top-feature-30hz` | reproduced (fragile) | Cell 40: PFD is first under both importances, but the permutation values tie with PrEn (0.076 each, sd about 0.01). PFD is first in 3 of 5 seeds under either importance. |
| `fig4-entropy-frequency-features-30hz` | reproduced (assumption: LZ and PFD not counted) | Cell 42: 61% at 30 Hz against 47% at 10 Hz, and it holds for all seeds. If LZ and PFD are counted, 10 Hz is 59% and the outcome is partial. |
| `fig3-auc-selected-10hz` | reproduced (assumption) | Cell 46: 0.689 / 0.640 / 0.495, all in tolerance with both KS tests holding, for all five seeds. It fails under O9c for random features (p 0.18), and the 0.5 Hz band gives only 2 of 3 means. |
| `fig3-selection-improves-10hz` | reproduced (by the criterion only) | Cell 50: 0.689 against 0.643. A gap of this size also arises from pure noise (problem 2). |
| `fig5-auc-selected-30hz` | partially_reproduced | Cell 48: the tests hold, but the selected-feature mean is below the 0.666 limit in 3 of 5 seeds (0.659, 0.663, 0.664). The main run passes narrowly at 0.672. The O7a and 0.5 Hz readings fail. |
| `fig5-selection-improves-30hz` | partially_reproduced | Cell 52: the order holds in all five seeds, but the selected mean is out of tolerance in the same 3. Under O7a the order reverses (0.578 against 0.591). |
| `fig3-fig5-features-frequency-specific` | reproduced (assumption) | Cell 54: the other scenario's set gives 0.635 and 0.623, in tolerance and below the own set, for all seeds. The gaps are about 0.05, against 0.11 and 0.14 in the paper. |
| `figs2-other-metrics-10hz` | reproduced (assumption: weighted F) | Cell 56: 0.606 / 0.596 / 0.599, all in tolerance and highest, for all seeds. With F of the VNS class only 1 of 3 is in tolerance, which is partial. |
| `figs4-other-metrics-30hz` | reproduced (fragile; assumption: weighted F) | Cell 58: 0.631 / 0.622 / 0.625, in tolerance and highest. This holds in 3 of 5 seeds: +2000 is not highest and +3000 fails both parts. |
| `figs1-rms-by-condition` | reproduced (assumption: baselines pooled) | Cell 60: 5 of 5 values, with signs and order. With same-session baselines the signs fail. Tests on the windows themselves give p 0.23 and 0.46. |
| `figs3-df-by-condition` | reproduced (assumption: baselines pooled, 3–15 cpm) | Cell 62: 5 of 5 values. With same-session baselines the order reverses. Window tests give p 0.30 and 0.059. |
| `df-alone-not-informative` | reproduced (assumption: reading b), weak | Cell 64: reading (b) holds in both scenarios and reading (a) fails in both. At 30 Hz, DF alone scores 0.614, the same as all 29 features. `methods_underspecified` would also be defensible. |
| `figs8-figs9-random-forest-best` | partially_reproduced | Cell 66: the forest has the highest AUC in both scenarios. Only 4 of 6 means are in tolerance, and at 10 Hz it is not highest on accuracy, F1 or F2. |

## B. Problems

1. **[affects a conclusion] The main input is not the criterion's pipeline (cells 9, 18, 30, 44, 60, 62).**
   - P1 states 0.01–0.5 Hz. Cell 7 shows the deposited features used 40 Hz, with 10 windows per segment and no overlap.
   - The helper module's own rule is that the Methods give the main result and the code is a variant. The notebook does the opposite and gives a reason in cell 9.
   - Under the stated band:
     - `fig3-auc` and `fig3-selection-improves` drop to partial.
     - `fig5-auc` fails its random-feature test (0.563 against 0.553).
     - `figs1` loses its order.
     - `figs3` changes with the window step.
   - Every outcome that rests on the tables should say so.

2. **[affects a conclusion] Selection and scoring use the same samples, with no matching chance level (`select`, `_iteration`, cell 44).**
   - The shuffled-label case keeps features chosen with the true labels, so it does not measure selection bias.
   - I ran the notebook's `select` and 5-fold scoring on 8 pure-noise data sets of 114 × 29. I used 30-tree forests in the selectors for speed.
   - Selected features beat all features in 8 of 8, by 0.065 on average (0.051 to 0.090). Mean AUC was 0.585 against 0.519.
   - The notebook's gaps are 0.045 at 10 Hz and 0.058 at 30 Hz, no larger than noise gives.
   - This follows the paper's scheme, so the criterion can still be met. It does not support "selection improves the classifier", and it weakens the comparisons with random features and with the other scenario's set.

3. **[affects a conclusion] The 40 Hz band keeps the stimulation artifact (cell 22).**
   - In 6 of the 7 segments with visible pulses, 76–100% of the 10 or 30 Hz line remains in the deposited features.
   - The classifiers may therefore partly detect the stimulator. AUC falls when the band is 0.5 Hz: 0.692 to 0.614 at 10 Hz, and 0.684 to 0.563 at 30 Hz, against the matched control.

4. **[affects a conclusion] O7 is reversed (cells 29, 43).**
   - The claims file makes O7a (the 80% training set) the main reading. The notebook uses O7b, citing the code.
   - O7a was run with one split and 30 resamples only. At 30 Hz it fails.

5. **[affects a conclusion] Seed dependence at 30 Hz (cells 40, 48, 52, 58).** Outcomes taken from the claim's own seed alone overstate `fig5-auc-selected-30hz` and `fig5-selection-improves-30hz`.

6. **[affects a conclusion] The selection methods are not cross-validated as P4 says (`_method_weights`).**
   - Table 2 puts every method except the variance threshold in 5-fold cross validation.
   - Here ANOVA, mutual information, both linear SVCs and permutation importance are fitted once on all samples. Permutation importance is also scored on its own training data.
   - The notebook does not list this as a departure, and no variant tests it. It could change the selected sets and their size.

7. **[affects a conclusion] The "partial" rule for the selected sets is near chance.**
   - A random 17 of 29 features contains more than half of the 10 named with probability 0.62. For 18 of 29 and the 11 named it is 0.85.
   - The overlaps actually found are unlikely by chance: P is about 0.016 for 9 of 10, and about 0.001 for 11 of 11. The notebook reports neither figure.

8. **[affects a conclusion] KS verdicts depend on the number of resamples (cells 44–48).**
   - The main run has 500 and the variants 30. The O9a result at 30 Hz (KS 0.30, p 0.135) is called "tests hold: False", but the same statistic at n = 500 would be significant.
   - The main scheme, reordering the samples, is not one of the claims file's O9 readings. It comes from the code, and the notebook says so.

9. **[does not affect a conclusion] O3b is degenerate and tested once (cell 18).**
   - Raw values reach 3.4e38, so replacing with the whole-signal mean inserts huge values. On a synthetic spike, `replace_beyond` returned 3.4e37.
   - The notebook does not say this, though O3b is the only reading where the 30 Hz discards exceed the 10 Hz ones.

10. **[does not affect a conclusion] "26 of the 29 columns are recovered" is overstated (cells 8, 9).**
    - The comparison lists omit `Mean`, so 25 were matched. `Mean` has the second-highest vote at 10 Hz.
    - Nine of the 25 were checked on only 9 windows.

11. **[does not affect a conclusion] Readings not run through selection and classification.**
    - Overlapping windows (O1a, O1b), features at 2 kHz (O4a), shorter Welch segments (O6b), mean band power (O12b) and Optuna tuning (O8b).
    - The linear SVM on unscaled features was also skipped, though the criterion asks for both scalings.
    - The deposited tables settle most of these for the authors' data, but not for the 0.5 Hz variant.

12. **[does not affect a conclusion] Visible pulses are defined by an arbitrary factor of 2 (cell 22).** Cell 5's rule finds stimulation in 12 of 14 sessions, cell 22's in 7. After filtering, only line amplitude and one trace are shown, not the comb.

13. **[does not affect a conclusion] The deposited data differ from the paper's design (cell 13).** 59-21 has two 10 Hz sessions and none at 30 Hz, so there are 7 animals at 10 Hz and 6 at 30 Hz. The second 10 Hz session is left out, following the authors' notebooks.

14. **[does not affect a conclusion] Windows are not independent.** They are nested in 6 or 7 animals. With each animal kept in one fold, AUC falls to 0.614 and 0.629. The effects differ in sign between animals (cells 60, 62).

**Claims file against the paper:** I found no misreading that changes a criterion. The values from S1–S4, S8 and S9 match the images. Its guess that KS 1.0 belongs to shuffled labels and 0.872 to random features is confirmed by the authors' printed output (cell 15).

**Helper checks on synthetic data:** `entropies` equals `antropy`, and `_rfe_path` equals scikit-learn's RFE. The band filter, thresholding, `comb` and DF behave as described. I found no hard-coded results.

## C. What I could not check

- **The authors' code.** I queried the archive's file list only. It confirms the named notebooks exist and that there is no feature-selection notebook for baseline against VNS at 30 Hz. What the code does rests on the notebook's comments. Printing the cited cells (FS10 21–57, CL10 18) would settle it.
- **Figs 1–5 and Table 2 as images.** They are not in the materials, so values printed only there were not checked.
- **Selection bias on the real data.** This needs `select` rerun on shuffled labels, or selection nested inside each training fold, with the resulting AUC printed.
- **P1 and P2 exactly as written.** This needs selection and AUC on 0.5 Hz features with 40 s steps, over several seeds.
- **Stability of O7a.** This needs several splits and as many resamples as the main run.
- **Whether the classifier reads the artifact.** This needs AUC with sessions split by visible pulses, or with the stimulation line removed at 40 Hz.
- **Recovery of `Mean`, and of the slow features beyond minute 15.** This needs them added to the cell 8 comparison.
