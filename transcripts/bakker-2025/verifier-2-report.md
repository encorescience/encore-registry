**Round 2 verifier report: Bakker et al. (2025), DANDI:001210, attempt bakker-2025-02**

**1. Outcomes**

The claims file has 27 claims, and the attempt record has 27 outcomes, one for each claim: 6 reproduced and 21 blocked (15 data_missing, 3 metadata_insufficient, 3 methods_underspecified).

- **The six reproduced claims (fig2-nvc-present-rest, fig2b-hbo-delay-1s, fig2-back-to-baseline-5s, fig2a-gcamp-dip-and-undershoot, fig10-unfiltered-similar, fig4b-hbo-detected-curves):** I agree with all six. Each is marked `assumed: true`, and its deviations name the assumptions: the reconstructed preprocessing, a translation-only coregistration, the form of the correction, the filters, the pathlengths and the mask. The pathlength dependence is now shown for fig2b (cell 25), back-to-baseline (cell 28) and fig4b (cell 37), and is stated where it matters. A pathlength ratio of 10 is reasonable.
  - One assumption is not stated as something the outcomes rest on: that the filters are applied forwards and backwards. The record uses forwards-only filtering as the reason to block the Fig. 8 claims, but runs none of the curve claims under it.
  - My own estimate, not in the notebook: a 4th-order Butterworth applied forwards only delays a signal by about 0.42 s at 1 Hz and about 0.14 s at 3 Hz. That would push the HbO delay of fig2b-hbo-delay-1s from 1.000 s to roughly 1.3 s, outside the 1.25 s limit.
  - So fig2b-hbo-delay-1s rests on the zero-phase assumption as well as on the pathlength assumption, and the record should say so.
- **fig8cd-detection-matches, fig8ef-random-matches, fig8ab-gcamp-more-events (blocked, methods_underspecified):** I agree, and this is the change I suggested in round 1. The firm ground is that the procedure's own chance level for "followed" is 9.91% against the paper's 5.1% (cell 43). The forwards-only explanation is incomplete (see section 2), so it should be presented as one candidate, not as the explanation.
- **The 18 blocked claims (data_missing or metadata_insufficient):** I agree with all of them. Cells 12 and 17 confirm two mice, A1 only, and no atlas, ROI or seed.

**2. Sentences the outputs do not support**

- **Cell 44 and the fig8ef-random-matches notes:** "23.23% (all; 25.8, tolerance 2.58, just outside)". The lower limit is 25.8 − 2.58 = 23.22, so 23.23 is just inside. Across the five seeds the value runs from 23.21 to 23.25, and the expected value is 23.24 (cell 43). The outcome does not change, because the three "followed" values are far outside.
- **Forwards-only filtering "moves the values towards the paper's":** this appears in cell 50, the Summary (cell 53), the README, and the fig8cd-detection-matches notes ("moves them towards the paper's"). It holds for the event ratio and for "followed", but not for every value (cell 49, full resolution):
  - M32 "preceded" goes from 55.8 to 40.3%. The paper's 49.6 is 6.2 points from the first value and 9.3 points from the second.
  - "Chance preceded" goes from 30.14 to 19.43% in M32 and from 25.19 to 16.41% in M34, against the paper's 25.7 and 26.0. In M34 the value falls from 0.8 points away to 9.6 points away.
- **Cell 53:** "The event counts and matches of Figure 8 change little with ... the pathlengths, the hemodynamic correction". In cell 46 the ratio drops from 2.57 to 1.89 with equal pathlengths and to 2.11 without the correction. In cell 40, M34 "followed" rises from 32.4 to 40.8% without the correction. "Little" holds only next to the gap to the paper.
- **Cell 50 and the fig8ab-gcamp-more-events notes:** full resolution and the grid "give the same values ... M34 2.82 and 2.96". These differ by about 5%. "Similar" would be accurate.
- **README:** "The paper analysed 34 mice." Cell 12 and the claims file give 34 mice, of which 15 CaCl and 17 Sham were analysed (32).

Every other number in the Result cells, the Summary, the README and the record's notes matches the printed outputs. I checked every value cited for fig2, fig10, fig4b, fig8 and the diagnostics block in cells 6, 13, 15 and 22 to 49.

**My round-1 reasons in the record:** they are in my words and are accurate. The value changes since round 1 are consistent with the factor of 2.303: 5.26 → 2.285 and 8.77 → 3.807. My problems 4 (camera alignment) and 5 (analysis grid) appear in the record only as "problem 4" and "problem 5" inside the responses; neither is stated in any `reason`. Both were marked as not affecting a conclusion.

**3. Round-1 points**

All nine are resolved:

1. Fig. 8 rebuild: the requested outputs were added and the outcome was changed.
2. log10 in `beer_lambert`: fixed, and the text in cell 7 is corrected.
3. Pathlength sweeps for back-to-baseline and fig4b: added.
4. Camera alignment: the well-aligned-pixel variant was added.
5. Analysis grid: the full-resolution block was added.
6. Random draws without a full window: now skipped.
7. Low power of fig10: a variant with no filter or normalisation was added, and the result says the test is weak.
8. "Reaching the threshold" reading: added.
9. scratch, stimulus and general groups: now printed.

What remains that bears on a conclusion:

- fig2b-hbo-delay-1s (and possibly fig4b-hbo-detected-curves) is not run under the forwards-only filters that the record treats as a live reading of the paper. The outcome should be marked as resting on zero-phase filtering, or the curves should be shown under that variant.
- The forwards-only sentences should be narrowed to the values they actually move. The fig8ef "just outside" should be corrected to "just inside".

**Claims-file readings to report (not corrected):**

- fig4b-hbo-detected-curves: the timing test ("HbO at the GCaMP peak frame above its value 2 s earlier") does not test the paper's "increase of HbO before the GCaMP curve shows a clear divergence from zero". GCaMP has already diverged by its peak (here at −0.60 s, cell 37), so HbO that starts rising after GCaMP would still pass.
- fig10-unfiltered-similar: the correlation threshold has little power, as I noted in round 1. The record now says so.

**4. Critical findings**

None of the six findings is rated `critical`. Findings 1 to 3 are `major`, findings 4 and 5 are `minor`, and finding 6 (about the paper) has no severity.

Finding 2 (the red camera is not coregistered, cell 13: offsets of (−2, −35) and (−4, −42), with residual misalignment in 31 of 36 and 23 of 36 blocks) is the closest to critical. I agree with `major`: the frames are raw, the Methods describe coregistration as a processing step, and the 35- to 42-column offset is plain in the mean images.

A small wording point on finding 4 (the movement mask): "periods of movement are 35 frames or longer" leaves out the final runs of 7 and 10 frames (cell 15). The finding does mention those frames from 9000 on separately.
