Round 3 is recorded for `chandak-2023-01`: one outcome changed and no proposals remain open. The entry's checks give 0 errors, and the notebook re-ran in 681 s with conclusions that match its numbers. Nothing is committed.

**Changed:** `supp6-manifolds-in-behaving-locusts` goes from partially reproduced to **not reproduced**, as the verifier agreed. It still rests on an assumption, because the paper gives no measure of overlap. With the 1 s baseline the Methods state, neither part of the criterion holds:
- **Variances:** three of the four are within tolerance. The first is 24.19%, narrowly under its lower limit of 24.84.
- **Overlap:** the separation between the two odorant groups grows after training in the ON period (-5.08 to +9.23 degrees). It falls in the OFF period (-3.02 to -11.79 degrees), and the criterion needs both.

**Totals:** 23 reproduced, 9 partially reproduced, 4 not reproduced and 1 blocked. No other outcome changed, and the findings and the first two verification rounds are as they were.

**Updated to match:**
- **Attempt record:** `measured` now holds the values from the Methods' baseline. The notes and deviations are rewritten, `proposed` is removed, and round 3 is added with the verifier's reason and my response.
- **Notebook and README:** the notebook's header, conclusion and summary, and the README, give the new outcome.

The verifier's reservations are kept in the text:
- The authors' script gives all four printed variances exactly, so the published figure was very probably made with its settings.
- "Not reproduced" does not mean the figure cannot be made from the deposit.
- Applying the Methods' three-point smoothing before the PCA was not run, and the record and notebook say so.
