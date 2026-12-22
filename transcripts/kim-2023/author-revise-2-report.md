The verifier agreed with all 15 outcomes and with both critical findings, so nothing changed in the outcomes: 9 reproduced, 3 partially reproduced, 3 not reproduced. Nothing is proposed for a third round. I re-ran the entry with `python tools/entry.py all entries/kim-2023` after the last edit: it passed in 28 minutes using 7.4 GB of memory, every number came out the same, and `check` reports 0 errors.

**Statements corrected to match the printed numbers**
- **fig2-60-fold background reason:** the record called the 0 to 0.7 region of the footprint "the flat floor". It now says it is the inside of the footprint without the edge, and that in two 833 kHz controls it takes in a bright centre. It also says the 0.33 to 0.7 ring, which leaves out both the centre and the edge, gives 43.0 and the same outcome. The assumption stays, with this better reason, and the ring range now reads 206 to 262. I fixed this in the record, the notebook and the helper's docstrings.
- **fig2-180-cancellation:** no longer says the outcome "does not rest on" the background. It now says it holds for every region tested, and that a region between 0 to 0.9 and 0 to 1.0 could bring it within tolerance.
- **1 Hz control choices:** the new count shows two of the ten 3-of-5 choices fail both 1 Hz readings, not the one the verifier reported. One of them prints as 1.80 but is just below 1.8 before rounding. This changes no outcome, because the 833 kHz value already fails.
- **fig2-facilitation-plateau:** now gives the 0 to 0.9 result at 833 kHz (level 3.08, rise end 111.1 degrees).
- **fig3-1hz-co-equals-cross:** "about twice" is replaced by the day means for each group, which run from about 1 to 3.3 times.
- **fig4a-single-pulse-follows-field:** now says that reading (b) is partly circular under the base1 assumption.
- **Summary:** the two angle models agree within 6 degrees only for ROIs 0 to 26 and differ by 7 to 18 degrees nearer the apex. The notebook now prints this.
- **Smaller fixes:** the README now says about 63 GB. The 3-frame Figure 5 value (9.0%) is now said to sit on the tolerance bound.

**Finding cells and findings**
- The cells for three non-critical findings now print what their findings state:
  - all 24 descriptions in 000632 say "triangular";
  - the 000634 description of 220 frames;
  - the two stitch sizes (22323 and 29696 pixels).
- While adding the last of these I found that frame 0 is not dark in `ground2204-13` (223 against 221), so finding 8 now says frame 0 is dark in 9 of the 10 files.
- Finding 2 now says the day's dishes are numbered 01 to 12 with 04 missing.

**Added**
- The round-2 entry under `verifications`, with all 15 claim results and the verifier's review of critical findings 1 and 2. Both stay critical. Neither has `versions` or `fixed_in`, because each dandiset has only the one published version that was read.
- A question in `questions/kim-2023.yaml`. The verifier found no misreading of the paper, but the claims file contradicts itself on Figure 5, and both Figure 5 outcomes depend on that wording:
  - the base criterion still says "Cell 2 (left and right poles)";
  - the apex criterion still says "Cell 1, top and bottom poles";
  - the header and `checks` still say the inset was not read.

**Not done**
- I did not change the claims file. That is for a reader to answer.
- Which 000634 files hold which Figure 5 location is still open, and stays a question for the paper's authors.
- I did not test a background region between 0.9 and 1.0 of the footprint radius. The report did not ask for one, and the conclusions now state the gap.

Nothing is committed.
