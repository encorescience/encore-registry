**A. Outcomes, one row per claim (32 claims in the claims file)**

| Claim | Outcome | Reason |
|---|---|---|
| fig1-14wk-similar | blocked (data_missing) | Neither the DANDI files nor the Zenodo versions hold every reach with its outcome (cells 9, 10, 20). The CSp cohort's total reach counts could be tested; the notebook prints their means (cell 20) but fits no model. |
| fig1-reaching-declines | blocked (data_missing) | Same as above. The success rate cannot be tested. The reach-count half could be tested on the CSp cohort only, with 3 MitoPark mice at 20 weeks. |
| fig2jk-rusboost-decodes-reaches | reproduced | Real F1 beats shuffled F1 in all 8 contrasts (BH p about 0) under both shuffles, and in the CSp-only check (cell 22). MitoPark F1 is 0.20 to 0.31, below the paper's 0.38 to 0.45; the criterion does not test this. |
| fig2m-reach-epoch-duration | reproduced | Mean duration: BH p 0.107, 1e-4, <1e-5, <1e-5. The MitoPark/control ratio falls from 0.51 to 0.13. Total duration and the CSp-only check agree (cell 24). |
| fig2n-nonreach-event-frequency | not_reproduced | At the main MAD 3 cut-off, the noise-SD events give a group effect p = 0.091. The trace-SD events give p = 0.0007, but the reductions (9.4, 9.5, 6.4, 15.9%) are all outside tolerance (cell 27). Only the trace-SD, MAD 2.5 variant would be partial (2 of 4). The model-estimated percentage reading was never run. |
| fig2o-reach-event-frequency | not_reproduced | Noise-SD: group p = 0.15. Trace-SD: p = 3e-11, but at every cut-off only the 14-week reduction is in tolerance; 18 weeks gives 53 to 61% against 20% (cell 28). |
| supp2bc-event-auc-unchanged | reproduced (trace-SD only) | Trace-SD: 0 significant contrasts in both epoch types. Noise-SD: 20 weeks non-reach BH p = 0.029 and 18 weeks reach p = 0.011, both borderline under Wald z (cell 29). |
| fig3cg-nonreach-subtypes-unchanged | reproduced | 0 of 8 contrasts significant under all 6 SD × MAD variants (cell 30). |
| fig3d-csp-reach-frequency-declines | not_reproduced | Noise-SD: no age significant, reductions 4.7, 19.2, 35.6%. Trace-SD: the 14-week contrast is significant (p = 0.029) and 20 weeks goes the wrong way (−6%) (cell 31). |
| fig3h-it-reach-frequency-unchanged | reproduced | 0 IT contrasts significant under all variants (cell 32). |
| supp2dg-subtype-auc-unchanged | reproduced | At most one significant age per cell type and epoch (CSp reach, 18 weeks, noise-SD) (cell 33). |
| supp3-pairwise-correlation-unchanged | blocked (other: tooling) | qgam was not run. The traces needed for the correlations are in hand and the correlations were not even computed. |
| fig4d-fewer-modulated-pyramidal | reproduced (classification reading b) | Under (b): control non-modulated 57.8 to 65.3%, MitoPark 78.4 to 87.1%, all chi-square p < 1e-14; the χ² values (95, 65, 324, 187) are close to the paper's (81, 75, 494, 179). Under (a): MitoPark 62.9% at 14 weeks, χ² p = 0.51 and 0.20 at 14 and 20 weeks, so it fails (cell 35). |
| fig4e-up-modulation-magnitude | reproduced | With (b) categories: 18 and 20 weeks BH p = 0.0007 and 0.005 (magnitude a), 0.0001 and 0.004 (magnitude b). Not with (a) categories (cell 36). |
| fig4f-down-modulation-magnitude | partially_reproduced | (b) categories, magnitude (a): significant at 16 (0.026) and 18 weeks (0.0003); 14 weeks 0.09, 20 weeks 0.055 (cell 37). The 16-week value is borderline under Wald z. |
| fig4g-up-variability | not_reproduced | With (b) categories, the reading under which fig4d holds: 18 and 20 weeks BH p = 0.21 and 0.099. With (a) categories it would be reproduced (0.0065, 0.027) (cell 38). |
| fig4h-down-variability | not_reproduced | (b) categories: 16 and 18 weeks BH p = 0.24. (a) categories: significant at 18 and 20 weeks but with MitoPark lower (cell 39). |
| fig4l-csp-fewer-modulated | reproduced (reading b) | Control pooled 52.1%. MitoPark is higher at every age, with χ² p ≤ 0.0007; the per-age control values (41.2, 58.4, 49.0, 54.7%) match the Source Data (40, 59.5, 46.9, 54.2). MitoPark at 18 and 20 weeks (83 to 84%) is above 14 and 16 weeks (74 to 75%) (cell 40). Fails under (a). |
| supp4-csp-modulation-magnitude-ns | reproduced | 0 significant contrasts in every reading (cell 41). |
| supp4-csp-variability-not-robust | reproduced (claim reading b) | (b) categories: one significant contrast in total (16 weeks, down), which meets reading (b) of the claim and fails (a) (cell 42). |
| fig5-stable-csp-fraction | blocked (data_missing) | No registration or footprints anywhere. DANDI holds 103 NWB files (593 GB) of OnePhotonSeries only (I checked the API). Re-segmenting would be too_large. |
| fig5-fleiss-kappa | blocked (data_missing) | Same as fig5-stable-csp-fraction. |
| fig6-seven-functional-clusters | partially_reproduced | With the claim seed the silhouette peaks at K = 7 (0.3590), but K = 5 is 0.3582, and 3 of the 4 other seeds peak at K = 5. ARI stability is 0.61 to 0.73 (cell 44). |
| supp5e-cluster-modulation-overlap | reproduced | Readings (a) and (b) hold in both groups and every cluster has non-modulated cells, with (b) categories; reading (a) also holds with (a) categories (cell 45). |
| fig6fi-cluster-proportions | partially_reproduced | Exactly clusters 1, 2, 3 and 6 differ at 20 weeks. The consistency part fails: 0 significant age pairs in both groups (cell 46). |
| fig7a-reach-decoding-accurate | partially_reproduced | Group means are 0.46 to 0.64 against the paper's 0.75 to 0.83. Only non-reach reading (b) keeps every mean above 0.5; reading (a) has MitoPark at 18 weeks at 0.457 (cell 48). |
| fig7a-accuracy-no-group-difference | partially_reproduced | No difference under 3 of 4 readings. Reading (a) with exclusion by session has 14 weeks at BH p = 0.016 (cell 49). The decoder sits near chance, so the absence says little. |
| fig7b-more-pcs-for-85-percent | reproduced | The group effect has MitoPark higher by 11.7 to 14.6 points, p ≤ 7e-4, under every reading (cell 50). |
| fig7c-cluster-weights-diverge | blocked (other: tooling) | The weights are already computed (`results[k]["logit"]`). Only R mgcv is missing. |
| supp6a-weight-variability-no-difference | reproduced | 0 significant contrasts under both readings (cell 51). |
| supp1i-striatal-th-loss | blocked (data_missing) | TH images are only on Zenodo, not in DANDI (confirmed). The protocol's fixed 150 × 150 ROI would allow an attempt. |
| supp1df-lens-position-matched | blocked (data_missing) | The registration images are only in Zenodo 24798336. |

**B. Problems**

1. [affects a conclusion] cells 26 to 31, `reductions`: percentages are only computed as raw per-cell means. The claims file's second reading (model-estimated means) is never run, and fig2n, fig2o and fig3d are judged on the percentages.
2. [affects a conclusion] cell 34 calls peri-event reading (a) "main", but the claims file leaves (a) and (b) open. Reading (b) reproduces the paper's own proportions and χ² values (fig4d, fig4l). fig4g and supp4-variability flip between readings, so dependent claims must be judged under the reading that fig4d uses.
3. [affects a conclusion] `C.lmm` and `C.contrast` use Wald z tests instead of Kenward-Roger df, which is anti-conservative with 5 to 14 mice per cell. The borderline results are fig4f at 16 weeks (0.026), fig7a-no-difference at 14 weeks (0.016) and supp2bc under noise-SD (0.029, 0.011).
4. [affects a conclusion] `C.lmm` silently falls back to dropping the mouse:age term, or to OLS on cell rows, which inflates significance badly. `LMM_FALLBACKS` is never printed, so no cell-level p value can be trusted to come from a mixed model.
5. [affects a conclusion] `process_session`, logistic reading (b): `forbid = reach_seg` excludes only the windows around isolated reaches. "Non-reach" segments can therefore contain non-isolated reaches, against the claims file's "periods without reaching". This affects fig7a, fig7b and supp6a under (b).
6. [affects a conclusion] `magnitude`, `variability` and the AUC in `detect_events` work on 5-frame-smoothed raw CNMF-E traces, not on ΔF/F or denoised traces. The docstring says "dF/F" and no assumption is stated. A group or hardware difference in trace scale (nVue 1.0 against 2.0) would bias the log-scale contrasts (fig4e to 4h, supp4, supp2bc, supp2dg).
7. [affects a conclusion] `detect_events`: the noise-SD against trace-SD choice is the author's, and it flips fig2n's group effect (p 0.09 against 0.0007) and supp2bc. Two further points apply to the noise-SD reading. `noise_sd` (CaImAn median method) underestimates the SD of white noise by √ln2: on synthetic data with σ = 2 it returned 1.68. That SD, taken from the raw trace, is then applied to the smoothed trace. The rule "adopt the literal reading where they disagree" is the author's own.
8. [affects a conclusion] fig7c and supp3 are blocked for tooling while their inputs are in hand. R with mgcv or qgam, or a GAM without AR1 as a stated deviation, would have allowed a test.
9. [does not affect a conclusion] cell 20, fig1: the CSp-cohort reach counts were not modelled, although that half of the claims is testable.
10. [does not affect a conclusion] cell 28: under trace-SD the interaction is significant (p = 3e-5), yet the additive group effect is still reported, against the criterion. The reductions fail regardless.
11. [does not affect a conclusion] IT cohort, cells 10 and 13: `isolated` is applied to a reach subset (reaches more than about 1 s apart, minus one), so a reach whose dropped predecessor fell within 2 s can pass as isolated. This is a stated deviation, and the CSp-only checks agree where they were run.
12. [does not affect a conclusion] `rusboost_f1`: a random frame-level holdout leaks through autocorrelation. It follows rusboost.m as the criterion requires.

Checks that passed on synthetic inputs: `bh` (against statsmodels), `isolated`, `epochs`, `detect_events` (5 of 5 planted transients found) and `peri_classify` (6.5% and 4% modulated on pure noise, near the 5% expected). `logistic_session` gave balanced accuracy 1.0 and 0.97 on a planted signal, so the near-chance real accuracies are not a pipeline bug. The 30-s shifted control in the notebook gives 7.5% modulated against the 5% chance level.

**C. What I could not check, and the output that would have settled it**

- Whether any reported p came from a fallback fit: print `C.LMM_FALLBACKS`.
- The units and scale of the trace files, by mouse, group and nVue version: per-session median trace value and noise SD.
- Percent reductions from the model's estimated means (emmeans-style) for fig2n, fig2o and fig3d.
- Kenward-Roger or Satterthwaite p values, for example via R pbkrtest, for the borderline contrasts in B3.
- Which 7 sessions had no reach file, and which sessions were dropped from each logistic reading, with their numbers of isolated reaches and segments.
- Whether the Source Data sheets Fig5.C and 5.D list cell names per session. If they do, the paper's registration could be combined with the notebook's own categories to test fig5 in part: print those sheets' headers.
- Whether the IDEAS peri-event and event-detection source is public, which the claims file says would settle the open readings. The notebook does not record a search.
