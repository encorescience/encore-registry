I've added the reconciliation of `gable-2026-02` with `gable-2026-01`, and `python tools/entry.py check entries/gable-2026` reports 0 errors. The record also validates against the schema. Both notebooks ran from a clean environment and passed (`reproduce_gable_2026.ipynb` in 407 s, the new `earlier_findings.ipynb` in 221 s). Nothing is committed.

**1. Blind.** Yes, `blind: true`. The audit printed three lines, none of them earlier-attempt material: two are the protocol's link to the pilot notes and one is the author's own runner URL. The author's report also says it never came across an earlier attempt's results.

**2. Earlier findings**

| # | Earlier finding | Status | Now |
|---|---|---|---|
| 1 | Units stored twice with identical spike trains (72 rows, 50 files) | still_present | 1 |
| 2 | Selection gives fewer mice and sessions than the paper's 11 and 20 | still_present | 6 |
| 3 | Every trial labelled "audio delay" | still_present | 3 |
| 4 | Quality column is "good" for all 1,441 units | still_present (checked directly) | 11 |
| 5 | 140 photostimulation onsets with a NaN timestamp; 126, 121, 130 and 41 events outside every trial | still_present (checked directly) | 12 |
| 6 | Observation intervals of 5.5 s; trials not covered | still_present | 5 |
| 7 | 10 units with spike times out of order; 10,895 and 4,665 spikes outside the observation intervals | still_present (checked directly) | 13 |
| 8 | Checks that passed (severity none) | not_checked | n/a |
| 9 | Question to the authors on how Figure S4 was selected | still_present | 6 |
| 10 | Imaging data not public | still_present | 7 |
| 11 | Sessions that declare photostimulation but hold no record | still_present | 2 |

- **Direct checks:** the new notebook reproduces the earlier counts for findings 4, 5 and 7 exactly. I added each to the record as a minor finding (11, 12, 13) with `found: on_prompt` and a tagged cell.
- **Partial matches:**
  - Finding 6: the blind attempt does not restate the earlier count of 574 trials without an observation interval, and I did not check it separately.
  - Finding 11: its part about the Ai32 crosses appears in the blind attempt only as a deviation, not as a finding.

**3. New findings in `gable-2026-02`:** 4, 8, 9 and 10.

**4. Outcomes that changed:** three claims went from `blocked` to tested. All three have cause `reading`, with high confidence.
- **figs4-lowest-couplers-correlated** (now reproduced): it turns on how the "session-wide firing rate" is measured.
  - With the rate taken within the analysis windows, both attempts give reproduced (0.0548 earlier, 0.0566 now).
  - With the rate over the whole recording, both give partially reproduced (0.0479 and 0.0496).
  - The earlier attempt saw no defensible basis for either and blocked the claim; this one adopted the window rate as an assumption.
  - No `supports` is given, because the outcome rests on that open choice.
- **figs4-high-couplers-correlated** (now not reproduced): it turns on whether early-lick and no-response trials are kept.
  - Every earlier reading with only the four trial types also gives not reproduced. In both attempts the 71.43 to 85.71% bin is below the paper's 0.06 under every reading, and no reading gives reproduced.
  - `supports: not_reproduced`.
- **figs4-middle-couplers-not-correlated** (now reproduced): the same trial-set and rate choices decide it, and the two attempts agree under matching readings.
  - The blind attempt's own notes show that keeping the duplicate units or the photostimulation trials would make it not reproduced.

**5. Protocol fit**
- `docs/pilot-notes.md` has no headings after pilot-14, so there are no notes for pilot-19 or pilot-20. I took the changes from `docs/protocol.md` and `tools/entry.py`:
  - pilot-19: a critical or major finding about the data must name the notebook cell that shows it, and a finding gives the dataset versions it was seen in.
  - pilot-20: a check that passed is no longer recorded as a finding.
  - Neither change affects an outcome.
- Earlier finding 8 records no problem, so none of the four statuses fits it. I used `not_checked` and said why in its note.
- An earlier finding whose problem the new attempt reports only in part (6 and 11) has no exact status; I used `still_present`, since the dataset version is the same and nothing can have been fixed.
- Two earlier findings (2 and 9) both point at the blind attempt's finding 6.
