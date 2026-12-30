# Verifier report, round 1: doi:10.1162/imag.a.1051 on ds005648 v1.0.3

All 39 claims in the claims file are treated as tested in the notebook, and none is blocked. My outcomes are 27 reproduced, 8 partially reproduced and 4 not reproduced. In two of these (fig5-aspect-first and fig5a-category-best-intact) I depart from the outcome the notebook's code prints.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig2-all-dimensions-decodable | reproduced | All 6 time courses have BF ≥ 9e5 at their peak, and 19 or 20 of 20 participants are above chance (cell 30). |
| fig2-onset-similar | reproduced | The spread is 15 ms under three of the four combinations. T1 R1 gives 35 ms because of an isolated point at 30 ms (cell 32). |
| fig2-peak-latency | reproduced, fragile | Passes only under P2 with reading (b). Category averages 112.5 ms, exactly on the tolerance edge, and its silhouette peak is at 100 ms, not 125 (cell 34). |
| fig2-second-peak | reproduced | 6 of 6 comparisons hold, all with evidence (cell 36). |
| fig2-decoding-offset | partially_reproduced | At most 3 of 6 offsets are within tolerance, and all are after 200 ms (cell 38). The authors' deposited accuracies do not give the paper's offsets under these readings either (cell 7). |
| fig2a-aspect-stronger-in-silhouettes | reproduced | 62.3% against 57.1%, both within tolerance. The silhouette peak is higher in 20 of 20 participants (cell 40). |
| fig2a-aspect-difference-period | reproduced | 65 to 140 ms under R2, at T1 and T2 (cell 42). Scattered later evidence means R1 fails on the end time. |
| fig2bc-intact-stronger | reproduced | All four accuracies are within tolerance under P1, with intact higher (cell 44). |
| fig2bc-difference-later-longer | reproduced | Under T2, starts are 90 ms (animacy) and 100 ms (category) against 65 ms, with 88 and 67 time points against 28 (cell 46). |
| fig2-searchlight-posterior | partially_reproduced | Part (i) holds in 6 of 6 maps and part (ii) in 2 of 6 (cell 54). See B4 and B5. |
| fig2-searchlight-lower | reproduced | Lower in 6 of 6 under both readings (cell 56). |
| fig2-searchlight-modulated | reproduced | All three directions hold under both readings (cell 58). |
| fig2-topography-similar | reproduced | All 9 correlations are between 0.86 and 0.97 (cell 60). Rests on the registry's measure. |
| fig2-topography-shift | reproduced | The measure goes from -1.21 to -0.33 (category) and -1.26 to -0.32 (animacy), against -0.68 for aspect ratio in the second bin (cell 62). Aspect ratio also rises, from -1.39. Rests on the registry's measure. |
| fig3-cross-decoding-generalizes | reproduced | 4 of 4 have BF ≥ 1.8e4 at the peak (cell 65). |
| fig3-cross-decoding-modulated | reproduced | Both directions hold under T1 and T2 (cell 68). |
| fig3a-aspect-peak | reproduced | 95 ms in both stimulus types (cell 70). |
| fig3b-animacy-intact-time-course | reproduced | Under P2 the peak is 115 ms and the end 525 to 580 ms in three combinations (cell 72). The highest point of the epoch is at 220 ms. |
| fig3b-animacy-silhouette-time-course | reproduced | Under T1 it starts at 65 ms, has evidence at every point to 200 ms, and peaks at 215 ms. It fails under T2 (cell 74). |
| fig4a-aspect-intact-transient | not_reproduced | The off-diagonal share is 13.5%, above the 10% limit, so (i) fails. It is still about half that of category and animacy, and (ii) holds at 1.2% (cell 79). See B6. |
| fig4b-aspect-silhouette-stable | partially_reproduced | Early patterns generalize to 790–800 ms, but no reading starts within 86 ± 8.6 ms; starts are 5 to 70 ms (cell 81). |
| fig4a-animacy-intact-generalizes | reproduced | All four parts hold under T2, with starts at 90 to 95 ms (cell 83). |
| fig4a-category-intact-generalizes | reproduced | All four parts hold under T1 and T2, and the correlation with animacy is 0.857 (cell 85). |
| fig4b-animacy-category-silhouette-little | not_reproduced | Shares are 15.3% and 20.0%, above 10%, though below aspect ratio's 30.1% (cell 87). See B6. |
| fig4-stability-reverses | reproduced | Aspect ratio has the smallest share for intact and the largest for silhouettes, under T1 and T2 (cell 89). |
| fig4c-generalization-differs | reproduced | For all three dimensions the share after 0 ms exceeds baseline under T1 and T2 (cell 91). |
| fig4-below-chance-at-offset | partially_reproduced | At most 2 of 3 dimensions hold under any reading (cell 93). |
| fig5-aspect-first | partially_reproduced | The 95 ms peak is robust (112 and 128 of 128 readings). The start is met in only 4 of 128, and aspect ratio is the first best model in 0 of 128 (cell 98). The criterion's letter gives "reproduced". See B1. |
| fig5a-category-best-intact | partially_reproduced | Both times fit in 5 of 128 readings, all with averaged trials, which the deposited RDM contradicts (cells 25, 100). With single trials, category is best over most of 110 to 425 ms in reading iade (cell 122). The letter gives "reproduced". See B2. |
| fig5a-aspect-unique-intact | reproduced | 43 of 128 readings meet both parts, including single-trial ones (cell 102). |
| fig5a-pixel-intact | reproduced | 17 of 128 readings, including iade under T2, but only with Jaccard reading (e) (cell 104). See B3. |
| fig5b-category-absent-silhouette | not_reproduced | Category has evidence at 32 to 51% of time points in every reading (cell 106). See B7. |
| fig5b-aspect-silhouette | partially_reproduced | The unique end near 400 ms is met in 10 of 128 readings, and "best until 120 ms" in none (cell 108). |
| fig5b-pixel-silhouette | not_reproduced | Starts are 50 to 65 ms and best from 50 to 110 ms. Neither time is met in any of 256 rows (cell 110). |
| fig5-dominant-model | reproduced | Reading (b) holds in 32 of 32; reading (a) in 17 (T1) and 16 (T2) of 32 (cell 112). |
| fig5-pixel-not-above-dominant | partially_reproduced | Holds for intact in 71 of 128 readings and for silhouettes in none (cell 114). |
| fig5-unique-beyond-pixels | reproduced | All three parts hold in 32 of 32 readings (cell 116). |
| fig5c-betas-differ | reproduced | All parts hold in 22 of 32 readings. The order against pixel fails in 8 (cell 118). |
| fig5-animacy-model-same | reproduced | Reading (a) preserves the outcomes in 32 of 32 (cell 120). |

## B. Problems

1. **[affects a conclusion]** Cell 98, fig5-aspect-first.
   - The code returns "reproduced" from 4 of 128 readings (all `ibde`, R1), while the same cell prints that aspect ratio is the first best model in 0 of 128. That contradicts the claim's own statement.
   - All four readings leave the median images out. The deposited aspect ratio matrix keeps those pairs at 0.5, and cell 25 matches the deposited joint betas using it on all 1326 pairs.
   - If reading (b) is excluded, the strict criterion would give not_reproduced.
   - Any conclusion should state both facts.

2. **[affects a conclusion]** Cell 100, fig5a-category-best-intact.
   - All five passing readings use averaged trials (j). Cell 26 itself concludes that the authors used single trials.
   - That inference was checked for one participant and one stimulus type only (sub-02, intact).

3. **[affects a conclusion]** Cells 94 and 104 and `models`, reading (e) for intact images.
   - This reading counts exactly equal pixel values, computed on OSF PNG files. The events file shows that JPGs were presented (cell 11), and compression could change exact equality.
   - Readings (e) and (f) correlate at -0.339, so (e) is not measuring mask overlap.
   - fig5a-pixel-intact passes only under (e). The notebook states the assumption that the images are the same, but does not mention the format difference or test its effect.

4. **[affects a conclusion]** `neighborhoods`, all searchlight claims.
   - The claims file asks for the three nearest sensors in the biosemi64 layout. The helper uses 3D cap distances and credits that choice to the claims file.
   - I compared it with FieldTrip's `biosemi64.lay`: 37 of 64 neighborhoods differ, usually by one sensor.
   - 14 sensors also have ties for the last place, broken by channel order.
   - The large effects probably survive. The counts in part (ii) of fig2-searchlight-posterior are the most exposed. This should be rerun or stated as an assumption.

5. **[affects a conclusion]** Claims file, fig2-searchlight-posterior, part (ii).
   - The measure is at ceiling. Three maps already have 55 of 55 outside sensors with evidence at 50 to 150 ms, so they cannot increase.
   - "Partially reproduced" therefore partly reflects the measure. Under BF > 10, 4 of 6 maps increase.

6. **[affects a conclusion]** Claims file, 10% cut-offs in fig4a-aspect-intact-transient and fig4b-animacy-category-silhouette-little.
   - The authors' own deposited matrices also exceed the cut-off over all off-diagonal cells: 12.8%, 16.2% and 13.2% (cell 7). For the second claim, that figure includes the 680 to 800 ms cells the criterion leaves out.
   - "Not reproduced" here means the registry's threshold is missed, not that the data disagree with the authors'. The write-up must say so.
   - Leaving out cells within 50 ms of the diagonal gives 8.7% for intact aspect ratio, and 12.0% and 8.5% for silhouette category and animacy.

7. **[affects a conclusion]** Cells 14 and 122, fig5b-category-absent-silhouette.
   - The deposited category matrix has three classes, not four. With it, the T1 share falls from 38–46% to 3–17%.
   - The failure is probably due to the model matrix rather than the EEG data. The outcome stands, because the paper describes four categories, but this must accompany it.

8. **[does not affect a conclusion]** Cell 123 overstates the match to Figure 5.
   - "Aspect ratio until 400 ms" omits a gap from 260 to 350 ms.
   - In the same variant, aspect ratio is the best silhouette model only at 100 to 105 ms, unlike the paper.

9. **[does not affect a conclusion]** Cells 11 and 12, image duration.
   - Images were shown for 100 ms with a 100 ms gap, so the "offset at 200 ms" windows actually mark the next image's onset. The claims file's "without a gap" is wrong for these data.
   - No window near 100 ms was tried for fig4-below-chance-at-offset.

10. **[does not affect a conclusion]** Cell 22, one-sided Bayes factors.
    - The deposited temporal generalization Bayes factors are one-sided. The notebook runs that variant only for decoding and fig4a-aspect-intact-transient.

11. **[does not affect a conclusion]** `_filter_matrix`.
    - The 0.1 Hz high pass is applied to 0.9 s epochs, where it is poorly defined. It is used only in a variant.

12. **[does not affect a conclusion]** Cell 95 tables use reading `iadf`, while the cell 96 figure uses `iade`. A reader could take them for the same analysis.

**Checks that passed**
- **Classifiers:** on synthetic data, `decode` (including the train/test axis order, searchlight and separate-test path), `_pairs` and `_pairs_dual` matched brute-force LDA to rounding error.
- **Bayes factors:** `_bf_table` matched direct integration for both priors.
- **Timing:** resampling kept a 95 ms peak at 95 ms. The time zero is the one in the authors' `step01_preprocess.m`.
- **Leakage:** I found none between training and test runs.
- **Hard-coded results:** I found none.

**Archive:** the API lists 1.0.3 as the newest snapshot, and sub-03 as a 1.2 MB stub. No file name in the listing suggests a deposited pixel model, cross-decoding or searchlight result.

## C. What I could not check

- **Searchlight with the specified layout.** Needed: the outputs of cells 54 to 62 using `biosemi64.lay` neighbors.
- **What was best before aspect ratio in Figure 5.** Needed: per reading, the first best model and its time, for each stimulus type.
- **Trial averaging in the deposited RDMs.** Needed: the 1/160 against 1/40 check for all participants and both stimulus types.
- **Sensitivity to image format.** Needed: reading (e) recomputed on JPG-compressed images, or with a small tolerance on pixel equality.
- **Label of each image.** Cell 3 shows only class means of P²/(4πA). Needed: the 52 values with their labels, to confirm stubby < median < spiky within each category.
- **Re-reference variant beyond whole-head decoding.** Needed: the no-reference results for cross-decoding, temporal generalization and RSA. The claims file leaves this point unsettled.
- **Figures.** No figure image from the paper was supplied, so nothing was compared with its plots.
