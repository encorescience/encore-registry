# Verifier report, round 2: Gao et al. 2016, ds000213 snapshot 00002

The claims file holds 25 claims. The attempt record holds 25 outcomes, all blocked: 10 `data_missing` and 15 `metadata_insufficient`.

## 1. Outcomes

I agree with all 25 outcomes and with the `blocked_by` value of each.

| Claims | Outcome | Basis |
|---|---|---|
| table1-bmi, table1-npsf, table1-restrained-eating, table1-appearance-comparison, table1-no-other-differences | agree: data_missing | Cell 8: `participants.tsv` has only id, gender and group. |
| stimuli-ratings | agree: data_missing | Cell 8: no ratings file. |
| wholebrain-perceptive-both-groups, wholebrain-affective-both-groups, wholebrain-mpfc-by-group, fig2-average-weight-thin-over-fat, fig2-overweight-fat-over-thin | agree: metadata_insufficient | Cells 13, 15 to 19: the events do not fit the images. |
| roi-acc-group-effect | agree: metadata_insufficient | The direction in each condition needs fat and thin apart, and even the body and control labels are inferred. The narrowed reason is correct. |
| roi-eba-interaction, roi-fba-interaction, roi-right-ipl-interaction, roi-dlpfc-interaction, roi-left-amygdala-interaction, roi-left-mpfc-interaction | agree: metadata_insufficient | Each needs fat minus thin. |
| simple-average-weight-thin-over-fat, simple-overweight-fat-over-thin, overweight-amygdala-dlpfc-trend | agree: metadata_insufficient | Same. |
| table2-amygdala-mediation, table2-dlpfc-no-mediation, fig5-npsf-correlations, no-other-npsf-correlations | agree: data_missing | No BMI or NPS-F. |

**Assumptions.** No outcome is marked `assumed: true`, and none needs to be. The inference that strong blocks are bodies and weak blocks are control is stated, is reasonable, and decides no outcome.

**Independent check.** I refitted the shared EBA course printed in cell 20 with my own code.
- The shares are 0.300 (events file), 0.255 (paper) and 0.881 (20 s cycle), matching cell 15.
- All 28 amplitudes match cell 18, and the ten weak cycles match cell 19.
- The printed participant courses average to the shared course within rounding.

**Claims file.** I found no misreading of the paper that changes a test.

## 2. Sentences against the outputs

The "Result:" conclusions, the Summary, the README and the notes agree with the printed numbers, except for the points below. None changes an outcome.

**Not supported, or too broad**

1. **Attempt record, finding 4:** "Five participants moved by more than the paper's exclusion limit of 1 mm in any of six directions".
   - Cell 22 shows four over 1 mm. sub-19 shifts 0.73 mm and turns 1.18 degrees.
   - The finding's later text, cell 23 and the Summary have it right.
2. **Cell 35:** "Strong blocks activate bilateral EBA and FBA in both groups". The perceptive note says the same.
   - Cell 34 supports this for all 26 participants only.
   - Without the five who moved, the average weight group has bilateral FBA in 1 of 16 rows and no surviving FBA voxel in 9.
   - Add "with all 26 participants".
3. **Cell 36:** "The processing gives the same numbers when repeated on one machine." No output shows this.
4. **Cell 36:** the change between runs altered the trend counts "and no other count of the criteria". The trend note's "The first run ... gave 8, 0 and 4" has the same problem.
   - This notebook prints only the second run, so neither can be checked here.
   - The 7.98 agrees with my round-1 report, and the 8.29 with cell 33 (8.286, last cycle as a weak block).
5. **Cell 36:** "The events file disagrees with the paper after 244 s".
   - Cell 10 shows the first difference at 260 s, where the paper has a block and the file has no event until 270 s.
6. **Cell 27:** "This is what labels unrelated to the images would give". This is an interpretation that no output tests.
   - Cell 26 also shows many surviving voxels under these labels, for example 1774 positive and 810 negative for O-W fat-control.
   - Limit the sentence to the failure to meet the criteria.

**Imprecise**

7. **README, cells 0 and 36, and finding 1:** the events file is said to have 18 blocks "30 s apart". Cell 10 shows one step of 40 s, as finding 3 says.
8. **Cell 0:** "The visual response that all 26 participants share" lacks the caveat for sub-03 and sub-19 given in cell 21, the README and finding 1.
9. **Note on fig2-average-weight-thin-over-fat:** "processing (a), 277 voxels" holds for the nonlinear normalisation. The affine one gives 115 (cell 26).
10. **README:** "It takes about 13 minutes." The only printed time is 10.7 minutes, for preprocessing (cell 2).

**Round-1 reasons.** The record states my reasons in my own words for all 25 claims.
- Each "Same." is expanded with the correct earlier reason, and the expansion is marked as such.
- The summary of B1 under roi-acc-group-effect is accurate.
- The author's responses there match cell 33: 2 of 32, and 17 of 32 (2 plus 15).

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, ACC dismissed too broadly | Resolved. The reason is narrowed and 64 combinations are shown (cell 33). |
| B2, triplet structure | Resolved (cells 19 and 21), with the caveat that it was noticed after the fact. |
| B3, last cycle | Resolved. It is modelled as rest, with the weak-block variant shown. |
| B4, 28 against 18 parameters; period chosen on all participants | Resolved (cell 17). |
| B5, weak participants | Resolved in cells 16, 19 and 21. Cell 0 still lacks the caveat. |
| B6, head motion | Resolved in the notebook. Finding 4's first sentence is wrong (section 2, item 1). |
| B7, FDR voxels | Resolved (cells 15 and 25, and the deviations). |
| B8, criterion tables look like outcomes | Resolved. "NOT outcomes" is printed in cells 26, 29 and 34. |
| B9, sidecar wording | Resolved (cell 11 and finding 8). |
| C, time courses as text | Resolved (cell 20). I refitted the shared course. |
| C, amplitudes per participant | Resolved (cell 19). |
| C, ACC and body maps under other readings | Resolved (cells 33 and 34). |
| C, registration slices and end-to-end check | Resolved (cell 6). The end-to-end check covers one participant. |

**What remains that bears on a conclusion:** nothing that bears on an outcome. The one exploratory conclusion to qualify is item 2 of section 2. The other items are wording corrections.

## 4. Critical findings

One finding is rated `critical`: **number 1**, "The events file does not describe the images."

**Do the outputs show it?** Yes, but not all in the cell it names. The `finding-schedule` tag is on cell 13 alone.

| Part of the statement | Cell |
|---|---|
| Raw images of six participants: 0.59, 0.33, 0.18 | 13 (the named cell) |
| Preprocessed EBA of all 26: 0.88, 0.30, 0.26; blocks of 15 s from 8 s | 15 |
| No shift or stretch above 0.21 | 16 (0.213) |
| sub-03 and sub-19 weak | 16 |
| 18 strong and 10 weak responses | 18 |
| Nine groups of three with one weak response each | 19 |
| 18 blocks of 14 s, 12 of them bodies | 10 for the count and onsets |

- The named cell shows the core of the finding, which is that the 20 s cycle fits the raw images far better than the events file.
- The other numbers are in cells tagged `schedule`. The finding should name that tag too, as the outcome notes already do.

**Versions.**
- 00002 is shown directly.
- For 00001, cell 4 shows that only `CHANGES` and `dataset_description.json` differ, so the same images and events file carry the problem. This supports listing both versions.
- No `fixed_in` is given, and none is claimed.

**Rating.** `critical` is right. The file is well formed and agrees broadly with the paper, and no deposited file warns of the mismatch. An analysis that takes it as given compares conditions at the wrong times. The 40 s step and the overrun (finding 3) are visible in the file, but they do not reveal the 20 s schedule.
