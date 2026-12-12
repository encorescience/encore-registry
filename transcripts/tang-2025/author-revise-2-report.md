No outcome changed. The verifier agreed with all 27 outcomes and nothing called for a proposed change, so the counts stay at 18 reproduced, 1 partially reproduced, 3 not reproduced and 5 blocked. The entry re-ran cleanly with `python tools/entry.py all entries/tang-2025`: 0 errors, notebook passes in 254 s, and the results are unchanged.

**Sentences corrected where the numbers did not support them:**
- **tables4 (cell 73 and the record's notes):** these no longer say the fit is the global minimum. They now say five starts reach the same minimum, which does not prove it is the global one, and that the day-2 fit is degenerate (A = 0, tau 0.012 min).
- **figs1, round-1 response:** it no longer says every separating fit gives a share above 0.91. It now names the fits that do, and gives the share of 0.680 at tau fast 400 min.
- **fig2ab (deviation and cell 6):** "at most 0.10" is now 0.105.
- **README:**
  - The stroke short-stall row now says it passes by the paired t-test only.
  - The runtime "about four minutes" now reads "2.5 to 4.1 min in recent runs".

**Output added:** cell 78 now prints the per-mouse stall counts with the mouse names. This confirms that Mouse008 holds 362 of the 918 day-2 stalls.

**Record:**
- **Round 2 under `verifications`:** all 27 claims are recorded as agreed, with the verifier's reasons and my responses. No finding is rated `critical`, so the round has no `findings` entries, and the `reviewed` text says so.
- **Round-1 corrections:**
  - The figs3 response now says that its `agrees: false` refers to the round-1 outcome.
  - The figs1 reason now includes the verifier's omitted note: the default-start fit stands because the other starts reach a higher error (229.8 against 224.9).
- **Finding 3:** it now notes that the repository names subject 002's later session Mouse002_3, so the age or the Methods are more likely wrong than the subject. It stays minor.

**Not done:**
- **The claims file's `checks` block** does not log the reader's amendment that added reading (ii). Only reader runs write that file, and the amendment is recorded in the answered question in `questions/tang-2025.yaml`.
- **No new questions were added.** The verifier reported no new misreading of the paper. The open points on figs3, fig7e, fig4 and fig7bc that it lists are already with a reader or already stated in the notes.
