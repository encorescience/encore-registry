**Verifier report, round 1: McGuire et al. (2014), ds003772**

I did not re-run the notebook. Helper functions were tested on synthetic data only. While checking metadata I also printed the first ~900 characters of one `events.tsv`; no other data were opened.

## A. Outcomes

My tally over the 42 claims is 24 reproduced, 11 partially reproduced, 4 not reproduced and 3 blocked.

| Claim | Outcome | Reason |
|---|---|---|
| fig2c-cpp-learning | reproduced | Median 0.529, p = 5e-10; 16 of 16 readings pass (cell 14). |
| fig2c-ru-learning | reproduced | Median 0.310, p = 1.5e-6; 16 of 16 readings (cell 16). |
| fig2c-fixed-learning-rate | reproduced | Median 0.393, p = 1.5e-8; 16 of 16 readings (cell 18). |
| fig2c-reward-learning | reproduced | Median 0.021, p = 6e-4. It passes in 8 of 16 readings; with invalid trials kept (O4b), p is 0.002 to 0.005, which is only partial (see B6). |
| behavior-regression-fit | reproduced | Median r2 is 0.967 to 0.969 in all readings (cell 22). |
| behavior-bias-and-edge | reproduced | Intercept 0.305 (p = 0.005); edge term positive (p = 5e-8); 16 of 16 readings (cell 24). |
| behavior-variants-equivalent | reproduced | All four coefficients are positive at p < 0.05 in all four fits, in every reading (cell 26). |
| figs1a-trialwise-learning-rate | reproduced | Values are 0.519, 0.925, 0.485 and 0.398, p = 9e-10. All are within tolerance in 4 of 4 readings (cell 28). |
| figs1a-learning-rate-decays | reproduced | Median rho is -0.104 to -0.121, p < 1e-4, in 4 of 4 readings (cell 30). |
| figs1b-noise-sensitivity | reproduced | Medians 0.455, 0.117 and -0.202, all p < 0.001, when the other terms are kept. The reduced model fails in all 16 readings (cell 32). |
| behavior-cpp-ru-correlated | reproduced | r2 is 0.648 to 0.694 under O4a. O4b gives 0.712 to 0.741, out of tolerance (cell 34, see B6). |
| motor-amplitude-decoupled | reproduced | Median r = 0.014 under both readings (cell 36). |
| invalid-trial-rates | blocked, data_missing | There is no home-position flag. The placement rule alone gives 20 participants with none and a maximum of 7.5%. |
| hazard-rate-robust | partially_reproduced | Three of four medians pass. RU at H = 0.2 is 0.974, below the 0.975 cut, under both starts (cell 38). |
| cpp-ru-bold-predictors-uncorrelated | reproduced | r = 0.107 with BLOCK and 0.082 with double gamma. GAM gives 0.022, out of tolerance (cell 47). |
| fig3-cpp-bold | reproduced | All nine regions are found with GAM and DG (24 of 36 readings). BLOCK, the base reading, misses the bilateral insula (cell 51). |
| fig3-ru-bold | partially_reproduced | At best seven of eight regions; the bilateral insula is never found, and DMFC in only 2 of 36 readings (cell 53). |
| fig3-reward-bold | partially_reproduced | Ventral striatum and parietal cortex are found. DMFC and the insulae are not, in any of 36 readings (cell 55). |
| fig4a-cpp-selective-positive | reproduced | Calcarine cortex and PCC are found in 36 of 36 readings (cell 57). |
| fig4a-cpp-selective-negative | reproduced | Both lateral occipital clusters are found in 36 of 36 readings (cell 59). |
| fig4b-ru-selective-positive | reproduced | 23 of 36 readings pass. With DG, 11 of 12 fail because the parietal cluster is missed (cell 61). |
| fig4b-ru-selective-negative | partially_reproduced | vmPFC and both MTL clusters are found; posterior cingulate never is (nearest voxel 23 mm, cell 63). |
| fig4e-reward-selective | reproduced | Both sides are found and there is no negative cluster, in 36 of 36 readings (cell 65). |
| fig4cd-timecourses | reproduced | Peaks are at 5.0 s and 10.0 s with both sets of peaks (cell 67). |
| fig5a-three-way-conjunction | not_reproduced | Only the two parietal regions are found, plus the right insula in 8 readings. DMFC never is, and four regions including DMFC are needed (cell 69). |
| fig5a-negative-conjunction | reproduced | At least one posterior insula cluster is matched in 36 of 36 readings (cell 71). |
| figs5-ppi-matched | reproduced | Contrast 0.017, p = 0.009; all 8 sphere readings pass. The effect is about half the printed one, and p = 0.07 with DG (cell 77). |
| figs5-ppi-other-ru-regions | reproduced | In the adopted reading, parietal p = 0.262 and cerebellum p = 0.084. The right cerebellum alone is significant (p = 0.029, cell 79). |
| figs5b-ppi-by-region | reproduced, by the letter only | Four regions have p < 0.05 and only right parietal survives correction. This holds in 1 of 8 sphere readings (cell 81, see B2). |
| fig5b-individual-differences-normative | not_reproduced | r2 is 0.21 to 0.35 and p is at least 0.12 over 144 readings. The overlap regions also fail (cell 83). |
| fig5b-dmfc-correlation | not_reproduced | DMFC r is 0.21 to 0.28; the smallest p is 0.115 (cell 85). |
| fig5c-individual-differences-reward | reproduced, fragile | In the adopted reading F test p = 0.113 and smallest correlation p = 0.035. Most other readings are significant (cell 87, see B3). |
| fig6a-residual-update-dmfc | partially_reproduced | One clear DMFC cluster, at (6, 21, 63), and no rostral, inferior one. It appears only with O6a and O4a (cell 73). |
| fig6a-residual-clusters-not-model-factors | not_reproduced | The one real cluster has a CPP effect at p = 0.023. The criterion fails on any significant test (cell 89, see B4). |
| fig6b-residual-in-common-rois | partially_reproduced | Six of seven medians are positive, but no region survives. Left parietal is closest, p = 0.0078 by t-test against 0.0071 (cell 91). |
| fig6c-dmfc-bold-model-fit | partially_reproduced | Inferior p = 0.036 and superior p = 0.197 show the pattern. Medians 0.42 and 0.04 are out of tolerance (cell 93, see B5). |
| fig6c-dmfc-bold-coefficients | partially_reproduced | Superior p = 0.036; inferior p = 0.25 (cell 95). |
| common-rois-bold-model-fit | partially_reproduced | All medians are positive and four regions have p < 0.05, for both LSS and LSA. Right parietal does not (cell 97). |
| common-rois-bold-coefficients | partially_reproduced | All medians are positive. Left parietal and PCC are significant; right parietal is not (p = 0.16, cell 99). |
| figs4-common-rois-beyond-error-size | partially_reproduced | All 14 medians are positive. Four to six regions pass at corrected p < 0.05, never all seven at 0.01 (cell 101). |
| figs3-followup-behavior | blocked, data_missing | No follow-up session is in the archive. |
| figs4-saccades-track-error-size | blocked, data_missing | No eye-tracking files are in the archive. |

**Archive check on the blocked claims.**
- The API lists 491 files in snapshot 1.0.1. Each participant folder holds only anat, fmap and func. There is no session label, and no eye, physio or behaviour-only file. The only other snapshot is 1.0.0.
- The events sidecar describes six columns, none of which records bucket collection.
- No part of the two follow-up claims can be tested.
- For invalid-trial-rates, the placement rule gives lower bounds only: 12 participants affected against the paper's 14, and a maximum of 7.5% against 10.2%. These are compatible with the paper but cannot be judged by the criterion.

## B. Problems

1. **The seven common regions are replaced by 6 mm spheres** at the printed Table 2 peaks (cell 75). [affects a conclusion]
   - The claims file defines them as clusters of the conjunction, which was not reproduced, and gives no fallback.
   - The substitution is stated and reasonable, but every region-level claim rests on it. The regions are 30 to 33 voxels each, against 15 to 212 in the paper.
   - Negative results, above all the two fig5b claims, should be worded as applying to these spheres.
   - The `overlap` set is selected on the tested effects and is rightly a variant. Its two "reproduced" rows in cell 101 must not be used.

2. **figs5b-ppi-by-region passes on a knife edge** (cell 81). [affects a conclusion]
   - The fourth region, right lateral PFC, has p = 0.0498. Seven of eight sphere readings and all four other-HRF variants fail.
   - The pattern contradicts the claim's statement. DMFC is significant here (p = 0.010; paper 0.197), while left parietal and right insula are not.
   - The criterion asks only for a count, so "reproduced" must carry this caveat.

3. **fig5c-individual-differences-reward depends on a fallback** (cell 87). [affects a conclusion]
   - No reading of fig5b succeeded, so the "adopted" reading is just the base one.
   - The F test is above 0.05 in only 72 of 288 sphere rows and 0 of 288 overlap rows. With O1a, O6a and O9a, GAM and DG give p = 0.018 and 0.016.
   - r2 (0.36 to 0.48 in the printed sphere rows) brackets the paper's 0.40, so the effect size agrees while the "absence" does not hold up.

4. **The second region in cell 89 is not a residual cluster.** [affects a conclusion]
   - It is a 515-voxel sphere at a non-surviving maximum, (6, 42, 9), and shares 290 voxels with the corrected RU map.
   - Its RU and reward effects say nothing about the paper's second cluster. The verdict should rest on the superior cluster alone.
   - That cluster's CPP effect is p = 0.023 uncorrected and 0.137 after correction for six tests. The outcome therefore depends on the uncorrected-test assumption in the claims file.

5. **The inferior DMFC region is unstable** (cell 93). [affects a conclusion]
   - Left-out peaks fall at 11 locations, from y = -12 to y = 42. The paper reports identical regions in 30 of 32 iterations.
   - The search mask is the whole anterior and paracingulate label, so some participants' spheres are neither rostral nor inferior.
   - The two fig6c outcomes do not test the same region as the paper.

6. **O4a drops more trials than the invalid-trial rule** (`add_model`, `skip_row`). [affects a conclusion]
   - It also removes trials whose next trial is invalid. This is stated and sensible, but it goes beyond the claims file and was not compared with the plain rule.
   - O4 changes the outcome for fig2c-reward-learning, behavior-cpp-ru-correlated and fig6a-residual-update-dmfc.

7. **No single HRF supports all the map outcomes** (cells 51 and 61). [affects a conclusion]
   - BLOCK fails fig3-cpp-bold, and DG fails fig4b-ru-selective-positive in 11 of 12 readings.
   - GAM passes both but misses the printed CPP-RU correlation.
   - The criteria allow a separate best reading per claim. The write-up should still say so and give the counts.

8. **PPI readings added by the author** (cell 77). [does not affect a conclusion]
   - Z-scoring the target amplitudes is not listed in the claims file. The unscaled rows alone give the same outcomes.
   - The other HRFs appear only as variants, and the matched contrast loses significance with DG.

9. **FSL and AFNI steps are replaced by custom code** (`prep.py`). [does not affect a conclusion, as far as the outputs show]
   - This is disclosed. Indirect checks are good: the fieldmap sign is right in 32 of 32 participants, calcarine timing is best at zero shift, and the mean EPI matches the template outline.
   - It remains a possible reason for the near misses in fig5a. In DMFC, both insulae and PCC, t values near the peaks exceed 3.1 for all three effects, but cluster correction removes them.

10. **Two participants' runs do not alternate noise levels, and two runs have 119 trials** (cells 7 and 8). [does not affect a conclusion]
    - Both are reported, and the noise labels agree with the data.

11. **Claims file.** [does not affect a conclusion]
    - All 42 quotes match the paper's text. The printed peaks and half-IQR tolerances I compared also agree. I found no misreading.
    - Two gaps are noted above: the count-only criterion for figs5b (B2) and no fallback for missing regions (B1).

**Helper tests that passed on synthetic data**
- The normative model matches an independent version of Equations 2 to 6.
- The behavioural regression recovers planted coefficients.
- `first_level` matches brute-force OLS, and LSS matches explicit per-trial models.
- `_max_mass` matches brute-force labelling.
- Slice-timing direction, motion-parameter inversion, nested z under the null and PPI term order are all correct.
- Simulated sequences also give about 0.975 for RU at H = 0.2, so the hazard-rate shortfall comes from the model, not a bug.

No leakage was found: the leave-one-out peaks exclude the held-out participant.

## C. What I could not check

- **Preprocessing against FSL and AFNI.** A comparison for one or two participants would settle it. `fmap_corr`, `shift_sd_vox` and `point_corr` are computed in `prep.py` but never printed; printing them would help.
- **The plain invalid-trial rule.** Refit cell 12 dropping only `invalid` rows, and print the reward p and the CPP-RU r2.
- **Dependence of region results on sphere size.** Repeat cells 83, 85, 97 and 99 with another radius, such as 9 mm.
- **The inferior DMFC region.** Restrict the search to a rostral part of the cingulate and print fig6c again.
- **fig5c by HRF.** Print how many of the 72 non-significant rows use BLOCK.
- **The edge-term equation, Table S1 and figure contents.** These are not in the supplied text, so O2 and the atlas-matched regions stay unverified.
