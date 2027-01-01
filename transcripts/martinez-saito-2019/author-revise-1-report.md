I've finished the round-1 revision and nothing is committed. After the last edits, `python tools/entry.py all` ran both notebooks without errors, and `check` gives 0 errors. The conclusions match the new numbers.

The outcomes are now 19 reproduced, 5 partially reproduced, 7 not reproduced and 1 blocked, the same as the verifier's on every claim.

## Outcomes that changed
- **`reaction-times-similar`: reproduced to not reproduced.** The criterion defines reaction time as the CHOICE stage, which lasts 3.8, 3.8 and 4.5 s against the paper's 11.2, 11.1 and 11.8 s. The authors' `rt` column matches the paper, but it starts at the lottery screen. I asked a reader about this in `questions/martinez-saito-2019.yaml`.
- **`fig4a-ppc-not-value`: partially reproduced to reproduced.** This follows the letter of the criterion. The buyer-competition half had no effect to retain, and the text says so.

## Added or corrected
- **Clock (B4):** in the three sessions of 30 May 2015, two of them analysed, events drift about 3.5 s early against the images by the end of the run. I corrected this and recorded it as a new `critical` finding. No outcome depends on the correction.
- **Onsets one volume early (B4):** I ran the shift the verifier asked for.
  - The nulls for `fig4a-bc-vs-nc-ppc`, `fig4b-pbv-ppc` and `fig6b-rejected-bid-adjustment` hold.
  - The striatal effects at OUTCOME fall below threshold, and a few voxels appear for `fig4c-mdi-prefrontal`.
  - Visual cortex fits the unshifted times.
- **`fig4c-mdi-prefrontal` (B3):** I ran both missing models. The null stands but is less firm, with a largest T of 3.40 against a threshold of 3.45.
- **Model comparison (B6):** the effect of the approximated evidence is now shown. SPM's own evidence could fall on either side of the paper's range.
- **Text:**
  - The boxcar results are now reported against the paper's "no additional effects" (B5).
  - The compliance miss is put down to a likely misprint in the paper (B2).
  - The simulation result is called fragile (B7).
  - B8, B10, B12 and B13 are now stated in the text.
- **Other outputs:** I added checks of the slider onset and the mean EPI image, and corrected the pooled z-score (B11).

The attempt record now has the round-1 verification for all 32 claims.

## Not done
- **Pulses against volumes:** the logs hold only the first 90 pulses, so they cannot be counted against the volumes.
- **Comparison with SPM12 output:** this needs MATLAB.
- **The paper's own masks:** they are not public, so atlas labels still stand in for them.
- **Readout time (B9):** I kept the assumed -30 ms because the fit cannot settle its size. Results without unwarping are shown, except for some of the parietal models in `fig4a-ppc-not-value`.
