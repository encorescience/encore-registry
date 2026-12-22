The reconciliation is written into `attempts/valero-2022-02.yaml`. `python tools/entry.py check entries/valero-2022` reports 0 errors, and `entry.py run` passed both notebooks (main 1777 s, `earlier_findings.ipynb` 150 s). Nothing is committed.

**1. Blind: yes.** The audit lines are the README's links to the registry site, the protocol's link to the pilot notes, and this attempt's own runner URL. The transcripts show no web fetch, no git history and no earlier record: `ls attempts | grep valero` returned only `valero-2022-02.yaml`. The author's report says it did not come across an earlier attempt.

**2. Earlier findings**

| # | Earlier finding | Status | Now |
|---|---|---|---|
| 1 | Pulse times and laps in only 2 of 28 sessions | partly_fixed | 1 |
| 2 | OptogeneticSeries in watts, no intensity per pulse | fixed | |
| 3 | Pulses for only 6 of 12 uLEDs, most pulses missing | fixed | |
| 4 | Every session deposited twice; fCamk3 sess20 misnamed | fixed | |
| 5 | fCamk3 sess17 raw signal truncated; six fCamk1 files without raw signal | fixed | |
| 6 | No cell types or waveforms | partly_fixed | 1 |
| 7 | session_start_time 2016 in every file | fixed | |
| 8 | Position conversion factor of 100 | fixed | |
| 9 | Epochs named only by a time stamp | still_present (three fCamk2 sessions) | 11 (new, on_prompt) |
| 10 | Which sessions the paper used is undocumented | partly_fixed | 1 |
| 11 | Ripples mark population bursts weakly in three sessions | still_present (fCamk3 sess17 and fCamk5 sess10) | 12 (new, on_prompt) |
| 12 | Offsets of 20 to 40 ms against 40 to 60 ms | still_present | 5 |
| 13 | Supplement could not be obtained | fixed | |
| 14 | 289 of 417 non-place cells does not add up | fixed | |
| 15 | Some units tables lack a shank column | fixed | |

- **Finding 3:** marked fixed, but in sess9 the gaps between pulses still fall near multiples of 20 ms, so a few pulses may still be missing there. The note says so.
- **Finding 14:** the supplement resolves it. 417 is 2 × 485 − 553, a count of running directions, not cells.
- **Findings 13 and 14** are about the paper. They are covered in the notebook by a note and an arithmetic cell, not a check of the files.

**3. New findings of valero-2022-02:** 2, 3, 4, 6, 7, 8, 9 and 10.

**4. Outcomes that changed**

| Claim | Earlier → now | Cause | Confidence |
|---|---|---|---|
| figs11-place-cell-fraction | partially → not reproduced | dataset_changed | high |
| fig3a-place-cells-more-excitable | not → reproduced | dataset_changed | high |
| fig3c-unmasked-fields | not → reproduced | dataset_changed | medium |
| fig3e-ghost-fields | partially → reproduced | dataset_changed | medium |
| fig4d-light-unmasked-cofiring | not → reproduced | dataset_changed | medium |
| figs9-excitatory-vs-inhibitory-swr | blocked → reproduced | dataset_changed | high |
| fig3g-spatial-information | partially → reproduced | reading | medium |
| fig4c-swr-cofiring-place-pairs | reproduced → partially | claims_changed | medium |
| fig3h, fig4ef, fig4gh | blocked → tested | claims_changed | high |

- **dataset_changed:** the earlier version had pulse times in only two fCamk1 sessions, with about a third of the pulses; this one has full pulse tables in 24 sessions.
  - figs11 and fig3a: over fCamk1 alone this attempt also finds no difference, and the earlier field and cell rules on the new data give the new outcome.
  - fig3c and fig3e: the earlier groups were 9 cells and 14 directions. The new outcomes also rest on taking coherence on the smoothed map, so I gave no `supports`.
  - figs9: cell types are now deposited.
- **reading (fig3g):** the open choice is whether the control maps are matched in time to the light maps. The earlier attempt decided on time-matched maps; this one used all time with no uLED on and ran no time-matched variant.
- **claims_changed (fig4c):** with the earlier claims file's buzcode field rule, the new data give p = 0.137 and the claim stays reproduced. The amended field rule gives p = 8.7e-3.
- **claims_changed (fig3h, fig4ef, fig4gh):** a reader wrote their criteria from the supplement.

**5. Protocol mismatches**
- **Missing pilot notes:** `docs/pilot-notes.md` has no section after pilot-14. Pilot-15 to pilot-17 appear nowhere, and pilot-18 to pilot-20 only as dated rules in `docs/protocol.md`, so the `protocol` note describes those from there.
- **Repository history:** it is a single commit, so `git show $c:entries/...` gives the new entry; I used `earlier-entry/` instead. The claims file the earlier attempt used is not in the repository either; I rebuilt its criteria from the reader's edits in `transcripts/valero-2022/answer.md`.
- **Claims file changed:** a reader amended it between the two attempts. That rewrote the populations of most light and place-field claims, so differences rarely have a single clean cause.
- **Untracked files:** `.bashrc`, `scripts` and the other dotfiles at the repository root are sandbox device files that were there before I started. I did not touch them.
