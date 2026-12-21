No outcome changed. The round-2 verifier agreed with all 24 outcomes: 18 reproduced, 2 not reproduced and 4 blocked. It rated none of the findings critical, so there was nothing to change on severity and no `proposed` entries were needed.

**What I corrected** (the five sentences the verifier said the outputs do not support):
- **hy-decreased-ini:** the result text in the notebook (cell 56) and the record's notes now say four of eight subjects improve, not three. Cell 55 lists four.
- **baseline-outcomes-similar:** cell 35 now says the baseline FAS difference is significant "under every reading except M2". The M2 reading tests the group by time interaction (whether the groups changed differently between visits).
- **Summary table (cell 91):** the baseline-outcomes-similar row no longer says it rests on the M1 reading (the assumed form of the paper's between-group test). It now gives p = 0.021 under M1 and 0.041 for baseline alone with age, and says only M2 gives p ≥ 0.05.
- **Placebo bradykinesia (cell 68 and finding 9):** the Wilcoxon test gives 0.812, which is within 0.01 of the printed 0.82. The text now says that. The claim that no test gives the printed placebo p still stands for UPDRS I, II and III.
- **README:** now says the tables hold the trial's 16 consented participants, 14 of them analysed.

**Re-run and record:** `python tools/entry.py all entries/novak-2019` passed with 0 errors, and the numbers are unchanged. I added round 2 under `verifications` in `attempts/novak-2019-01.yaml`. It has all 24 claims marked agreed, with the verifier's reasons closely paraphrased from its report and a response for each. It also records that the verifier would rate finding 5 (the MSA subject coded as a man) minor, not critical. `tools/entry.py check` passes.

**What I did not do:**
- I did not add a question to `questions/novak-2019.yaml`, because the verifier reported no place where the claims file misreads the paper.
- I left round 1's recorded response for updrs3-placebo-unchanged as written. It is part of that round's history, and the round-2 response records the correction.
- Nothing is committed, as instructed.
