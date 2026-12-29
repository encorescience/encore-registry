# Reconciliation of `li-2015-03` with `li-2015-02`

The `reconciliation` block is in `attempts/li-2015-03.yaml`. `entry.py check` gives 0 errors, and both notebooks passed in a clean environment (880 s and 203 s). The blind attempt's outcomes, statements, notes, claims file and notebook are unchanged, and nothing is committed.

## 1. Was the author blind?
Yes, `blind: true`. The audit's five hits are README text, the prompt and provenance lines. The author listed the names of the old claims files under `claims/li-2015/` and reports not opening them.

## 2. Earlier findings
All 13 are still present, none fixed. Findings 3, 7, 8 and 13 had no match in the new record. I checked them in `earlier_findings.ipynb` and added them as findings 25 to 28, with `found: on_prompt`.

| Earlier | Subject | Status | Now |
|---|---|---|---|
| 1 | Behaviour, anatomy and Extended Data Fig. 7 not deposited | still present (imaging is in alm-2 and 000010) | 1 |
| 2 | Stimulation codes 3 to 5 undescribed | still present | 11 |
| 3 | Test light in 3,756 trials undescribed | still present | 25 |
| 4 | 43 "no light" trials that have light | still present | 12 |
| 5 | Neurons that failed the collision test unlabelled | still present | 2 |
| 6 | Spike widths do not match the stated limits | still present | 14 |
| 7 | Spike times out of order | still present | 26 |
| 8 | Lick trace has no scale or sign | still present | 27 |
| 9 | Question on reaction time | still present | 20 |
| 10 | Question on latency and jitter | still present | 22 |
| 11 | Question on the Fig. 3f, j tests | still present | 19 |
| 12 | 389 and 304 exchanged in the text | still present | 17 |
| 13 | Epochs that are not 1.3 s | still present in part | 28 |

The checks also corrected or added to two earlier statements:
- **Finding 13:** its second half does not hold. All 99 alm-1 NWB files tag performing trials and stimulation type, and 76 have a light trace.
- **Finding 13, cause:** 3,617 of the 3,707 odd epochs are lick early trials, which the Methods say were followed by a timeout. Another 88 have placeholder times.
- **Finding 7:** the same 10 units are out of order. 34 more are too, through spikes beyond the trial table, which the earlier helper dropped.

## 3. New findings
3, 4, 5, 6, 7, 8, 9, 10, 13, 15, 16, 18, 21, 23 and 24.

## 4. Outcomes that changed
All three have cause `claims_changed`, with high confidence. The numbers the two attempts share agree.

| Claim | Earlier | Now | Why |
|---|---|---|---|
| `tagging-counts` | reproduced | partially reproduced | The new criterion gives partial when the failed groups are unlabelled. The evidence supports partial. |
| `ed1-fast-spiking-properties` | partially reproduced | reproduced | The new criterion adds selectivity relative to firing rate, the only measure on which fast-spiking neurons are less selective. |
| `contra-ipsi-selectivity-forms` | partially reproduced | reproduced | The old rule also required the preferred-trial rate not to be below baseline (36.5% against 38.9%). The new one does not (74.0% against 62.3%). |

For the last claim, I applied both rules to one unit table and got both attempts' results. I left `supports` out for the last two, because the paper defines neither measure.

## 5. What did not fit
- **Missing copy:** `earlier-entry/` was empty, so I read the earlier entry from `entries/li-2015-crcns-alm-1`. The history has a single commit, so I could not confirm that this is the entry as it was when the earlier record last changed.
- **Protocol version:** `docs/protocol.md` says pilot-20, this attempt records pilot-14, and `docs/pilot-notes.md` stops at pilot-14. I described only the pilot-14 change. The four added findings carry a severity, as the current protocol asks; the blind ones do not.
- **Renamed claims:** many claim ids changed between the two claims files, so matching by id skips them. For example, the imaging claims went from blocked to tested without appearing under `outcomes`.
- **No status for a wrong statement:** an earlier finding that is partly wrong has no status of its own, so finding 13 is explained in its note.
- **Checker bug:** `entry.py check` can hang on a short list of long integers (the `LONG_LITERAL` pattern). It cost this run an hour. I changed my helper to avoid it and left the tool alone.
