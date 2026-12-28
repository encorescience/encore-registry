**Verifier report, round 1: Maffei et al. 2020, Zenodo 4575702**

The claims file holds 42 claims. The notebook tests 26 and blocks 16. My outcomes are 18 reproduced, 4 partially reproduced, 4 not reproduced and 16 blocked.

"Pooled t" is the t-contrast in the group ANOVA (criterion reading b). "Numbering (a)" means bin 1 is the first FIR bin. I judged the time-course claims on these two unless stated.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| table1-language-left-fga | reproduced | Cell 16: k = 265, p-FWE = 0.00046, F = 6.435 and 3.497, at the exact coordinates. |
| table1-language-right-ots | reproduced | Cell 18: k = 353, p-FWE = 4.9e-5, all three peaks exact. |
| table1-language-precuneus | reproduced | Cell 20: k = 169, p-FWE = 0.0071, all three peaks exact. |
| table1-rendering-left-ips | reproduced | Cell 22: k = 376, p-FWE = 5.6e-5, all three peaks exact. |
| table1-rendering-left-fgb | reproduced | Cell 24: k = 137, p-FWE = 0.027, F = 4.977. |
| table1-rendering-right-ips | reproduced | Cell 26: k = 224, p-FWE = 0.0022, all three peaks exact. |
| table1-interaction-ifg-triang | reproduced | Cell 28: k = 193, p-FWE = 0.0045, F = 6.119 and 3.729. |
| table1-interaction-lingual | reproduced | Cell 30: k = 464, p-FWE = 6.3e-6, all three peaks exact. |
| fig3-fga-fgb-separate | reproduced | Cell 32: both clusters exist and share 0 voxels. They are only 2.83 mm apart, and share 2 voxels at a cluster-forming p < 0.005. |
| table1-language-pmvs-pmd | reproduced | Cell 37: sphere 1 has peak p = 0.00048 and cluster p = 0.0011, both below 0.0042. F = 4.537. k = 84 matches as the whole cluster (60 voxels inside the sphere). |
| table1-rendering-pmvi | reproduced | Cell 39: sphere 2 has peak p = 0.0020 and cluster p = 0.0021. F = 4.086 and whole-cluster k = 111. The listed peak is not the cluster's maximum, which is F = 4.30 at (-62, 4, 10). |
| roi-language-ffa-pits | reproduced (peak level) | Cell 41: left FFA p = 8.8e-7 and right pITS p = 0.0028. At the cluster level pITS fails (p = 0.0088), which would give partially reproduced. |
| roi-language-absent | reproduced | Cell 43: smallest peak p = 0.11, and no suprathreshold voxel in any of the five spheres. |
| roi-rendering-absent | not_reproduced | Cell 45: it fails under both readings. Left FFA is significant at the peak level (p = 0.0028) and TVSA at the cluster level (p = 0.0037). |
| roi-interaction-pmvi | not_reproduced | Cell 47: (a) peak p = 0.53 and 0.64; (b) F = 0.87, p = 0.57. The interaction F is at most 2.14 anywhere in the PMvi cluster. |
| roi-interaction-absent | reproduced | Cell 49: smallest peak p = 0.25, and no suprathreshold voxels. |
| minimum-effect-size | reproduced | Cell 51: lowest measured F = 3.256, giving 0.1463 (0.15 ± 0.015). |
| fig4-fga-early-italian-late-arabic | partially_reproduced | Cell 55: bins 1–3 are significant 3/3. Bins 6–8 have the right sign 3/3 but are significant 2/3 (bin 7, q = 0.0515). Numbering (b) is also partial. |
| fig4-iog-ots-like-fga | reproduced | Cell 57: phase means have the stated signs at all three peaks. The OTS has 2/3 early and 1/3 late bins significant. The late bin is marginal (q = 0.048) and is lost in the approximate t(19). |
| fig4c-precuneus-opposite | not_reproduced | Cell 59: directions are right and bins 3–4 are significant. Bins 7–8 are not (q = 0.07 and 0.15), and "partially" needs one significant bin in each phase. Every reading shown agrees. |
| fig5a-pmvs-pmd-late-italian | reproduced | Cell 61: bins 6–9 are significant 4/4 and bins 1–5 0/5. Bins 10–12 show no Italian excess. Numbering (b) or the approximate t(19) would give partial. |
| fig4ef-early-forward | partially_reproduced | Cell 63: right IPS 2/2. FGb has bin 1 significant and bin 2 not (q = 0.063). |
| fig4d-left-ips-trend | reproduced | Cell 65: uncorrected p = 0.013 and 0.035. Bin 2 also survives FDR (q = 0.022), so the statement's "uncorrected only" does not hold. The approximate t(19) gives 0/2 (p = 0.10 and 0.17). |
| fig4g-ifg-triang-shifted | partially_reproduced | Cell 67: under reading (ii), Arabic is 2/2 and Italian 3/3. The negative levels required for "reproduced" cannot be tested. |
| fig4h-lingual-deactivation | partially_reproduced | Cell 69: AB and IF are the two lowest in bins 3–4, and the interaction is significant 2/2. De-activation against rest cannot be tested. |
| fig5b-pmvi-italian-forward | not_reproduced | Cell 71: IF is highest in bins 8 and 9, but the interaction is not significant (q = 0.96 and 0.26; smallest q in any bin 0.114). |
| fig4g-ifg-triang-no-preference | blocked: data_missing | The IF against AF test needs the mean of all conditions. Both t(19) tests need participant values. Only the second test's point difference is available, 0.0008 in cell 74, which agrees with the paper but is not a test. |
| fig2-visual-speech-network | blocked: data_missing | No all-stimuli analysis is deposited, and the three contrasts cannot give it. |
| error-trials-weaken-effects | blocked: data_missing | The inputs are labelled "_Corr_" (correct trials), and no all-trials analysis is deposited. |
| motion-energy-similar | blocked: data_missing | No clips are in the record. |
| 12 behavioural claims: fig1a-rendering-above-chance, fig1b-dprime-languages-similar, fig1b-dprime-above-zero, fig1c-bias-forward-italian, fig1c-no-bias-arabic, fig1bc-experiments-similar, fig1a-language-above-chance, fig1d-dprime-rendering-similar, fig1d-dprime-above-zero, fig1d-bias-follows-rendering, language-task-more-sensitive, task-sensitivities-uncorrelated | blocked: data_missing | No responses are in the record. |

**Archive check for the blocked claims.**
- The API lists only Lang.zip, TimeRev.zip and LangxTimeRev.zip in both 4575702 and 3881470, with identical MD5s.
- I read the zip directories by range request. Each holds 32 betas, 3 ess maps, 3 spmF maps, mask, ResMS, RPV and SPM.mat, and nothing else.
- No blocked claim can be tested, even in part, beyond the point difference in cell 74.

## B. Problems

1. **[affects a conclusion]** Cells 0, 52–71, `across_participants`: the form of the post-hoc t-test decides some outcomes.
   - The criteria allow a t(19) across participants or the pooled t. Only the pooled t can be computed exactly, and the notebook says so.
   - Under the approximate t(19), fig4d becomes not reproduced, fig4-iog-ots-like-fga loses its late phase, and fig5a becomes partial (1/4 late bins).
   - In my simulation the approximation tracked the exact t closely (r = 0.99). With substantial between-participant variance, the pooled test had about 11% false positives at a nominal 5%.
   - These three conclusions should say that they depend on the pooled t.

2. **[affects a conclusion]** Cells 41 and 45: the level of the small-volume correction is open.
   - It decides roi-language-ffa-pits: reproduced at the peak level, partial at the cluster level.
   - For roi-rendering-absent it changes only which region fails. Any conclusion should state the level.

3. **[affects a conclusion]** Cell 61: the bin numbering decides fig5a. It is reproduced under (a) and partial under (b), with 3/4 late bins and one early bin significant. Choosing (a) is reasonable, since the Methods call the first bin "one TR at stimulus onset", but the dependence should be stated.

4. **[does not affect a conclusion]** Cell 6: the sign of each contrast is assumed, not shown by the files. It was checked at three peaks against the directions the paper reports, which is partly circular. The direction claims therefore test the pattern, given that sign. The notebook discloses this.

5. **[does not affect a conclusion]** Cells 5–6: SPM.mat models no covariance between bins, but adjacent bins correlate at 0.19 to 0.25 (−0.09 expected if independent). The text says the correlations "show whether that holds" and never says that it does not. The F and pooled-t p-values may be off as a result. Using the deposited settings is what the criterion asks.

6. **[does not affect a conclusion]** Cell 67, reading (i): the within-language error is not identifiable, so it is scanned over an assumed correlation r, held constant across bins. Arabic bins 3–4 fail at r = −1 and Italian bins fail at r = +1. The partial outcome should rest on reading (ii).

7. **[does not affect a conclusion]** Cell 71: the criterion asks for paired t-tests of Italian Forward against each other condition, and for other bins where it is *significantly* highest. Neither is given, and the notebook does not say they are impossible with this record.

8. **[does not affect a conclusion]** Cell 69: the criterion asks for correlations of the mean time courses. The values given (IB with AF 0.13, AB with IF 0.61) are on condition values with the common mean removed. They are not the paper's quantity and should not be used against its "very similar time-course". The label is honest.

9. **[does not affect a conclusion]** Cell 35: only 22 of about 257 voxels (left pITS) and 82 (right pITS) lie in the mask. The absence results for pITS are weak evidence. The peak test for right pITS uses the Bonferroni bound (0.0028); random field theory alone gives about 0.0035, also below 0.0042.

10. **[does not affect a conclusion]** Cell 55: "independently of rendering mode" is supported only by a non-significant interaction (smallest q = 0.156). The late Arabic excess comes almost entirely from Backward clips: −25, −17 and −25, against −5, −2 and −1 for Forward (x1000).

11. **[does not affect a conclusion]** Cells 14–30: the Table 1 matches are read from the authors' own deposited group maps. They confirm that the table matches the deposit and that the inference can be recomputed. They do not reproduce the analysis from participant data, and a summary should say so.

**Claims file.** I found no misreading of the paper that changes a test. Every quote matches the paper's text. One mismatch is internal: the fig4d statement says "at an uncorrected threshold only", while its criterion ignores the FDR result.

**Helper checks that passed.**
- `bh` equals SciPy's Benjamini-Hochberg.
- `ec_density` matches the chi-squared limit.
- `p_peak` and `p_rf` return the printed ROI p-values from the printed smoothness.
- `bins_at` returns the true bin means.
- `clusters` and `roi_test` behave correctly on a synthetic map.
- No model is trained, so leakage does not apply. The paper states no chance level for a selection in any tested claim.

## C. What I could not check

- **The loaded values themselves.** I did not download the data or re-run the notebook. The recomputed F (relative difference about 1e-7, cell 3) and the MD5 check in `read_zip` are the evidence for them.
- **Whole-brain cluster p-values.** The search-volume resels (`m["resels"]`) are not printed. Printing them would allow a hand check.
- **Contrast sign and weights (±1 or otherwise).** The deposit does not give them. Printing every descriptive field of SPM.mat would show whether any hint exists. The TimeRev and LangxTimeRev SPM.mat files are about 3.6 MB against 1.0 MB for Lang, and the notebook does not explain the difference.
- **The exact t(19), within-language tests and levels against rest.** These need participant images or the all-stimuli contrast, which are not deposited.
- **`docs/protocol.md` and `docs/archives/`.** They are not in the directory I was given, so I followed the instructions in the request. I found no attempt record either, so the counts come from the claims file and the notebook.
