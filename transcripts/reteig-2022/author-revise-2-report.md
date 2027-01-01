# Round 2 revision of `reteig-2022-01`

**No outcome changed, and I propose no changes.** The verifier agreed with all 27 outcomes: 26 reproduced and 1 partially reproduced (`replication-bayes-factor`). A third round isn't needed. The entry was re-run from a clean environment and passes its check with 0 errors. Every claim's numbers are the same as before, and the repository's tests pass.

## Corrected or added

| Verifier's point | What I did |
|---|---|
| "Lag 8 declines in the baseline block only" is true only of the overall mean | The conclusion, summary, notes and finding 8 now say so. The notebook prints the change by group and block: in the cathodal-first group, lag 8 accuracy falls in all three blocks. |
| Acquisition times "near the end" of the recording not shown (finding 4) | **My statement was wrong.** They are timestamps of the source files, a median of 0.3 minutes *after* the recording ended. The dataset's own conversion script shows this. |
| Only one block of sub-22 printed | All blocks of the two visits with a wrong time are now printed. The source READMEs say both files were split by hand, which would explain the wrong times. |
| "Not mentioned in the dataset" not shown (findings 1 and 2) | The notebook now searches the READMEs, `CHANGES` and the preprocessing log. None mentions either problem. |
| README wording | It now says "lack one or both answer codes", three sources instead of four, and a run time of two to three minutes. |
| Missing colon in the quotation (finding 6), and the round-1 phrase stronger than the verifier's | Both corrected. |

I also checked the source recording of the block with the most missing answer codes. It lacks the same codes, so in that block they were not lost in the conversion to BIDS.

Round 2 is recorded under `verifications`, with the verifier's reasons and my replies. It has no `findings` entry because no finding is rated `critical`.

## Not done, and why
- **Finding 1 stays `minor`:** the verifier called `major` arguable. I kept `minor` because only 0.6% of letter streams are affected, the gap is visible in the codes, and no conclusion of the paper changes. The record gives the verifier's remark and this reason.
- **No question for a reader:** the verifier found no misreading that changes a test.
- **Other source recordings:** I did not check them all for missing codes, and the finding is worded to cover only the one block.

As I said in my earlier reports, the paper should also be listed on its OSF deposit, Y6HSF. Nothing was committed or pushed.
