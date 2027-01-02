# Verifier report, round 2: kobayashi-2022-01

**Counts, from the claims file and the attempt record.** There are 25 claims: 19 reproduced, 2 partially reproduced and 4 not reproduced. The claim ids match in both files. I ran no analysis. The checks below use the printed outputs, the code, the paper's text and the 34 stored images.

## 1. Outcomes

I agree with all 25 stated outcomes.

| Claims | Stated outcome | My view |
|---|---|---|
| 16 of the 17 behavioural claims | reproduced | Agree. The values and P match `behavior.ipynb` cells 11 to 59, and no outcome changes with the seed. |
| fig1c-disadv-competence-stronger | not reproduced | Agree. P is .0508, and .0511 with 400,000 permutations. The record correctly marks it seed-sensitive and calls it a missed threshold with a matching number. |
| fig2b-ofc-trait | not reproduced | Agree. P is .123 (adopted) and .443 (main), and it fails under all five seeds. |
| fig2b-mentalizing-trait | partially reproduced | Agree, but this rests on a choice. Reading (b) in the adopted maps would give "reproduced" under all five seeds. Reading (a) gives one of two regions, with the left STS at .0474 to .0552. |
| fig2b-frontal-trait | partially reproduced | Agree, with a caveat on the group mask (section 3, item 1). |
| tables1-peaks | not reproduced | Agree. |
| disc-no-mpfc-trait, disc-no-hippocampus-trait | reproduced | Agree. |
| fig3b-ofc-predicts-choice | not reproduced | Agree, as a weak test. |
| fig3b-other-regions-no-choice | reproduced | Agree, as weak support. |

**Assumptions (`assumed: true`, all 8 imaging claims).** Each is stated, and each is reasonable.
- **Gray matter above 0.1 with training-run covariance.** It was chosen by agreement with the deposited maps (.773, against .760 for the next reading, better in 31 of 32), not by which regions pass. The main reading is shown beside it.
- **Reading (a) for the mentalizing claim.** It is stated. The claims file lists (a) first but does not rank it above (b), so this is the author's choice. tables1-peaks uses (b), which is also stated.
- **Masks from the deposited maps, Harvard-Oxford labels and reconstructed character lines.** All are stated and reasonable.

**Claims file.** I found no new misreading of the paper. My two round-1 remarks still stand: the code keeps one choice per repeated pair, and the OSF data folder was not opened.

## 2. Sentences against the printed outputs

All the "**Result:" numbers agree with the outputs. These sentences are not supported, or need a correction:

1. **README, "Running it": "up to four processes of 3 GB each".** `fmri_rsa.ipynb` cell 5 prints "most memory in one process 3.9 GB".
2. **fmri cell 13: "The claims of presence use the reading whose maps agree best with the deposited ones".** The README and the Summary (cell 44) say the same.
   - This is not true of fig3b-ofc-predicts-choice, a claim of presence that is judged on the main reading (cell 39).
   - The adopted reading gives mean z .047, corrected P .297 and P alone .006. The outcome does not change, but the text should say "the trait claims".
3. **fmri cell 40: "there is a weak tendency in the reported direction"** (also in the record's note). The main-reading output does not support this well.
   - Cell 39 prints a range up to .598, and own choices above others' in only 17 of 31 participants.
   - Without that one participant, the mean of .0236 falls to about .0045 (my arithmetic).
   - The text should say that the mean rests largely on one participant.
4. **fmri cell 23: "The result at the right PMC thus depends on how gray matter is defined".** This is incomplete. Cell 12 shows that it also depends on the covariance (.050 pooled, .081 training run) and on the group mask (.050*, below .05, with the template mask). The record mentions the covariance but not the group mask.
5. **fmri cell 28: visual-cortex clusters are "2,216 of 3,250 in the main one".** Cell 29 shows that 68 of these voxels are a cluster at [2, -54, -12] with "no label". The lingual cluster has 2,148.
6. **Record, deviations of the two `disc-` claims: "No mask, and a cut at 0.3 of the brain's median, are run as variants".** My round-1 reasons for these claims are answered in the same words.
   - Cells 31 and 34 print only the main, adopted and deposited maps, so neither variant is shown for these regions.
   - For the fig3b claims only the no-mask variant appears (cells 39 and 42), not the 0.3 cut.
   - The name-alone count is likewise not shown for the `disc-` or fig3b claims.
7. **Record, finding 2: "Counting every trial moves the paper's 22 printed correlations by up to 0.049".** In `behavior.ipynb` cell 7, .049 is the largest distance from the printed values. The largest move between the two rules is .050 (15-9, warmth).
8. **Record, tables1-peaks `measured`.** The right PMC entry, 4.79, lies within tolerance of 4.47 but is counted as a miss because there is no cluster. The note explains this, but an automatic comparison would count three T values rather than two.

**Round-1 reasons.** All 25 are in my words. Two differ only in that my outcome qualifiers, "borderline" and "weak test", were moved into the reason. Both `agrees: false` entries are fair.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Adopted against main reading | Resolved. Both are shown under five seeds, and two outcomes were changed. |
| 2. Unstated signal mask | Resolved for the trait claims (cells 8 and 12). Not shown for the `disc-` regions. |
| 3. OFC failure and the missing T1 images | Resolved. It is stated as a pipeline failure. |
| 4. fig3b masks | Resolved as far as possible. Trait signal and nonlinear placement were added. The criterion question is said to be with a reader, in a file I do not have. |
| 5. Outcome on the .05 line | Resolved. |
| 6. Timing | Resolved. A -2 s shift lowers agreement in 32 of 32 (.760 to .465), and no region passes. |
| 7. Derivative scaling | Resolved (.520, OFC P .079). |
| 8. Extra clusters | Resolved (cell 29). Their cause is stated as unknown. |
| 9. Combined readings | Resolved. |
| 10, 11. Claims file | Said to be passed to a reader. I cannot check this. |
| 12. Motion | Resolved. The same regions are found without the three participants. |

**What remains that bears on a conclusion**
1. **Group mask for the frontal claim.** With the adopted maps and the template mask, a reading the claims file allows, cell 12 has all three frontal regions below .05 under (b). That would be "reproduced". It is one seed, with the PMC at the threshold. The conclusion should mention it.
2. **The OFC "tendency" in fig3b** rests largely on one participant (section 2, item 3).
3. **Coverage of the medial prefrontal cortex.** Cell 31 reports 991 of 991 voxels "tested", but this counts nonzero voxels of smoothed maps.
   - Cell 8 shows that the signal mask drops much inferior frontal tissue, and the frontal medial label is centred at z = -20.
   - The number of native voxels behind region (a), and its P without the mask, should be printed.
   - The deposited maps also show nothing there (P .261), so I do not expect the outcome to change.

## 4. Findings

**No finding is rated `critical`**, and I see none that should be. None gives `versions` or `fixed_in`.

| No. | Rating | Comment |
|---|---|---|
| 1, T1 images missing | major | fmri cell 3 shows it: 32 of 32 answer 404, and all 64 BOLD runs answer 206. The rating is right. "Unversioned copies were not looked for" can be updated, since my round-1 check found 404 there too. |
| 2, repeated pairs | major | `behavior.ipynb` cell 6 shows the counts, cell 4 the match with the logs, and cell 7 the effect. I would rate it **minor**: it is evident from the events files and easy to work around. Counting every trial would change one outcome, figs2b-disadv-competence-by-payoff, to partial (9-15: -.249, outside .028). |
| 3, side of the equal option | minor | `behavior.ipynb` cell 4 shows it. The kind `metadata_error` looks wrong: the logs agree with the dataset's description, so the error is in the paper's Methods. |
| 4 to 8 | none | No. 4 and no. 8 name no cell, and no output shows them. |

The output name `sanity` is ambiguous. It tags `behavior.ipynb` cells 3 and 4, and fmri cells 6 and 10. This affects findings 3 and 7.

## 5. Plots

I opened all 34 images. None contradicts the printed numbers, and every claim and both `major` findings have a plot. These have problems:

- **fmri cell 6, left panel.** The legend covers the peak at -2 s, which is the point that cell 7 discusses.
- **fmri cell 8.** The left OFC marker is on the right of each image, while cells 15, 19 and 22 show left on the left. None of these has a left/right label, so a reader could take it for the wrong hemisphere.
- **fmri cell 22.** It shows only the adopted and deposited maps. The main reading, where the right PMC is strongest (P .002), is not plotted, though the conclusion turns on that contrast.
- **fmri cell 29.** There is no colour bar; the scale is given only in the title.
- **fmri cell 31, right panel.** The legend hides part of the curve for region (a).
- **`behavior.ipynb` scatter plots (cells 14, 17, 23, 26, 32, 35, 41, 44, 50 and 56).** Many recipient names overlap and cannot be read. The points and lines are clear.

The plot in fmri cell 39 is sound, and it shows the outlying participant described in section 2, item 3.
