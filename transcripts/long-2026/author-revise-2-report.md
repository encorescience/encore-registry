I went through every point in the round-2 report. The entry re-ran cleanly twice with `python tools/entry.py all entries/long-2026` (about 23 minutes each, 0 errors), and `tools/entry.py check` passes. Every number came out the same as in the copy the verifier reviewed.

**Outcomes:** none changed. The verifier agreed with all 50 (30 reproduced, 9 partially reproduced, 10 not reproduced, 1 blocked), and I found no reason to propose a change, so nothing is under `proposed` and a third round is not needed.

**Text corrected to match the outputs:**
- **fig2d-e** (cell 84 and the record's notes): the GLM is z = -0.471, p = 0.638. MU stranger and partner entries are 15.2 and 16.2, Sidak p is 0.998, the EMD is 0.0939 with p = 0.540 (0.537 to 0.542 over five seeds), the supplement's test gives p = 0.19, and MU's median index is 0.067.
- **supp7c** (cell 87 and the notes): the GLM p is 0.0055, not 0.0022.
- **Frame rate** (cells 3, 8 and 9): now "19.43 to 19.85 frames/s" in place of "about 19.85".
- **Summary:** it no longer says every trace count matches to within a few traces. It names the larger gaps: Fig. 3f-h has 946 and 1210 traces against the legend's 932 and 1193, and Fig. 2i-k under the code's filter has 197 against 182.
- **README:** the assay-start tests now read "3 to 8 minutes" (189 s in this run, 479 s before).

**Findings:**
- **Finding 1 (clock):** kept `critical`. Cell 9 now prints the frame rate and first-frame times itself, as the verifier noted they were only in cell 4. The statement now says the annotations *fit* BORIS media time, since the BORIS files are not in the dataset and were never loaded. The offsets are corrected to 14 to 42 s for introductions and 9 to 70 s for the other short assays.
- **Finding 2 (duplicate sessions):** the verifier agreed with `critical`; no change.
- **Finding 3 (V6413's PPT split over two files):** raised from `minor` to `critical`, as the verifier asked. One session deposited as two files is the protocol's own example of a critical finding.

**Added:**
- **Two questions for a reader** in `questions/long-2026.yaml`:
  - supp12f-m: should "within roughly 100 s" be read as an upper bound? The measured 73.0 s and 87.8 s fail "100 ± 10 s" but are within 100 s.
  - supp6 and supp8: should the count tests be limited to the bout numbers that Supplementary File 1 tests? The only differences found are in per-behavior counts, and only under the generalized Poisson GLM.
- **Record notes:** the notes for those three claims say the questions are asked. The tdTomato notes now give the whole-session correlation of the rebuilt Delta F/F: median r = 0.986, range -0.89 to 1.000, above 0.99 in 18 of 37 sessions.
- **Round 2 under `verifications`:** all 50 claims marked as agreed, with the verifier's reasons in its own words, my responses, and its review of findings 1 to 3.

**Not done:** round-1 problems 8 (the Sidak post hoc tests) and 9 (Markov intervention states) are left as they were. The verifier said neither bears on a conclusion. Problems 1, 2, 3 and 5 are still waiting on a reader, so the claims they affect stay as tested on the current claims file. Nothing is committed.
