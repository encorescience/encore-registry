No outcomes changed, and none are proposed for change. The verifier agreed with all 39: `imaging-cell-counts` is partially reproduced, 20 claims are blocked as `data_missing` and 18 as `metadata_insufficient`. `tools/entry.py all` passes with 0 errors (the notebook runs in 45 s). The cell counts are the same: 203, 183 and 176 per day, 187.33 ± 8.09.

**Corrected or added, by report point**
1. **M5's sampling rate:** the verifier was right, and I withdrew the statement that nothing suggests a wrong rate. A new notebook section tests it:
   - **Timing:** at 10 Hz, M5's steps are 101.6 to 101.8 s apart and its files last 1654 to 1681 s, close to M3 and M4.
   - **Interpolation:** converting the other mice's traces from 10 to 11 Hz by linear or cubic interpolation leaves an 11-frame pattern that M5 lacks. That argues against M5 having been "brought to 11 Hz" that way.
   - **Conclusion:** 10 Hz is favoured but not shown. It assumes M5 followed the same schedule as M3 and M4, and the correlation between M5's frames is still unexplained. The finding asks the data's owners to confirm the rate.
2. **Segments "outside the baselines":** the counts are now split by group.
   - **M1 and M2:** 18.1 to 18.6 outside the baselines.
   - **M3 to M5:** 16.0 to 16.5 for the whole file, or 14.0 to 14.6 with baselines as long as in M1 and M2.
3. **Screening:** the summary no longer says the files describe manual screening.
4. **Recurring steps:** the text now says 121 of 258 gaps are 90 to 115 s, and that the 101.8 s median comes from those preselected gaps.
5. **Unprinted statements:** a new cell prints the DANDI searches, the code repository's file list and the lines that read stimulus fields. The repository is now listed under `inputs`; no result uses it.
6. **Helper docstring:** it now gives the amended unit.

**Record:** round 2 is written for all 39 claims. Round-1 responses that were wrong carry a marked correction. The record also says that round-1 cell numbers no longer match, and why the three model claims keep `metadata_insufficient` where the verifier had said "other". The README now mentions M5's rate.

**Not done**
- The claims file's `checks` log does not list the reader's amendment of the cell-count claim. Author runs may not edit that file, so I only noted it in the record.
- I added no question for a reader, because the verifier found no misreading that affects an outcome.
- Nothing is committed or pushed.
