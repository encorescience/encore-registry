The round 2 revision of `dabbagh-2024-01` is done. The final clean run passed for both notebooks, the entry check gives 0 errors, and nothing is committed.

## Outcomes
No outcome changed and none is proposed. They stay at 21 reproduced, 13 partially reproduced, 2 not reproduced and 2 blocked, with the same measured values.

Two findings changed severity:
- **Finding 2:** from major to critical.
- **Finding 3:** from critical to major, with a corrected statement.

## Added
- **Check without sub-37**, for every BOLD claim. Hardly any cord was found in two C6 slices of this participant on Day 2.
  - `fig3-average-response` would become partial (91 voxels instead of 63).
  - The two blocked Figure 3 claims would count as reproduced, but on a single Day 1 voxel.
  - All other outcomes stay the same. The paper and the criteria use all 40 participants, so I proposed nothing.
- **Leave-one-out check of the C6 response.** Leaving out any other participant gives 47 to 81 voxels. The count is within tolerance in 17 of 40 cases, so this result is now called reproduced but fragile.
- **Second normalization measure**, without segmentation: r is 0.12 for beta and 0.13 for z, neither significant. It is not the measure the criterion names, so that claim stays not reproduced.
- **Checksum search for duplicated files.** It found no duplicates among the EPI, T2w, skin conductance or pupil recordings. The duplicated physiology and pupil marker files are listed in the notebook.
- **New or redrawn plots**, including overlap maps, limit contours and comparisons with the paper. I looked at all of them in the executed notebooks. Three had legends over labels or points, so I fixed those and repeated the clean run; the numbers were identical.

## Corrected
- My description of the wrong `onset_scr` values was partly wrong. They are two interleaved series, 180 and 200 samples apart.
- Conclusions, summaries, README and record now match the final numbers.
- The record has the full round 2 block, with a response for each claim.
- `questions/dabbagh-2024.yaml` has a new question: should C6 be slices 819 to 848? The stated 819 to 849 does not give the mask sizes the paper prints.

## Not done
- **Comparison with FSL and the Spinal Cord Toolbox:** they cannot be installed here.
- **The gap in the `fig3-day1-more-caudal` criterion:** it is noted in the record but not raised as a question, because the verifier did not call it a misreading.

`git status` also lists untracked names such as `.bashrc`, `.idea` and `scripts`. They are sandbox placeholders and should not be committed. Only the entry, attempt and questions files changed.
