I've finished the round-2 revision. No outcome changed, the entry re-ran cleanly with the same numbers, and `python tools/entry.py all entries/gow-2017` passes with 0 errors.

**Outcomes**
- **rct-model3-age-gender:** I agree with the verifier, but round 2 can't change an outcome, so it stays "reproduced". I marked it `assumed: true`, added a deviation naming the two readings it rests on, and wrote `proposed: partially_reproduced` with the reason for round 3 to review. New notebook output supports the change:
  - With age continuous, which matches Table 3's 4 degrees of freedom, none of the 32 readings gives the difference within tolerance.
  - The tolerance window covers 3.6% of the range of differences, so about two of 64 readings would fall in it by chance. Two do.
- **retention-6-months:** now marked `assumed: true`. The deviation says the 28 rests on the table's rows, or on S0610 being S0611; counted by records, usual care has 27.

**Outputs added (on request)**
- **S0618 dual-task files:** the hashes are now printed, and V1 and V2 are identical. Finding 1's statement is now supported.
- **Footswitch run durations:** now printed by the values on either side of each run. They showed that my earlier text was wrong: the runs between heel and toe have a median of 0.147 s and a 95th percentile of 0.393 s, not "up to about 0.15 s". The 0.2 s threshold still holds for the runs the rule uses, those after a toe value: 17,981 under 0.1 s, 176 between 0.1 and 0.3 s, and 107,457 at 0.3 s or more. In 156 of 200 records, -32767 also codes "heel and toe both down" in at least half the strides. I corrected the 11 copies of the deviation, finding 3, the summary and the `taichi.py` docstring.
- **Lowest longitudinal p by model:** 0.269, 0.185 and 0.134. The z-against-t deviation now uses these numbers.
- **Other files in the version:** the notebook now lists them and the columns of `EMG_Subset.csv`, which has the subject table's 22 columns under nearly the same names, for 124 visits.

**Text corrected**
- Five of the 194 counted walks have fewer than 425 intervals. S0689 V2 fails the 5% rule and is not counted.
- The summary now says the 86-of-87 baseline count comes from S0610 (Model 5 uses 85). The S0618 V2 exclusion only affects the longitudinal models.
- The stride-length check for S0610/S0611 is now called weak evidence, in the notes and in finding 2.
- I read ref 41 (Walsh et al. 2015). It builds the score the way this attempt does: z-scores against both groups' baseline, Trail Making sign reversed, summed. The deviation and the question to the authors now say so.

I recorded round 2 under `verifications`, with each claim's agreement, the outcome the verifier would give, its reasons and my responses. The verifier's review of critical finding 1 is there too: it agreed the rating is critical, and the round's entry now notes that the dual-task output it asked for has been added.

**Not done**
- No question was added to `questions/gow-2017.yaml`, because the verifier reported no misreading of the paper in the claims file.
- The round-1 responses in the record still contain the old "at least 0.185" text. I left them as they were; the round-2 response records the correction.
- Nothing is committed, as instructed.
