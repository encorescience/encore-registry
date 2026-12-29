## A. Outcomes

The claims file has 22 claims. The notebook tests 10 and treats 12 as blocked. Unless noted, figures are for the deposited artifact flags ("authors") and the mean amplitude.

| Claim | My outcome | Reason |
|---|---|---|
| artifact-rejection-rates | partially_reproduced | Cell 14: the deposited flags exclude exactly the 16 marked participants. The overall mean is 7.25% (within 6.8 ± 0.68), but semantically implausible is 7.23% (limit 7.04). O1b/O2a gives 6.40% overall but fails well-formed and excludes 10–11 (13 at most under O6b). "Recomputed" passes all five rates but excludes 14 (O6a) or 18 (O6b), outside 16 ± 1.6. No reading passes everything. |
| fig2-acceptability-semantics | reproduced | Cell 19: 11.93 points (paper 11.66 ± 5.27), p = 5.6e-05. All O4/O5 rows agree. |
| fig2-acceptability-syntax | reproduced | Cell 21: 50.84 points (paper 50.67 ± 5.27), p = 1.5e-36. All rows agree. |
| fig3a-n400-semantics | reproduced | Cell 23: −1.714 uV (paper −1.71 ± 0.40), p = 9.4e-17. All 20 rows agree. |
| fig3b-n400-syntax | reproduced | Cell 25: 1.400 uV (paper 1.40 ± 0.39), p = 6.5e-12. All 20 rows agree. |
| n400-no-semantics-by-syntax | reproduced, dependent on the reading | Cell 27: 0.635 uV, p = 0.111 (paper 0.64, 0.112). Four of 10 mean-amplitude readings (all O1a) and 6 of 10 peak readings are significant. See B1. |
| n400-electrode | reproduced | Cell 29: F(2, 488) = 12.57, Cz−Pz = −1.178 uV (paper −1.18 ± 0.48), p = 1.8e-06. All 20 rows agree. |
| fig3b-p600-syntax | reproduced | Cell 31: 2.970 uV (paper 2.97 ± 0.39), p = 4e-41. All 20 rows agree. |
| p600-no-semantics | reproduced | Cell 33: Semantics −0.061, p = 0.761; interaction −0.685, p = 0.089. All 10 mean readings agree. Two peak readings (O1b/O2b) give interaction p = 0.033. |
| p600-electrode-differences | reproduced, order (b) Pz > Cz > Fz | Cell 35: F = 39.16; sizes 0.623 and 1.495 uV, p = 0.012 and 2.5e-09. All mean readings agree. Two peak readings are partial (Fz−Cz p ≈ 0.051). The paper's sentence has the order reversed; Table S8 is right. |
| python-test-scores | blocked: data_missing | No mean or SD can be computed. The two counts can be checked from the labels and match (27 and 18, cell 4). |
| fig2-acceptability-syntax-by-expertise | blocked: data_missing | Needs the individual scores. |
| fig2-acceptability-semantics-by-expertise | blocked: data_missing | Needs the individual scores. |
| acceptability-other-effects-absent | blocked: data_missing | The Expertise term needs scores. The Semantics by Syntax half is testable and agrees: 2.09, p = 0.715 (cell 37). |
| p600-expertise | blocked: data_missing | Needs the individual scores. |
| fig4-p600-syntax-by-expertise | blocked: data_missing | Needs the individual scores. |
| n400-syntax-by-expertise | blocked: data_missing | Needs the individual scores. |
| n400-semantics-independent-of-expertise | blocked: data_missing | Needs the individual scores. |
| p600-no-semantics-by-expertise | blocked: data_missing | Needs the individual scores. |
| model-explained-variance | blocked: data_missing | The R² values depend on the scores. |
| english-proficiency-no-better-fit | blocked: data_missing | Neither English nor Python scores are deposited. |
| english-models-expertise-effects | blocked: data_missing | Neither English nor Python scores are deposited. |

**Archive check.**
- I listed all 333 files of snapshot 1.0.0 through the API. `participants.tsv` has only an Expert/Novice label and good/bad usability.
- No filename suggests a score, statistics or behavioural file. The README offers the original Jamovi files on request.
- The blocks are therefore justified. Only the two partial checks above are possible.

**What I tested.**
- `fit_lmm` matched statsmodels REML on synthetic data, with and without electrode: estimates, standard errors and variance components.
- `least_residual` stayed below the residual of the true covariate and of 150 random covariates.
- `_step`, `_p2p` and `add_answers` behaved as documented on synthetic inputs.
- The answer timing (0.9 s per item plus 1.0 s) and YES = 100 on either side follow from `PYerp2.sce`.
- The windows and the mean measure match `PlotGrandAverages_Python.m`. The "recomputed" rules match `ProcessSessionERP_Python.m`.

## B. Problems

I found none that changes an outcome.

1. **[does not affect a conclusion]** Cells 13 and 27: the N400 interaction outcome depends on the reading.
   - The notebook settles this by adopting the deposited flags, which are not one of the claims file's eight combinations. The choice is stated and reasonable: those flags reproduce the 16 exclusions and both 3.8% rates.
   - The claims file's own tie-break (closest to 6.8%) picks O1b/O2a, which also gives reproduced with the mean (p = 0.085). The O1a readings reject about 25% of epochs, so they are implausible.
   - The conclusion should still state the dependence.
2. **[does not affect a conclusion]** Cell 14: the flags and the recomputed rules disagree on 60 of 9737 epochs, and exclusions change from 16 to 14. This is reported but not explained.
3. **[does not affect a conclusion]** Cell 14: the deposited flags give higher rates than the paper prints in every condition (8.00, 7.23, 7.11, 6.67 against 7.5, 6.4, 6.9, 6.4). The notebook does not discuss why, although the ERP estimates match almost to the printed digit.
4. **[does not affect a conclusion]** Cells 6–7: 267 of 7197 answers fall within 0.2 s of the computed screen onset, 117 of them within 0.1 s. Some are probably anticipatory presses. No variant excludes them. The `answer_any` variant changes 19 lines and no outcome.
5. **[does not affect a conclusion]** Cell 19: the semantics effect on acceptability is skewed across participants. The median is 3.8 points against a mean of 11.9, positive in 32 of 45. The conclusion should say so.
6. **[does not affect a conclusion]** Cell 38: the text omits that acceptability Semantics by Expertise has p = 0.047 with the label, where the paper has 0.051. The label decides no outcome.
7. **[does not affect a conclusion]** Cell 5: the 256 Hz rate and 0.1 Hz high-pass are disclosed. The epoch end of 1199 ms instead of 1205 ms is printed in cell 4 but not mentioned. It lies outside both windows.
8. **[does not affect a conclusion]** Cells 19 and 21: no line is unanswered, so the O4 "answered" rows are identical to the "presented" rows and are not an independent check. The notebook does not say this.
9. **[does not affect a conclusion]** Cell 36: it says the supplement gives "only" means and SDs of the scores. Table S10 also gives the minimum and maximum. The scores are still not recoverable.

**Claims file.** I found no misreading of the paper in the tested claims. The values I compared with Tables S1–S10, S14, S15, S17, S18 and S20 agree, including the text/table contradiction on P600 electrode order.

## C. What I could not check

- **The 60 disagreeing epochs.** A list by participant, rule and margin from the threshold, plus the separate ERPLAB flags 2, 3 and 4, would show whether they come from window placement or manual edits.
- **The gap in rejection rates.** Rates from the deposited flags over all 480 epochs per participant, not only critical items, would show whether the paper used another denominator.
- **The acceptability interaction across O4 and O5.** Cell 37 prints only the main reading. A table like cell 19's for Semantics by Syntax would complete the testable half of that claim.
- **Raw data.** As instructed, I did not download recordings or re-run the notebook. Epoch loading, channel order and the stored flags rest on its printed checks (cells 4 and 6) and on the near-exact match with the paper's estimates.
- **The web search in cell 36.** The notebook shows no output for the statement that no other deposit exists. A list of queries and results would help.
- **Protocol and attempt record.** `docs/protocol.md`, the archive page and the attempt record were not among my files. I followed your instructions and took the claim count from the claims file.
