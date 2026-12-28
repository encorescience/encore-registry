**Checker:** `claims/willmore-2010.yaml: 33 claims, 33 quotes, 20 statistical values, 0 problems` (rerun after the edits). I compared every claim with the text, and all Table 1 values match.

**The file is ready for an attempt** (`ready: true`). The `checks` entry is added, no claim id changed, and nothing was committed.

## Changes
- **Header:**
  - Removed "single" from the electrode description, which the paper does not say.
  - Corrected the paragraph cited for the Gabor filter remark (4, not 3).
  - Added the paper's typical image size, 128 x 128 pixels, to the resampling detail (P1).
- **strf-prediction-accuracy:** The second reserved 10% is now only a variant. The paper names the cross-validation set for the 40% and 30%.
- **prediction-correlation:** The statement now includes p < 1e-7, with a note that no test is named. The two readings of the validation data are defined here.
- **fig8b-no-fit-quality-bias:** Now points to those two readings.
- **table1-bwt-predicts-best:** Notes that the legend says seven models but the rows give nine. It also points to the claims that hold each model's open details.
- **table1-output-nonlinearity:** Named two missing open details: how the threshold is applied, and whether half-squaring covers one or both signs.
- **table1-logistic-threshold:** "Similar predictions" is now tested in both directions; before, a much worse model would have passed. Whether the wavelets stay rectified is named as open, because the paper's passages differ.
- **table1-contrast-normalization:** Added the missing test that predictions do not improve.
- **fig5a-v1-example:** Added "low-frequency" to the suppression, and noted that the text and legend differ on where it lies.
- **cluster-a-single-channel:** Weak suppression was defined but never tested; it now is.
- **fig9-suppression-increases-selectivity, fig9b-suppressive-channel-twice:** The paper ties only the V1 cell to Figure 5, not the V2 cell. The first claim also marks its response bounds as assumptions.

I found no main finding without a claim, and no claim drawn from anything but this paper.

## Still open
- The formula for the excitation index E is inferred from the Figure 6 legend, because the equations and inset are missing and there was no PDF.
- The explainable variance formula is only cited (David and Gallant, 2005), and I did not have that paper.
- The text does not identify the example cells of Figures 5, 9 and 10. Claims on them can be judged only as existence, or not at all.
- Nine claims rest on working definitions the paper does not give. Each says so, and the `checks` entry lists them.
