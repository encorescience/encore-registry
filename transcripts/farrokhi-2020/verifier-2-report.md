**Verifier report, round 2: Farrokhi & Erfanian (2020) on CRCNS mc-1**

The claims file has 36 claims and the attempt record has 36 outcomes: 14 reproduced, 19 partially_reproduced, 2 not_reproduced and 1 blocked. These match the notebook table (cell 147), the Summary (cell 146) and the README, including every "assumed" flag. `docs/protocol.md` was not in my materials, so I took the base-reading rule from `judge.py`. I did not re-run anything.

## 1. Outcomes and assumptions

**I agree with all 36 stated outcomes.** Each follows from its criterion under the stated base reading.

**Four outcomes changed from reproduced to partially_reproduced.** I agree with each, given that the hands of S1 to S4 are exchanged.

| Claim | Cell | What decides it | With the files' names |
|---|---|---|---|
| fig14-right-hand-performance | 118 | 5/6; r in X is 0.478, where 0.49 is needed | 6/6 |
| fig14-left-hand-performance | 121 | 5/6; NRMS in Y is 0.132, where 0.13 is the limit | 6/6 |
| left-right-hand-no-difference | 133 | r differs, p=0.031; with one value per session p=0.078 | p=0.53 |
| fig15-right-hand-lda-pls-better | 138 | three of four differences are out of tolerance | all four within |

- The left-hand miss is 0.002. It would pass if rounded to the paper's two decimals.
- The other 32 outcomes are unchanged from round 1, and I still agree with them.

**The hands assumption is stated and reasonable, with three qualifications.**
- It is not in the claims file. It was made the base after round 1, so it departs from "the first reading the claims file lists". Cell 0 and the record disclose the assumption. The evidence for it does not use the decoding outcomes.
- The files' names fit the paper's printed per-hand values better. The record reports this for each affected claim.
- One alternative was not tested. In S1–S4 the file's left hand has the larger Z excursion, and in S5–S6 the right has (cell 11). A classifier that follows movement size could also flip between the groups. Figure 13 supports the exchange independently, but only for S1.

**The other assumptions are stated and reasonable, except for how some are listed.**
- **fig4-informative-sites-low-bands:** the outcome also rests on reading "between Cs and As" as all electrodes; reading (b) gives 8/10 (cell 27). The notes say so, but the `deviations` list does not name it as an assumption.
- **Over-long lists:** several records list assumptions that do not change the outcome.
  - Only the unit and test choice matters for fig8-ipsi-best-bands, fig8-contra-best-bands, fig11c-bilateral-better-than-others and fig15-left-hand-lda-pls-better.
  - Only the folds matter for fig12-contra-performance.
  - Only the hand names matter for fig14-left-hand-performance and fig15-right-hand-lda-pls-better.

I found no misreading of the paper in the claims file.

## 2. Sentences checked against the outputs

All 35 "**Result:" conclusions and the blocked one appear word for word in the record's notes. Their numbers match the outputs. These sentences are not supported as written:

1. **Cell 146:** "far stronger in seven of the ten ipsilateral sessions than elsewhere". Cell 15 gives ipsilateral S3 as 810.8, below contralateral S9 at 1023.3 and close to contralateral S2 at 719.0. It holds for six sessions.
2. **Cell 146:** "With random folds it has no advantage in ipsilateral movement." This is true for r (cell 93). For NRMS the state-based method still beats the Kalman filter under all five seeds (0.024 to 0.026, p≤7e-7; cell 105). Finding 9 has the same overstatement ("loses its advantage in ipsilateral movement"). Both should say "in r".
3. **Cell 146:** "the time course shows a slow rise". Cell 55 shows a fast rise and a slow decay. Contralateral gamma3 goes from −0.34 at −1 s to +0.50 at 1 s, peaks at 2 s, and is still +0.24 at 12 s.
4. **Cell 45 and the fig6 notes:** the testing samples and the log power "give the same outcome in all readings". Cell 44 runs those two variants under the base labels only.

**One omission bears on interpretation.** Cell 58 shows that, against the three cleaner ipsilateral sessions, theta-alpha (p=4e-5) and beta (p=0.0005) are both significantly better ipsilaterally. Neither cell 64 nor the fig8-ipsi-better-low-bands notes mention this, although the same comparison is reported for the high bands. The partial outcome for beta may therefore reflect recording quality.

**README:** the sentences are supported. "With the names corrected" is firmer than the finding's own "likely wrong ones". `decode.py` is said to hold "every assumption in its docstring", but the exchange of hands is not there.

**Round-1 reasons:** all are in my own words. Twenty-nine are verbatim table entries. Seven also add sentences from section B of my report, accurately. My B5 remark that the Figure 13 stretch does not confirm the 8–12 min window is not carried into the fig13 reason. The author's responses agree with the outputs.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 hand names | Resolved. One naming is used throughout, S1 alone was run, and there is new evidence for S2–S4 (cell 12). |
| B2 movement end | Resolved. Merged and isolated movements reach at most 2/8 (cell 55), so not_reproduced is now secure under the criterion's baseline. |
| B3 recording quality | Resolved for the high bands; the caveat accompanies the outcome. Not extended to the low bands (section 2). |
| B4 order limit | Resolved. The limit is removed and the orders are printed (cell 19). |
| B5 bilateral test window | Disclosed, not resolvable from the data. |
| B6 Figure 10 | Resolved. The S7 values are printed (cell 80) and blocked stands. |
| B7 units not independent | Disclosed in the notes where it changes an outcome. |
| B8 random numbers | Resolved. Cell 0 names the two claims whose random-fold outcome varies with the seed, and the outputs agree. |
| B9 rounding | Resolved. |
| B10 train/test overlap | Resolved. Leaving out the first second changes no outcome. |
| Traces for Figures 9(b) and 13 | Resolved (cells 76, 115). The Figure 13 traces follow the peak times. |

**What remains that bears on a conclusion:**
- **Hand names:** the four changed outcomes depend on them. Only the authors can settle this, and the record asks them.
- **Folds:** random folds change ten outcomes, among them fig12-ipsi-performance, fig12-unilateral-nrms and fig9a-ipsi-example, which become not_reproduced. This is disclosed. Block folds are the better choice because neighbouring intervals overlap by 900 ms.
- **Text:** the four sentences and the omission in section 2 need correcting. None changes an outcome.

## 4. Findings rated critical

**Finding 1 (hand names in the bilateral sessions) is the only one rated `critical`.**

- **Cell named:** `finding-bilateral-hands` is cell 12, and its output shows what the finding states.
  - Accuracy is 0.65–0.81 among S1–S4, 0.65–0.72 between S5 and S6, and 0.20–0.38 across the groups.
  - Trained on the unilateral sessions, it is 0.30–0.40 for S1–S4 and 0.59 and 0.66 for S5 and S6.
  - Cell 12 also shows the reversed sign of Y in S1, S3 and S4, and the Figure 13 peaks under the opposite names. The 0.039 min error itself is printed in cell 9.
- **Strength:** the inconsistency between the two groups is well shown. That S1–S4 are the wrong ones is less certain, and the finding says "likely". With speed labels and only the cleaner unilateral sessions, S1, S3 and S4 score 0.52–0.53, which no longer points to them. The finding describes this test as near chance.
- **Rating:** `critical` is right. The data are filed under the wrong hand label, nothing in the files or the description shows it, and per-hand results pooled over the six sessions come out wrong. Four outcomes here change with it.
- **Versions:** the finding gives no `versions` or `fixed_in`, and the dataset has one unversioned release, so there is nothing to check.

**One citation to fix in a finding not rated critical.** Finding 3 names `finding-description` (cell 17), but its figures of −0.739 and −0.132 are printed in cell 25 (`finding-electrode-order`).
