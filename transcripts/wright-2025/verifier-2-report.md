## 1. Outcomes

Counts from the claims file and attempt record: 34 claims, with 18 reproduced, 5 partially reproduced, 6 not reproduced and 5 blocked.

**I agree with all 34 stated outcomes.** Each follows from its criterion and the printed values. I found no misreading of the paper in the claims file that changes a criterion.

- **fig4-acute-sex-effect-actx:** I now agree with `partially_reproduced`. My round-1 outcome was `not_reproduced`. Sex p is 0.009 and 0.016 with females higher, and the group p is 0.054 (coverage) and 0.046 (density) (cell 100). The criterion gives partial when one measure's sex test holds. The change came after results were seen, but the cell 19 figure supports the corrected layers, and the record says so.
- **fig4-acute-no-treatment-effect-actx:** no longer provisional. Treatment p is 0.52, 0.14 and 0.83 (cell 97).
- **fig6a-chronic-actx-correlation:** agreed, but it is more fragile than the conclusion says (see section 2).

**Assumptions marked `assumed: true` (15 claims).** All are stated.

| Assumption | Assessment |
|---|---|
| Mouse 1465 left out | Reasonable. The post hoc choice and partial circularity are disclosed, and results are shown both ways. |
| Brightness threshold in place of hand outlines | Reasonable and unavoidable. Eight thresholds and a variant without elongated objects are shown. |
| ACtx is the middle 100X image | Reasonable. The area of the paper's own 200X fields gives the same outcomes. |
| PRNc is the whole pontine fields | Acceptable, but the weakest of these (see section 3). |
| R1, R3 and T1 readings | Reasonable. The claims file favours them. |

**Missing flag.** Three outcomes rest on keeping the nine "Cdh23 hom" mice but are not marked `assumed: true`:
- table1-startle-genotype-age-interaction (p = 0.064 without them)
- fig1cd-short-gaps-no-effect (p = 0.012)
- fig3c-acute-256ms-genotype (p = 0.070)

Mouse 1465 is treated as an assumption for the same kind of dependence. Keeping the nine mice is reasonable, but it should be flagged the same way, including among the assumptions of fig5a-chronic-p120-startle.

## 2. Sentences checked against the outputs

The conclusions, Summary, README and notes match the printed numbers, except for these.

1. **Not supported, cell 112 and the fig6a note:** "No single mouse carries the coverage result (r from -0.53 to -0.79 with one left out)."
   - With 13 mice, r must reach about 0.553 for p < 0.05. An r of -0.53 gives p of about 0.06 (my calculation).
   - Leaving out the first mouse listed in cell 111 therefore makes coverage non-significant. The outcome could then fall to "not", depending on size, whose leave-one-out values are not shown.
   - The sentence should say that the result does depend on one mouse, as cell 115 does for fig6b.

2. **Broader than what was run, cell 125:** "Without them four outcomes would differ". The README ("four outcomes would differ without them") and finding 12 say the same.
   - Cell 84 repeats only the behavior tests.
   - No histology or correlation claim was rerun, although three of the ten acute and three of the 14 chronic 5XFAD mice in the main analysis are "hom".
   - The age trend of fig1b-saline-startle-decline and the comparison in fig5a-chronic-ket-matches-acute were not rerun either.
   - It should read "at least four, among the behavior tests repeated".

3. **Not shown in any output, cell 118 and the fig6c note:** "for five of these ten mice the session taken as p120 is at 124 days." Cell 10 prints only the 12 of 23 count for all acute mice.

4. **Incomplete quotation, finding 2:** "Both descriptions say that they include all mice in the published analysis."
   - This is true on the archive, but no cell prints it.
   - The same sentence continues that counts may differ from the paper's Methods because of mice excluded for Pde6b genotype. That is a possible explanation for the missing mice and should be quoted.

5. **Attribution not shown, cell 101:** the first version failed "because the layers of mice 2013 and 1983 were counted from the white matter". This is plausible and agrees with my round-1 test of 2013. However, the revision also changed the pia extension and the brightness profile for every image, and no before-and-after table is printed.

6. **Minor inconsistency:** cell 18 places Figure 2A's inset in runs 28124 to 28134, while the `gapdet.py` docstring says run 28123.

Statements about earlier versions, the scale bar and when the threshold was chosen cannot be checked from the outputs. Cell 18 says so for the scale bar and the threshold, and the fig6a deviation says so for its earlier result.

**My round-1 reasons** are stated accurately and essentially in my own words, for all 34 claims. Two notes for readers:
- The cell numbers in them refer to the first notebook and no longer match. For example, "cell 24" is now cell 27. The record should say this.
- `agrees: true` for the fig4 sex effect refers to the earlier outcome. The record discloses this.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Layers of mouse 2013 inverted | Resolved. All 24 middle images now have layers counted from the pia (cell 19). The same error in 1983 was found and fixed. |
| 2. Mouse 1465 excluded post hoc | Resolved. Stated in all four dependent conclusions. |
| 3. Regions chosen by eye | Resolved for ACtx (cells 19 and 22). Partly resolved for PRNc: fields are shown, but no atlas border is applied. |
| 4. Automatic thresholds | Disclosed. Agreement with hand outlines is still unmeasured, as none are deposited. |
| 5. Vessel-like objects | Resolved with the "round" variant. |
| 6. Cell on ketamine and correlations (now 123) | Resolved. The conclusion does not use it as support. |
| 7. Bent layers | Resolved for the middle images. By eye, 1469 image 2, 1471 image 0 and 2007 image 2 still have kinked lower borders (cell 20). They enter only the variants. |
| 8. p120 session at 124 days | Resolved, apart from sentence 3 above. |
| 9. "Cdh23 hom" mice | Partly resolved. Behavior tests were rerun; histology and correlations were not. |
| 10. Uncheckable statements | Resolved by disclosure. |
| 11. Smaller samples | Resolved. |

My round-1 requests for a per-mouse table, side-image overlays, field outlines and scale checks were met in cells 20 to 22. The raw files were searched for weights in one session per mouse.

**What remains that bears on a conclusion**
1. The fig6a leave-one-out sentence is wrong, and the outcome's dependence on one mouse is not stated.
2. Histology and correlation claims have no run without the "Cdh23 hom" mice, and three behavior outcomes lack the assumption flag.
3. In the acute PRNc data, the fields of mice 1975 and 1976 cover four times the area of the others and reach further across the section (cell 22). The scale is corrected, but the larger region and coarser resolution are not mentioned in the conclusions. No variant without these two of ten mice is shown. This bears on fig4-acute-prnc-no-effect and fig6c, where 32 ms against coverage has p = 0.047.
4. fig6a and fig6c change outcome with the threshold. This is stated.

## 4. Critical findings

**No finding is rated `critical`, and I would not raise any to it.** No finding gives `versions` or `fixed_in`.

The two nearest candidates are correctly `major`:
- **Finding 7, pixel sizes.** Cell 16 shows stated ratios of 8 and 16 against measured ratios of 4 (24 mice) and 8 (22 mice). The inconsistency can be detected from the images. The absolute 0.52 um value comes from the paper's figure and is not shown by the cell.
- **Finding 8, stacks of 1975 and 1976.** Cell 17 shows one stack per mouse at ratio 4, and DAPI images of the same fields labelled 100X. The "all 8 fields" and "none of the 97" counts are in cell 22, which the finding does not name. The conflicting DAPI labels, and the archive description's statement that magnification was inferred, mean the files do give a sign of the problem.

**Other ratings and references**
- **Finding 12, genotype codes:** rated `minor`; I would rate it `major`. It changes four results, and the files offer no way to resolve it.
- **Finding 13, 30 kHz against 10 kHz:** names no output. Cell 5 shows it.
