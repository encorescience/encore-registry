# Revision after verification round 2, `mughrabi-2023-01`

**Outcomes.** None changed, and I proposed no changes. The verifier agreed with all 28: 9 reproduced, 3 partially reproduced, 6 not reproduced and 10 blocked. The entry was re-run with `python tools/entry.py all`, the check gives 0 errors, and the record validates against its schema. All numbers printed before are the same.

**Ratings and flags**
- `fig3b-qo-vns-intensity` is now `assumed: true`. It rests on the vagus nerve trains starting at sweep 61. With a start at sweep 101 or 141, the Qo slope of VNS-DoseResponse2 is -10.9 or -12.8, and the claim would not be reproduced.
- Finding 1 (the sham recording labelled 1000 uA) goes from `critical` to `major`, as the verifier rated it. The file's own name, `sham1`, shows the problem.

**Outputs added to the notebook**
- When the signal rises in vagus, optogenetic and splenic recordings. This supports a vagus start at sweep 61 over 101, but does not prove it. For VNS-DoseResponse2 it rests on two recordings.
- The vagus slopes and the splanchnic windows with trains starting at sweeps 61, 101 and 141. The splanchnic outcome does not depend on the start.
- What the empty sweeps between segments do to the traces and windows, the timing in `master.m`, and the window and Qo of the four signals that had not returned to baseline.

**Text corrected**
- **`figs1bc-ne-transient-not-saline`:** the sweep 703 explanation is withdrawn, and the mismatch is now called unexplained.
- **Finding 10:** "up to 5 s" was wrong. Window ends move by a median of 1.3 s, and by 88 s in one recording.
- **Findings 14 and 15:** they now cover the padded window of Lidocaine2-Stim2 and the stimulus start as a valid bound.
- **`fig2a-magnitude-duration-intensity` and `fig4c-eo-similar`:** the conclusions now report variants in both directions.
- **`fig2d-lidocaine-reduces`:** p = 0.16 is marked as context only, because the intensities of the extra recordings are not given.
- **Responders and timing:** "responders only" is now worded as the readme's statement, and the README says which timings are assumed.
- **`figs1a-eo-spleen`:** the reading of its ambiguous criterion is now stated.

**Record.** Round 2 is recorded for all 28 claims and for finding 1. Finding 16 is new and asks the paper's authors when the trains started. The round-1 entry now says that its cell numbers refer to the older notebook.

**Not done**
- No question was added for a reader, as the verifier found no misreading in the claims file.
- The 19.84 uC mismatch and the authors' scoring of unfinished signals remain open. The scoring question for the authors is already in the record.
- Nothing was committed or pushed.
