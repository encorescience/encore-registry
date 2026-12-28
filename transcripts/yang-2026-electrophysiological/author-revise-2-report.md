I've worked through the round-2 report. No outcome changed and nothing is proposed. The counts stay at 14 reproduced, 5 partially reproduced and 2 not reproduced. The entry re-ran cleanly with `python tools/entry.py all` (0 errors, about 18 min), and the conclusions, README and record match the new outputs. Nothing is committed.

**New analyses the verifier asked for (its remaining points 1 and 2):**
- **X4PS plus C1LSFINEST reading.** This is now a fourth long-pulse reading, run for every long-pulse claim. It gives the paper's 9 lines but 3272 cells, so fig1c still fails. It turns no failing claim into a match:
  - fig2a: PC1 is 31.5–37.7% and PC2 18.9–20.0%, against 39% and 15%.
  - fig2d: at most 6 of 8 features, and the PC2 signs are wrong.
  - fig2e: Slc32a1 is highest in every reading.
  - fig5d: long pulse against brief gain does not pass in every reading.
- **Stimulus tables.** The `sanity` cell now prints, for each long-step family, its command range and how many sweeps spike. Neither older family is a suprathreshold set the way X4PS is: 99.6% of X4PS sweeps hold a spike, against 41.5% for C1LSCOARSE and 75.9% for C1LSFINEST. The unsupported sentence that C1LSCOARSE "steps past rheobase as X4PS does" is replaced. The same cell now shows the two ramp designs, which supports the ramp descriptions in finding 4 and the fig3a notes.
- **Per-version cell (new, under fig2e).** This confirms the verifier's concern in part. The pooled long-pulse PC2 separates the two protocol versions: the median is 0.49 for the older (C1-named) files against −1.11 for the newer (X-named) ones, and the older cells sit higher in every line.
  - **fig2a:** a PCA of either version alone still fails, so its failure is not caused by pooling.
  - **fig2e:** among the newer cells Sncg is lowest; among the older cells Vip is lowest, with Pvalb highest in both.
  - **fig5a:** within one version the correlation is weaker: 0.650–0.967 in the newer files (the main reading gives 0.650) and 0.357–0.548 in the older files. Ramp PC1 has the same offset between versions, so part of the pooled r = 0.950 comes from pooling. I kept fig5a as reproduced, because the per-version PCA is my own variant, not a reading in the claims file. The notes say this, and finding 5 now asks the authors whether they pooled the versions.

**Text corrected (report section 2):**
- README streaming time.
- The summary's "every sweep is identical", which now says what was actually compared.
- The fig2e reading count, now 6 of 32 (6 of the 16 with 0 mV detection).
- Finding 4's file counts and ramp description.
- "Three things" in the Geometries cell, now "Four things".
- fig2e and fig5a no longer claim to rest on spike detection, since under the adopted sweep set the outcome is the same either way. This is changed in the notebook, README, summary and record.

**Record:**
- **Overlap (point 3):** the notes and the argument for the adopted sweep set now say that every brief-pulse cell is in the long-pulse set under every reading, which contradicts the "limited overlap" of Methods 5. The overlap argument now counts only in part.
- **Round-1 gap:** the verifier's round-1 overlap point, which was missing, is added to that round.
- **Round 2:** recorded under `verifications` for all 21 claims, with its reasons and my responses, plus its review of finding 1. It agreed that `critical` is the right rating, so the severity is kept. I made the finding's "no other pair" sentence more precise: the check compares summary values, not samples.

**Not done:**
- **Reader questions:** none added. The verifier reported no place where the claims file misreads the paper; its Methods 5 point is about the paper against the data.
- **Figure 2D lists and Figure 2E scale (point 4):** the verifier still cannot open the PDF, so these remain checked only by me, as the record says.
- **`versions` / `fixed_in` on finding 1:** not given, because the pinned version is the only published version of the dataset.
