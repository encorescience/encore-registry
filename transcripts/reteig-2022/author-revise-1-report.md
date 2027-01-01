# Round 1 revision of `reteig-2022-01`

**No outcome changed.** The record still has 26 claims reproduced and 1 partially reproduced (`replication-bayes-factor`), and the verifier agreed with all 27. The entry passes its check with 0 errors, ran in full from a clean environment, and the repository's tests pass. I committed nothing.

## Replies to the verifier's problems

| Problem | What I did |
|---|---|
| 1. Bayes factor write-up | The notebook, README and record now say that 13.6 reflects the archived event codes and is not a failure of the paper's analysis. BF0r is within tolerance only for a study 2 correlation of .007 to .035; the codes give .073. |
| 2. Weak "0 conflicts" count | Every letter stream is now paired with a line of the task log. There are still 0 conflicts, and all 240 planted errors were found. The 224 blocks of equal length also agree position by position. |
| 3. Unlogged streams not shown | All 20 are listed. 18 are trials cut off by a restart or the end of a recording. The other two were answered. |
| 4. Study 1 coding unsourced | The file's codebook and the paper's code are now quoted. Reversing either code no longer gives the printed -.18. |
| 5. Redundant "T1 codes" lines | They are no longer printed for T2\|T1. |
| 6. Sample description | S14, who is not in the dataset, is the sixth person excluded for low T1 accuracy. Their logs give 52.9%. |
| 7. p-values | "< .001" is now printed as such in the lines for each claim. |

## Also added or corrected
- **An error of mine:** 295 answered trials lack a code, not 293, which was the net difference. This is corrected in the record and the notebook.
- **Lag 8 decline:** the notebook now gives its 95% CI (-0.027 to 0.022). The conclusion says this part of `t2-learning-across-sessions` rests on the sign of a mean close to zero.
- **Paper's code:** the lines the analysis rests on are quoted with line numbers.
- **Figure 6:** its printed intervals now stand beside mine.
- **Log loading:** the task logs are now read as one zip file per participant, checked by checksum. A run takes about 2 minutes; one with the old loader took 11, close to its time limit.

## Not done, and why
- **Figure images:** I did not copy them, because the protocol forbids it. For Figure 4, the notebook names the image file in the paper's repository.
- **Questions for a reader:** there are none, because the verifier found no misreading in the claims file.
- **Re-extracting trials from all the raw recordings:** the verifier listed this as unchecked but did not ask for it.

As in my first report, the paper should also be listed on its OSF deposit, Y6HSF.
