I worked through every point in the round-1 report and re-ran the entry with `python tools/entry.py all entries/bakker-2025`. Checks show 0 errors and the notebook passes in 12 minutes with a peak of 7.8 GB. The conclusions, README, summary and attempt record now match the new numbers. Nothing is committed.

**Outcome changes**
- **fig8cd-detection-matches, fig8ef-random-matches and fig8ab-gcamp-more-events** went from `not_reproduced` to `blocked` (`methods_underspecified`, the analysis was run). The verifier had called this a defensible alternative. Two results back it:
  - **Chance level:** our procedure gives a chance level for "followed" of 9.91%, about twice the paper's 5.1%, so the procedures differ. The protocol blocks a claim in that case.
  - **Filter design:** in a 64 x 128 pixel block at the centre of each brain, three things barely moved the values: full resolution against every second pixel, and Butterworth order 2, 4 or 8 run forwards and backwards. Running the filter forwards only moved them a long way towards the paper's: the GCaMP:HbO ratio went from 3.72 to 5.41 (M32) and from 2.82 to 8.26 (M34). The "followed" chance level went from 8.2% to 3.6% and from 9.3% to 2.0%. The paper does not say how its filters were applied.
- **Other outcomes:** the six reproduced and 18 blocked claims are unchanged.

**Fixes and added outputs**
- **Problem 2 (units):** HbO and HbR now use base-10 absorbance, as Prahl's coefficients require. All µM values are 2.3 times smaller (M32 HbO change +2.29 µM, HbR -0.93 µM). I removed the incorrect sentence saying the values were consistent with the units. Signs and delays are unchanged.
- **Problem 3 (pathlengths):**
  - **fig2-back-to-baseline-5s:** stays below 0.25 at every pathlength ratio from 1 to 20; the largest value is 0.204.
  - **fig4b-hbo-detected-curves:** passes at ratios 2 to 20. At ratio 1, keeping the same HbO events, M32's HbO does not rise towards the GCaMP peak. With HbO events detected on the equal-pathlength HbO, all three conditions hold. The notes now say this outcome rests on the pathlength assumption.
- **Problems 4, 5 and 8 (variants for Figure 8):** I added onset counts and matches for:
  - GCaMP without the hemodynamic correction;
  - only the pixels where the two cameras align to within 2 pixels;
  - the full-resolution block;
  - the "reaching the detection threshold" reading.

  None brings the values within tolerance.
- **Problem 6:** random onsets without a full 2 s window are now skipped. Random "followed" is now 9.92% and "preceded" 23.23%.
- **Problem 7:** I added a fig10 variant with no filtering or slow normalisation. It still passes, with correlations of 0.970 or more. The notes say the test has little power.
- **Problem 9:** the data check now prints the scratch, stimulus and general groups. They hold only empty groups and device, subject and imaging-plane metadata.
- **Memory:** peak memory briefly reached 12.7 GB, above the protocol's 12 GB limit. I fixed that in the matching helpers without changing any output.
- **Record:**
  - **Round-1 verification:** recorded under `verifications`, with the verifier's reasons and my response for each of the 27 claims.
  - **Finding 6 (`methods_unavailable`):** now also asks the authors whether the filters were run forwards only.
  - **Question for a reader:** the Figure 8 "reaching the detection threshold" reading is added to `questions/bakker-2025.yaml`.

**Not done**
- **One-mouse descriptions:** I added no single-mouse hemisphere comparison and no seed-free connectivity summary. As the verifier noted, neither can decide its claim.
- **Affine registration:** not implemented. The well-aligned-pixel variant addresses the same question.
- **Whole-brain forward-only run:** the forward-only filter was run only in the central block, as a diagnostic. It decides no outcome.
