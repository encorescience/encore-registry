# Round 2 verification, burleigh-2023-01

I read the notebook's code and printed outputs and opened its plots. I did not re-run it or download the data. I did not re-read the paper this round, so the check for misreadings rests on round 1. Round 1 found none in the claims file that changes an outcome.

## 1. Outcomes and assumptions

**I agree with all 55 outcomes.** Counted from the claims file and the attempt record, they are 37 reproduced, 5 partially reproduced, 10 not reproduced and 3 blocked. The README, the Summary table (cell 213) and the Result cells give the same outcomes.

**All 21 assumed outcomes have a stated and reasonable assumption**: 1 fear, 13 SCR, 2 ROI, 2 whole-brain and 3 MVPA.

Four SCR outcomes changed since round 1, and I agree with each:

| Claim | Round 1 → now | Basis |
|---|---|---|
| scr-imagery-acquisition | partial → reproduced | Means 0.3145 and 0.1799, just above the lower bounds of 0.305 and 0.178 |
| scr-visual-acquisition | reproduced → partial | No criterion reading has both means in tolerance |
| scr-other-pairs-not-different | reproduced → partial | One of nine pairs at p = 0.040 |
| scr-bayes-acquisition | not reproduced → partial | BF10 3.03 and 3.45, just above the bound of 3 |

These outcomes sit close to a threshold:
- scr-no-imagery-to-view: p = 0.040.
- mvpa-ain-imagery-to-visual-acquisition: P = 0.067.
- mvpa-ain-no-imagery-to-view-generalization: P = 0.022.

## 2. Sentences against the printed outputs

**Not supported, or misleading**

1. **Cell 136 and the scr-other-pairs note:** "Nine tests without a correction make one such p likely by chance."
   - For nine independent tests the chance is about 37%, which is not "likely".
   - The text also omits that, in cell 135, only the main filter, S3(b) and the recovered-sets row give a pair below 0.05. Forwards only and the other filters give none.
2. **Cell 105:** "Every SCR test against the upper cut-off of the band-pass, the one detail of the filter that could matter". The record's responses likewise say "every test at seven cut-offs".
   - The cell runs 10 tests. It leaves out the nine other pairs, the order terms and the Bayes factors.
   - Filter direction matters more than the cut-off (see part 3).
3. **Cell 97 and the responses:** the statement that the filter was chosen before its results were seen is not shown by any output. I also could not check the quotations from Burleigh 2022 and Greening 2022.
4. **Cell 208:** "moves accuracy by up to 1.7 points". The largest shift is 1.8 (51.44 to 53.21, cell 207). The rounding fault in the classifier offset is described but not shown.
5. **Cell 6:** "The largest head shift, 16.9 mm, is in one run of sub-05." Cell 5 prints 16.88 mm but not the person.
6. **README:** "It takes about 30 minutes". Cell 212 prints 38.0.
7. **README:** "every BOLD run for duplicates and motion". Cell 5 covers the 336 analysed runs, not all 768.
8. **Record, finding 16:** "Two results on the ratings … differ between the 27 and all 31." A third does: order by percept in the visual phase, p = 0.0522 against 0.0496 (cell 76).
9. **Cell 103:** sub-19 is called "the clear non-responder". An area of 0.000 with a median of −0.120 is a consistent drop, since no response would be 0.5. The cell also omits sub-13, who is noisier than the excluded sub-05 and was kept.

**Minor**
- Cell 150 says the whole-brain cluster "covers the region", but no ROI coverage is printed.
- Finding 14 mentions brief events only for the visual phase. The imagery-phase CS- precentral cluster also disappears with them (cell 169).
- Finding 13's "with them" includes censoring, which was not run.
- The smallest significant ROI cluster is one voxel (cells 149–161), so the ROI test passes on any voxel above z = 2.3. The text should say so.

The other Result sentences, the Summary and the notes match the outputs.

**My round-1 reasons** are stated fairly, and I found no distortion. The record omits:
- some claim-specific numbers from Problem 1;
- my labels for points that do not affect a conclusion;
- Problem 9;
- Problem 6 for roi-no-csminus and the visual-phase MVPA claims.

## 3. Round-1 points

| Status | Points |
|---|---|
| Resolved | 3, 4, 6, 7, 8, 9, 10, 11 |
| Mostly resolved | 1: the filter now has a source, but its direction and its use in this paper are unknown |
| Partly resolved | 5: registration and motion are shown and tested (cell 8), but not compared with FSL |
| Cannot be resolved from the files | 2: smaller samples than the paper's |

**What remains that bears on a conclusion**

- **Filter direction.** Running the filter forwards only would change four outcomes. Three notes mention direction, but the scr-other-pairs note and the Summary do not.

| Claim | Now | Forwards only |
|---|---|---|
| scr-visual-acquisition | partial | reproduced (0.337 and 0.203) |
| scr-no-imagery-to-view | not reproduced | reproduced (p = 0.075) |
| scr-other-pairs-not-different | partial | reproduced (no pair below 0.05) |
| scr-bayes-generalization | not reproduced | partial (BF01 1.04 and 4.47) |

- **Sample size.** Fewer people can be analysed than in the paper, for both SCR and imaging.
- **Motion regressors.** They affect roi-imagery-to-view-generalization and the whole-brain visual-phase result.
- **MVPA in the insula.** Both trained-on-imagery results cross 0.05 under other readings. The second also crosses it in three of six 1 mm ROI shifts (cell 207).

## 4. Critical findings

**Finding 1 is the only critical one** (two SCR files hold another run's recording). The named output, `finding-scr-duplicates`, is cell 20.

- **Shown:** sub-03 imagery run 2 equals run 3, and sub-14 visual run 3 equals run 4. The largest difference is 0.000000 µS over 219 and 223 s.
- **Shown, with one qualification:** the shock triggers are at the other run's times. In sub-14 one of the two shocks (134.2 s) falls at the same time in both runs.
- **Inferred, not printed:** "The recordings that belong under those names are not in the dataset."
- **Versions:** 1.0.0 and 1.0.4 are supported by cell 5. No `fixed_in` is given.
- **Rating:** I agree with `critical`. The data are wrong and nothing in the files says so.

**Finding 5 (major) may be incomplete.**
- In cell 20's list of files with identical first 30 s, sub-12 visual run 5 is the only sub-12 file. Its match must therefore belong to another person.
- So that joined file appears to begin with someone else's recording, while finding 5 and cell 21 say only "another run".
- This is my inference from the code and output. The notebook should print the matching file.
- No outcome changes, because the analysis uses the last segment. `major` still fits, as the file's length reveals the joining.

**Smaller points:** finding 9 gives no versions. Finding 10 names the output `sanity`, a tag shared by 12 cells; cell 5 is the one that shows it.

## 5. Plots

I opened every plot in the claims' cells and in the critical and major findings' cells, plus the main check plots. **None contradicts the printed numbers.**

**Misleading or hard to read**
- **Cell 105:** two lines end at almost the same point (0.0645 and 0.0638) and share a colour. The labels do not show which one crosses 0.05, which is the plot's main message.
- **Cells 166, 169, 172:** the green crosses (the paper's peaks) and left/right are explained only in the printed text. The colour bar starts below the z = 2.3 threshold.
- **Cell 76:** the point at p = 0.0522 sits on the 0.05 line, so its side cannot be read. The 31-person result, which falls on the other side, is not plotted.
- **Cells 21, 76, 138, 161:** some markers are cut off at the edge of the axes.
- **Cell 21:** the grey label "another run's" has the same gap as finding 5 for sub-12.
- **Cell 98:** the left panel's axis cuts off the shock artefact. The output says so.
- **Cell 8:** sub-10 visual and sub-32 imagery look slightly tilted against the outline, though their Dice values are 0.92 and 0.93. Cell 9's "Every mean EPI lines up" is a little strong for these two.

**Missing plots that would help**
- **Cells 36 and 39** (fear claims) have none, though cell 33 shows the same data.
- **Cells 117–135** (SCR pairs) and **149–158** (ROI) show only the main reading. The assumed outcomes depend on the other readings, so a plot by reading, as in cells 111 and 114, would show this.
- **Cells 22 and 23** (major findings) have none. I agree with the notebook that one would add little.
