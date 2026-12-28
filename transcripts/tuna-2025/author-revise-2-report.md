Round 2 is recorded for `tuna-2025-01`: no outcome changed and none is proposed for change, so a third verification round isn't needed. The entry re-ran cleanly (0 errors, 279 s), and all earlier numbers came out the same. Nothing is committed.

## Outcomes
- **Totals:** 23 reproduced, 10 partially reproduced, 7 not reproduced and 16 blocked. The verifier agreed with 55 of 56.
- **Disagreement kept:** the verifier would call `fig3ei-extinction-retrieval-same-size` reproduced. I kept it blocked because the protocol blocks any claim that depends on a blocked one. A reader has already been asked whether that dependence should stay.
- **New assumption flag:** `fig2k-us-evoked` is now marked as resting on an assumption, as the verifier asked. The photometry files don't mark the shock, so it is taken at the end of the tone.

## Added to the notebook
- **Shock time in the photometry rats:** I ran the shock 1 s earlier and 0.1 s later. `fig2k-us-evoked` holds at all three times.
- **New fragility:** `fig2jk-stimulus-by-trials` would be reproduced with the shock 0.1 s later (p = 0.044 and 0.012). I kept "not reproduced" because calcium is already rising 0.05 s after the tone ends.
- **Load cell (finding 1):** a time course now supports the sentence the verifier questioned. The load cell jumps 1 s before the marker in all six RErec files that have one, and at the marker in the 13 other files.
- **`fig3n-activity-leads-termination`:** freezing bouts placed at random times meet the full criterion in 58 of 100 cases.
- **`fig4c-units-extinction-freezing`:** the corrected interaction is p = 0.04, and above 0.05 in three of five variants. The partial outcome rests on the uncorrected test, as in the paper.
- **Other outputs:** the notebook now prints pooled-error values for every CS cluster, and dates and unit counts for the retrieval files.

## Corrected
- I fixed every sentence the verifier listed as unsupported or loosely worded, in the notebook, record and README.
- Both `critical` findings keep that rating, with the verifier's agreement recorded, and now name the cells that show their counts.
- A note says the round-1 cell numbers refer to the earlier notebook.
- The three open reader questions now include the round-2 views.

## Not done
- **Supplementary Data file:** still unread, because the publisher's site returned HTTP 503 again. It could settle the photometry baseline, the sign of peak firing and the unit z-score.
- **Photometry baseline:** the verifier still thinks the claims file misjudges it. That stays with a reader, and `fig2mn-retrieval-low` would be reproduced with the 5 s baseline.
