Round 3 is recorded for `zhang-2022-01`. One outcome changed and no proposals stand. `python tools/entry.py all entries/zhang-2022` finished with 0 errors, and the revised conclusions match the new outputs. Nothing is committed.

**Changed outcome:** `fig4c-wc-bd-rotates-180` goes from reproduced to **not reproduced**, still marked `assumed: true`. The verifier agreed, narrowly.
- **Reading (a), the difference of preferred directions:** the mean change is 168.6°, just below the accepted 169.2° to 206.8°. The V-test and KS test both hold.
- **Reading (b), the cross-correlogram peaks:** it fails both its V-test (p = 0.16) and the mean (162.2°).
- **Record:** `measured` is now 168.6 instead of 180.4, and `proposed` is removed.

**The outcome depends on the direction of subtraction.** The verifier raised this in round 3, and the paper does not say how the change is signed.
- **Effect:** the analysis counts from lemon to vanilla, clockwise, as the other rotation claims do. Counted the other way, the mean is 191.4°, which would make the claim reproduced.
- **Why I kept the convention:** reversing it for this claim alone, after seeing the result, would be choosing by outcome.
- **What the result means:** the printed mean was not matched. It does not count against a rotation of about 180°, which the V-test under (a) supports.

**Other updates**
- The notebook cell for this claim now also prints the means counted the other way, for each version of (a) on the main 19 cells and for (b).
- The direction of subtraction is now a stated assumption and part of the question to the paper's authors.
- The claim's result text, the notebook summary, the README and the attempt notes match the new outcome.

The record now has 21 reproduced, 9 partially reproduced, 3 not reproduced and 8 blocked, the counts the verifier expected. No other outcome changed.
