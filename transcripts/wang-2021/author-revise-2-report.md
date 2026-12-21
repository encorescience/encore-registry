No outcome changed, and I proposed no change. The verifier agreed with all 23 outcomes in round 2. The re-run with `python tools/entry.py all entries/wang-2021` passed with 0 check errors in 24 min, and the numbers came out the same as before.

**The two points that bear on a conclusion**
- **table5-6-diagnostic-zone, the IRT-1 TCEmax tie.**
  - Cell 48 now prints the two zone biases to four decimals: -0.0695 C for offset and -0.0703 C for binning (bins of Tref 0.1 C).
  - Offset has the smaller absolute bias in 54% of the splits. It is also smaller in the median under all five seeds (52% to 62% of splits). Under reading r1 binning is smaller, which the record already gave as two of four.
  - The criterion names no rounding, so the case is judged on the medians as computed. I recorded this as a new deviation.
  - The cell also prints ties judged at two decimals:
    - if the case counts when either tied method meets the rule (how table7-best counts ties), it stays at three of four;
    - if both tied methods must meet it, it falls to two of four, which would be "not reproduced".
  - The outcome stays partially reproduced. The conclusion, the summary and the notes now state this.
- **sec351-irt-vs-ncit-accuracy, the bin width ranking.**
  - Cell 43 now ranks the bin widths under r1 and under the four other seeds.
  - Under the other seeds, 0.1 C is still closest by mean absolute difference, and closest by RMS difference under three of the four.
  - Under r1, 0.2 C is closest by both measures (0.041 against 0.047 C). With r1 as the round reading this claim would be reproduced.
  - I kept the verified outcome, because the width is chosen under the adopted round reading. A new deviation and the notebook text say the outcome rests on the round reading as well as the width.

**Text corrected**
- **sec32-repeatability (cell 52 and the Summary):** the label now says the outcome rests on the binning and segmented readings. It also names the combinations that give "partially reproduced".
- **Finding 8:** the stale sentence about sec32 is fixed. It now says five claims rest on the round reading, since sec351 does too.
- **sec352-forehead-diagnosis (cell 89 and the record's notes):** the canthus and face minima are now 0.148 to 0.154 with the adopted bins, and 0.141 to 0.181 over every binning reading.
- **README:** the check that the combined files equal their group files now notes the exception (finding 3). The run time now reads 24 minutes.

**Recorded:** round 2 is now under `verifications`, with the verifier's agreement, outcome and reason for each of the 23 claims, and what I changed under `response`. No finding is rated critical, so the round has no `findings` list; the `reviewed` text notes that the verifier would keep the seven rated findings minor.

**Not done:** I added nothing to `questions/wang-2021.yaml`, because the report found no place where the claims file misreads the paper. I left the existing uncommitted change to `tools/authors.py` alone; it is not part of this attempt.
