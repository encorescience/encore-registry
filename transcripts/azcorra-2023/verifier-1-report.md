## A. Outcomes

The claims file has 28 claims. I find 20 reproduced, 6 partially reproduced, 0 not reproduced and 2 blocked.

| Claim | Outcome | Reason |
|---|---|---|
| recording-counts-locomotion | partially_reproduced | Under the judged code rule the counts are 42, 22, 43, 64, 73 (cell 16). DAT 64 is below 66.6, so 4 of 5 are within tolerance. The stored flags give 5 of 5; the Methods rule gives 0 of 5. |
| recording-counts-stimuli | reproduced | All eight counts and all eight mouse counts equal the legends (cell 18). |
| fig2f-xcorr-direction | reproduced | Integrals are Vglut2 −0.034, Calb1 −0.031, Anxa1 +0.017, all p×3 < 1e-4, under every selection (cell 20). The 405 nm integrals are small, though significantly positive for Vglut2 and Calb1. |
| fig2i-trough-lag | partially_reproduced | Vglut2 is 0.414 s (in) and Calb1 0.152 s, just under the 0.153 s bound; p×3 = 3e-6 (cell 23). The code's +0.02 s convention would pass. |
| fig2jk-pca-variance | reproduced | PC1 61.0% and PC2 20.3%, both within tolerance (cell 25). |
| fig2l-pc-angles | reproduced | Means are 138, 207 and 234 degrees, with all three tests p×3 ≤ 2e-4 (cell 27). |
| fig2g-event-counts | reproduced | 135.3 ± 78.0 accelerations and 136.9 ± 102.3 decelerations (cell 30). |
| ed7f-prob-transient-after-event | reproduced | 62.5%, 62.2% and 57.8% (cell 32). |
| ed6f-dec-peak-timing | partially_reproduced | Vglut2 0.460 s against Calb1 0.315 s, p = 0.0035. The order holds but both means are out of tolerance (cell 34). The code's 0.01 s offset does not help. |
| fig5ab-transient-scaling | reproduced | 214%, 243% and 197%, all p×3 ≤ 0.012 (cell 36). With the Methods' "maximum" amplitude only 1 of 3 is within tolerance. |
| fig4g-reward-response | partially_reproduced | With the judged Methods windows, 8.77, 13.73 and 6.69 are all significant and all out of tolerance (cell 40). The code's windows give 7.90, 12.40 and 5.88. |
| fig4g-anxa1-no-reward | reproduced | Mean −0.42, p×4 = 0.12 (cell 42). Uncorrected p is 0.03, so the absence depends on the ×4 factor, as in the paper. |
| fig4g-airpuff-response | partially_reproduced | Vglut2, Calb1 and Anxa1 meet the full criterion. DAT is +2.69 against 5.3, significant but out under every variant (cell 44). |
| fig4h-reward-vs-airpuff | reproduced | Air puff minus reward is +8.03 for Vglut2 (p×4 = 9e-6) and −8.32 for Calb1 (p×4 = 0.003) (cell 46). |
| fig4i-reward-size | partially_reproduced | Calb1 +4.51 (p×4 = 0.005) and DAT +2.43 are significant but out of tolerance; Vglut2 and Anxa1 are not significant (cell 48). The code's windows with the files' tags would pass in full. |
| ed8f-rest-reward-same | reproduced | p×4 is 3.4 and 3.8 (cell 50). With n = 8 each, the smallest possible p×4 is 0.031, so this is weak evidence of absence. |
| fig6c-kmeans | reproduced | Median accuracy 90.0% over 100 seeds, against 35% for shuffled labels and the paper's 33% chance level (cell 52). |
| fig7f-soma-axon-correlation | reproduced | 0.650, 0.672 and 0.540 against DAT 0.365, all within tolerance, p×3 < 3e-4 (cell 54). |
| ed9c-snc-stimulus-responses | reproduced | All five parts hold: Vglut2 and Calb1 are positive with p×4 ≤ 0.0078, and the Anxa1 reward test gives p×4 = 1.6 (cell 57). |
| ed9k-snc-variance-explained | reproduced | 48.1 + 26.4 = 74.5%, within 10% of both readings (cell 59). This uses the three pure subtypes; see B3. |
| ed1h-aldh1a1-depth | reproduced | rho = −0.61, p = 9e-9, and the literal sign conditions hold (cell 61). The "negative below 3 mm" part is weak; see B4. |
| ed1i-aldh1a1-reward-locomotion | reproduced | rho = −0.52, p = 0.023, n = 19 (cell 63). The high-reward half still has a positive mean integral (+0.0045, negative in 3 of 9), so the "deceleration-correlated" wording is not shown. |
| fig3a-overlap-locomotion | reproduced | Calb1 −0.027 and Anxa1 +0.024, p = 0.0008 (cell 66). The counts are 16 and 9, not the legend's 5 and 16; see B5. |
| fig4l-overlap-stimuli | reproduced | Rewards are 14.35 against 0.94, p = 0.0005, and the Anxa1 air puff mean is −2.06 (cell 68). The counts 9, 13 and 17 match the legend. |
| snrna-nuclei-qc | reproduced | 12,065 nuclei, 3,435.8 UMIs and 1,684.1 genes (cell 70). |
| snrna-anxa1-within-aldh1a1 | reproduced | Odds ratio 8.2, p = 2e-107; 76.9% of Anxa1 nuclei have Aldh1a1, and 10.6% the reverse (cell 72). |
| snrna-clusters | blocked (other) | Needs Seurat and SCTransform in R, which the environment lacks. The input data exist; see B6. |
| scrna-meta-integration | blocked (other) | Same software reason; see B6. |

**Blocked claims, archive check.**
- All 1,238 DANDI assets are NWB files, and the version metadata describes only photometry and behaviour, so neither claim can be tested from the dandiset.
- GSE222558 holds both samples' matrices, but no cluster labels.
- GSE116138 and GSE115070 both have files on GEO.
- For `snrna-clusters`, the paper gives 30 PCs and resolution 0.5, and the authors' R script gives the workflow. It could be run in an R environment. A Python clustering could test part of it, such as an Anxa1-enriched cluster within Aldh1a1 nuclei, but not the count of 15 or the cluster numbers.

## B. Problems

I compared the helper module with the MATLAB code at commit fad12b2. Every function I compared matches except for the points below. Synthetic tests passed for `crosscorr` lag sign, `fastsmooth`, `select_acc_dec`, `response` and `run_mask`.

1. **[affects a conclusion] The published artifact code does not reproduce the authors' stored flags (cells 5, 14, 16).** It marks 42 recordings above 5%, while the stored flag marks 1. This alone moves `recording-counts-locomotion` from 5 of 5 to 4 of 5. The judged rule comes from the claims file, so the outcome stands. The file's reason for it, "its selection is what the legends count", is not borne out: the stored flags give exactly 42, 22, 47, 74 and 75.

2. **[does not affect a conclusion] The effect of the noise bound is confounded with a third code departure (`artifact_mask`, cells 13 and 16).**
   - The published code also has inverted edge conditions. The docstring says so, but cell 13 and the claims file name only two departures.
   - The "methods" option changes both the bound and the edges, so cell 16's "by noise bound" table attributes both effects to the bound.
   - `bad_edges` is computed but never printed.
   - On pure synthetic noise the published rule marks 0.5% of samples; with corrected edges it marks none.

3. **[does not affect a conclusion] The SNc variance rests on one of two readings (cell 59).**
   - The Methods say recordings "of all subtypes" were decomposed. The code uses only Vglut2, Calb1 and Anxa1, as the notebook does.
   - With all five groups the result is 44.3 + 27.9 = 72.2%, where only the total is within 10%. That would be partially reproduced.
   - The claims file does not mention this ambiguity. The code reading is supported by Extended Data Figure 9h, whose 28 + 6 + 34 = 68 recordings match the stored selection.
   - `snc_variance` divides by total SNc variance, while the code divides by the variance within the retained striatal components. I expect the difference to be very small, but it is not stated.

4. **[does not affect a conclusion] The ventral sign in `ed1h` is not distinguishable from zero (cell 61).** The mean below 3 mm is −0.0006 from four recordings, two positive and two negative. Including the recording at 3 mm gives −0.0000, or slightly positive in two variants. Only the depth correlation is well supported.

5. **[does not affect a conclusion] The Figure 3a count mismatch is not explained (cell 66).** Calb1 has 16 recordings against 5, and Anxa1 has 9 against 16. The circle conversion is correct, and the same region gives exact counts for Figure 4l. The locomotion subset in the legend is therefore not recovered, and the notebook only prints both sets of numbers.

6. **[does not affect a conclusion] The reason given for the blocked claims is environmental (cell 0).** It should not be read as missing data or an underspecified method. The claims file also gives neither claim a criterion.

7. **[does not affect a conclusion] The paper's locomotion numbers appear to include the 5 s after stimuli, contrary to its Methods (cells 5, 10, 25, 59).**
   - Stored running time equals the version with stimuli kept in 94.4% of recordings.
   - The stored selection with stimuli kept gives PC1 64.2%, PC2 20.2% and 84.3% together, almost exactly the paper's values.
   - The notebook prints this but does not state the implication.
   - The code excludes time after consumed rewards (`Reward`), while `stim_vector` uses all rewards. This is not stated, though it follows the Methods.

8. **[does not affect a conclusion] The reward-tag "problem" lacks its cause (cells 8 and 47).** `selectSignals_paper.m` sets the long/short threshold at 2.5 samples from 2022-02-23, so 3-sample pulses are tagged `long` by the authors' own rule. The tags follow the code. The split by pulse length is the notebook author's own. Under it Vglut2 becomes significant (p×4 = 0.033), but the outcome stays partial.

9. **[does not affect a conclusion] Artifact samples are not removed in `quintile_amplitudes`.** This matches `AccDecSizeAnalysis.m`, but cell 13 says artifact samples are removed without naming the exception.

10. **[does not affect a conclusion] One check was not followed up (cell 5).** The correlation of stored acceleration with the velocity derivative has a minimum of 0.462 (median 0.982). The file is not named, nor is it said whether it enters a selection.

11. **[does not affect a conclusion] Tests treat recordings as independent.** Many recordings come from the same mouse. This follows the paper, and per-mouse means are printed, but no mouse-level test is given.

## C. What I could not check

- **Traces and per-recording values.** I did not download data or re-run the notebook, so I checked the code and printed outputs only.
- **Effect of the edge conditions alone.** Needed: cell 16 counts with `bad_edges`, for both the first fiber's and each fiber's own trace.
- **Which recordings differ between the `code` and `stored` selections.** Needed: a list of the 4 Anxa1, 10 DAT and 2 Aldh1a1 recordings, with `bad_code`, `bad_edges`, `bad_methods` and the stored flag.
- **Source of the DAT air puff gap.** The count matches the paper (69) but the mean is half. Needed: the per-recording DAT values, to compare with the paper's source data.
- **Source of the `ed6f` gap.** The peak times do not match under any convention in the paper or its code. Needed: per-recording peak times, for the same comparison.
- **Figure 3a membership.** Needed: the coordinates and slice of each recording inside the circles.
- **SNc variance with the code's denominator.** Needed: one extra line in cell 59 dividing by the variance within the striatal components.
- **Other inputs to `scrna-meta-integration`.** I did not check dropviz.org or the Bioconductor La Manno dataset.
