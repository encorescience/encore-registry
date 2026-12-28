Round 2 is done: no outcome changed, and nothing is under `proposed`. The verifier agreed with all 44 outcomes: 11 reproduced, 10 partially reproduced, 15 not reproduced and 8 blocked. The entry re-ran cleanly in 453 s, every tested outcome in the record matches the notebook, and the entry's checks give 0 errors.

**Corrected from the report**
- **Assumption flag:** `fig4-full-charge-within-3us` is now marked `assumed: true`, with the assumption stated.
- **Outcomes that hang on one choice:** the table now has 27 rows, including the five the verifier named. I completed it from the notebook's own printed tables.
- **`figs1-noisier-than-fluovolt`:** the noise SD alone is now judged as a reading of its own. Only 4 of 8 readings agree with the outcome, and the notebook says so.
- **`figs1-effects-same-as-fluovolt`:** this is now run under every reading.
- **Wording:** I corrected all nine sentences the report listed. For example, the README and the Figure 6C conclusion now say how few readings pass (1 of 4 for 6B, 3 of 24 for 6C).

**Added**
- **Reference region:** there is now a check that isn't circular. A region chosen on half of the recordings and read in the others does not react to the pulse in 001273 (-0.2 ± 0.5%), and neither does the whole background (+0.1 ± 0.5%). In the ten pulse recordings of 001274 the background rises slightly (+1.3 ± 0.5%), which is reported.
- **Neuron images:** the images behind the mislabelled-session finding are now shown.

**Changes beyond the report**
- **Finding 2 (critical), 5_1 part withdrawn:** the images show the first 5_1 session is most likely the same cell, moved by 8 pixels; my earlier search only allowed 2. I put the session back under its file's label. This moves `ap-amplitude-duration` slightly (10.0 to 9.9%, 20.3 to 20.5 ms). The 13_1 and 14_1 part stands.
- **New finding 30 (major):** seven 20-kHz sessions of neuron 12_4 in 001035 show no cell. I kept them in the analysis; leaving them out changes no outcome. No verifier has reviewed this finding.

**Not done**
- **Reader questions:** none were added, because the verifier found no misreading that changes an outcome.
- **Still open:** the files cannot settle the delivered field, whether the camera's level should be subtracted, or which cells are C7 and C8.
