The reconciliation block is written in `attempts/gou-2024-02.yaml` and `python tools/entry.py check entries/gou-2024` reports 0 errors. Both notebooks passed a clean `entry.py run` (192 s and 78 s). Nothing is committed.

**1. Blind: yes (`blind: true`).** The audit printed two lines, and neither is about the earlier attempt:
- `author.md:52` is the protocol's link to `docs/pilot-notes.md`.
- `author.md:1781` is this attempt's own runner URL.

When the author listed `attempts/` in its revise-1 run, only `gou-2024-02.yaml` was there. Its report says it saw nothing from earlier attempts.

**2. Earlier findings**

| Earlier finding | Status | Now |
|---|---|---|
| 1: no stimulus, epochs, laser times or ROIs in the files | still_present | 1 |
| 2: series rate 3 Hz vs imaging plane 13 Hz | still_present | 2 |
| 3: no field names the experiment; file counts don't match fly counts | still_present | 4 |
| 4: data labelled dF/F but holding raw fluorescence | still_present | 3 |
| 5: empty last frame | still_present, checked here | 7 (`found: on_prompt`) |
| 6: model code gives 404; models' time unit and stimulus length not given | still_present | 5 |
| 7: the 44 natural-scene images are not listed | still_present | 6 |
| 8: Quantification section has the two Wilcoxon tests the wrong way round | still_present, checked here | 8 (`found: on_prompt`) |

`gou-2024-02` did not report findings 5 and 8, so I checked them in a new notebook, `entries/gou-2024/earlier_findings.ipynb`, and added it to `entry.yaml` and the README. The lock file did not change.
- **Finding 5:** the last frame is zero in every pixel in 213 of the 282 files, and no file's second-to-last frame is empty. In the sample of one file per recording length, 9 of 11 have an empty last frame, the same as the earlier attempt found.
- **Finding 8:** the STAR Methods sentence is unchanged. The legends of Figures 1, 3, 5 and 7 still give signed-rank tests across flies.

On finding 6, the new attempt does not repeat the earlier question about the form of the f2 function. The note says so.

**3. New findings:** none. Findings 1 to 6 of `gou-2024-02` all match earlier ones, and 7 and 8 were added in this step.

**4. Outcomes that changed:** none, so there is no `outcomes` list. Both attempts have the same outcome on all 42 claims: the two model claims are reproduced and the other 40 are blocked. The only difference is the `blocked_by` label for missing data: the earlier record says `dataset_missing` and this one `data_missing`. That is a change of name, not of outcome.

**5. Where the protocol did not fit:**
- `earlier-entry/` was empty, and the repository's history is one squashed commit (a1d0d42). Running `git show $c:entries/gou-2024/...` therefore returns the new attempt's entry, not the earlier one. This did not matter here because no outcome differs. A reconciliation that needed the earlier code could not have read it.
- The protocol says to check every finding "on this version". Finding 8 is about the paper's text, which no dataset version changes. I checked it against the paper under `paper/` and quoted the text in the notebook.
