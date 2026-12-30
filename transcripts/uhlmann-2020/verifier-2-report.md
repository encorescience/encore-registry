**Verification report, round 2: Uhlmann et al. 2020 (doi:10.1002/hbm.24958), Zenodo 2621302**

The claims file and the attempt record each hold 25 claims: 23 stated as reproduced and 2 as blocked. I checked printed outputs only and did not re-run the notebook. Cell indices start at 0 and refer to the current notebook.

## 1. Outcomes

I agree with all 25 stated outcomes.

| Claim | Stated | Agree | Basis |
|---|---|---|---|
| fig3b-threshold-agency | reproduced | yes | Cell 24: 228.80 and 183.10 ms, F = 20.7625, p = .0002 |
| fig3b-threshold-agency-self | reproduced | yes | Cell 24: 222.88 and 184.63 ms, F = 7.524, p = .0119 |
| fig3b-threshold-agency-other | reproduced | yes | Cell 24: 234.72 and 181.56 ms, F = 23.599, p = .0001 |
| threshold-no-hand-identity-effect | reproduced | yes | Cell 24: p = .671 |
| threshold-no-interaction | reproduced | yes | Cell 24: p = .332, −14.92 ms |
| slope-no-effects | reproduced | yes, with the stated caveat | Cell 38: deposited p = .398, .125, .320; refit (b) standard deviation, hand identity p = .048 |
| movement-duration-no-difference | reproduced | yes | Cell 41: p = .820 on valid trials, .833 on all logged durations |
| ownership-rating-self-higher | reproduced | yes | Cell 45: 7.609 and 4.826, t = 3.959, p = .0007 |
| tables1-hands-distinguishable | reproduced | yes | Cell 45: 2.739 and 1.696 |
| prep-threshold-no-effects | reproduced | yes | Cell 49: p = .201, .390, .177 |
| prep-slope-no-effects | reproduced | yes | Cell 50: p = .362, .157, .184 |
| figs1-prep-threshold-direction | reproduced | yes | Cell 49: 201.3 and 184.1 ms |
| table1-passive-over-active | reproduced | yes | Cell 53: four clusters and both extra maxima, all exact |
| passive-over-active-visual-areas | reproduced | yes, at the margin as stated | Cell 57: 14 of 14 regions, left cuneus 1 voxel |
| table1-active-over-passive-none | blocked: data_missing | yes | Cell 61: largest computable T is 2.805; most of the brain is undetermined |
| table1-other-over-self | reproduced | yes | Cell 66: three clusters exact; 52, 12 and 7 voxels in the named regions |
| table1-self-over-other | blocked: data_missing | yes | Cell 14: no such map, and no negative values in the reverse map |
| table2-interaction-parietal | reproduced | yes | Cell 70: three clusters exact |
| table2-interaction-frontal | reproduced | yes | Cell 70: four clusters exact |
| table2-interaction-temporal | reproduced | yes | Cell 70: T = 4.17, 89 voxels |
| interaction-not-in-sensory-areas | reproduced | yes | Cell 73: 0 of 39 maxima in a sensory region |
| fig5b-interaction-pattern | reproduced | yes | Cell 77: 8 of 8 clusters |
| figs2-overlap-with-agency | reproduced | yes | Cell 81: seven of seven within tolerance |
| figs2-no-overlap-with-other-over-self | reproduced | yes | Cell 84: 0 shared voxels |
| tables2-precentral-over-baseline | reproduced | yes | Cell 88: T = 12.77 and 12.95 at the printed voxels |

**Assumptions.** No outcome is marked `assumed: true`, and I think that is correct.
- Behavioural outcomes rest on the authors' deposited fits, as the claims file directs.
- Map outcomes use the authors' maps. Their headers give T = 3.185, which matches 88 degrees of freedom (cell 6), the reading the claims file makes decisive.
- The two eigenvariate assumptions the claims file asks for are stated in cell 76 and in the record. The outcome does not depend on them, because the authors' own extracted values are used.

**The new partial test (cells 60 to 62) is sound.**
- The fit error is 1.7e-06 across 1,742 voxels, and it holds when fitted on one half and checked on the other.
- The coefficients 1.0854 and 1.1003 imply a correlation of about 0.58 between the two condition estimates. This is a possible value and explains why the 1/√2 approximation I suggested gave T values that were too small.
- Blocked remains the right outcome.

**Claims file.** I found no misreading of the paper in the passages I checked. Its GROUP MAPS note says reading (b) "is run and shown". The deposit does not allow that, and cell 7 and the record say so.

## 2. Sentences against outputs

The numbers in the result conclusions, the Summary, the README and the notes match the outputs, except for the items below. None affects an outcome.

1. **README: "every row of Tables 1, 2 and S2 against the maps and the AAL atlas".** Not supported. Cell 8 checks 73 rows and leaves out the Self > Other row of Table 1, which has no map. Cell 9 states this correctly ("for which a map is deposited").

2. **README: "It takes about five minutes, nearly all of it the 188 refits."** Not supported. Cell 19 prints 150 s for the refits, and the execution timestamps span about 2 min 50 s for the whole notebook.

3. **Record, movement-duration notes: "the readme says such trials were kept".** The same point is in the round-1 response ("which the readme says was intended"). Cell 4 prints only the start of that sentence, "These trials were", and cuts off the rest. The claim may be true, but no output shows it.

4. **Cell 42: "the readme and this match place them in the fMRI session".** The same point is in the record's deviation ("The readme says the fMRI file is the one behind the durations"). The readme lines in cell 4 name sections 2.4, 2.6 and 3.1 but no file or session. The exact match and the missing duration column in the preparatory file (cell 41) do support the conclusion.

5. **Record, finding 5: "in 1/ms, as the record's readme says".** The printed readme line gives the definition but no unit. The unit is supported by the refits in cell 19.

6. **Cell 74 and record: "Two voxels of one cluster".** Cell 73 prints the two voxels but not which cluster or clusters they belong to.

7. **Cell 42 and record: the all-durations values are "the printed ones".** The notebook has t = −0.214 and the paper prints 0.214. Only the order of subtraction differs.

**My round-1 reasons in the record.** They are given in my words, condensed, with the correct agreement and outcome for all 25 claims. The `reviewed` text describes what I did accurately. Three things are left out, none of which changes a reason:
- the 1.4 ms detail from problem 4
- the GROUP MAPS remark from problem 12
- the list of what I could not check

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Slope definition and p = .048 | Resolved. Stated in cell 39, the Summary, the README, the notes and two findings. |
| 2. Partial test from the baseline maps | Resolved (cells 60 to 62). |
| 3. One voxel in left cuneus | Resolved. Counts and the alternative minimums are given (cells 57 and 58). |
| 4. Refit (b) F values outside tolerance | Resolved as disclosure (cells 28 and 32). The authors' fitting options remain unknown. |
| 5. Other-hand reversal | Resolved (cell 79). |
| 6. Eigenvariate assumptions | Resolved (cell 76). |
| 7. Missing durations | Resolved on the counts (cell 41: 109 of 120 not excluded). The readme's reason is not printed (section 2, item 3). |
| 8. Excluded trial in one preparatory fit | Resolved (cell 22 and finding 3). |
| 9. 201.3 against 200 ms | Resolved (cell 51). |
| 10. AAL2 coverage | Resolved. Cell 11 shows no differing voxels in the listed regions, and the docstring is corrected. |
| 11. Psignifit port and version | Resolved. Cell 1 prints 4.3, and the port is listed as a deviation. |
| 12. Claims file remarks | Resolved for the missing criterion. The GROUP MAPS wording is unchanged and harmless. |
| Listing of zip contents | Resolved. Cell 14 lists every file, and no participant image is present. |

**What remains that bears on a conclusion**
- **slope-no-effects:** the result for hand identity depends on how the asymptotes are treated. Only the authors can settle this, and the record asks them.
- **passive-over-active-visual-areas:** the outcome rests on one voxel and on the criterion counting any voxel.
- **Map claims:** they show that the deposited maps match the tables. They do not test the group analysis. The notebook, README and record all say so.

All three are disclosed, so no change to an outcome is needed. The README and readme-quotation points in section 2 are text corrections.

## 4. Critical findings

No finding is rated `critical`, and I would not rate any of them so.

The three findings with a severity are rated correctly, and their named cells show them:
- **Finding 1, `major` (cell 14):** thresholded maps only, no participant images and no reverse contrasts. This visibly blocks the group analysis. The 83-voxel extent is printed in cell 6, not cell 14.
- **Finding 2, `minor` (cell 16):** `MedFG_left.txt` belongs to a cluster peaking at (4, 54, −14), with 82 voxels right of the midline, 3 left and 13 on it. The map and Table 2 both reveal the wrong side.
- **Finding 3, `minor` (cell 22):** the deposited threshold is 255.24 ms. Refits give 255.14 with the excluded trial and 246.52 without it.

Findings 4 to 7 have no severity. Cells 38, 50 and 91 show what findings 5, 6 and 7 state, apart from the readme unit in section 2, item 5. Finding 4 names the refits cell (19), which shows the threshold counts, but its p = .086 and .048 are printed in cell 38. No finding gives `versions` or `fixed_in`.
