I added the reconciliation block to `attempts/ramachandran-2022-02.yaml`, and `python tools/entry.py check entries/ramachandran-2022` reports 0 errors. The entry was locked and run, and both notebooks pass. Nothing is committed.

**1. Blind: yes.** `tools/blind.sh audit` found five lines. Three are the protocol's link to `docs/pilot-notes.md`. The other two are this attempt's own CI run URL (actions/runs/48453599553) in the record it was writing. None of them shows the earlier attempt.

**2. Earlier findings**

| # | Earlier finding | Status | Now |
|---|---|---|---|
| 1 | Sham session appended to each file and shared across the rat's files (critical) | still_present | 1 |
| 2 | Spike times only: no stimulus or ultrasound times, depths, electrodes table or control sessions | still_present | 3 (4 and 5 cover the depth and control parts) |
| 3 | 118 assets are 59 recordings, deposited twice or three times | still_present | 2 |
| 4 | session_start_time values look like placeholders; 59 paths labelled ses-20211103 | still_present, checked directly | 10 (added, `found: on_prompt`) |
| 5 | 16 sessions at 100 Hz and 13 at 50 Hz, where the Methods give 15 each | still_present | 5 |
| 6 | Which baseline SD defines a significant change is not stated | still_present | 7 |
| 7 | "Thirty sessions" against the 60 + 30 + 5 sessions in the Methods | still_present | 8 |

Finding 4 is checked in the new `entries/ramachandran-2022/earlier_findings.ipynb` (cell `earlier-finding-4`). Each of the 30 rats has one start time, at midnight, on 30 consecutive days from 2021-11-03 to 2021-12-02 in the order of the animal numbers. The blind attempt's finding 6 covers only the path dates, so I added finding 10 (metadata_error, minor).

**3. New findings:** 4, 6 and 9 have no earlier finding pointing at them. 4 and 6 overlap parts of earlier findings 2 and 4. 9 is the 66 to 89 min gaps before the sham part in eight files.

**4. Outcomes that changed:** eight claims, all blocked in the earlier attempt and tested in this one.

| Claim | This attempt |
|---|---|
| fig3a-psth-shape | not_reproduced |
| fig3b-ultrasound-increase-vs-sham | reproduced |
| fig3b-sham-no-increase | reproduced |
| fig3b-10hz-highest | not_reproduced |
| fig3b-75hz-least | not_reproduced |
| fig3c-increase-duration | reproduced |
| correlation-75hz-least | partially_reproduced |
| large-correlation-change-with-firing-change | reproduced |

All eight have the same cause, `reading`, with high confidence. The paper takes the stimulus onsets from the EMG artifact, which is not in the files. The earlier attempt blocked these claims as `data_missing`. This attempt rebuilt the onsets from the 5 s stimulus lock in the spikes, as an assumption, and tested them. I left out `supports` on all eight: without the EMG times, the evidence cannot say which outcome is right. The ten claims both attempts tested have the same outcomes.

**5. What did not fit the protocol:**
- **The earlier attempt's code could not be recovered.** The repository history is squashed into a single commit (8b64a4a), which also last changed `ramachandran-2022-01.yaml`. So `git show $c:entries/...` returns this attempt's entry, not the earlier one, and `earlier-entry/` was empty. The diagnoses rest on the earlier record's notes and deviations. That is enough here, since every difference comes from the blocking decision, but I could not read the earlier code.
- **`now` takes only one number.** Earlier finding 2 maps to three of the blind attempt's findings (3, 4 and 5), so I pointed at 3 and named the other two in the note.
