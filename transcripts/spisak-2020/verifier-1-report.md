**Verifier report, round 1: Spisak et al. (2020), ds002608 v1.0.2**

The claims file has 28 claims. My outcomes are 16 reproduced, 3 partially reproduced, 9 not reproduced and 0 blocked. No attempt record was among my materials, so I could not cross-check outcomes against one.

## A. Outcomes

"Main" is the notebook's image-derived analysis. "Authors' series" is its variant using the regional series in the authors' repository.

| Claim | Outcome | Reason |
|---|---|---|
| study1-images-link | reproduced | The best match has the same number for 41/41 series and 41/41 FD traces (cell 15). Male and female brain volumes also fit the table. |
| study1-motion-exclusions | not_reproduced | Main excludes 5, not 4. Scrubbed frames average 8.07%, above the 7.81 limit; mean FD 0.083 is in tolerance (cell 18). Neither the count nor both means agree. The authors' FD files give 4, 0.078 and 6.9%, so the failure comes from the mcflirt substitute (B1). |
| study1-pain-sensitivity-range | reproduced | -1.471, 1.547 and 2.605 are all in tolerance (cell 20). |
| study1-optimal-hyperparameters | not_reproduced | Main selects K 200, ratio 0.7, alpha 0.05 (cell 24). The authors' series on the Methods grid also miss (15, 0.1, 0.01). Only the code's short grid on the authors' series gives 25, 0.999, 0.005. |
| fig2b-internal-validation | reproduced | MSE 0.332, EV 37.8%, r 0.627, p_MSE 0.0005 and p_r 0.0 meet the criterion (cell 26). The evidence is weak (B2, B3): at the paper's hyperparameters MSE is 0.525, EV 1.7% and p_MSE 0.064. |
| fig2a-learning-curve | reproduced | Test error and the gap are both lower at 35 than at 20, for all five seeds (cell 28). |
| rpn-21-connections | reproduced | 22 non-zero of 7503 (cell 31). This says little, since K = 25 caps the count and every feature set gives 21 to 23. |
| rpn-four-strongest-connections | not_reproduced | Three of the four pairs are absent. Only PO/pSTG–pPut is kept (+0.118, rank 8) (cell 33). |
| rpn-four-strongest-half-of-variance | not_reproduced | Readings give 0.741, 0.734 and 0.321, all outside 0.45 to 0.55 (cell 35). See B5. |
| rpn-global-signal | not_reproduced | No connection of the mean grey-matter signal has a weight (cell 37). |
| supp-table4-bootstrap-weights | partially_reproduced | The count, 15, is in tolerance. The non-significant connections are ranks 13, 15, 17 and 19 to 22, not the weakest ones as the statement says (cell 39). The criterion has no explicit outcome rule. |
| rpn-links-per-node | reproduced | 1.128 is within 1.08 to 1.32 (cell 41). |
| fig3-key-nodes | not_reproduced | 3 of 7 by the criterion's indices (cell 43). Random networks average 2.6. See B6. |
| table1-study1-no-confounds | not_reproduced | T50 (p 0.019) and GABA (p 0.044) are significant (cell 46). None is with the authors' series. |
| table1-study1-largest-effects | partially_reproduced | R² is 0.149 for menses and 0.0985 for GLX. Both are out of tolerance (GLX limit 0.0979), but both are at least 0.09 (cell 48). |
| fig2c-external-validation-study2 | reproduced | MSE 0.524, EV 17.8%, r 0.429, p_MSE 0.022, p_r 0.004 (cell 53). This uses the authors' series and a model trained on them (B4). |
| fig2d-external-validation-study3 | partially_reproduced | With centring, MSE 0.178 and r 0.455 fit and both p are below 0.05. EV is 15.05 or 10.8%, below 15.3 (cell 55). Without centring, MSE is 0.457 and p_MSE 0.52. The code's thresholds plus centring meet every value, but they are a variant. |
| studies23-pain-sensitivity-range | reproduced | All six values are in tolerance (cell 51). |
| table1-study2-no-confounds | not_reproduced | MRI to QST delay has p 0.048 at the main seed (cell 57). This is a borderline case: seeds span 0.048 to 0.052, the parametric p is 0.058 and R² equals the paper's 0.099. |
| table1-study3-no-confounds | reproduced | Nothing is significant (cell 59). Alcohol and education are not in the table, and the claim lists no value for them. |
| table1-studies23-largest-effects | reproduced | 0.080, 0.113, 0.338 and 0.099 are all in tolerance (cell 61). "Not significant" is borderline for the delay. |
| suppfig6-threshold-correlations | reproduced | -0.504, 0.194, mean absolute r 0.255 and omega 0.621, with the right significance pattern (cell 64). |
| suppfig8-shared-component | reproduced | Loadings are in tolerance and p is 0.0481 at seed 0. One of five seeds exceeds 0.05 (0.0516) (cell 66). |
| suppfig10-composite-captures-shared-component | reproduced | 0.927, -0.783, 0.710 and -0.633, all with p of 0.0 (cell 68). |
| suppfig11-12-prediction-by-modality | not_reproduced | Correlations are 0.07 to 0.19 in size, and four of six have p above 0.05 (cell 70). With the authors' series all six are significant, but MPT (-0.207) is out of tolerance. |
| suppfig13-no-modality-bias | reproduced | p is 0.774, 0.548 and 0.271 (cell 72). This says little, because the prediction correlates only 0.18 with the composite. |
| suppfig14-robust-to-noise | reproduced | Reading (b), noise on features, is above the reference at 9 of 9 weights. Reading (a), noise on the regional series, is at 0 of 9 (cell 74). The criterion accepts one reading, but the statement's own wording ("regional signals") fails. |
| suppfig15-robust-to-dropout | reproduced | Reading (b) holds to 18 dropped and reading (a) to 21. Both are lower at 19 than at none (cell 76). |

**Blocked claims.** The notebook treats none as blocked. I queried the archive: 90 files, 41 participants, 82 images, and no participants.tsv or other table. This matches cells 1 and 8.

## B. Problems

1. **[affects a conclusion] `preproc.mcflirt_like`, cells 0, 17, 18.** The criterion asks for FD from mcflirt.
   - The substitute reads 10% higher than the authors' FD. It moves participant 35 over the 30% limit (31.5% against 24.5%), which decides study1-motion-exclusions.
   - The method was chosen by comparing three participants with the authors' FD, so it is partly tuned to the target. That comparison is not shown.
   - The stated reason, that FSL cannot be pinned in a Python lock file, is a tooling choice. FSL's public conda channel lists versioned `fsl-mcflirt` builds.
   - The failure should not be read as evidence against the paper.

2. **[affects a conclusion] Cell 0, registration seed.**
   - An earlier unseeded run gave other outcomes for seven Study 1 and pooled claims. It is not shown, and the claims are not named in what I have.
   - One ANTs seed therefore decides those outcomes. The five "seeds" elsewhere vary only permutations and draws, never the registration.
   - "Fixed before the results were seen" sits badly with an earlier run whose outcomes were known.

3. **[affects a conclusion] Cells 24 and 26, fig2b.** Hyperparameters are chosen on the same left-out errors that are then reported.
   - The criterion prescribes this and the authors did it, so it is not a deviation. The permutation p-values do not repeat the search, however, so they are too small.
   - I ran 40 simulations with random features and a reduced grid. Both p were below 0.05 in 30%, and MSE and r both landed in the claim's bands in 10%.
   - The nested variant gives MSE 0.451, EV 15.6% and r 0.40. The conclusion should state this.

4. **[affects a conclusion] Cells 49, 53, 55, 63, 70, choice of model.**
   - fig2c, fig2d and the Study 2 and 3 confounder claims use a model trained on the authors' series. They test the authors' processed data, not the images.
   - The image-trained model fails externally: r is -0.03 in Study 2 and -0.09 in Study 3.
   - The pooled claims do use that model, on features from a different preprocessing. The suppfig11-12 failure therefore mixes a pipeline mismatch with the claim itself.
   - The authors' series variant in cell 70 uses its own grid choice (K 15, ratio 0.1) for Study 1, not the paper's values. This may explain its MPT miss.

5. **[affects a conclusion] Cell 35, half of variance.** Reading (a) is a regression on "the four connections". The notebook uses its own top four, not the paper's four pairs, and does not state this. The other version was not run and could give a different value.

6. **[affects a conclusion] Cell 43, key nodes.** The criterion fixes the indices, so 3 of 7 stands. By MIST name, main also contains an anterior insula parcel (85) and a left anterior middle frontal parcel (38). Counting them gives 5 of 7, which would be partial. The notebook does not mention this. No MIST name contains the habenula; index 36 is THALAMUS_ventral, kept from Table 2.

7. **[affects a conclusion] `preproc.py` generally.** bet, fast, flirt BBR, mcflirt, 3dDespike and 3dBandpass are all replaced, and registration is at 2 mm instead of 1 mm.
   - Regional series agree with the authors' at a median of 0.84. Features agree at only 0.51 across participants, and the two networks share 1 connection (cells 15, 22, 31).
   - The network failures therefore show sensitivity to preprocessing. They do not show that the authors' result is wrong, since their series return Table 2 closely.

8. **[does not affect a conclusion] Claims file and paper, "MAE".** The printed 0.271, 0.553 and 0.248 look like median absolute errors.
   - With the authors' series, the medians are 0.275, 0.560 and 0.254. The means are 0.416, 0.588 and 0.335 (Studies 2 and 3 with the code's thresholds).
   - `model.py` prints both measures. The claims file takes the values as means. No outcome rule uses MAE.

9. **[does not affect a conclusion] Cell 26.** The nested search uses only the code's short grid, not the Methods grid.

10. **[does not affect a conclusion] Cells 74 and 76.** The pooled r without noise (0.469) includes Study 1 participants the model was fitted to, as in the paper's note. The per-study split is not shown, and Studies 2 and 3 contribute nothing positive.

**Helper checks that passed**
- On synthetic data, `features` against `ledoit_wolf_partial`, `Scaler`, `grid_predictions` against GridSearchCV, `loo_predict` and `feature_of` all agreed.
- `pooled_permutation` matched mlxtend, apart from the documented +1.
- `realign` recovered known motion, and the band-pass behaved as intended.
- Scaling and feature selection sit inside the leave-one-out loop. I found no hard-coded results.

## C. What I could not check

- **Registration seed:** which seven claims changed, and by how much. A table of each claim's key values over several ANTs seeds would settle this.
- **mcflirt calibration:** the three-participant comparison. Its FD values, or a run with real mcflirt, would let me judge B1.
- **Half of variance:** reading (a) with the paper's four pairs on the main features.
- **Pooled claims:** `by_modality` for the authors' series at the paper's hyperparameters, and per-study r for suppfig14 and suppfig15.
- **Omega:** `omega_total` replaces R's `psych::omega`. Its 0.621 matches the paper, but I did not run psych.
- **Image steps:** I did not test `anatomical`, `coregister` or `despike`, or re-run any image. I relied on cell 4's figures and the match with the authors' series.
- **Study 2 raw images:** the claims file lists ds002609, but the notebook does not use it. I did not check that archive. Processing it the same way would allow a fair external test of the image-trained model.
