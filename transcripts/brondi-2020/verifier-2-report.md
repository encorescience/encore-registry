**Verifier report, round 2: brondi-2020-01**

**1. Outcomes**

The claims file has 37 claims, and the attempt record has 37 outcomes: 28 blocked, 4 not reproduced, 3 reproduced, 2 partially reproduced.

- **Blocked (28):** I agree with all 28 blocks. The new outputs back them: `movie_doc` holds 7 raster movies and 2 SLS movies (survey cell 19), the per-cell pixel counts are printed (cell 20), the .abf channels are listed (cell 21), and the raster example's largest shift is 0.70 µm (cell 22). One reasoning step is weak (see 2c), but the outcomes stand because the raster series are absent.
- **figs6abc-rate-vs-cells-surround, partially reproduced:** I agree. Part C holds 9/9 at p = 0.0012, 0.0016 and 0.0013 (survey cell 25).
- **figs6d-expression-level, not reproduced, assumed:** I agree (survey cells 29 and 30). The assumptions are stated and reasonable: which FOVs, `reference_image` as the FOV fluorescence, and the rate pairing.
- **fig3b-large-artifacts-discarded, not reproduced:** I agree. Awake is 1/28 under both readings at thresholds 0.2 to 0.4; anesthetized is 21/260 under (a) and 13/260 under (b) (sls cells 9 and 10).
- **fig3de-pixel-reassignment, partially reproduced:** I agree. The SNR rise holds in 6 of 6 readings of S. Count reading (b) is 15.4 (global) and 15.3 (weighted), but 22.5 (local) (sls cell 24). The local count is high because of the acquisition set (surround ≥2 only) rather than the strategy, and the record says so.
- **fig3f-reassignment-tracks-y, not reproduced, assumed:** I agree with the label only with a strong reservation. The reimplemented registration reaches its ±3 px bound in 36, 53, 64 and 70 of the 71 acquisitions at the four rates (sls cell 28). Its Y-shift SD is 0.22 px at 0.5 Hz. No output shows that `rigid_shifts` recovers a known shift on a patch of this size and noise. So the null result may come from the measurement, not the data. The paper used *non-rigid* NoRMCorre ("non-rigid motion correction computed with NoRMCorre", Results). The deviation names only "NoRMCorre's rigid step" and should say that the paper's method was non-rigid. The assumption about the window-mean shift is stated and reasonable.
- **fig3f-x-not-significant, not reproduced, assumed, seed sensitive:** I agree under the criterion. With control (a) and the claim's seed, p = 0.041 at 0.5 Hz; over the five seeds it ranges from 0.0039 to 0.087 (cells 28 and 29). The registration reservation above applies here too.
- **fig4cd-neuropil-pc1-correlation, reproduced, assumed:** I agree, but it is fragile. The same-ROI assumption is stated and follows from the legend's n = 172 ROIs at every surround. C at surround 0 is 0.507 against the 0.5 bound (cell 18). It fails pooled (0.463) and in anesthetized ROIs pooled (0.493). Point 4 (below) bears on it directly.
- **fig4f-neuropil-reduces-correlation, reproduced:** I agree (cell 21).
- **methods-pc1-variance, reproduced:** I agree. The four values are 15.8, 13.0, 34.5 and 62.8%, all within tolerance (cell 14).

**2. Sentences the numbers do not support**

a. Survey cell 31 (figs6d Result) has three errors:
   - "Under neither reading do low-expressing FOVs have fewer cells": reading (i) gives 61.0 against 66.3, and cell 29 prints `fewer cells in low (claim) True`.
   - "The printed direction flags show it: under both readings low-expressing FOVs do not have fewer cells": the flag is True for reading (i).
   - "without the 0.30 um mice, the low group still does not have fewer cells (… 52.4 against 66.6 …)": 52.4 is lower than 66.6.
   
   The record admits only the first and leaves the cell uncorrected.

b. Record, figs6abc notes:
   - "falls at every step (p from 0.0018 to 0.0039)": the consecutive steps give 0.0012, 0.0029 and 0.0039; 0.0018 is S1 vs S3 (cell 25).
   - "differ by less than 0.1%" (deviations): no output shows this.

c. Survey cell 23, the record's fig5h notes and the README: "I_MTest 2 … shows no spike train (at most 0.44 transients per second). None is a juxtasomal recording." In `s0-puff7-438`, I_MTest 2 spans −10 to 7.44 mV, against about ±0.2 in the other 18 files, at 0.44 events/s (cell 21). The paper's juxtasomal firing rate is 0.29 ± 0.13 Hz, so this rate does not exclude a juxtasomal recording. The blocks still hold, because the raster series at 10 and 30 Hz are absent.

d. Record, figs2 notes ("raster movies for 5 FOVs only") and the figs6d deviation ("t-series … for 5 FOVs only") contradict cell 19 and the fig2e notes, which give 7 FOVs. The 7 FOVs come from 5 mice.

e. Finding 4: "the folder's other acquisition has no segmentation". m11 has two readable acquisitions (survey cell 4), and both lack a segmentation (256 of 260 anesthetized, sls cell 6).

f. Record, methods-pc1-variance: "24 more acquisitions". No output shows this; awake went from 7 to 28 acquisitions, which is 21.

g. Smaller mismatches:
   - fig3f-x notes and sls cell 30: "reassigned pixels lower, not higher" and "the paper's tendency … is not seen" depend on the shift sign. `rigid_shifts` returns content displacement, while NoRMCorre returns the correcting shift, which is likely the opposite sign. With the sign flipped, X at 0.5 Hz is reassigned *higher*, matching the paper's tendency. The p value and both outcomes are unchanged.
   - sls cell 23 says the 1 s step was run on "four acquisitions"; cell 25 shows three.
   - sls cell 7, "With fewer ROIs on the trajectory than in the segmentation…", contradicts cell 6, which shows 0 of 284.
   - The README gives the run time as "About 57 minutes"; cell 32 prints 61.7 min.
   - The README says the dataset "holds 289 … SLS acquisitions"; one of them is a stub, so 288 are readable.

h. All the other Result and Summary sentences, the record's notes and the README match the printed outputs.

**Round-1 reasons in the record:** the `reason` fields restate my round-1 points faithfully. However, point 4 is filed only under methods-pc1-variance. In my report it also bore on fig4cd C at surrounds 0 and 1, on fig4f local and on the fig3de pool.

**3. Round-1 points**

Resolved:
- 1: fig3f tested.
- 2: all six readings of S run.
- 3: same-ROI run done.
- 5: 36 of 37 segmentations read; all 28 awake acquisitions have one.
- 6: fields printed.
- 7: µm² variant run.
- 9: reference patch excluded.
- 10: 1 s step gives identical counts.
- C1 to C7.
- 8: resolved in the outputs (flags added), but the conclusion text is still wrong (2a).

Remaining points that bear on a conclusion:
- **Point 4 (fig4cd, partly fig4f):** local neuropil at surrounds 0 and 1 is still built from other cells' path segments. fig4cd's reproduced outcome depends on C at surround 0 (0.507). The Methods allow local neuropil only for surround > 1.
- **fig3f, both claims (new):** the registration is not validated, it hits its bound in up to 70 of 71 acquisitions, it is rigid where the paper used non-rigid, and the sign convention is unstated. A synthetic-shift test of `rigid_shifts` at the patch's size and SNR is needed before "not reproduced" can be read as a property of the data.
- **figs6d:** the conclusion text is uncorrected (2a). The outcome is unaffected.

**4. Critical findings**

No finding is rated `critical`, and I would not rate any of them critical.

- Finding 8 (metadata_insufficient, segmentation fields and .abf channels undescribed) names no notebook or output cell.
- Finding 11: in m16, `numero_puntos` holds plausible-looking outline-point counts (means 57.4 and 46.3, survey cell 14), not pixel counts. Since the field is undescribed and `rois_inside` reveals the difference, `minor` is defensible. I would accept `major`, because a user would not notice.
- Finding 6 (the .xml time stamps are not the line times) is evident from the line period in the same file, so `minor` is right.
