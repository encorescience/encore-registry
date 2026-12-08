I've worked through every point in the verifier's round-1 report and re-run the entry with `python tools/entry.py all entries/wang-2021`. It passes in about 19 minutes, and `check` reports 0 errors. No outcome changed. Nothing is committed.

**Outcomes**
- **Unchanged:** all 23 outcomes stay as they were.
- **sec351-irt-vs-ncit-accuracy:** the verifier would give reproduced. I kept partially reproduced and recorded the disagreement (B1, B2). The bin width is a method detail and this criterion doesn't ask for "one reading". So the protocol takes the outcome every reading gives, or the best-supported reading's where they differ. Bins of Tref 0.1 C wide are now chosen by how closely each binning reading matches the paper's own binning values. The comparison covers 53 values from Tables 5, 6, A1 and A2, leaving out the three that claims judge. The 0.1 C bins are closest, with a mean absolute difference of 0.038 C against 0.044 C for 0.2 C bins. The margin is small (RMS 0.0520 against 0.0524 C), the notes say so, and with 0.2 C bins this claim would be reproduced.
- **table7-segmented-worst:** ties are now judged at two decimals (B5). Segmented is worst in 4 of 4 cases, so the outcome no longer rests on the round reading and no longer depends on the seed. It stays partial because the Se values are off.
- **sec41-inverse-regression:** each inverse binning fit now bins the same variable as its forward fit (B6, fixed in `irt.py`). The measured value fell from 4 to 0 of 16; still reproduced.

**Corrected or added**
- **One rule for combining readings (B1, B10):** a single function, `settle`, now applies it in every claim:
  - where a criterion says "under one reading", the best outcome counts;
  - otherwise it is the outcome all readings give, or the adopted reading's where they differ.

  The non-protocol label "differs over readings" is gone.
- **Circular reasoning (B3):** the binning choice no longer cites fig6's own outcome.
- **Left and right forehead points (B4):** `_Table1.pdf` is now printed (I added `pypdf` and relocked). It does name T_FHLC TFL and T_FHRC TFR, so the code keeps the documented names. But the values match the paper's labels the other way round in all four groups and IRTs. I recorded this as a new minor finding (number 10, added at the end of the findings). Over the 14 locations, 52 of 56 values are within tolerance with the documented names and 56 of 56 with left and right swapped.
- **sec352 Tukey test (B8):** the rule now also holds on the median adjusted p of each pair, and a check confirms the per-subject values come from the same splits as the medians.
- **Outputs the verifier asked for:**
  - per-split shares for the borderline results (fig4 IRT-2 TFC within 0.3 C in 30% of splits; sec352 IRT-2 TFCmax in range in 42%; segmented worst in 71% to 99%);
  - a table of every claim's outcome under each binning reading alone. It shows that no single binning reading reproduces both fig6 and fig9.
- **Questions for a reader (B7):** I added two to `questions/wang-2021.yaml`:
  - sec41: if an improvement in either metric counted, 11 to 14 of 16 cases improve and the claim would fail.
  - sec34: the rule fails on the paper's own tables, but would pass if it compared only bias and RMS difference.

  I did not change either claim.
- **Record:** round 1 is recorded under `verifications` with each claim's agreement, the verifier's reasons and my responses. The notes, deviations, findings, README, notebook conclusions and summary all match the new run.

**Not done**
- B9 (the "first" round reading): no change. It was already stated as an assumption with "r1" also run, as the verifier noted.
- There are no critical findings, so there was nothing for a round-2 findings review.
- `tools/authors.py` was already modified before I started; I left it alone.
