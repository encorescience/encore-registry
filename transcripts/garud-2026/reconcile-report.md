I've added the `reconciliation` block to `attempts/garud-2026-02.yaml`, written `entries/garud-2026/earlier_findings.ipynb` and listed it in `entry.yaml`. I also added a short paragraph about the new notebook to the entry's README. The lock was unchanged, `python tools/entry.py check entries/garud-2026` reports 0 errors, and both notebooks ran and passed. Nothing is committed.

**1. Blind: yes.** The audit printed four lines. Three are the protocol's link to the pilot notes, which is part of the author's prompt. The fourth is the author writing its own record, `garud-2026-02.yaml`. Nothing in the transcripts refers to `garud-2026-01`, the earlier entry or the git history.

**2. Earlier findings**

| Earlier | Status | Now | Evidence |
|---|---|---|---|
| 1 Duplicate recordings (F2 Day3/4, F4 Day5/6) | still_present | 2 | Same two pairs |
| 2 Photometry and events on different clocks | still_present | 1 | Same offset of 3.6 to 251 s; the TTL channels are the only link |
| 3 Time base 1000 times too fast in 64 of 144 FP files | still_present | 3 | Same files |
| 4 VR-FP files have photometry only | still_present | 6 | Rated minor now, major before |
| 5 TTL, eventFlag, lick code, unmarked near-zero 470 nm runs | still_present | 11 (new, `found: on_prompt`) | Checked in the new notebook, see below |
| 6 Sessions come in blocks, not alternating | still_present | 8 | |
| 7 Paper gives the ITIs two ways (plus the Fig. 2B split) | still_present | 7 | The Fig. 2B half is the same preprint text; this attempt did not report it |
| 8 Questions to the authors on Fig. 4 | still_present | 9 | |
| 9 Questions on Figs. 2G-H and 3 | not_checked | | The Krausz table can't be downloaded |
| 10 Supplement missing, OSF code not public | still_present | 10 | |
| 11 nom_rwd is in percent, not µL | not_checked | | The Krausz table can't be downloaded |

For earlier finding 5, the check shows:
- **Lick code:** licks are code 5 ("Lick3 onset") in every file with events. The `golicktube` task parameter is `[1 1 3 1]` in the FP files but `[1 1 1 1]` in the dLight-ramp2 files.
- **Near-zero runs:** the 470 nm runs at the end of M4 Day9 and M5 Day9 (2951 and 2975 samples) are not marked anywhere in the files.
- **eventFlag:** the earlier statement's eventFlag part does not hold. On this version the description gives a meaning (omission or cue identity, depending on the task).

**3. New findings:** 4 (two F4 recordings share a start time) and 5 (unknown event code 2621440). Finding 11 is the one added by this reconciliation, not a new one.

**4. Outcomes that changed:** only the 12 Krausz claims. The earlier attempt reproduced 10 of them and partially reproduced 2 (fig3, fig3cd); this attempt blocked all 12 as not_runnable. I recorded the cause as `data_used`, with high confidence and no `supports`. On 2026-11-25 the earlier attempt downloaded `hexLevelDf.csv.zip` and checked its SHA-256. Today the earlier attempt's own link and the API's link both return HTTP 403 with a Cloudflare challenge (shown in `earlier-finding-9`). Neither attempt's code is at fault; Mendeley's access changed.

fig4d is partially_reproduced in both attempts, so it needs no item. Under the same reading (ITI from reward, an observation counted as a trial) the earlier p was 0.0043 and this attempt's is 0.64. I reproduced the earlier slope, p and r exactly from this attempt's data with two changes:
- counting the 20 observations over all of a session's trials, not only those with an ITI of 30 s or more;
- averaging per trial before averaging over the session.

With only one of the two changes, p is 0.25 or 0.60, so that p-value is fragile.

**5. What did not fit the protocol**
- **No pilot notes for the change:** `docs/pilot-notes.md` has no heading after pilot-14. I took the pilot-19 and pilot-20 changes from `docs/protocol.md` and `tools/entry.py`. Both change how findings are recorded, not how claims are tested.
- **No cause for a source that stopped serving a file:** none of the listed causes covers an external source that stopped serving the same file. I used `data_used` as the closest.
- **Same version in both attempts:** both attempts read 0.250828.1728, so `fixed` could never apply. Any difference between the two is a difference in reading, not in the data.
- **Inconsistencies in the blind attempt, left unchanged:**
  - Its fig4a deviation says `golicktube` is 3. That holds only for the FP files.
  - Its first draft, in the transcript, had fig4d as not_reproduced. The final record says partially_reproduced, which matches its README and summary.
