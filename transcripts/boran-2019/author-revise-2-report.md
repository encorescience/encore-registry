The round-2 revision is written and no outcome changed, but **I couldn't re-run the full revised entry**. The G-Node server returned "403 Forbidden, administrative rules" to every request from 09:05 to 11:31 UTC, and four of the five notebooks read from it. I did not try to get around the block.

`entry.py check` gives 0 errors. Outcomes stay at 18 reproduced, 10 partially reproduced, 7 not reproduced and 1 blocked, with nothing under `proposed`, so no third round is needed.

**The verifier's main point (dPCA)**
- `executed/` holds a complete run of all five notebooks, finished at 08:38 UTC on the exact entry the verifier reviewed. Every dPCA number in the conclusions matches it, and so do the numbers in the other notebooks.
- On the revised entry, `entry.py all` passes only the PLV notebook. The other four stop at the G-Node request.
- The analysis code behind the existing results is unchanged. I ran the new checks separately, and they work.

**Corrected**
- **Fig. 4B and 4C:** both now say they need opposite z-score readings, so no single dPCA run gives both outcomes.
- **Seizure onset zone claim:** its assumption now includes the band definition as well as the tapers.
- **Subject 1 PLV:** the notes say only per-taper PLV meets the partial rule literally.
- **Section 2 of the report:** the unsupported sentences are fixed in the notebooks, README and record. The two omissions from the round-1 reasons are restored.

**Added**
- **Edge effect:** neurons with a constant firing rate were put through the same dPCA. The widest kernel alone lowers fixation speed to 0.83 of maintenance (0.93 with the adopted kernel). The Fig. 4B exception at that width (0.96) can therefore be an edge effect.
- **Printed checks:** Probe stage numbering, the LFP timestamps of subject 2 session 5, and power and SOZ counts by taper reading.
- **Questions for a reader:** a new one on whether N = 94 in the spike-field claim should be judged. The band question now cites the table S1 heading.

**Not done**
- **Full re-run:** `python tools/entry.py all entries/boran-2019` still has to be run once G-Node answers. The README and the record say so, and both need updating after it passes.
- **G-Node zeros:** I removed the statement that the deposit "holds the same zeros" for subject 8 session 5, because I couldn't add the output that would show it.
