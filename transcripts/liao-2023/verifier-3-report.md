**Verifier report, round 3: liao-2023-02 (DANDI:000540, version 0.230515.0530)**

The attempt record has proposed outcomes on two claims, `fig2d-yaw-lag-difference` and `fig5b-neck-phase-shifts`. No other claim carries one. Cell indices are 0-based in the re-executed notebook.

| Claim id | Recorded outcome | Proposed outcome | Agree | My outcome if different | Reason |
|---|---|---|---|---|---|
| fig2d-yaw-lag-difference | partially_reproduced (assumed) | not_reproduced | Yes | — | See section 1. |
| fig5b-neck-phase-shifts | not_reproduced (assumed) | partially_reproduced | Yes | — | See section 2. |

## 1. fig2d-yaw-lag-difference (cells 33 and 36)

**The numbers come from the data.** Cell 36 computes the foraging-minus-rearing lag from the across-rat averages built in cell 31. Its corrected averages use the per-rat random-time curves from cell 33. The printed values match the record's reason:
- Uncorrected: −1.58, +0.81 and −0.39 ms under the sign-at-onset split; −2.83, −12.56 and −7.70 ms under the slow-component split.
- Corrected: +14.44 ms CW and +0.60 ms CCW, with CCW ranging from −12.53 to +3.73 ms over five seeds.
- In cycles: +0.046 cycle CW. The longer rearing period alone accounts for +10.1 ms of the +14.4 ms.
- No peak is within a quarter cycle of onset under either split (`within_quarter` is False in rows 18 to 23).

**The criterion as applied.** The criterion has three readings (CW, CCW, mean) and two direction splits. The random-time correction is not one of them, so the earlier partial outcome rested on a reading the criterion does not include. The proposal drops it, which is right.

Strictly, one uncorrected value meets the letter of the partial clause: +0.81 ms (CCW, sign-at-onset split) is a positive difference outside tolerance. I do not count it:
- Cell 33 shows that this split puts the peak at lag 0.0 ms around random times under all five seeds, whatever the breathing does. The lags it gives are set by the split, not by timing relative to breathing.
- +0.81 ms is under half the 2 ms sample spacing and comes from parabolic interpolation.

The record's reason states this, so I agree with not reproduced.

**A possible misreading in the claims file, to report, not correct.** The paper says "the time-lag is 11 ms greater for foraging than rearing". The claims file reads this as a signed difference, where foraging's peak is later. Every peak lies before onset, so "time-lag" may instead mean distance before onset. Under that reading the uncorrected slow-component split gives foraging further from onset than rearing by +2.8 ms (CW), +12.6 ms (CCW) and +7.7 ms (mean) (cell 36, rows 18 to 20). That would meet the partial clause. The reproduced clause would still fail, because no peak lies within a quarter cycle. A reader should settle which sense of "lag" the paper means.

## 2. fig5b-neck-phase-shifts (cells 56 and 59)

**The numbers come from the data.** Cell 56 computes the coherence phases from the C(b) onset-train coherence. Cell 59 takes the shifts from those phases. I rechecked them from the printed phases:

| Muscle | Foraging (π) | Rearing (π) | Shift (π) |
|---|---|---|---|
| SM | −0.990 | −0.013 | 0.977 |
| CM | −1.000 | 0.033 | 0.967 (after wrapping) |
| CT | 0.190 | −0.264 | 0.454 |

All three agree with the printed values (0.978, 0.967, 0.455) to rounding. In foraging, CT (0.190 π) is within 0.25 π of SP (0.293 π) and BC (0.205 π).

**The choice of reading.** C(b) is one of the claims file's own readings (opening comment C). Cell 56 runs it for every muscle, not only where it helps. The claim's criterion says "under one reading of P and C … partially reproduced when three or four shifts are". Reading (a) of P with C(b) gives three shifts within tolerance (SM, CM, CT), so the partial clause is met as written.

**Caveats.**
- The result is narrow. CT clears its lower bound of 0.45 π by 0.005 π, and under C(a) it misses (0.448 π).
- Only one of the six P×C combinations reaches three shifts.
- The criterion's "under one reading" conflicts with opening comment C ("the outcome is the one both give"). A reader should still resolve that conflict.
