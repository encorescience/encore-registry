## A. Outcomes

The claims file has 34 claims. I find 17 reproduced, 4 partially reproduced, 7 not reproduced and 6 blocked.

| Claim | Outcome | Reason |
|---|---|---|
| repository-participants-link | reproduced | Age, sex and group label agree for 50/50. Framewise displacement (FD) best matches the same number for 50/50; r is at least 0.58 on the diagonal and at most 0.19 off it (cell 11). |
| fig1-condition-effect | reproduced | F(2,98) = 15.89, P = 1e-6, generalized eta-squared 0.145; both values are within tolerance. |
| fig1-sugarfree-above-containing | reproduced | t = 4.87, d = 0.689, corrected P = 3.6e-5. |
| fig1-sugarfree-above-nonedible | reproduced | t = 4.12, d = 0.583, corrected P = 2.2e-4. |
| fig1-containing-nonedible-same | reproduced | Corrected P = 0.092; t is -1.72 with its sign. |
| tables1-effect-survives-rtm | reproduced | Reading b gives 9.180 and -0.367 exactly, with P = 5e-8 and 0.82. Reading a gives 5.61, outside tolerance, but one reading is enough. |
| table1-sugarfree-tasty-nonsweet | reproduced | 1.096 (P = 0.006) and -1.214 (P = 0.005), identical to Table 1. |
| table1-sugarcontaining-no-moderation | reproduced | P = 0.52, 0.37 and 0.57; the coefficients are identical. |
| tables2-no-trait-moderation | reproduced | Smallest corrected P is 0.092 (conscientiousness); all 18 coefficients match. |
| median-split-groups | not_reproduced | The median is 4.333, outside 3.0 ± 0.3. Counts are 24/26 at the true median but 30/20 at the stated 3.0. The printed 3.0 is the median of the sign-reversed sugar-containing score. |
| fig2-auditory-isc-highest | not_reproduced | The criterion needs all eight ROIs significant. Heschl_L is 0.006 (P about 0.2) in every window, denoising variant and seed. The peak is in Temporal_Sup_R, as claimed, and 7/8 are significant. |
| fig2-higher-order-isc | partially_reproduced | 6/6 are significant in all seeds, but only 2/6 values are within tolerance. Depends on the denoising (B1). |
| tables3-significant-rois | partially_reproduced | All 20 are positive; 16 are significant, or 16 to 18 over seeds. |
| fig3-unpersuaded-more-synchronized | not_reproduced | None of the five is significant after correction in any reading, variant or seed; precuneus is best at P = 0.10. All five differences are positive, and precuneus, ACC and ROL have uncorrected P < 0.05. |
| fig3-none-higher-in-persuaded | reproduced | No such ROI in any variant or seed. |
| figs1-isc-negative-correlation | partially_reproduced | Precuneus r = -0.462, P = 0.001, outside tolerance. vmPFC (P = 0.088) and SMG (P = 0.43) are not significant. |
| figs1-acc-rol-not-significant | reproduced, fragile | Main window: P = 0.103 (ACC) and 0.068 (ROL). ACC falls below 0.05 in all three other windows (B2). |
| fig4-anna-karenina | partially_reproduced | Under G1i a, precuneus r = 0.138, P = 0.001. No form of G1 gives all three ROIs significant and within tolerance. G2 is negative throughout. |
| spatial-isc-no-group-difference | not_reproduced | K1 precuneus difference is 0.0029, corrected P = 0.028 (0.020 to 0.037 over seeds). It holds with the deterministic model, the within-group fit, 208 volumes and K2. The size is still under the paper's 0.004 bound. |
| figs2-dynamic-spatial-isc-isolated | reproduced | Reading c: 13 TRs, 10 up and 3 down, none adjacent, stable over seeds. Readings a and b give none. See B5 on chance. |
| figs5-alignment-improves-spatial-isc | not_reproduced | Mean spatial ISC falls with alignment (0.0018 to 0.0010), and only 21 of 115 ROIs gain. Temporal ROIs lose more than the others. |
| fig5-unpersuaded-stronger-isfc | reproduced | All four pairs are significant and stronger in the unpersuaded under F1, F2 and F3, in every window and denoising variant. |
| isfc-vmpfc-no-group-difference | not_reproduced | F1 with BH makes three vmPFC pairs significant (P = 0.009 to 0.010). At least one is significant in every window and denoising variant. Holm gives 0 in the main run. |
| table2-groups-matched | reproduced | All listed variables were tested; the smallest P is 0.189 (tSNR, reading a). |
| bmi-isc-no-correlation | reproduced | The five Pearson P-values are at least 0.164. The paper's "all P > 0.659" is not matched uncorrected, but the criterion does not need it. |
| figs4a-head-motion-low | reproduced | Mean FD is 0.1251 mm (tolerance 0.108 to 0.132) and the maximum is 0.281 mm. |
| tsnr-level | not_reproduced | Readings a, b and c give 108.7, 126.2 and 26.5 against 85.9 to 104.9. Reading a is a near miss that depends on the mask (B3). |
| figs4c-tsnr-dorsal-ventral | reproduced | Higher above z = 10 mm under all three readings, in 50/50 participants. |
| figs3-no-group-effect-food-images | blocked (data_missing) | No product-trial onsets (see the check below). |
| glm-condition-roi-interaction | blocked (data_missing) | Same. |
| glm-sog-habituation | blocked (data_missing) | Same. |
| glm-wtp-correlates-vmpfc | blocked (data_missing) | Bids exist in the paper's repository, but there are no trial times to estimate activity from. |
| glm-wtp-nacc-none | blocked (data_missing) | Same. |
| glm-dwtp-no-correlation | blocked (data_missing) | Same. |

**Check of the blocked claims:**
- I queried the 1.0.1 snapshot. It holds BOLD, T1, sidecars, events and `participants.tsv`, with no derivatives, behavioural, stimulus or log files.
- `task-narrative_events.json` describes only the narrative and its arguments. Cell 9 shows 14 rows per events file and none for products.
- The paper's repository has no raw PsychoPy logs or event files. `Dataset.xlsx` has bid and RT but no onset or jitter column. With a random 2 to 6 s fixation, onsets cannot be rebuilt from RT.
- No part of the six claims can be tested as specified.

## B. Problems

1. **[affects a conclusion] The substitute ICA-AROMA removes far fewer components than the paper's run** (`aroma_classify`, `ica`; cell 7).
   - It flags a mean of 43 of 200 components; the paper's own run flagged 159. The notebook prints this gap but does not explain it.
   - With the paper's components ("published AROMA"), fig2-higher-order falls from 6/6 to 1/6 significant. All three figs1 negative correlations lose significance, and ACC in figs1-acc-rol becomes significant (P = 0.010). By the criteria, those three outcomes would change.
   - fig2-auditory, tables3, fig3, fig4, fig5 and isfc-vmpfc keep their outcomes.
   - The published variant is itself a hybrid: its non-noise components are stand-ins from the author's ICA.

2. **[affects a conclusion] The main window may be one TR late relative to the paper's code** (`series`, cell 7).
   - The repository's event script stores a 1-based volume index. `crop.py` adds 4 and uses the result as a 0-based index.
   - All 50 dataset onsets are even, which fits that index times 2, as `glm_1st_level.py` converts it. In that case the code's window is the notebook's "T1, one TR earlier".
   - The dataset's JSON says only "in seconds", so this is not certain, and the notebook does not discuss it.
   - In that window the ACC correlation has P = 0.049, which would turn figs1-acc-rol into not_reproduced. T2 (0.042) and T3 (0.032) do the same. Other window-tested claims keep their outcome.

3. **[affects a conclusion] tSNR uses a different brain mask from the criterion** (`preprocess`, cell 63).
   - The criterion names fMRIPrep's own mask. The code uses the template brain mask with a 10%-of-median intensity cut, and does not state this as an assumption.
   - Reading a misses the upper limit by 3.8, so a mask with more edge voxels could bring it inside. Restricting to atlas voxels in view moves it away (117.7).

4. **[affects a conclusion] Spatial ISC was run only on the main denoising** (`V_` in `preprocess`; cells 47, 49, 51).
   - The spatial not_reproduced outcome rests on one ROI, the left precuneus. Its temporal ISC difference drops from 0.038 to 0.013 with the paper's noise components.
   - Whether the spatial difference survives is unknown.

5. **[does not affect a conclusion] figs2 is close to chance, and this is not said** (cell 49). Reading c runs 207 separate BH families of five. Under the null, about 10 TRs would show a rejection; 13 were found. The criterion is met, but this is weak evidence of an effect.

6. **[does not affect a conclusion] The notebook does not tell its reader that preprocessing is a substitute for fMRIPrep** (cell 5). Realignment, smoothing, registration and AROMA were all rewritten or simplified. Only the docstring of `narrative.py` says so.

7. **[does not affect a conclusion] Registration and ICA quality are under-reported** (cell 7). T1-to-template correlation is only 0.59 to 0.73. The EPI-to-template correlation (`epi_cc`) and ICA iterations (`n_it`) are computed but never printed. The temporal-lobe ISC pattern argues against gross misalignment.

8. **[does not affect a conclusion] figs5 was run with the probabilistic model only** (cell 51). The deterministic variant was not shown there. In cell 47 the two models gave nearly identical group differences.

9. **[does not affect a conclusion] K2 permutes labels over fixed leave-one-out values** (cell 47). The group averages are not recomputed. This is stated, and K1 decides.

10. **[does not affect a conclusion] Claims file, shared method T.** It says `crop.py` adds 5 volumes to the 1-based onset; the code adds 4. The two agree only after converting to a 0-based index, which is the source of problem 2. I found no other misreading that matters.

**Helper checks on synthetic data, no errors found:**
- `srm`/`align` matched a direct full-space EM I wrote from the published equations (0.698 against 0.698 and 0.132 against 0.132 at k = 100).
- `isrsa` matched scipy.
- `slice_timing` has the right sign, with error under 1% of amplitude.
- `realign` recovered a known movement to within 0.01 mm.
- On null data, `isc_groups` rejected at 3.3% and `isc_bootstrap` at 0%, so both are conservative. `isfc_tests` (F1) rejected at 7.7%, slightly liberal.
- I saw no numbers typed in as results, and no leakage in the cross-half alignment.

## C. What I could not check

1. **Why so few noise components are found.** Needed: per-participant counts by rule (motion/edge, high frequency, CSF), with the same features for the published components.
2. **EPI registration and ICA convergence.** Needed: `epi_cc` and `n_it` per participant, and a mean EPI overlay on the template.
3. **Spatial ISC under the paper's noise components.** Needed: the K1 table and the figs5 gain for "published AROMA" and "no AROMA".
4. **tSNR with an fMRIPrep-like mask.** Needed: reading a within an EPI-derived mask, and with the published components.
5. **The exact narrative start.** Needed: a comparison with the speech envelope, or a statement from the authors. The shift curve in cell 7 is too broad to settle one TR; it peaks at -1, with 0.293 against 0.287 at 0.
6. **That the main denoising was "fixed before any result was seen"** (cell 5). Nothing in the materials can show this.
7. **The protocol's rule for combining readings.** `docs/protocol.md` was not among the files, so I used the claims file's "T1 is the main reading". This matters for figs1-acc-rol.
