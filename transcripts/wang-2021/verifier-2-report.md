# Round 2 verification: Wang et al. (2022), attempt wang-2021-01

## 1. Outcomes and the assumptions behind them

The claims file has 23 claims and the attempt record has 23 outcomes, one for each claim.

**I agree with all 23 stated outcomes**, including sec351-irt-vs-ncit-accuracy, where I disagreed in round 1.

- **Why I now agree on sec351.** The claims file's opening comment now says a claim is reproduced "when it holds under the readings as the protocol states". Under that wording, "settle" takes the adopted reading where readings differ, which is consistent. The adopted reading is bins of Tref 0.1 C wide. It is chosen in cell 43, before this claim is judged, by closeness to the paper's 53 other binning values. The three values that claims judge are left out, so the choice is not circular.
- **Outcomes marked `assumed: true`.** There are eight: table3, table4, table5-6-diagnostic-zone, sec32, fig6, fig9, sec351-accuracy and sec352-forehead-diagnosis. Each one states what it rests on in `deviations`.
  - Round reading "first": reasonable. It gives the paper's 1020 subjects and 612 in training (cell 17).
  - Binning variable, bins of Tref: reasonable. Cell 43 shows a mean absolute difference from the paper's binning values of 0.038 to 0.060 C for bins of Tref, against 0.18 to 0.21 C for bins of Tskin.
  - Bin width of 0.1 C: stated, but the margin is thin. Against 0.2 C it is 0.0376 against 0.0436 by mean absolute difference, and 0.0520 against 0.0524 by RMS difference (cell 43). The record says this openly, and sec351 flips on it.

## 2. Text that the printed outputs do not support

Every other sentence I checked in the "**Result:**" cells, the Summary, the README and the record's notes matches the printed outputs.

- **Cell 89** (and the record's sec352-forehead-diagnosis notes) says the forehead minima are larger "than for TCEmax and Tmax (0.141 to 0.154)". The record adds "the canthus and face minima are 0.148 to 0.154 with bins of Tref".
  - Cell 88 shows these ranges hold only for 0.1 C bins. Bins of Tref 0.2 C give 0.159, and bins of Tskin give up to 0.164 (0.2 C) and 0.181 (0.5 C).
  - The claim's "larger" condition still holds in every combination, so the outcome is unaffected.
- **Finding 8** says "sec32-repeatability rests on the segmented reading with bins of Tskin". That is stale: the sec32 outcome and its deviation now rest on the binning variable.
- **Cell 52 and the Summary** say sec32 is "reproduced, resting on the binning reading". This is imprecise.
  - Cell 51 gives "reproduced" for bins of Tref and for bins of Tskin alike, and cell 94 gives R under every binning reading.
  - What is actually assumed is the combination: bins of Tskin with segmented reading (c) at 0.1 or 0.2 C gives only "partial".
  - The record's deviation says this correctly; the notebook's label does not.

The record restates my round-1 reasons accurately and in my own words, attached to the right claims. Problem 10 (the "differs over readings" return value) is not recorded, which is fine because it bears on no claim.

## 3. Round-1 points

**Resolved:**
- B1: one combining rule, "settle", cell 41.
- B3: the binning reading is no longer chosen from fig6, and the fig6/fig9 conflict is stated (cells 42 and 95).
- B4: `_Table1.pdf` is printed (cell 14), and the swap is recorded as finding 10.
- B5: ties are judged at two decimals.
- B6: `irt.py` lines 287–294 now bin the same variable in each inverse fit as in its forward fit. I checked the argument order. The count is 0 of 16 (cell 66).
- B8: the median-p rule is printed and holds under (a) and (b) (cell 85).
- B10: settle returns protocol outcomes.
- All section C requests:
  - per-split shares (cells 34, 57, 88)
  - the outcome-by-binning table (cell 94)
  - the split consistency check (cell 85)
- B7: forwarded to a reader. The either-metric variant is printed (11 to 14 of 16).

**Partly resolved:** B2. The width is now chosen by a stated, non-circular rule, which I accept.

**Remaining points that bear on a conclusion:**
- **table5-6-diagnostic-zone.** Under the adopted reading, the IRT-1 TCEmax case depends on an unresolved tie.
  - Offset and binning_ref_0.1 both print a zone bias of -0.070 (cell 48).
  - If binning is the smaller of the two, its SD of 0.414 fails the 0.4 limit. That gives 2 of 4 cases and "not reproduced".
  - The notebook should print these two values to more digits, or give the per-split share in which offset wins.
- **sec351-irt-vs-ncit-accuracy.** The choice of 0.1 C over 0.2 C bins, which decides this outcome, is ranked only under seed 1506199913 and reading "first" (cell 43). It is not shown that the ranking holds under r1 or the other four seeds.

## 4. Findings rated critical

**No finding in the record's `findings` list is rated `critical`.**

I checked the seven findings that carry a severity against their cells, and each cell shows what its finding states:

| # | Finding | Cell | Rating |
|---|---|---|---|
| 1 | No round 1 values for 17 and 54 subjects | 8 | minor |
| 2 | IRT-2 has 1009 subjects | 10 | minor |
| 3 | Combined IRT-1 file differs | 6 | minor |
| 4 | Humidity of 3021.1% | 12 | minor |
| 5 | Distance of 79 m | 11 | minor |
| 6 | Overlapping age groups | 13 | minor |
| 10 | Forehead left and right swapped | 14 | minor |

I would keep all of these as minor.
- **Finding 3:** one subject is overwritten in one file, and the group files show it.
- **Finding 10:** it touches only unanalysed locations, and whose "left" is meant is not stated, so it is a convention mismatch, not data that are clearly wrong.

Findings 7 to 9 (methods unavailable and paper inconsistency) carry no severity, as their kinds expect.
