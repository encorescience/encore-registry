`claims/gao-2016.yaml` is ready for an attempt (`ready: true`). I read it against the full text, the S1 File and the S1 and S2 Tables; no figure images were available.

**Checker, after corrections:** `claims/gao-2016.yaml: 25 claims, 24 quotes, 33 statistical values, 0 problems`

No quote, statistic, expected value, tolerance or claim id needed changing. Each main finding has a claim, and every claim comes from this paper.

**Changes by claim**
- **Opening comment:** the printed PACS F (3.66) does not follow from its means and SDs (about 3.4), though the file said it did. I also noted that the Figure 4 legend counts eight ROIs while the Results name nine.
- **`table1-restrained-eating`, `table1-no-other-differences`:** the paper does not say how the DEBQ is scored. This is now named and read as a sum. The STAI-T scoring is added from the Methods.
- **`table1-appearance-comparison`:** the two readings together allowed any p-value. The criterion now says the outcome rests on the means and direction.
- **`wholebrain-perceptive-both-groups`:** it now names that "10 mm" could be a radius or a diameter.
- **`wholebrain-affective-both-groups`:** "bilateral" is restored to the statement.
- **`wholebrain-mpfc-by-group`:** it includes an absence, so it is now judged on one fixed analysis, with the other readings as variants.
- **`fig2-average-weight-thin-over-fat`:** the statement now lists every region the paper names. "Reproduced" needs all seven region sets, up from six. The Discussion's different region list is noted.
- **`roi-acc-group-effect`:** averaging over the sphere was credited to the Methods. It is now marked as a standard choice.
- **`roi-eba-interaction`:** it now says the direction is read from the simple effects, for all the interaction claims.
- **`simple-average-weight-thin-over-fat`** (also affects `simple-overweight-fat-over-thin` and `overweight-amygdala-dlpfc-trend`): I removed a p < 0.025 threshold that is not in the paper. The Methods' 0.003 remains.
- **`table2-amygdala-mediation`:** it now says the link from BMI to NPS-F is reported only as a group difference in Table 1.
- **`table2-dlpfc-no-mediation`:** the processing and sphere readings are now fixed for the absence test.
- **`no-other-npsf-correlations`:** line wrapping only.

**Still open (the paper does not settle these)**
- **Imaging details:** sphere radius or diameter, high-pass filtering, motion regressors and time course scaling. The file names readings or variants for each.
- **Statistical details:** the error term of the simple effects, and whether step 3 of Table 2 was fitted stepwise. The file names readings for both.
- **Printing errors only the authors can correct:** the F values for BMI and NPS-F, and the significance stars on .52 in Table 2.

Nothing was committed or pushed.
