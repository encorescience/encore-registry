## Verifier report, round 3: brondi-2020-01

I took the proposals from the attempt record (`brondi-2020-01.yaml`). Only one claim has a `proposed` key: **fig3f-x-not-significant**. Its current outcome is not reproduced, with `assumed` and `seed_sensitive` set, and the proposal is to change it to blocked, `not_runnable`. The analysis behind it is in cell 33 of `sls_pixel_analysis.ipynb` (the registration check), the conclusion is in cell 34, and the code is `sls.synthetic_shift_test` and `sls.rigid_shifts`.

| Claim | Proposed outcome | Agree | My outcome if different | Reason |
|---|---|---|---|---|
| fig3f-x-not-significant | blocked (not_runnable) | Yes | — | See below. |

**Reason.**

1. **The numbers come from the data.** `synthetic_shift_test` takes each acquisition's own patch movie and moves its mean frame by known shifts. It then adds that movie's own residuals back in shuffled order, so the image, patch size and noise are the acquisition's. Cell 33 prints the result for all 71 acquisitions at each rate:
   - Without noise, X shifts are recovered: median r_x is 0.80, 0.72, 0.70 and 0.72 at 0.5, 1, 2 and 5 Hz.
   - With the data's noise and shifts of SD 1 pixel, median r_x falls to 0.22, 0.042, 0.002 and 0.001. The slope falls to 0.40, 0.09, 0.004 and 0.002. Only 27, 8, 5 and 2 of the 71 acquisitions reach r_x ≥ 0.5.
   - Y is measured on the same patches by the same code. With noise it is recovered at 0.5 and 1 Hz (median r_y 0.77 and 0.66). So the code does work, and the failure is specific to X.
   - These numbers match the reason given in the proposal.

2. **The choice was not made to get this result.** I asked for this check in round 2. It is run the same way on both axes, and the author kept the unfavourable not-reproduced outcome for the Y claim, where the same check supports it. The X result rests on the noise of the data itself, not on a tuned parameter.

3. **The criterion cannot be applied as written.** The criterion (claims file) is a claim of absence: no significant paired t test (p < 0.05) at any of the four rates, using control (a). At 1, 2 and 5 Hz the measured X shift is essentially unrelated to true X motion (median r ≤ 0.04). So "not significant" there says nothing about the paper's claim. The one significant rate, 0.5 Hz (p = 0.041; 0.0039 to 0.087 across the five seeds, cell 34), is where X is only weakly recovered (27 of 71 acquisitions). Neither the current not reproduced nor a reproduced outcome can be supported with this measure, so blocked is the right outcome.

**Remarks.** None of these changes the outcome.

- **The first half of the reason is overstated.** "NoRMCorre is not run" is a choice: `sls.py` notes a Python port exists (CaImAn, distributed through conda). The block really rests on the check with known shifts, which uses the patch's own noise. It shows the limit is in the patch data at this noise, not just in the reimplementation. No output shows NoRMCorre itself would do better.
- **One subset test is missing.** Cell 33 restricts the test to acquisitions where *Y* shifts are recovered. At 0.5 Hz that subset gives X p = 0.02, but the subset is chosen by the wrong axis. The direct analogue would restrict to acquisitions where X is recovered (r_x ≥ 0.5). That is only possible at 0.5 Hz (27 acquisitions); at 1 to 5 Hz the 8, 5 and 2 acquisitions are too few. So the four-rate criterion still cannot be judged, and the block stands.
- **The claims file reads the paper correctly here.** Figure 3F left gives p = 0.08, 0.18, 0.06 and 0.32 with n = 13, and the paper's text matches the claim statement. I found no misreading.
