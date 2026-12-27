# Verifier report, round 3: Zhang et al. 2022, Figshare 21647423 v1

The record has 41 outcomes: 22 reproduced, 9 partially reproduced, 2 not reproduced and 8 blocked. One has a `proposed` entry. "Cell n" is the zero-based notebook cell index. I read the printed outputs and did not re-run the notebook. I recomputed the means, V, p and counts within 45° from the angles printed in cell 71.

| Claim | Proposed outcome | Agree | My outcome if different | Reason |
|---|---|---|---|---|
| `fig4c-wc-bd-rotates-180` | not_reproduced | Yes, narrowly; keep `assumed: true` | | With the largest peaks of the boxcar curve (M1), the mean is 168.6°, below the accepted 169.2 to 206.8. Reading (b) fails both its V-test and the mean (cell 71). The result depends on the direction of subtraction, which neither the criterion nor the record names as open. |

## Checks

**The numbers derive from the data.**
- The M1 directions are the peaks of the boxcar-smoothed curves. Those curves are built from the recovered spike counts and dwell samples (cells 5, 62 and 71).
- My recomputation from the printed angles agrees with cell 71:

| Directions | Mean | V | p | Within 45° of 180° |
|---|---|---|---|---|
| Boxcar curve (M1) | 168.6° | 8.34 | 0.0034 | 14/19 |
| Deposited, unsmoothed | 180.4° | 8.52 | 0.003 | 11/19 |
| Cross-correlogram peaks (b) | 162.2° | 3.11 | 0.16 | 11/19 |

- The corrected count of eight deposited changes more than 45° from 180° is right, and so is five for the boxcar curve.

**The criterion is applied as written.**
- Reading (a) names "largest peaks, M1", and M1 takes the peak of the boxcar curve. This matches Methods, "HD polar plot".
- The KS test holds (cell 71), and so does the V-test under (a). The mean is outside tolerance under both readings.
- A partial result also needs the mean within tolerance, so "not reproduced otherwise" applies.

**I see no sign that the choice was made to reach the result.**
- The boxcar curve is the criterion's own measure, and `fig6a` already uses it (cell 90).
- The code's bin centres and the clockwise convention are general settings in the notebook. The proposal goes against the more favourable recorded outcome.

## What the outcome depends on

1. **Direction of subtraction. This is not disclosed, and it decides the outcome.**
   - Cell 62 takes the change from lemon to vanilla, clockwise. Reversing the order or the sense turns 168.6° into 191.4°, which is inside the range and closer to the paper's 188°.
   - The V-test against 180° and the KS test do not change under reversal. Reading (a) with M1 would then meet every condition for "reproduced".
   - With two compartments, "the one clockwise adjacent" (Figure 2 legend) does not fix an order. The paper does not say how ΔPFD is signed.
   - The record says that shifts are counted clockwise, but not that this decides the outcome. I missed this in rounds 1 and 2.
   - I still agree with the proposal. The convention is the one used for the other rotation claims, and head direction sense is supported by the cylinder rotations (cell 11). The BC-BD cross-correlograms give 174.0°, the paper's value (cell 62), though reversal would give 186.0°, also within tolerance there. Reversing it for this claim alone, after seeing the result, would be choosing by outcome.

2. **Bin numbering. This is disclosed.**
   - M1 says "60 bins of 6 degrees". Numbering the bins that way gives 169.3°, just inside.
   - The code's centres are the better choice, because the deposited curves were binned on them. The 6° variant only relabels those bins and does not rebin the headings.
   - The 0.6° miss is therefore smaller than the binning can resolve.

3. **Choice of cells. This is disclosed.** The 21 cells chosen with boxcar scores give 173.0°, which is inside. The main set of 19 is the one used for the other WC-BD claims.

The outcome means that the printed mean was not matched within the set tolerance. It does not count against a rotation of about 180°, which the V-test under (a) supports.

## Changes needed if the outcome is adopted

- Add the direction of subtraction to the deviations, with the 191.4° result, and to the question for the paper's authors.
- Revise "Three results speak for the recorded outcome" in the proposal's reason. The reversed direction is a further result on that side.
- Change `measured` from 180.4 to 168.6. Update the README, the result text in cell 72 and the summary in cell 134.
- The counts would become 21 reproduced, 9 partially reproduced, 3 not reproduced and 8 blocked.

## Claims file

I found no misreading of the paper in this claim. There is one gap: the criterion does not name the order or sign of the difference as open. The accepted range is centred on 188° and not on 180°, so the sign matters.

## Not checked

I could not determine which direction of subtraction, or which curve, the authors used for ΔPFD. The deposited code lines printed in cell 7 show how the stored direction is made, but not how the change between compartments is computed. The line of deposited code that computes ΔPFD, if there is one, or an answer from the authors would settle it.
