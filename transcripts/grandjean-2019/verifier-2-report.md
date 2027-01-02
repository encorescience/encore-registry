# Verifier report, round 2: Grandjean et al. (2019), OPENNEURO:ds001541 v1.1.3

Counts from the claims file and attempt record: 34 claims and 34 outcomes, with matching ids. There are 11 reproduced, 8 partially reproduced, 2 not reproduced, and 13 blocked (12 data_missing, 1 other). I did not re-run the notebook. Cell numbers count from 0 in the current copy.

## 1. Outcomes and assumptions

I agree with all 34 stated outcomes. Reservations are in the last column.

| Claim | Stated outcome | Agree | Basis and reservation |
|---|---|---|---|
| 12 data_missing claims (fig1c, fig1de, fig1h, fig1k, three figs8, fig3b, fig3cd, fig3e, fig3f, figs10) | blocked | yes | Cell 3 lists only CBV, BOLD and T2w images with sidecars and tables. |
| fmri-minimal-motion | not_reproduced | yes | Cell 21: 0.0078 and 0.0084 mm (a), 0.0026 and 0.0028 mm (b). |
| figs9g-cbv-larger-than-bold | partially_reproduced | yes | Cell 35: ratios 3.03 to 3.65. |
| figs9f-bold-same-pattern | partially_reproduced | yes | Cell 40. Uncorrected reading (b) gives "reproduced" by the letter, with 1 of 16 DRN voxels (7 mice) or 3 of 16 (9 mice). The choice of (a) is stated and reasonable. |
| fig2a-opposite-responses | reproduced | yes | Cell 26. The short DRN COPE (+0.124) is below eYFP (+0.196). The trace is the better evidence. |
| fig2a-rebound-overshoot | reproduced | yes | Cell 29, on the long protocol only. |
| fig2a-adaptation | reproduced | yes | Cell 32. "Not in the DRN" holds in all 12 readings against the scan's baseline and fails in all 12 against the 20 s before each block. The record gives only "the DRN kept in 12". |
| fig2b-cope-by-region | reproduced | yes | Cell 43. |
| fig2c-voxelwise-map | partially_reproduced | yes | Cell 46. |
| figs9e-no-response-without-chr2 | reproduced | yes | Cell 49: smallest adjusted p 0.227. This changes my round-1 view. |
| figs9e-laser-power | reproduced | yes | Cell 52. |
| fig2d-no-correlation-with-projections | reproduced | yes | Cell 57. |
| figs12f-htr1f, fig2e-htr2a, figs12e-htr2c | partially_reproduced | yes | Cells 60, 63, 66: 27.1, 41.5 and 36.1% by energy, all outside tolerance. |
| figs12bc-htr1a-htr1b-no-correlation | reproduced | yes | Cell 69. |
| receptors-better-than-projections | reproduced | yes | Cell 72. |
| fig4b-restraint-blunts-voxelwise | reproduced | yes | Cell 75. |
| fig4c-restraint-blunts-regions | partially_reproduced | yes | Cells 78 and 79. |
| fig4d-blunting-persists | partially_reproduced | yes | Cell 82. |
| figs14-normalised-no-difference | blocked (other) | yes | Cell 85. The stated reason holds for the adopted mask, not for every mask (section 3). |
| fig5b-fluoxetine-voxelwise | reproduced | yes, by the letter | Cell 88. One peri-hippocampal voxel separates this from "partially reproduced". The seed flag is right. |
| fig5c-fluoxetine-regions | not_reproduced | yes | Cell 91. This changes my round-1 view. Reading (a) is consistent with fig4c and fig5b, and the rule of adopting the best-supported reading replaces my "one reading suffices" assumption. |

**Assumptions.** Those marked `assumed: true` are stated and reasonable. Three points need attention:

- **figs14** has no `assumed: true`, although its deviations say "Assumed, as the paper and the dataset give no masks" and its result runs from 37 to 0 of 38 with the mask.
- **fig2c** has no flag either, although it lists the M8a assumption. Its outcome does not depend on it, as M8b agrees.
- **M8b** leaves out sub-620 session 2 run 1 (cell 17). No deviation that describes M8b says so, and the reason given is doubtful (section 4, finding 2).

**Claims file.** I found no new misreading. My two round-1 points stand: the short-protocol rebound test is nearly circular, and reading (b) of M6 has no session term for fluoxetine. The record says both are asked in `questions/grandjean-2019.yaml`, which I do not have.

## 2. Sentences the outputs do not support

The numbers in the "**Result:" cells match the outputs. These sentences do not hold or are not shown:

1. **Cell 95:** "Its 10 ChR2 "mice" are sessions of 5 mice in the files". **Cell 18:** the sessions "add up to the paper's 10 (9 here, with one session missing) but come from 5 mice". **Finding 9:** "The control and laser-power sessions that add up to the 10 mice of Figure 2 come from 5 mice".
   - The 9 deposited sessions come from 5 mice (cell 17). The missing tenth is sub-562 (cell 6), which is not one of those five. The 10 sessions therefore come from 6 mice.
2. **Cell 9:** sub-620 session 2 run 1 is left out "as its onsets are wrong". **Cell 95** and **finding 2** say the same of this scan. Cell 5 does not show it (section 4).
3. **Cell 5 output and finding 2:** "Ordinary scans fit best 4 to 10 s after the listed onset." This is a fixed print string. The cell shows two ordinary scans, at 8 and 6 s. Cell 16 gives a median of 6 s for ChR2 CBV scans, with 105 of 109 between 0 and 14 s.
4. **fig2c deviation in the record:** "Session 573-1, whose images do not reach the DRN". Cell 15 prints 69% of the mask covered. Finding 19 and cell 95 have it right. The code comments in cells 15 and 46 repeat the error.
5. **Finding 19:** "The session cannot be used for the DRN." The eYFP DRN values in cells 26 and 49 (+0.196) include it.
6. **README:** "repeated recordings (by checksum and by motion trace)". No cell prints a motion-trace comparison. The checksums in cell 3 are all different, so they do not reveal the duplicate either. Cell 4 shows it by comparing values.
7. **Finding 8:** the "between 20 and 23 g" of `participants.json` is not printed. Cell 3 prints only 21.2 to 34.5.
8. **Cell 47:** "the critical size is 127 or more in every test". This holds for the increase contrast. Decrease tests in cell 46 go down to 96.
9. **Cells 13 and 95, and the mask deviation in the record:** the fibre is a landmark "the registration does not use". It is not used as a landmark, but `_fit_linear`, `_fit_start` and the SyN step do not mask out the midline, so the dark track is in the images being fitted. The agreement with the atlas DRN is good evidence but not fully independent.
10. **fig2a response in the record:** the old fit set two sessions "about four slices off". Cell 9 says this was "not run here", so no output shows it.

The README outcomes match the record. Its fluoxetine voxel-wise row does not say that the outcome depends on the seed.

**My round-1 reasons.** They are stated faithfully. Two things are missing: that the 9 fluoxetine sessions come from 6 mice (fig5b, fig5c), and that fig5c reading (a) weakens further by mouse.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. DRN mask position | Largely resolved. The tip lies at the top of the atlas DRN in 49 sessions (cell 14). See the first item below. |
| 2. Short rebound test circular | Resolved in the notebook. Open for the claims file. |
| 3. Model misses the DRN timing | Resolved as far as the data allow. Peak test p = 0.133, and 0.057 to 0.149 over the masks (cell 79). |
| 4. figs14 marked blocked after the result | Resolved. The literal result and the timing of the decision are stated. |
| 5. Reading (b) for fluoxetine | Resolved in the notebook. Open for the claims file. |
| 6. eYFP result depends on the seed | Resolved: 0.167 to 0.336 over five registrations. |
| 7. fig4c reading (a) unstable | Resolved for the seed (23 to 28). It is still 0 of 39 without session 620-5, which is stated. |
| 8. Sessions counted as subjects | Stated, with the error in the mouse count above. |
| 9. Motion radius | Open in the paper, asked of the authors. |
| 10, 11. Cluster size, missing regions | Resolved. |
| 12. Software substitutes | Stated. |
| Section C: voxels tested, rebound spread, seed stability of fig5c (c), fig4b (b) and fig5b (b) | Resolved. |

**What remains that bears on a conclusion:**

- **figs14, the reason for the block.** "Not measurable here" holds for the adopted mask. In the fibre's slice the control divisor is +0.157 (p = 0.02) and 0 of 38 areas differ, which would meet the criterion. One slice back it is +0.127 (p = 0.01) and 30 of 38 differ (cell 85). The atlas DRN is centred at slice 1.65 and the fibres at 1.10 (cell 14), so the fibre's slice is a plausible mask. The conclusion should say that the control divisor is measurable under two masks and that they disagree. The block still stands.
- **fig5b and fig5c, where the effect comes from.** Much of the contrast is the controls' response fading. The change from scan 1 is -0.239 with fluoxetine against +0.298 in controls in mPFC, -0.169 against +0.674 in Cg, and -0.157 against +0.325 in Cpu. The fluoxetine group also starts at half the control response in mPFC (-0.66 against -1.30) (cell 91). The conclusions do not say this. The outcomes do not change.
- **fig5b** rests on one voxel. This is stated.
- **The new registration** was adopted after round 1. It changed figs9e-no-response to reproduced and figs12e-htr2c to partially reproduced, and moved fig2a-adaptation from the long to the short protocol. The reason is anatomical and sound, but no comparison of the old and new fits is printed.

**Not checked:** BROCCOLI's source, Figures 2 to 5 of the article PDF, `docs/protocol.md`, and the questions file.

## 4. Findings rated critical

Two findings are rated `critical`, numbers 1 and 2. Neither gives `fixed_in`.

**Finding 1, duplicate BOLD recording (`finding-duplicate-bold`, cell 4).**
- **Shown:** yes. All values are equal, the listed onsets are 152 and 150 s, and the correlations are 0.652 (session 5) and 0.849 (session 6). That session 5 holds the wrong copy is an inference, and it is worded as one.
- **Versions:** both are supported by cell 3, not cell 4. Only `CHANGES` and `dataset_description.json` differ between 1.1.2 and 1.1.3.
- **Rating:** `critical` is right. One recording is deposited as two sessions, and the differing checksums and onsets hide it.

**Finding 2, light onsets of four CBV scans (`finding-event-onsets`, cell 5).**
- **Shown for three scans:** sub-562 session 2 runs 2 and 3 (150 s listed, best 178 and 176 s) and sub-620 session 3 run 3 (134 s listed, best 122 s). Cell 16 agrees, with delays of 28, 28 and -12 s and R2 of 0.65 to 0.71.
- **Not shown for sub-620 session 2 run 1:** the numbers are printed as stated, but they point to an inverted response at the listed onset, not to a wrong onset.
  - The fit at the listed 154 s is -0.62, three times stronger than the "best" +0.21 at 132 s.
  - I ran the notebook's onset fit on noise-free responses. A normal response starting at 132 s gives 1.00 there and only -0.22 at 154 s. An inverted response at 154 s gives -1.00 there and +0.22 near 130 s, which is the observed pattern.
  - Cell 16 puts this scan's best delay at +38 s (192 s), which disagrees with 132 s.
- **Consequence:** this scan should be taken out of the finding or described as a response of opposite sign with unknown cause. Its exclusion from M8b then rests on its response, which the claims file rules out ("No rule is to be made up from the responses"). M8b should be shown with it. No outcome rests on M8b alone.
- **Versions:** both are supported by cell 3, as the events files are the same.
- **Rating:** `critical` is right for the three scans, since the events and images are on different clocks and nothing in the files says so. All three carry the undescribed code o100, which the finding should mention. For the fourth scan I would not give `critical` on this evidence.
