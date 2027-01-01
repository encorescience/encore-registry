The round-2 revision of `cera-2014-01` is done. No outcome changed, and no changes are proposed for a third round. `python tools/entry.py all entries/cera-2014` passes with 0 errors; the notebook took 48 minutes. Every number from the previous run came out the same, and the conclusions match them. Nothing is committed.

**Outcomes:** the verifier agreed with all 15: 2 reproduced, 2 partially reproduced and 11 not reproduced.

**Outputs added**
- **One-sided test:** the six claims on within-group maps are now also judged one-sided, in every setting and reading.
  - `t0-anterior-insula-fc` would become partial (14 of 28 pairs), as the verifier said.
  - `t1-anterior-insula-largely-similar` would also become partial (12 of 14 pairs kept), which the report did not mention.
  - Both outcomes stay, because the claims file sets a two-sided test. The dependence is now stated wherever it matters.
- **Table 2 distances:** the 16 ipsilateral insula clusters are added. Each has a voxel above the threshold within 1 to 10 mm.
- **Table 1 distances:** these now cover all 80 rows (17 to 106 mm), not only F1/K1.
- **Readings table:** every claim is shown under each F, K and B reading.

**Text corrected**
- **Slice timing:** interleaved acquisition is excluded only if the files were not corrected before deposit. No shift and descending order are not separated. The lowest coherence is 0.52, not 0.56.
- **`no-drug-effect-other-seeds`:**
  - The slice timing change no longer appears as the reason the outcome changed after round 1. The EPI placement is given as a likely explanation that no output shows.
  - The README now says the claim fails in six of ten settings and holds in four.
  - F and K are named among what the outcome rests on.
- **Smaller points:**
  - The README says "FDR threshold" and gives the 20 voxels above t > 3.93.
  - The summary says "no evidence of an increase".
  - Finding 1 says the match without registration used 18 sessions.
- **Round 1 record:** three responses and the description of what was reviewed are corrected. The verifier's reasons and `agrees` values are untouched.

**Not done**
- I did not test whether the EPI placement caused the `no-drug-effect-other-seeds` change. That would mean preprocessing every session again with the round-1 placement, and no outcome depends on it.
- There is no questions file, because the verifier found no misreading of the paper.
- The round has no `findings` block, because no finding is rated `critical`.
