The reconciliation for joshi-2023-02 is written in `attempts/joshi-2023-02.yaml`. `python tools/entry.py check entries/joshi-2023` reports 0 errors, and `entry.py run` passes both notebooks (`reproduce_joshi_2023.ipynb` in 487 s, the new `earlier_findings.ipynb` in 79 s). Nothing is committed.

**(1) Blind: yes.** The audit printed two lines, and neither shows earlier results: one is a link to the protocol's pilot notes, the other is this attempt's own run URL. When the author listed `attempts/` during the first revision, only `joshi-2023-02.yaml` was there, and its report says it came across no earlier attempt.

**(2) Earlier findings.** Every one is still present.

| Earlier # | Problem | Status | Now | How it was judged |
|---|---|---|---|---|
| 1 | No position, tracking or video (and no LFP or units) | still_present | 1 | Same problem in the blind attempt |
| 2 | Video frame index stored as a SpatialSeries in meters | still_present | 2 | Same |
| 3 | W-track epoch counts 68 against 61 | still_present | 3 | Same (finding 4 covers the missing Lotus session 03) |
| 4 | Electrode location is None for every channel | still_present | 7 | Same |
| 5 | Peanut-01 sleep epoch with only 486 of 1005 s of voltage | still_present | 6 | Same |
| 6 | Three Roqui frame series run past the epoch stop | still_present | 5 | Same |
| 7 | Headstage analog series is all zeros | still_present | 9 | Checked: zeros in 15 of the 20 files that have it (the earlier attempt counted 14, from other windows). The Peanut files have no such series, and the description names 10 columns for 9. |
| 8 | Lotus-02 sleep tags misnumbered; first linear epoch has a 30 frames/s series | still_present | 10 | Checked: tags are sleep1, sleep1, sleep2, sleep3, sleep5, and 02_linear1 has 948 frames at 30 frames/s |
| 9 | validate_plant_times.m computes the touchdown IQR from the fingersplay offsets | still_present | 8 | Same |
| 10 | Paper says "eight to twenty" sessions, but its own counts run 8 to 17 | still_present | 11 | Checked against the paper text |

Findings 9, 10 and 11 are new entries in the blind attempt's record, marked `found: on_prompt`.

**(3) New findings:** none. Every finding the blind attempt made matches an earlier one. Its finding 4 (the missing Lotus session 03) was part of the earlier finding 3.

**(4) Outcomes that changed:** none. All 25 claims have the same outcome in both attempts:
- methods-epochs is not reproduced, with the same measured values (68, 11, 20, 11, 18, 8).
- ed1-plant-validation is reproduced.
- The other 23 are blocked for missing data.

So the block has no `outcomes` list.

**(5) What did not fit the instructions:**
- **No earlier entry to compare against.** The repository has a single commit, which adds both records at once. So `git log -1 -- attempts/joshi-2023-01.yaml` returns that commit, and `git show` at it gives the blind attempt's entry, not the earlier one. The `earlier-entry/` folder was empty. Since no outcomes differ, the earlier code was not needed.
- **Finding 10 is about the paper.** No dataset version can change it, so I marked it still present from the paper text. The notebook adds that the W-track epochs per subject in the files range from 8 to 20, which matches the words "eight to twenty".
- **Untracked files I did not create.** Dotfiles and folders (`.bashrc`, `.profile`, `.idea`, `.vscode`, `scripts` and others) appeared untracked at the repository root, alongside your earlier uncommitted changes under `tools/`. I left all of them alone. Please make sure the dotfiles are not swept into the workflow's commit.
