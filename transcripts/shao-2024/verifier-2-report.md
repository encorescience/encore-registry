# Verifier report, round 2: Shao et al. 2024 (ds005529 v1.0.1)

Cell numbers are 0-based indices in the round-2 notebook. I did not re-run it or download any data.

**Main problem.** The conclusions, Summary, README and record were not updated to the re-executed outputs. One outcome flips, hippocampal CBF (fig2f), and about 15 conclusions quote numbers that the notebook no longer prints. The code's own tally (cell 153) is 20 reproduced, 16 partial and 3 not. The record, README and cell 154 say 19, 17 and 3.

## 1. Outcomes and assumptions

The claims file and the record both hold 39 claims. I agree with 38 outcomes and disagree with one.

**Disagree: `fig2f-hippocampus-cbf-age-by-sex`.**
- The record says partially reproduced. Cell 56 prints "1 of 10 readings meet the criterion", "+0: 1, reproduced" and the same at all five seeds, then "Outcome by the criterion: reproduced".
- By the criterion the outcome is **reproduced**, but it is fragile:
  - Only one reading holds (gray matter voxels, cross-validation, race as candidate): -0.127, p = 0.00077.
  - The adopted reading has no age x sex term.
  - No reading holds with one scan per person.
- `seed_sensitive: true` is also not what this run shows. The outcome changed between runs, not between seeds.

**Agree, with a correction to the record**

| Claim | Correction |
|---|---|
| fig1b-gm-kw-no-sex-difference | Readings now disagree (1 of 23 holds), so the criterion requires `assumed: true`. `seed_sensitive: false` is doubtful: the same data and model hold no age x sex term at 2 of 5 other seeds (cell 24). |
| fig1d-gm-cbf-higher-in-females | The change to reproduced is defensible, because the criterion asks for "the sex term" and the sex main effect is a listed reading. Confidence is low: it holds at 3 of 5 seeds, and never in the adopted reading. |
| fig5b-cbf-age-by-sex-clusters | The "all" mask with face connectivity finds 2 of 3 regions (cell 130). The outcome rests on mask or connectivity and should be `assumed: true`. |

**Assumptions already marked `assumed: true`**
- All are stated, and I find them reasonable.
- The weakest is voxels as the ANOVA unit (fig3-att). The record says so properly.
- The mask reason for fig5a is stated with a wrong count (see section 2).
- The sex-main-effect assumption carries a false sentence for fig2b: "With the main effect the term is mostly not significant". Cell 44 shows it significant in all 8 readings.

**Claims file.** All quotes are found in the paper text or the supplement. I found no misreading.

## 2. Sentences the outputs do not support

**Conclusions.** The record's notes repeat these unless stated.

| Conclusion cell | Text | Output |
|---|---|---|
| 25 | "In all 24 readings … holds a significant age x sex term" | 1 of 23 readings holds none (cell 24) |
| 34 | "4, 0, 1, 1 and 1 readings hold"; only "the seed plus 1000" would be partial | 4/0/1/1/0; +1000 and +4000 are both partial (cell 33) |
| 42 | "26 of 29 readings keep an age x sex term" | 30 of 31 (cell 41) |
| 51 | "14 of 15 readings keep an age x sex term"; p = 0.46 | 16 of 16; p = 0.454 (cell 50) |
| 54 | "The adopted reading has males declining by 0.93 per year after 62" | The adopted model is empty, and its plotted lines are flat (cell 53) |
| 57 | "Partially reproduced"; "5 of 10 readings"; "none meets the criterion at the claim's seed. One does at the seed plus 3000" | Reproduced; 4 of 10; one holds at every seed (cell 56) |
| 71 | "6 to 10 over the five seeds"; "best of 192 readings gives 16"; "best at any of the five seeds is 17" | 7 to 10; 14; 16 (cell 70) |
| 74 | "best reading has 8 regions … (7 or 8 over the five seeds)"; "Each step gives a partial reproduction"; "p below 1e-4 in all" | 7, and 6 to 7 over seeds. At +1000 and +2000 step A is below the cut-off of 7. Putamen with gray matter voxels has p = 0.000104 (cell 73) |
| 77 | "one or two over the five seeds"; "3 to 6 in the others" | 1 to 3; the fewest is 4 (cell 76) |
| 93 | Voxel differences "8.7, 4.1 and 4.2%" | The first is 8.64 (cell 92) |
| 116 | "49581 voxels"; 771; 4503 | 49766; 785; 4504 (cell 115) |
| 122 | "52% in the mask covered by all scans" | 51% (cell 121) |
| 128 | 423, 3105 and 3437 voxels, 33 medial | 428, 2998, 3357 and 35 (cell 127) |
| 128 | "4 of the paper's 15 locations lie outside the smaller one" | 5 of 15 (cell 113). Also wrong in `claims.py` and the record's deviation |
| 131 | 679, 162, 329 and 1211 voxels; frontal mean T -2.4; T -1.81 | 692, 166, 212 and 932; -2.53; -1.85 (cells 130, 113) |
| 131 | "under both masks, all kinds of connectivity" | False for "all" with faces: hippocampus 0 (cell 130) |
| 131 | "89 voxels or more lie in the inferior frontal gyrus, its opercular part above all, under every mask and connectivity" | False. With faces, "all" has 0. The adopted reading has 70, all orbital, and 0 opercular (cell 130) |
| 134 | 798, 2925 and 740 voxels; T -2.68, -3.52, -2.14 | 816, 2924 and 739; -2.64, -3.49, -2.12 (cells 133, 113) |

Last-digit mismatches that change nothing:
- Cell 22: CI bound -0.26, printed -0.254.
- Cell 62: precuneus p 0.022, printed 0.0214.
- Cell 68: putamen p 0.083, printed 0.081.
- Cell 148: parietal p 0.023, printed 0.0224.

**Other notebook text**
- **Cell 8:** "their fit to the priors is ordinary" is wrong for sub-090. Its `affine_r` of 0.891 is the lowest of all 186 scans (cells 5, 7).
- **Cell 19:** "agree on the size of the sex differences in … ATT" is too strong. ACC is 96 against 68 ms, and putamen 93 against 47 ms (cell 18).
- **Cell 25:** "chance selection is an unlikely cause" cites only cross-validation (2 of 40). With GCV it is 10 of 40 (cell 16).

**Summary (cell 154)**
- "19 claims are reproduced, 17 partially reproduced" should be 20 and 16. The fig2f row is wrong.
- "Gray matter kw has an age x sex term in every reading" is wrong (22 of 23).
- The other sentences hold.

**README**
- The hippocampus CBF row is wrong.
- "About 50 minutes" does not match the printed 38 (cell 153).
- The listed check that the T1w header agrees with the maps is not printed in any cell.

**Record only**
- The fig5b response, "89 to 217 voxels", should read 0 to 209.
- The supp1b response, "8 of 12", should read 7.

**My round-1 reasons** are given in my own words for all 39 claims. Three carry an added "Marked …" that reflects my wording. Their cell numbers refer to the round-1 notebook, which the record should say. The record is right that my introduction miscounted: my table gives 18, 18 and 3, not 15, 21 and 3.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 sex offset against age x sex | Resolved. The averaged difference is shown and "weak evidence" is stated. |
| B2 both slopes required | Resolved. It is stated as an assumption, with the alternatives shown. |
| B3 split at 63/64 | Resolved. No outcome changes. |
| B4 mask choice | Resolved, except for the count (5, not 4). |
| B5 frontal labels | **Not resolved.** The breakdown was added, but the new output contradicts the conclusion drawn from it. |
| B6 seed dependence | **Partly resolved.** The spread is given, but the numbers are out of date. |
| B7 voxel ANOVA | Resolved. |
| B8 repeat scans | Resolved by disclosure. |
| B9 normalization quality | Resolved, except for sub-090. |
| B10 data oddities | Resolved (cell 136). |
| B11 ATT simulation | Resolved. |
| Adopted readings fixed in advance | Resolved. The record now admits they were not chosen blind. |

**What remains that bears on a conclusion**
1. Correct fig2f and the totals, and regenerate every quoted number from the deposited outputs.
2. Results change between runs although registration seeds and threads are fixed. Voxel counts, MARS models and one outcome moved. The cause is not identified, and the five seeds do not cover it. This must be stated, above all for fig2f and fig1d.
3. Rewrite the fig5b conclusion. In the adopted reading the frontal overlap is 212 voxels, mostly orbital, olfactory and rectus. None is opercular, where the paper's location lies.
4. Correct the `assumed` and `seed_sensitive` flags listed in section 1.

Agreement with SAS MARS remains untested. The record says so.

## 4. Critical findings

**Finding 1 (repeat scans)** is the only one rated `critical`. It names `finding-repeat-scans`, which is cell 10.
- **Shown in cell 10:**
  - the 8 groups, with identical T1w checksum, age, sex, race and ICV
  - M0 correlations of at least 0.978 within groups, and at most 0.944 between persons
  - differing kw maps (r = 0.858 to 0.956)
  - 18 scans of 8 persons, and 176 persons in all
- **Not shown:** "no file says that scans repeat". No cell prints the README, `CHANGES` or dataset description.
- **Versions:** cell 10 reads 1.0.1 only. Cell 14 shows that 1.0.0 differs only in `CHANGES`, `README` and `dataset_description.json`, so the problem is in both. No `fixed_in` is given.
- **Rating:** `critical` is right. Scans of one person are filed as separate subjects with nothing to flag it, and an analysis by subject treats them as independent.

The `major` finding (M0 headers, cell 11) is shown as stated, and I would keep that rating.

## 5. Plots

I opened all 44 images. Every claim cell has a plot, and so do the critical and major findings.

**Misleading or incomplete**
- **Cell 56:** the left panel shows the adopted reading, which has no age x sex term. The reading that decides the printed outcome is not plotted.
- **Cell 53:** the plot agrees with the output but contradicts conclusion 54.
- **Cells 21 and 24:** both are labelled "adopted reading" for gray matter kw but show different curves, because the seeds differ. The labels should say so.
- **Cell 118:** nearly the whole brain is significant, so the black outlines surround the non-significant holes. The title "Black outline: significant clusters" invites the opposite reading.
- **Cell 133:** the outlined clusters have the sign opposite to the claim, and the title does not say so.
- **Cell 101:** there is no line at the 2.2% bound, so the GM+WM point beyond it (-2.35%) is not apparent.
- **Cells 30 and 36:** the residual axes are cut and do not start at zero. In cell 30 this makes a difference of about 1% between ages 14 and 40 look structured.
- **Cells 115, 118, 121, 127, 130 and 133:** left and right are not marked.
- **Cell 10:** the two kw maps have no color bar.

**Result not shown**
- **Cells 61, 70, 73 and 76:** the plots show only step B or added-term estimates. The step A counts that decide cells 61 and 70, and that count in 73 and 76, have no plot.

The remaining plots agree with the printed numbers and can be read.
