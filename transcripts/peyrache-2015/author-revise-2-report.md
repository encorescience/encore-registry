# Revision after round 2: `peyrache-2015-03`

**No outcome changed and none is proposed.** The verifier agreed with all 35: 21 reproduced, 8 partially reproduced, 6 not reproduced. The final clean run passed in 32 minutes and `check` gives 0 errors. All 35 conclusions match the notes in the record.

## What I corrected or added
- **Session selection:** `adn-pos-peak-rate` and `supfig2a-unimodality` are now marked as resting on an assumption, so nine claims are.
  - Both would be partially reproduced with all thalamic sessions.
  - For the peak rate, the ratio of means the verifier found missing is 3.92 to 4.11, also out of range.
- **Lab's flags:** the Summary and the introduction to the HD cells now say that the flags decide `fig7e-interneurons-no-difference`. Under (hd-b) it would be reproduced.
- **`fig4d-ole-near-bayesian`:** the conclusion now gives both ways of taking the 25% margin. In ADn it holds for the ratio of medians (1.222) but not for the median ratio (1.307).
- **Other wording and output points:**
  - The conclusions of `fig2f-sws-tenfold-faster`, `fig3a-adn-stronger-than-pos`, `fig5e-adn-predicts-pos`, `fig6a-fast-oscillation` and `fig7e-driven-pos-hd-information`, finding 10 and the README are corrected.
  - The medians of the 160 and 117 cells are now printed and equal the values quoted before.
  - The misleading gap in the `fig5e` table is gone.
- **Critical finding 3 (copied units):** the rating stays, as the verifier agreed. Its cell now shows that no column of the unit table marks the copies.

## New since the review
- **Finding 18, rated critical:** CRCNS:th-1 holds the same three copied units, with identical spike trains. No verifier has seen this finding.
- **Processor rounding:** the re-run gave slightly different values for some speed fits, packet coherence and spike predictions. I updated four conclusions and noted this in the README and Summary; no outcome is affected.

## Not done
- Values the paper gives only in figures are still not compared, because the supplied text lacks them.
- The waveform classes still give 158 interneurons against the paper's 92. This is stated as resting on an assumed wavelet.
- The decoders and fast correlograms were not run with all thalamic sessions, and the Summary says so.
- I added no reader questions, since the verifier found no misreading of the paper.
