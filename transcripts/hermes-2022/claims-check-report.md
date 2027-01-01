The claims file for `hermes-2022` is **ready for an attempt** (`ready: true`). I corrected it against the paper, the supplement (text and figures) and the BrainBeat code at the cited commit. I did not look at the dataset.

**Checker**
- **Main text only:** `41 claims, 40 quotes, 4 statistical values, 6 problems`. All six are text from the supplement's legends, which is only supplied as a PDF.
- **With those legend sentences transcribed from the PDF:** `41 claims, 40 quotes, 4 statistical values, 0 problems`.

**Changes, by claim**
- **Opening comment:**
  - The SVD runs on the original time samples, and only the components are resampled to 128 points.
  - A legacy script in the code does hold a signal equation with tissue values.
- **`fig2a-reliable-voxels`, `fig3d-shapes-consistent`:** the statements said more than the paper, so I reworded them. The first now also names the gray matter regions its criterion tests.
- **`fig3d-opposite-carotid-flow`, `fig5a-components-consistent`:** a timing placement and a borrowed 70% limit are now marked as not the paper's own.
- **`fig4c-early-minima-three-arteries`:** "similar" is now named as having no measure.
- **`fig5d-model-beats-retest`:** the code counts voxels without signal in the denominator. I noted this and added a variant.
- **`fig6a-artery-vein-separation`, `fig6b-csf-separation`:** a made-up percentile reading could have decided these claims alone. It is now only a variant.
- **`fig7c-arteries-200ms-earlier`:** I added a variant for the different components the code uses to draw the curves.
- **`suppfig4b-two-weight-groups`:** the source now notes that the legend prints panel B as D.
- **`signal-equation-t1-sensitivity`:** I added the code's T1 and T2* values, and both definitions of sensitivity as readings.
- **`suppfig2-ecg-ppg-delay`:** I added the unit (seconds) and the code's second filter pass on the ECG.
- **`suppfig3-heart-rate-variability`:** "typically below 50 ms" is a condition in the Methods, not a result, so I removed it from the statement.
- **`suppfig5a-fewer-reliable-voxels`, `suppfig5c-spatial-pattern-correlation`:** I measured the bars in the figure image and corrected three values: 0.03 to 0.04, 0.57 to 0.56, and 0.76 to 0.77.

Each main finding has a claim, and no claim comes from outside this paper.

**Still open**
- Main Figures 1 to 9 were not supplied, so anything shown only there is unchecked, such as the flow curve in Figure 3d.
- The paper does not define sensitivity or give its tissue values for `signal-equation-t1-sensitivity`. The two definitions may give different outcomes; relative change is best supported.
- In Supplemental Figure 5A, the legend says percentage of voxels but the code plots a fraction of a full scan. All three readings stay in the file.
- Several findings are judged by eye or without a measure in the paper. Their limits are the file's own and are marked as assumptions.
