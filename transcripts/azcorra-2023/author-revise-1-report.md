The round 1 revision of `azcorra-2023-02` is finished. The entry passes its checks and a clean run (236 s), and I compared the revised conclusions with the new outputs.

## Outcomes
No outcome changed: 20 reproduced, 6 partially reproduced, 2 blocked. The verifier agreed with all 28.

`ed9k-snc-variance-explained` stays reproduced but is now marked `assumed`. The Methods can also be read as using all five groups, and that reading would make it partially reproduced. The verifier cited the Extended Data Figure 9h legend as support for three subtypes, but that legend lists all five groups. The support is the paper's code alone, and I added a question for the paper's authors.

## Corrected
- **Artifact rule:** the inverted edge conditions are now named as a third difference between the code and the Methods. The noise bound alone does not explain the missing recordings. Correcting both, with the first fiber's flag, gives 42, 22, 47, 73 and 74.
- **Reward tags:** they follow the code's date-based threshold in all 4,885 rewards. That finding is now `metadata_insufficient` instead of `metadata_error`.
- **Wording:**
  - `ed1h` no longer claims a reversal with depth, and `ed1i` no longer implies a deceleration signal.
  - The Figure 3a count mismatch is stated as unexplained.
  - The paper's locomotion numbers appear to include the 5 s after stimuli.
  - The two blocked claims are blocked by the environment, not by missing data.

## Added
- Counts for each noise bound and edge rule, and the 16 recordings that differ between the judged and stored selections.
- Per-recording values for the `ed6f` peak times, DAT air puffs and Figure 3a positions.
- The code's denominator for the SNc variance, which changes it by less than 0.001.
- The six files with low acceleration correlation; none enters a selection.
- Tests across mice. All effects keep their direction, but several, mostly in Calb1, do not reach p = 0.05.

## Not done
- **DAT air puff comparison:** the Figure 4 source data could not be downloaded, so the gap with the printed mean stays open.
- **`ed6f` source check:** I read the Figure 2 source data outside the notebook. By the stated definition it does not give the printed means either. The record says this was not run in the notebook.
- **Python clustering for the blocked claims:** the claims file gives no criterion to judge it by. I kept `not_runnable` where the verifier wrote "other".
- **New reader question:** none added. The verifier found that the claims file's reason for its selection rule does not hold, but the reader already had those counts and kept the rule.
