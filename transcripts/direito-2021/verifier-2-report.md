# Verifier report, round 2: Direito et al. (2021), ds004142 v1.0.1

The claims file has 20 claims. The attempt record gives 10 reproduced, 5 partially reproduced, 2 not reproduced and 3 blocked.

## 1. Outcomes and assumptions

**I agree with all 20 stated outcomes.**

| Claim | Stated | My view |
|---|---|---|
| fig2-target-identified | reproduced, assumed | Agree. 9 of 10 in the two maps with AR(2) and no spike predictors (cell 17). |
| text-target-volume | blocked | Agree. |
| text-threshold-tau | not reproduced | Agree. 0 of 16 readings match (cell 20). |
| table1-condition-clusters | partially, assumed, seed-sensitive | Agree, which changes my round-1 outcome. This run finds 11 of 15 and the cut-off is 12 (cell 41). |
| fig3-reward-salience-clusters | reproduced, assumed | Agree. |
| text-target-no-condition-difference | reproduced | Agree. |
| fig4-success-declines | partially | Agree. |
| text-four-of-ten-modulate | reproduced, assumed | Agree. |
| fig5-response-shape | partially | Agree. |
| fig5-peak-4omi-higher | reproduced, assumed | Agree, as a near tie (+0.0052%). |
| fig6-threshold-unrelated-to-success | not reproduced, assumed, seed-sensitive | Agree on the letter of the criterion only. |
| fig7ab-putamen-active, fig7ab-putamen-4omi-greater | reproduced | Agree with both. |
| fig7cd-insula-4omi-greater | partially, assumed | Agree. |
| fig7ef-dmn-deactivation | reproduced | Agree. |
| fig8-positive-stronger | reproduced | Agree on the criterion. It does not show a response to valence. |
| fig9-valence-betas | partially, assumed | Agree. |
| text-ventral-striatum-valence | reproduced, assumed | Agree, but more fragile than stated (section 2, item 2). |
| text-worse-than-previous-study, text-debriefing-distracting | blocked | Agree with both. |

**Assumptions.** All nine `assumed: true` outcomes state their assumption, and each is reasonable. Two are incomplete:
- **fig5-peak-4omi-higher** names AR(2) only. The largest box also reverses it (-0.0051, cell 70). The note says so, but the box is not listed as an assumption.
- **fig6-threshold-unrelated-to-success** also depends on the box. Two of the four other boxes give no significant correlation (cell 70). The record's note omits this.

**Claims file.** All 19 quotes are in the paper verbatim; fig9 is marked as inferred and has none. I found no new misreading. My round-1 point on fig4 stands: a fall at every step is stricter than "a trend for a slight decrease".

## 2. Sentences against the outputs

The numbers I checked in the conclusions, Summary, README and notes match the outputs, except for the sentences below.

**Bearing on a conclusion**
1. **Cell 27:** "The rise at the end comes from sub-04, the participant who moves most".
   - This is not supported. From NF2 to transfer, t rises by 6.2 in sub-03, 4.2 in sub-08 and 3.9 in sub-04 (my arithmetic from cell 29).
   - Leaving out any one of the three removes the rise. Only leaving out sub-04 also gives a fall at every step.
2. **Cell 68:** "It needs sub-04". **README:** "Reproduced (assumption, depends on sub-04)".
   - This is true but singles out one participant. In cell 67, p is above 0.05 without 01 (0.058), 04 (0.100), 05 (0.093), 08 (0.099), 09 (0.100) or 10 (0.069), and prints as 0.050 without 03.
   - It stays clearly below 0.05 only without 02 or 07. The result depends on nearly every participant.
3. **README:** "With that difference taken away, positive cues no longer give the stronger response."
   - This holds for the mean. By the peak, positive is still higher in 2 of 4 regions in all 8 peak readings (cell 61), which the criterion would call partial. Cell 62 and the record word this correctly.

**Not bearing on a conclusion**

4. **README:** "ten participants who learned to raise the activity". Only 4 of 10 did (cell 29).
5. **README:** "about 25 minutes: 10 to stream and preprocess the images, and most of the rest to repeat the alignment". The outputs print 5.6 min (cell 1) and 7.3 min (cell 73). No total is printed.
6. **Record, fig5-response-shape:** "2OMI peaks at 22 s (0.130%), the last volume of the block". The last volume is at 20 s; 22 s is the next block's onset (cell 32).
7. **Cells 64 and 65:** "The paper does not give its scale". The paper says the betas "are directly related to PSC, considering a percent-transform time course normalization". Only the predictor's scaling is missing.
8. **Record, fig6:** "Both were fixed before this outcome was known". No output can show this.
9. **Cell 74:** "The processor matters as much as the seed". This rests on a run outside this notebook, as the cell says.
10. **Cells 50 and 59:** the p-values come from the spheres, but the text does not say so.
11. **Record, text-worse-than-previous-study:** the statements about the Sousa et al. article are not in any output. I could not check them.

**Round-1 reasons in the record.** They are my reasons, condensed, with the sense kept. The one disagreement (table1) is recorded as such. My point that primary readings were undeclared appears only through the responses ("now declared").

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Primary readings undeclared | Resolved (cell 0) |
| 2. fig6 fragile | Resolved (cells 38, 39) |
| 3. table1 seed and chance level | Resolved. Shared clusters, rule (b) chance (13.7 of 15) and uncovered positions are given (cell 41). |
| 4. Difference before the cue | Resolved (cells 61, 62, 67) |
| 5. No test without sub-04 | Resolved (cells 67, 70), apart from section 2, items 1 and 2 |
| 6. sub-06 kept throughout | Resolved (cell 70) |
| 7. Box size | Resolved (cells 20, 70) |
| 8. 1 mm reading | Resolved (cell 41) |
| 9. Other successful groups in fig5 | Resolved (cell 32) |
| 10. Beta scale in the fig9 plot | Resolved, apart from section 2, item 7 |
| 11. fig4 criterion | Open, put to a reader |

**What remains that bears on a conclusion**
- **The two wordings on sub-04** (section 2, items 1 and 2).
- **The pairing of logs and scans in sub-02.** In NF2 the region follows the other run's log better than its own (0.41 against -0.01, cell 7). Cell 8 says only that the correlation is "near zero or negative". Blocks are rebuilt from these logs, so a swap would alter this participant's NF1 and NF2 results. Fitting each scan with both logs would test it. This is a question, not evidence of a swap.
- **Where the "putamen" clusters lie.** In cell 44's plot they sit mostly medial to the striatum outline. Cell 47 prints no share of voxels inside the putamen. The criterion uses positions, so the fig7ab outcomes stand, but the label needs that number.

## 4. Critical findings

**No finding is rated `critical`.** I would not raise any.
- **sub-06 truncated (major):** right. Cell 10 shows it in both versions, and readers fail visibly.
- **Masks and thresholds absent (major):** right. Cell 11 shows it, and that only four metadata files differ from 1.0.0.
- **Condition labels (major):** right, though the closest to critical, since a literal reading swaps the conditions. The labels `vertical` and `CrossMoving` in the files reveal the problem (cell 12).
- **Two minor findings:** rated correctly. For sub-01's protocol name, the auditory evidence is in cell 7, not in the cell the finding names (cell 14).

## 5. Plots

I opened all 22 images. None contradicts the printed numbers. These mislead or fall short:
- **Cell 41 (table1):** the title promises Table 1's positions, but only 13 of 15 are drawn. Left precentral and left temporopolar, both found, lie outside the slices shown. The color scale starts at 0 although the threshold is 6.9.
- **Cell 44 (fig3):** no slice shows the left ventral striatal cluster or the right precentral peak (F = 63.8), and the five positions are not marked. A slice near z = -8 and one near z = 50 would show them.
- **Cell 55 (fig7cd):** the right panel shows the frontal and insular part, not the whole cluster of the primary reading. No plot compares the insula's difference with the putamen's, which decides the outcome.
- **Cell 58 (fig7ef):** the posterior cingulate panel shows the sphere, while the primary reading is the cluster. Its title says so.
- **Cell 17 (fig2):** the t-values come from the unsmoothed map without spikes or AR(2), which the axis does not say. Peaks from all heights are drawn on one slice. The voxel count that decides the claim is not plotted.
- **Cell 67 (ventral striatum):** readable, but it has no leave-one-out panel like cell 38's, which would show item 2 of section 2.

The plots of the other claims, and cell 10's for the truncated files, are readable and agree with the numbers. The findings in cells 11 and 12 have no plot, and the cells give a fair reason.
