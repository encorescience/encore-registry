# Verifier report, round 2: riefolo-2019-01

I did not download the dataset or re-run the notebooks. I checked every number against the printed outputs, recomputed the docking distances from the printed poses, and looked at published Fig. 3, S4.1 and S4.2. Cell numbers count from 0; "docking" marks cells of `docking_riefolo_2019.ipynb`.

## 1. Outcomes

There are 40 claims in the claims file and 40 outcomes in the record, in the same order: 6 reproduced, 1 not reproduced, and 33 blocked (31 data_missing, 2 methods_underspecified). **I agree with all 40.** Every quote in the claims file is in the paper, and I found no misreading.

| Claim | Agree | Assumption stated and reasonable? |
|---|---|---|
| fig3a-ipx-response | Yes | Yes. The response rule is stated. The second recording passes alone (1.157 against 1.023, cell 24). |
| fig3a-ipx-light-no-effect | Yes, not_reproduced | Stated, but weak and not fully disclosed (see below). |
| fig3bc-trans-pai-activates | Yes | Yes. The failure of exp_5 alone and the use of chosen example cells are both reported. |
| fig3bcd-uv-reduces | Yes | Yes. The unknown measure and the rise under M are both reported. |
| fig3bc-blue-restores | Yes | The rule is stated and reasonable, but a caveat is missing (section 3, point 2). |
| fig3c-diverse-time-courses | Yes | Yes. All 36 threshold sets give the three types (cell 40). |
| picomolar-potency | Yes | Yes. The text says this is activity, not equal potency. |
| figs5-1-docking-pose, tables1-docking-affinity | Yes, blocked | No `assumed` flag. The rotamers are not in the paper, and iperoxo does not redock in either model (docking cell 7). |
| 31 data_missing claims | Yes, blocked | None needed. |

**fig3a-ipx-light-no-effect.** The claims file says event times marked in the dataset are used, and its criterion fails in all 16 rows (cell 27). `not_reproduced` with `assumed: true` is therefore the correct mechanical outcome. The record rightly says it shows no effect of light. Three facts about the chart marks are not disclosed:
- **Bar colour:** the paper uses orange/yellow for PAI. The IPX bar in published Fig. 3a is green. The notebook reads the blocks by the legend's colours but does not say that the bar's colour points to PAI.
- **Bar length:** the bar ends at 14.0 min, before the blue block ends at 15.1 min (cell 11). In the published figure the drug bar runs to the end.
- **Same timing as Fig. S4.1A:** that light-only control has 365 nm at 5 to 10 min and 460 nm at 10 to 15 min, on a 20 min axis. This supports the 5 min reading of the blocks. It also leaves open that the shapes were copied from another chart.

## 2. Sentences against the outputs

The numbers in the conclusions, Summary, README and notes match the outputs, apart from rounding. These sentences are not supported, or only partly:

1. **"The data descriptor cites this result without its data"** (notes of figs4-1a, figs4-2a, figs4-2b, figs4-2c and si43). Cell 11 prints only a few descriptor lines.
   - They support S4.1.
   - The 23:77 line fits the cis results of S4.2 only indirectly.
   - Nothing printed mentions the 3 pM result or the M1 comparison.
   - The same gap affects finding 4 ("and the M1 comparison, which the data descriptor cites as its technical validation") and cell 45 ("The control recordings of Fig. S4.1 and S4.2, which the data descriptor cites as its validation").
2. **"In the two models with the fewest contacts"** (finding 10). Docking cell 5 prints the closest contact, not a count. The two models were chosen because all three tyrosines are turned and no contact is under 2.3 Å. At 2.34 Å they are among the tightest of the 12 allowed.
3. **"The last 20 min of the Fig. 3C sheet ... are the 30 pM IPX recording of the Fig. 3A sheet"** (cell 45, and similar wording in the README). Cell 9 shows this for 7 of that recording's 70 cells. Finding 1 words it correctly.
4. **"its signal stays above baseline for 97% of the period"** (cell 41, cell33). `classify` counts from the first crossing of the level, not over the whole period.
5. **"The receptor's hydrogens had been placed differently on every run"** (two responses in the record). No output shows this, so I could not check it.

**Round-1 reasons.** They are stated faithfully and close to my own words for all 40 claims. The fig3bcd reason leaves out my point that the Fig. 3D sheet does not state its measure, but the author's response covers it. The light claim's entry shows `agrees: true` with `outcome: blocked`. That was correct in round 1, but the outcome has since changed, so it needs a round-2 entry.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, atom order in `pose_xyz` | Resolved. The round-trip error is 0.0001 Å (docking cell 3). My distances from the four printed poses agree within 0.15 Å, and the statement about trans is withdrawn. |
| B2, search for light times | Resolved. The `Overview` text, chart shapes and descriptor passages are printed (cell 11). |
| B3, M rises at 30 pM | Resolved for fig3bcd-uv-reduces (cells 33 and 35). |
| B4, positive control and convergence | Control added. Poor convergence remains and is reported. |
| B5, narrow choice of receptor models | Not changed, but now stated. Acceptable for a blocked claim. |
| B6, first IPX recording not from untreated cells | Resolved (cells 8, 23 and 25). |
| B7, Fig. 3B sheet against the published panel | Resolved (cells 30 and 31). |
| B8, `classify` | Resolved in code. One doubtful label remains (point 4 below). |

**What remains that bears on a conclusion:**

1. **fig3a-ipx-light-no-effect:** add the three facts about the chart marks from section 1. The criterion also asks for the size of the slow rise under 365 nm in published Fig. 3a. Cell 15 gives only "about 1.05 to 1.10", and cell 28 and the notes do not mention the rise.
2. **fig3bc-blue-restores:** at 30 pM the signal was already recovering under UV. M is 0.077 in the last UV minute (cell 33) but 0.061 over the 460 nm period (cell 37). The rule passes because it compares with the mean of the whole UV period. The outcome holds, but cell 38 and the notes should say this, as they do for fig3bcd-uv-reduces.
3. **figs5-1-docking-pose:** the notes and docking cell 12 omit that cis-PAI puts its *iperoxo* end in the site in 2 of 3 runs of m-85/t80/m-85 (3.88 and 3.78 Å, docking cell 11). That is the opposite of the paper's flipped pose. The claim stays blocked, but this belongs beside the statement about trans.
4. **fig3c-diverse-time-courses:** by eye, cell33 under 460 nm is a transient that decays, not a step (cell 40 figure). The step type therefore rests on cell18 alone. The outcome is unchanged.

**Minor, no effect on an outcome:**
- `IPX_PART` can match the benzyl carbon in place of a methyl. This moves the iperoxo centre by up to 0.15 Å in the printed poses.
- In the "chart - 0.5 min" rows of cell 27, reading b averages a single frame.

## 4. Critical findings

Only **finding 1** is rated `critical`: the Fig. 3C sheet, titled 10 pM PAI, ends with IPX data.

- **Does the named cell show it?** Yes for the main statement. The finding names `finding-ipx-in-pai-sheet`, which is cell 9. That cell prints the sheet title, the match of frames 397 to 696 for all seven cells under the same names, and that the sheet never mentions IPX.
- **What the named cell does not show:**
  - The "large late response" is in cell 43 (average peak 1.351).
  - That the cells had PAI before IPX is inferred from the order of the sheet.
  - That they had light before IPX also relies on light times read from the figure.
- **Is `critical` right?** Yes. IPX data are filed under a PAI label with no note, and an analysis of the whole sheet as titled would come out wrong. The only hints are 20 empty frames before the block (cell 5) and the same cell names in another sheet. The finding should mention the empty frames. The paper's own 25 min window is not affected.
- **Versions:** the finding gives no `versions` or `fixed_in`, so there is nothing to check.

I would not raise any other finding to `critical`. The `major` ratings of findings 2 to 4 and the `minor` ratings of findings 5 to 7 are right. Findings 8 to 10 carry no severity.
