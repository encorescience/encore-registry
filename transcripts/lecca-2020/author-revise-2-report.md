The round-2 revision of `lecca-2020-01` is finished, and no outcome changed. The final `python tools/entry.py all entries/lecca-2020` passes with 0 errors in 456 s, and the repo's tests pass (301 passed, 1 skipped). Nothing is committed.

**Outcomes:** 19 reproduced, 9 partially reproduced, 2 not reproduced and 10 blocked. The verifier agreed with all 40, and nothing is listed under `proposed`.

**Added**
- **Bulk photometry (Figure 2B):** there is now a variant with a longer baseline before the looming (up to 2.98 s) where the trace allows it. The areas come within tolerance, but the runaway against action-locking test still fails (p = 0.162).
- **Speed (Figure 1C):** the notebook now covers 42 choices of jump limit and smoothing. Runaway comes within tolerance in 10 or 12 of them, depending on the baseline, and action-locking in none.
- **Distance (Figure 1D):** results are also shown without the two POD198 trials whose tracks carry the other label. The conclusion holds.
- **Single cells:** I compared our classes with the authors' own flags. They agree for all 248 cells, except for two on excitation in action-locking.
- **Questions for a reader:** `questions/lecca-2020.yaml` is new. It holds two questions about the claims file naming only baselines before the looming.

**Corrected**
- **My round-1 reply on miniscope speed was wrong:** the files do hold one speed per runaway trial for those mice. That claim stays blocked, because no start or stop episodes are marked.
- **Severities:** finding 2 (traces under conflicting labels) is now critical, and finding 8 is now minor.
- **Record:** several findings and notes are reworded, two gaps in the round-1 reasons are filled, and two outcomes now carry `assumed: true`.
- **Run time:** the entry now says 7 minutes, not 5. The last two full runs took 390 s and 456 s.

**Not done, and why**
- **Findings 1 and 2 are not merged.** Finding 2 includes a second case, and findings keep their numbers.
- **The trials in the authors' speed table are still unidentified.** Its peaks don't match the tracks.
- **18 of the 79 onset-aligned photometry traces have no looming time.** No looming-aligned trace has the same counts.
- **Two old binary Prism files could be searched only through their readable text.** Open tools can't read their tables.

One run failed when Zenodo returned a server error on a download. The retry passed with no change to the entry.
