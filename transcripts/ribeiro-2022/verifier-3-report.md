## Round 3 report: proposed changes of outcome

The attempt record holds 75 outcomes: 52 reproduced, 18 partially reproduced and 5 not reproduced. Two carry a `proposed` change. **I agree with both.** With them the counts are 50, 20 and 5.

I read the code and printed outputs. I did not re-run the notebook or download data.

| Claim id | Proposed outcome | Agree? | My outcome if different | Reason |
|---|---|---|---|---|
| fig3a-cnv-rt-correlation | partially_reproduced (recorded: reproduced) | **Agree** | – | Cell 61. C5 is significant (mean r = 0.072, t(73) = 4.36, corrected p = 0.0010). Only 7 of 14 significant channels are left frontocentral under both readings, which is not "most". |
| fig11a-adjustment-increases-cnv-rt-correlation | partially_reproduced (recorded: reproduced) | **Agree** | – | Cell 193. The mean difference is positive (0.0256) and no channel is significant in either direction (largest CP6, t = 3.12, p = 0.0530). This is the criterion's partial condition word for word. |

### Checks common to both

- **The numbers derive from the data.**
  - The coefficients are skipped correlations of single-trial amplitude with reaction time, per participant and channel (`measures.py`, `within`).
  - The adjusted ones use residuals from a regression on the cosine and sine terms of the slow signal plus a constant, as the claims file says.
  - Both are tested by sign flips with the maximum statistic over 59 channels and 5000 permutations (`cuestats.py`, `tmax1`).
  - The outcomes are computed in the cells, not typed in.
- **The choices were not made to reach these results.**
  - The main analysis (A2, 200 uV) was already the main one in round 1. It moves both outcomes away from the paper.
  - The main-analysis values are those I reported in round 2, so the first ICA fit was not swapped afterwards.
  - The main seed is a checksum of the claim id (cell 16), not a picked number.
  - As cell 0 admits, nothing can show that A2 was chosen before any outcome was seen.
- **The stated reasons are accurate.** Every number in the two `proposed` reasons matches the printed output.

### fig3a-cnv-rt-correlation

- **Criterion.** The claims file covers "most are left frontocentral" and "most are elsewhere", but not an exact half.
  - The code gives partially reproduced for a tie (cell 61), and cell 62 says so openly.
  - This is the right treatment: "reproduced" needs a majority, and "not reproduced" would ignore the significant C5.
- **Seeds.** Reading (a) gives partially reproduced under all five. Reading (b) gives it under three, and reproduced under two (8 of 15 channels).
- **Second ICA fit.** It also gives partially reproduced, with 12 of 25 channels under (b) (cell 247).
- **Variants.** Both A1 variants with 200 uV or no rejection give reproduced under (b). A2 with no epoch left out gives reproduced under both readings (7 of 12). Both 100 uV variants give partially reproduced.
- **Confidence.** The C5 correlation is robust. The regional majority is not, and `seed_sensitive` and `assumed` are both warranted.

### fig11a-adjustment-increases-cnv-rt-correlation

- **Seeds.** CP6 has p = 0.0530, 0.0466, 0.0480, 0.0550 and 0.0484, so three of five seeds give reproduced.
  - I still agree with the proposal, because the record's outcomes rest on the main seed. Switching to a majority of seeds for this claim alone would be a choice made after seeing the result.
  - Averaged over the five seeds, p is about 0.050, so this is a result at the limit and not a clear absence.
- **Paper's channels.** None of the three is significant in the main analysis: F4 p = 0.107, C1 p = 0.192, C4 p = 0.157.
- **Variants.** All three A2 variants give partially reproduced and all three A1 variants give reproduced.
- **Second ICA fit.** It gives reproduced (FC2 and C1, C1 p = 0.012; cell 247). The `proposed` reason omits this, but the claim's notes and cells 194 and 248 state it. The author calls the two fits equal in standing but keeps the first as the main analysis, which is consistent.
- **Confidence.** The mean increase is stable. Whether any single channel is significant depends on the seed, the components removed and the ICA fit. `seed_sensitive` and `assumed` are both warranted.

### Claims file

I found no misreading of the paper in either claim. The quotes match, and the paper's Discussion says that the unadjusted correlation was "observed mostly in left frontocentral channels", which supports the "most" criterion.

Two points to report, not to correct:
1. The fig3a criterion names no outcome for exactly half.
2. Reading (b) adds the midline channels FCz and Cz but not Fz. Fz is significant here, and counting it would give 8 of 14, a majority. The paper lists no electrodes, so this is a boundary choice. I applied the reading as written.

### If the changes are accepted

These texts still describe the changes as pending and need updating:
- the notes of both claims
- cells 15, 62, 194, 248 and 264
- the README's opening paragraph and its two table rows

The other outcomes do not need to change because of these two. fig11a-adjusted-cnv-rt-more-electrodes uses the number and position of the fig3a channels, not its outcome, and stays reproduced under all five seeds (cell 190).
