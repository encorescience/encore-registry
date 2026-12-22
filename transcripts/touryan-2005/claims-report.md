I wrote `claims/touryan-2005.yaml` with 29 claims. The quote checker reports 29 quotes, 4 statistical values and 0 problems.

**Text read**
- I read the version of record in full: main text and Experimental Procedures. I also opened PDF pages 3 to 7, 9 and 10 for Figures 2 to 8 and the garbled equations.
- **Supplement missing:** Figures S1 and S2 (simulations of model cells) are not under `paper/`. No result on recorded cells rests on them, so I went on. If you read the stop rule more strictly, supply the supplement. The two claims about it, `figs1-normalization-needed` and `figs2-second-criterion-reduces-false-positives`, are written from the main text and say so.
- The paper links to no code. I read the pvc-2 readme as a description only and opened no data.

**Counts**
- All 29 claims have a quote and a criterion.
- 10 have expected values.
- 4 have statistics. The paper's other support is r values, means and SDs without tests.

**Details left open, with the readings named** (O1 to O10 in the header, the rest in the criteria)

| Detail | Readings |
|---|---|
| Cutoff of the main analysis | 35%, with 60% as a variant |
| Components beyond the cutoff | Left at unit scale, or scaled by the value at the cutoff |
| Timing of random spike trains | Uniform at random (a standard choice) |
| "Significantly correlated" repeats | Pearson p < 0.05, or no exclusion |
| Contrast-response bins | Equal width, or equal count |
| Grating phase | Averaged over phases, or best phase |
| Grating contrast | RMS 0.32, or matched to the measured range |
| Spatial profile | Summed along the preferred orientation, or a cut through the center |
| Phase reference for the Gabor fits | Shared center, or a common point on the axis |
| Mean exponent | Over all fits, or per cell |
| Bandwidth half height | Above baseline, or above zero |
| Tuning curve dot product | Curves as they are, or minimum subtracted |
| 1000 validation frames | Last, first, or all held-out blocks |
| Linear prediction | Plain dot product, or through its contrast-response function |
| Upper bound frames | All frames, or the 1000 |
| Tests in the natural against random comparison | Wilcoxon signed rank, or paired t-test |
| Significance criteria for random stimuli | First criterion only, or both |
| Spatial frequency regression | Natural on random, or the reverse; with or without intercept |

**Missing from the paper that claims needed**
- **Gratings:** no parameters for the drifting gratings.
- **Figure 8 simulations:** no response functions, sigma, spike generator, or shapes of the 30 suppressive subunits.
- **Spatiotemporal check:** no subset, number of frames or test. That outcome will rest on an assumption.
- **Qualitative findings:** no measure for "well approximated", "slightly" or "no clear spatial structure". The thresholds I set are marked as this file's own.

**For the author run:** the paper's random stimuli were made for each cell, matched in contrast, with a flat spectrum. The readme describes natural-phase and random-phase images instead, so the Figure 7 claims may not be testable on pvc-2.
