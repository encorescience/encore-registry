The round 1 revision of `pressler-2025-01` is finished, and one outcome changed: Figure 4F went from reproduced to **partially reproduced**. Of 62 claims, 23 are now reproduced, 6 partially reproduced, 1 not reproduced and 32 blocked. The entry re-ran cleanly in 85 s and the final check gave 0 errors. Nothing is committed.

## Changed outcome
**`fig4f-ccpa-prefers-landd`:** the verifier agreed with all my round 1 outcomes, but noted that I had set the event threshold without measuring granule cell noise.
- **New threshold:** granule cell noise is 1.20 times that of the calibration cells, so the same rule now gives 0.30 mV instead of 0.25 mV.
- **Effect:** the four cells the criterion selects now give p = 0.053. The fall is still larger for LANDD EPSPs in all four.
- **Worth a look in round 2:** this outcome depends on the threshold. The Figure 4d cells taken alone would give 0.25 mV, where the claim passes. The five cells filed under Figure 4f also pass at 0.30 mV (p = 0.039). I kept one threshold for all cells and the criterion's own selection, and the record says so.

The other claims that use the threshold keep their outcomes. For Figure 4D, all sweeps and the last half are now both within tolerance.

## Corrected
- **Calcium current leak (2D):** the true scale is 7.0 in four cells and 14.0 in two; the verifier's 7.8 was an average of two groups. The outcome is unchanged.
- **Slope measure:** I fixed the error for traces that start above 5% of the peak. Results barely move.
- **Figure 7C text:** "10 or more sweeps" was wrong; the computed gap is 9 to 11.
- **Wording:**
  - 1E/1F (APV) no longer implies the slope is shown to be unaffected.
  - 5E now says its EPSPs are not LANDD by the paper's own rule.
  - 7C notes the bias in reading (b).

## Added
- **Outputs the verifier asked for:**
  - granule cell noise, with example detections
  - last-half probabilities for 5C and 5E
  - overlaid traces for 3C and 5E
  - array lengths for all 43 command-potential files, which leave no room for a hidden recording
  - a table of injected current steps
- **Found along the way:**
  - Without the one spiking cell, two readings of the 1C peak fall within tolerance. I kept all 11 cells, as in the paper.
  - The 1A match rests on the 10 ms baseline.
  - Some Figure 5E sweeps have an undocumented second stimulus 400 ms after the first.

## Not done
- **No question for a reader:** the verifier found no misreading of the claims file.
- **No review of critical findings:** none is rated critical, and that review belongs to round 2.
- **Visual check of events:** it still can't be repeated, so the threshold remains an assumption and a question for the paper's authors.
