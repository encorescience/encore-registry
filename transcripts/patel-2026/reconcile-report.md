I've written the `reconciliation` block into `attempts/patel-2026-02.yaml`, added two findings marked `found: on_prompt`, and added the new notebook `earlier_findings.ipynb` to `entry.yaml`. Both notebooks ran clean (543 s and 300 s) and `python tools/entry.py check entries/patel-2026` reports 0 errors. The diff only adds lines: no outcome, statement, note, claims file or existing notebook of the blind attempt was changed. Nothing is committed.

**1. Blind: yes.** The audit printed three lines: two are the pilot-notes link inside `docs/protocol.md`, the third is the attempt's own record, which contains its own runner URL. The revise runs' `ls attempts` showed only `patel-2026-02.yaml`, and the claims file's header comments are the reader's from 2026-10-21, with no earlier results in them.

**2. Earlier findings**

| Earlier | Status | Now | Evidence |
|---|---|---|---|
| 1 data missing | still_present | 10 | Unimplanted controls and the Extended Data Fig. 7 stability imaging are named only in the note |
| 2 flat VmSec files | still_present | 7 | Also finding 8 for the one-sweep M6.3 file |
| 3 duplicate traces | still_present | 1 | Same three pairs |
| 4 swapped forced codes | still_present | 6 | |
| 5 uncurated ROIs | still_present | 4 | |
| 6 Fig. 2c cell selection | still_present | 12 | |
| 7 no projection label | still_present | 3 | |
| 8 ranks / M3.1 | still_present | 11 | The M3.1 part, not in the blind findings, was checked in the notebook: one label, two subject ids that differ by date, ranks 1 and 3 |
| 9 lick times as data | still_present | 9 | |
| 10 cohort 9 traces / long sessions | still_present | 5 | Also finding 18 |
| 11 clock not shown | still_present | 20 (on_prompt) | Rerun: shown for 38 of 53 sessions; 12 of the earlier 13 still fail |
| 12 count mismatches | still_present | 21 (on_prompt) | Same counts in the notebook |
| 13 questions | still_present | 14 | Also findings 12, 13, 15, 16 and 19 |

Nothing was fixed or left not checked. I rated both on-prompt findings minor. For finding 20 that matches how the blind attempt rated the same kind of evidence in its finding 18, but the earlier `findings_review` had rated it major.

**3. New findings:** 2, 8, 17 (data); 15, 16, 19 (questions for the authors).

**4. Outcomes that changed (7)**

| Claim | Earlier → now | Cause | Why |
|---|---|---|---|
| fig2c | not → partially | label | Same numbers (F = 4.70, 14 of 26 steps, no significant Sidak step), judged differently |
| supt1-male | not → partially | label | p = 0.052 earlier, 0.0502 now; same cells |
| ed5d | not → partially | label | Both find a modest response that is not transient |
| fig2e | reproduced → partially | error (this) | The 10 mV re-arm drops real spikes at -20 mV; supports reproduced |
| ed2e | reproduced → not | error (this) | Same cause; supports reproduced |
| ed6ij | not → reproduced | data_used | 9 mice against 7 (M1-4 and M3-3 left out now) |
| fig6lm | not → reproduced | random | The earlier result rests on one random draw; supports reproduced |

- **fig2e and ed2e:** I reran the blind attempt's own spike counter with a 1 mV re-arm. It gives the earlier numbers exactly (ed2e at -20 mV: p = 0.00239 against 0.88). With its 10 mV re-arm, 104 nonspecific sweeps count fewer spikes at -20 mV than at 0 mV, which is impossible, since every spike that crosses 0 mV also crosses -20 mV.
- **ed6ij:** with the blind attempt's z on the earlier 9 mice, p = 0.0434. The correlation is r ≈ 0.65 to 0.73 in every mouse set; only the p-value moves.
- **fig6lm:** 3 of 5 further draws of the earlier code meet the criterion, and the blind code meets it in 6 of 6. The earlier code also counts 5 of 69 stimulated bouts that start after bottle retraction, when stimulation had ended.

**5. What did not fit**
- `docs/pilot-notes.md` has no sections for pilot-15 to pilot-20, on this branch or on main; it ends at pilot-14. I took the pilot-18, -19 and -20 changes from the dated rules in `docs/protocol.md`. What pilot-15 to 17 changed I could not find. None of the seven differing outcomes traces to a protocol change.
- The diagnostic reruns for fig2e, ed2e, ed6ij and fig6lm were scratch scripts outside the entry. Their numbers are in the outcome notes, labelled "reconcile check", but no committed notebook reproduces them.
