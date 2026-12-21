The round-2 revision is finished. No outcome changed and I proposed no change. The entry re-ran cleanly with `python tools/entry.py all entries/moriguchi-2018` (0 check errors, notebook passed in 159 s). Nothing is committed.

**Outcomes:** all 17 stay as the verifier agreed: 12 reproduced and 5 blocked (data_missing). The verifier asked for one change of marking: fig3-rearfoot-contact-decrease is now `assumed: true`. A new deviation states the assumption: the recording filed under both 007 (post-ES) and 009 (pre-ES) is counted once. The deviation also explains why counting it twice is wrong. Without that assumption the claim would be partially reproduced, which the notes already said.

**Outputs added (notebook):**
- **Finding 1:** cell 5 now prints the lines that differ in each 007/009 pair. P_007_post2 and P_009_pre2 differ only in line 28, the total-surface label ("Total plantar surface" against "Total plantar pressure"). Finding 1 now says this.
- **EMG saturation:** cell 10 now prints value counts in 0.02-wide bins near both ends of each EMG channel. The TA has 175 samples in its top bin against 13 to 28 in each bin below it, and 216 and 538 in its two lowest bins. Finding 6 now states this pile-up. Its wording is "appear to saturate", since the values bunch near the limits without sitting at one fixed value.
- **Table 2 check:** cell 39 now prints the Shapiro-Wilk and O5 P-values for the Summary sheet's 17-subject subset. For stance time, Shapiro-Wilk gives P = 0.048, so the O5 variant takes the Wilcoxon P of 0.045.

**Text corrected:**
- **Summary cell:** "ten walks" is now "nine walks, and in one only 2 of 7 contacts". It also says the EMG saturates at about +3.34 and -3.27, and that the rear-foot outcome rests on the assumption above.
- **Table 2 (cell 40 and notes):** "follow" is replaced with the r values, including swing before ES at r = 0.46. The text now says:
  - The deposited and duplicates-only rows keep subject 016's inconsistent walks, and their differences are far from normal (Shapiro-Wilk P at most 0.005).
  - The Summary sheet's Wilcoxon P for the 17 subjects is 0.045.
  - The outcome rests wholly on the Summary sheet for all 20 subjects. On those, stance time gives P = 0.21 by both the t-test and the O5 variant, so I proposed no change.
- **README:** names the 005/006 shared forefoot table and marks the two outcomes that rest on assumptions.
- **Round 1 in the record:** the two missing parts of the verifier's round-1 Problem 2 are added to its fig12 entry: "all contacts" is an extra reading, and O1 reading (b) cannot be run.

**Recorded:** round 2 is now under `verifications`, with all 17 claims agreed, the verifier's reasons in its own words and my responses. Its `findings` list records that it agreed with both `critical` ratings (findings 1 and 2), and both stay critical.

**Not done:** I added nothing to `questions/moriguchi-2018.yaml`, because the verifier found no place where the claims file misreads the paper.
