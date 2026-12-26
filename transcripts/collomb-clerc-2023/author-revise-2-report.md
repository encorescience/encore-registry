No outcome changed and none is proposed for change. The round-2 verifier agreed with all 27: 4 reproduced, 2 partially reproduced, 2 not reproduced and 19 blocked. The entry re-ran from a clean environment with 0 errors (notebook 173 s), and I checked the revised conclusions against the new outputs. Nothing was committed.

**Corrected**
- **Summary, joint shuffles:** the sentence that only the Qp association is significant is now limited to losses counted as +1. With signed losses, the Qp-minus-Qr difference is also significant, in the direction opposite to the paper's (pc 0.0040 to 0.0055).
- **`fig2c-qp-after-cue`:**
  - The text no longer says that slow change over the session causes the effect before the cue. It says the covariates account for most of that estimate and that trial number alone halves it.
  - "Not a response evoked by the cue" is now "not shown to be a response to the cue".
- **README:**
  - It now says that the Qp and Qr associations, not their difference, are present before the cue.
  - It also reports that Qp exceeds Qr with the covariates, which favours the paper.
  - The runtime and a missing comma are fixed.
- **Round-1 record:** the verifier's dropped points are restored for `fig1d-slower-punishment`, `fig1h-ql-better-than-random` and `fig2c-qp-after-cue`.

**Added**
- **Combined check:** covariates plus joint shuffles now runs in all four readings, not only the main one. No cluster overlapping the paper's windows is significant in any of them.
- **Estimates without patients 1, 3 and 6:** Qp is 0.073 in the window and 0.094 before the cue, and Qr is 0.055 and 0.060. The effect before the cue therefore does not come from their nearly degenerate fits.
- **`fig2ab-expected-value-lfo`:** the text now reports the negative cluster from 0.28 to 0.98 s (pc 0.021 to 0.022). The claim stays blocked.
- **Finding 2:** its cell now prints the column names, which show that only 4 to 12 Hz power is deposited.
- **Round 2:** it is recorded claim by claim in the attempt record.

**Not done**
- **Critical findings:** no `findings` block for this round, because no finding is rated `critical` and the verifier would raise none.
- **Reader questions:** none added. The verifier found no misreading that changes an outcome, and a reader has already answered the question about median reaction times.
- **Still open:** the three fig2c outcomes depend on details only the paper's authors can give: the sign of losses, the scope of the z-score and the units of LFO. The record asks them.
