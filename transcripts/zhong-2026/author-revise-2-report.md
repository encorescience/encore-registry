No outcome changed, and nothing is proposed for a third round. The round-2 verifier agreed with all 13 outcomes and said nothing it raised would change one. The entry re-ran cleanly with `python tools/entry.py all entries/zhong-2026` (0 check errors, notebook passes in 237 s), and the conclusions match the new outputs.

**What I corrected, by report point:**
- **A. methods-subjects-included:** `measured` is now [19, 15]. Both numbers now come from the analysis over all 19 subjects, which cell 21 lists first. The notes now say which subject set each count belongs to.
- **B and C. Chance rate behind the fig3a block:** "about a tenth" is replaced everywhere it appeared: notebook cell 30, the summary in cell 39, the notes on methods-subjects-included and fig3a, and the methods_unavailable finding. The rate is about a hundredth of [41]'s for boundary cells and a ninth for event cells, and the text now says it was computed for the paired reading only. The unpaired readings, whose rate was not computed, find as few cells (8 to 9). Cell 18 also says "paired reading only".
- **D. Finding of kind other:** I reordered it. "No constant offset" now rests on the offset scan. The marker match is described as tying the table to the event channel. I added the verifier's evidence: 450 markers per session, and TWH101, TWH110 and TWH113 respond at recognition onsets, which suggests those 3 sessions share the event clock.
- **E. Cell 26:** "peaks near 1 s" now reads "peaks at 700 ms or later".
- **F. "Sorting changed no printed result":** this needed a new output, not just a wording change.
  - The helper now keeps the stored, unsorted spike times of the one affected unit (TWH116 unit 8), and the data check prints how many of its window counts sorting changes.
  - The result: 0 of 810 counts in 1 s windows change, and 4 of 324000 counts in 5 ms bins, with no net change. The 4 come from one spike moving to the next bin at two events.
  - So the old sentence was slightly too strong. The deviation now states these numbers. It also says the unsorted data are not run in the notebook, and that the round-1 numbers, computed before sorting, are unchanged.
- **Round-1 reasons:** I added the two points the record had left out (problem 2, all sessions still counted as included; problem 3, the (1b) partial verdicts are not evidence either way).

The round-2 entry is recorded under `verifications`, in the verifier's wording, with a response for each claim.

**Not done:**
- **G. Not checkable from the notebook:** the by-eye recheck of the Table S2 transcription and the quote from [41] ("analyzed across 19 subjects") are still outside the notebook. The record says so; I added nothing for them.
- **18 against 19 subjects:** the question already in `questions/zhong-2026.yaml` stays open for a reader. The claims file is unchanged.

Nothing was committed or pushed.
