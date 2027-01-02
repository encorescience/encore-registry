# Verifier report, round 2

`docs/protocol.md` was again not in my directory. I rely on the author's account of its rule for readings that disagree: adopt the best supported reading as an assumption.

## 1. Outcomes and assumptions

The claims file and the attempt record both hold 42 claims, with matching ids. The record has 26 reproduced, 8 partially reproduced, 3 not reproduced and 5 blocked. I agree with all 42 outcomes, including the two I disputed in round 1:

- **hippocampus-no-r2s-increase:** the outcome is now `not_reproduced`, which is what the criterion gives. One WM-mask voxel has t 6.18 against a limit of 4.98 (cell 114).
- **genu-not-splenium:** I now accept `reproduced`, conditional on the assumption below.

I found no place where the claims file misreads the paper.

**Outcomes with `assumed: true`.** All three assumptions are stated.

| Claim | Is the assumption reasonable? |
|---|---|
| genu-not-splenium | Yes, with a reservation. Both outlines agree at 5, 10 and 15 mm (cell 84). However, the 15 mm limit was set after the results were seen, and the first significant voxels lie at 16 mm (MT) and 17 mm (R1). At 20 mm both outlines give `not_reproduced`. The record discloses this. |
| fig6-r2s-decrease | Acceptable, but weaker. The paper itself reports R2* decreases in the callosum, and there are none within 15 mm of the midline (cell 57). This counts against the assumption for this claim. The record does say that the two claims pull in opposite directions. |
| scanner-no-effect-maps | Yes. The recorded TIV is the better supported regressor. See section 3, point 1, for a second dependence that is not stated. |

One argument for the callosum assumption holds only in part. The record says "the rates found near the midline are the closer to the paper's".
- This is true for the splenium, and for the JHU genu.
- It is false for the genu drawn on the MT map. Its rate is 0.00212 at 5 mm but 0.00209 at 30 mm, the only cut within tolerance of 0.0019 (cell 81).

## 2. Sentences against the printed outputs

By script, the outcome notes match the "**Result:" cells, apart from one added sentence each in Khalil and Peran saying which values are `measured`. The README and Summary tables match each other and the record. The numbers in the conclusions match the outputs except as follows.

**Not supported, or only partly**

1. README: "It takes about six minutes and 8 GB of memory." Cell 129 prints "Total 8.6 min". No output shows memory use.
2. Cell 130 and the record: "the translations are spread widely … and none is near 0". Cell 129 shows only that nobody is within 5 mm of 0 on all three axes at once. Mean x is −0.7 mm, and z runs from −17.2 to 51.7 mm. Only y stays away from 0 (minimum 13.4 mm).
3. Cell 130: "Measuring from the centre of the brain gives the same." This is true, but the third variant is left out. With the scanner origin expressed in the head, y is not related to age either (p = 0.13, cell 129). The outcome does not change.
4. Summary (cell 131) and the deviations of seven outcomes: the red nucleus and substantia nigra labels "lie on the matching structures".
   - The plot in cell 28 supports this for the red nucleus.
   - For the substantia nigra it is overstated. At z = −9 the label used is a small lateral patch off the bright tissue. At z = −12 the brightest tissue lies in front of it.
5. Cell 29: "the two ways of placing the labels in MNI space nearly coincide". This is true for the red nucleus, but not for the substantia nigra at z = −9 (cell 28).
6. Cell 18: "vermis 10 is missed as well". Cell 17 tests this in GM-masked voxels only, not for reading (b), GM or WM.
7. Cell 112: the other voxels "lie mostly in" the named areas. Of the ten areas printed, the named ones hold 1449 of 2759 voxels (53%). Another 604 lie outside AAL, which is not mentioned (cell 111).
8. Cell 87 prints "percent of each structure's tested voxels", but the code divides by the masked voxels. Cell 88 does not repeat the label.

The blocked claims' notes say what the README of the dataset states about raw data. No notebook output prints it. I confirmed it in round 1.

**My round-1 reasons.** For the 37 tested claims they are word for word. For the five cord claims they fairly condense my "Blocked claims" section. The cell numbers in them follow the round-1 notebook and no longer match this one; for example, "cell 16" is now cell 17. The record should say so.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 partial tract outlines | Resolved. The JHU tract is extended (MT 129 and 18 voxels), and every fig7 reading now gives partial (cell 63). |
| B2 genu and splenium outlines | Resolved by the width and level checks (cell 84). The choice of limit remains an assumption. |
| B3 hippocampus mask | Resolved. |
| B4 Talairach labels against WFU | Partly resolved. No shift, erosion, dilation or second transform reaches the paper's red nucleus values (cell 28). The match with the WFU file is still unchecked, and the record says so. |
| B5 left-out voxels | Resolved (cells 5, 7, 17, 63). |
| B6 Khalil ages | Resolved. |
| B7 R2* scanner difference in WM | Resolved. |
| B8 author's choices | Resolved. They are listed in cell 5, and the break age is varied in cell 120. |
| B9 circular reading (a) | Resolved. |
| B10 qform | Stated as an assumption. It cannot be checked with this dataset. |
| C1 protocol text | Still not supplied to me. |
| C2, C4, C5 | Resolved. |
| C3 | As B4. |
| C6 paper's figures | Still not available. |

**What remains that bears on a conclusion**

1. **scanner-no-effect-maps (new).** The outcome rests on a margin of 0.012 in F, which the record attributes only to the TIV.
   - The limit also depends on the smoothness estimate. That uses all 138 residual images, where SPM8 uses at most 64.
   - `mpm.Fit` has an `nres` option for this, but the notebook never uses it. The PD* WM limit with 64 images should be printed, or the dependence stated in the notes and in finding 9.
2. **genu-not-splenium and fig6-r2s-decrease.** Both depend on how far the callosum extends, which only the paper's authors can settle.
3. **table1-r2s-peran.** The red nucleus gap is unexplained. The WFU outline could still differ, but partial would stand unless the other misses also changed.

## 4. Findings

No finding is rated `critical`, and I see none that should be.

- **Finding 1 (`major`, spinal cord missing):** the rating is right, since it blocks five claims and a user would notice.
  - Cell 12 shows the volume starting at z = −72 mm, no file name with "cord", "spin" or "C2", and no cord columns in `participants.tsv`.
  - Cell 12 covers 1.0.1 only. For 1.0.0 the support is in cell 7, where only `CHANGES`, `dataset_description.json` and `README.md` differ. The finding should also name that cell.
- **Findings 2 to 6 (`minor`):** the ratings are right, and the cells they name show what they state. Cell 7 extends them to 1.0.0.
- **Findings 7 to 9 (`methods_unavailable`):** these have no severity. Finding 9 should mention point 1 of section 3.
- No finding gives `fixed_in`.

## 5. Plots

I opened all 40 images. None contradicts its printed numbers outright.

**Misleading or hard to read**
- **Cell 17:** the areas are numbered, not named, so the missing `Vermis_1_2` cannot be found.
- **Cells 51, 75 and 90:** the single-voxel rows are thinned without saying so, and the largest values are missing. In cell 51 the plot ends near 0.40, while the printed maximum is 0.4352.
- **Cell 84:** significant voxels are painted over the outlines. Those inside the JHU splenium cannot be told from those outside it, and that is the deciding point.
- **Cell 102:** the increases (at most 0.72%) are practically invisible on an axis reaching 95%. They need their own panel.
- **Cell 114:** the last GM bar crosses the GM limit line, although the highest GM t is 5.23 and the limit is 5.33. This is an effect of bin width.
- **Cell 126:** the PD* WM excess of 0.012 cannot be seen, and the plot does not give the number.

**A plot that would show the result is missing**
- **Cell 57 (fig6):** the callosum, the 15 mm limit and the corticospinal tract are not drawn, though they decide the outcome.
- **Cell 63 (fig7):** there is no chart of the share by lobe, which is the part that fails. The tracts are not outlined.
- **Cell 45 (fig4, cortex):** there is no chart of the motor cortex share against the lobes.
- **Cell 111:** there is no chart of where the 2759 voxels outside the red nucleus lie.

Every tested claim has a plot, and so does the `major` finding (cell 12, readable and consistent).
