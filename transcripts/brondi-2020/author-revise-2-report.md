I've revised the attempt after verification round 2, re-run the entry, and recorded the round. No outcome changed; I'm proposing one change for round 3. The final run passed both notebooks (survey 8 min, SLS analysis 58 min), and `tools/entry.py check` reports 0 errors. Nothing is committed.

**Proposed for round 3**
- **fig3f-x-not-significant**: stays not reproduced (seed sensitive). Under `proposed` I've asked for blocked, `not_runnable`. The verifier asked for a test of the registration on known shifts, and it shows X shifts are not measured at the data's noise level: on a scale where 1 means fully recovered, the median is 0.22 at 0.5 Hz and 0.04 or less at 1 to 5 Hz (0.70 to 0.80 without noise). The one significant result, at 0.5 Hz, comes from that measure, so this claim that X shows no significant effect can't be judged with it.
- **fig3f-reassignment-tracks-y**: no proposal; it stays not reproduced. The same test shows Y shifts of about 1 pixel are recovered at 0.5 and 1 Hz (median 0.77 and 0.66) but poorly at 5 Hz. On the acquisitions where they are recovered, reassigned pixels still do not track Y motion (p 0.50 to 0.91). The notes say that at 5 Hz, and for motion well below a pixel, the registration cannot tell.

**What I added in reply to the report**
- **Point 4 (local neuropil at surrounds 0 and 1):** I added a result on surround 2 or more alone for the three claims it bears on.
  - fig4cd: C holds at surrounds 2 and 3 on every ROI set (0.687/0.809, 0.675/0.760, and 0.696/0.755 pooled), so "reproduced" doesn't depend on the surround 0 and 1 construction.
  - fig4f: the local subtraction still lowers the median correlation, from 0.678 to 0.165 or 0.135.
  - fig3de: the signal-quality gain holds in all 6 readings, and the pixel count (about 22) is outside 10 ± 8, so it stays partial.
- **fig3f method:** the deviation now says the paper's correction was non-rigid. It also says the registration returns the opposite sign to NoRMCorre; flipping the sign changes no p value. With NoRMCorre's sign, X at 0.5 Hz shows the paper's tendency.
- **figs6abc:** the record's "rates differ by less than 0.1%" was wrong. In 5 of 25 groups the rates differ by up to 121%, because 5 acquisitions run at exactly the rate and pixel count of another surround label in their folder. With the median rate per field of view, part C still holds 9 of 9 (p = 0.00086, 0.0012, 0.0013). I recorded this as new finding 12, rated `major`, because the data can't settle which label is right.
- **Text corrections:**
  - the figs6d conclusion
  - the I_MTest 2 sentence: a rate of 0.44 events/s does not exclude a juxtasomal recording; the blocks rest on the missing raster series
  - "7 FOVs from 5 mice"
  - "21 more acquisitions"
  - the p values of each surround step
  - finding 4 (the folder's two readable acquisitions lack a segmentation)
  - finding 8 now names its output cell
  - "three acquisitions"
  - the cell 7 sentence
  - README: 289 folders, 288 readable; run time 58 min
- **Speed-up:** I vectorized the registration (shifts match the old code to within 3e-6 pixel) after the first full run hit the 60-minute cell limit.

**Recorded, not done**
- No finding is rated critical, so there was nothing to review as one. I kept finding 11 at minor; the verifier said minor is defensible.
- The verifier reported no place where the claims file misreads the paper, so I added no questions.
- The 5 suspect surround labels are shown only by rate and pixel count. I didn't check them against the pixel classes.
