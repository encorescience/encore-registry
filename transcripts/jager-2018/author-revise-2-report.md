I've finished round 2. No outcome changed and none is proposed for change. The verifier agreed with all 26 outcomes, so the counts stay at 11 reproduced, 5 partially reproduced and 10 not reproduced. I re-ran the entry with `python tools/entry.py all entries/jager-2018`: both notebooks pass (32.2 and 29.9 min), the checks report 0 errors, and the new numbers match the text.

**Sentences the verifier said the outputs did not support, now corrected:**
- **README, mV tolerance.** I removed "disappears". It now says that with one tolerance in mV the paper's Table 6 subsets drop to 54.59–86.26%, but a rerun selection still reaches 95.28–99.81%.
- **Main notebook summary (cell 91).** "Follows from the stored gain" now reads "much reduced when the stored gain is taken out". It adds that the single TOCO subsets then give 55.31–85.85%. I made the same correction in cell 89 and in the table7 notes.
- **Fig 7 (cell 31 and notes).** Cell 30 now prints which band edge the maxima sit at. All 13 are at the lower edge (1.0 Hz). Of the 24 values below 1.08 Hz, 13 are those edge maxima and 11 are peaks inside the band. The text now says exactly this.
- **Table 1 (cell 37).** Cell 36 now prints the largest relative and absolute departures. S2 term labor is third (−43%), after S3 term labor (−50%) and TOCO preterm nonlabor (+44%). The text names all three.
- **Finding 3.** It now says 100% in three of four tasks and 98.96% in the fourth.
- **Runtimes.** I updated them in the README and `entry.yaml`.

**Other remaining points:**
- **TPEHG DB Table 10.** The verifier suspected that the ~100% for early records comes from a degenerate class, not real separation. The new output in tpehgdb cell 16 confirms it. The 19 real and 121 synthetic preterm records have rank 18 in 22 features, and all of them lie on the span of the 19 real ones. The term records lie off that span. Cell 17, the summary, the notes and finding 4 now say the ~100% likely reflects this. The outcome stays reproduced, because the claim's criterion is met on the printed values.
- **`assumed` flags.** Three TPEHG DB outcomes (most selected features, Table 10, comparison with other methods) come out the same under every reading. I removed `assumed: true` from them, along with the "(assumption)" labels in the README and both notebooks. Only the TPEHG DB ranking claim still rests on the assumption.
- **Stored-gain artefact behind table7, fig16 and table6.** This was already stated, and I made no change.
- **Seed dependence of table4 and table5ab.** The outcomes follow the claim's own seed, as the protocol requires, and both stay flagged seed sensitive.

**Recorded:** the round-2 entry under `verifications` gives all 26 claims, each with the verifier's reason and my response. The record rates no finding critical, so the round has no `findings` list. The verifier said `minor` is right for findings 1 and 2, and I noted that.

**Not done:**
- The non-pregnant interval length (102 s in the files against 92 s in the paper) still cannot be checked against the paper's source. It stays as finding 2.
- I added no question to `questions/jager-2018.yaml`, because the verifier reported no place where the claims file misreads the paper.

Nothing is committed, as instructed.
