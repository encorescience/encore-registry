The verifier agreed with all 20 outcomes in round 2, so no outcome changed and nothing is proposed for round 3. I fixed every sentence it said the numbers do not support and added the outputs it asked for. The entry re-ran cleanly (`entry.py all` passed in 720 s, `check` reports 0 errors), every number in the record is the same as before, and nothing is committed.

**Text corrected (notebook, README, record)**
- **Figure 2D-F result:** body pitch corrected p is now 0.28, not the round-1 value of 0.32.
- **Controller fit result:** removed "near those of Beatus et al. (2015)", since no Beatus values are printed.
- **Back-to-front wing pitch check:** removed the circular "The data support O2's reading". It now says:
  - the peak wing pitch outcomes depend on reading peak pitch as the maximum (O2, which the claims file fixes);
  - the data cannot show which reading is right;
  - under the other reading, i2 activation increases wing pitch (+2.28, corrected p 0.00095).
  The notes for fig2abc and fig2def now say the same about their wing pitch parts.
- **Figure 4 result:** the 4.30 ratio holds with the Methods' ellipse wing area. With the code's wing area the ratio is 3.94, but the b3 pattern fails there.
- **Summary and README:** now list all four outcomes marked `assumed` (fig3s2, fig4kp, fig2ghi, fig2s1), not two. They also note that the wing pitch outcomes rest on O2.
- **README:** the fig2s1 row no longer says "i1 only". It says "866 files of 797 distinct recordings", and the notebook header says the same.
- **fig2s1 notes:** record the verifier's caveat. The outcome holds only if the two stroke amplitude readings (O1) count among the criterion's readings. Otherwise the result would be not reproduced.

**Outputs added, and findings corrected to match**
- **Finding 1, duplicate recordings:** cell 5 now compares every matched pair in full. All 69 of 69 have the same time base and all nine angle series. It prints the pairs by kind: 47 CsChrimson control with i2 activation, 21 i1 with i2 inhibition, 1 i2 with b3. The statement now lists all three kinds and points to finding 2 for the 47.
- **Optogenetic metadata:** cell 7 now prints the stimulus site location, which is "TBD" in every file.
- **No perturbation marker:** cell 10 now prints the group of each CsChrimson experiment. The finding said free flight shows a 2 to 9° median roll excursion; it now notes the exception, i1 activation experiment 16082019/Expr_45, at 20.9°.
- **Labels:** cell 13 now prints the strain strings and the experiment numbers with their dates. The finding no longer says Expr_97 is "between Expr_99 and Expr_100". It now says that its 2014 date sits among experiments numbered next to it that are dated March 2024, so the year is likely wrong.

**Critical findings:** the verifier agreed that both should be critical, and both are kept. Its reasons and my responses are under the round-2 `findings` in `attempts/ludlow-2026-01.yaml`, with all 20 claim results.

**Not done, and why**
- **No question added for a reader.** The verifier reported no misreading of the claims file. The open wing pitch question is about the files' undocumented stroke convention, which is already a finding.
- **The fig3s2 and fig4kp caveats need no new work.** The verifier accepted those assumptions as stated, and the notes already say what each outcome rests on.
- **Two items the verifier raised still cannot be tested:** the 40 to 50 ms window, and the wing pitch convention itself. The files do not hold the data for either.
- **The three corrected non-critical findings have no `response` field in the record.** The record only has that field for the critical-finding review, so those three fixes are listed in this report only.
