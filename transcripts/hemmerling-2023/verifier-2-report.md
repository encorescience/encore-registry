# Verifier report, round 2: hbm.26458 / ds004616 v1.1.1

`docs/protocol.md` was again not among my materials, so I worked from the task text. Cell numbers are those of the new notebook.

**Main points**
- I agree with all 29 outcomes as applications of the criteria.
- The outcomes on spinal segments should be marked as resting on an assumption about slice height. Several independent signs suggest the slices are placed too low.
- Nine statements need correction (section 2).
- Both `critical` ratings are right.

## 1. Outcomes and assumptions

The attempt record has 12 reproduced, 12 partially reproduced, 4 not reproduced and 1 blocked. The README and the Summary match it.

**Changed since round 1, or disputed then**

| Claim | Outcome in the record | My view |
|---|---|---|
| c7-most-active-segment | partially reproduced | Agree. C7 is largest in 2 of 4 maps and has the largest mean, 26.58 against 24.92 (cell 71). |
| rostrocaudal-peak-c7 | partially reproduced | Agree, 3 of 4 maps. It is fragile: the C7 peaks at 776–779 lie 0 to 3 slices above the C8/C7 border at 776 (cell 77). |
| beta-peak-decreases-with-n | partially reproduced | Agree, 4 of 5 panels. `seed_sensitive` is right, as two of five seeds give 5 of 5 by the mean (cell 94). |
| mvc-right-detectable-small-n | reproduced | I now agree. "First n decides" is stated once for all claims (cell 39), and it also counts against the paper in beta-peak. The evidence is weak, weaker than cell 101 says (section 2). |

I also agree with the other 25 outcomes, including the block.

**Assumptions stated and reasonable**
- 14 s blocks.
- 3D TFCE.
- The dorsal-ventral line (b).
- The first n participants as the smaller samples.
- The most probable segment for each slice.

**Assumption not marked: slice height**
- The README defines "assumption" as a method detail the paper leaves open. Finding 20 says slice height is one, and that six outcomes change with it.
- `c8-increase-mvc`, `direct-contrasts-peak-c7` and `tsnr-drop-c8` have no `assumed: true`.
- `c7-most-active-segment`, `rostrocaudal-peak-c7` and `sample-size-increases-activation` are marked, but for other reasons. Their height deviation is not labelled an assumption.
- All six should carry it.

**Claims file.** I found no misreading of the paper that changes an outcome. The gap in the c8-increase-mvc criterion is now recorded as a deviation.

## 2. Sentences the outputs do not support

**Should be corrected**

1. **Cell 18:** "The discs of the fit lie on the discs of the images in all participants." Cell 43 and the c7 response repeat this.
   - I enlarged 16 of the 26 panels of cell 17. In all 16 the C7–T1 line lies above the disc, over the vertebral body. The C6–C7 line is usually high too.
   - Part of this may come from the drawing, which uses a fixed slant and not the cord's normal that the fit uses. Either the fit or the plot is off.
2. **Cell 49 and the no-deactivation notes:** "In size the effect is close to none." This is true of extent (0.12% of the mask) but not of amplitude. The mean estimate there is −8.04, against a median of 5.8 in activated voxels (cells 48, 45).
3. **Cell 101 and notes:** "for one comparison among four equal maps 5 of 20 are expected."
   - The 8 of 20 comes from a criterion that allows four comparisons.
   - If those were independent, about 14 of 20 would be expected by chance. Comparing 8 with 5 makes the evidence look better than it is.
4. **Cell 114 and the Dice notes:** "The order of the three is as in the paper." The paper has Unit–Ideal (0.32) below %MVC–Ideal (0.34). Under the claim's seed it is above for all three scalings (0.556, 0.551 and 0.556 against 0.550, cell 113).
5. **Cell 66 and notes:** "three of the four are within 0.1 of it." This holds for the claim's seed only. The other four seeds give two of four (cell 65).
6. **Cell 43:** "The blocks of 15 s change none of them."
   - tSNR was never computed with 15 s blocks, as the record's own deviation says.
   - The tSNR entries for 15 s, scaled images and 2D in cell 42 are copies of the main value.
7. **Cell 119:** "Blocks of 15 s change two outcomes." It should add that 15 s was not run for the sample-size claims, AIH or tSNR.
8. **README:** "about 55 minutes." The notebook prints 44.6 min (cell 118).
9. **README and cell 5:** pulse rates that "agree" between sessions. The median difference is 3 per minute, but it reaches 17 (cell 4).

**Claimed but not printed in the notebook**
- Cell 5: "about a quarter of the scans". The record says 13 of 52.
- Cell 46: both HRFs "with their maximum at 5 s".
- Cell 63: equal rows in C5. Only heights 794 and 826 are printed.
- Cell 78: peaks at 778 to 780 in Figure S4. My look at the supplement is consistent with this, but I did not measure it.
- Cell 95: estimates fall in C6 and C7 "under every choice". Per-panel values are printed for one setting only.
- Cell 114: "other slice heights give the same". Only %MVC–Ideal is printed for those heights.
- c7 response: the new penalty "moves slices by at most 0.33 voxel".

All other result sentences, the Summary and the notes match the printed numbers.

**My round-1 reasons.** The main sentence of each is reproduced word for word, and the added (B…) and (C) parts are fair condensations. Two small points:
- The cell numbers in them refer to the round-1 notebook, which the record should say.
- The ventral-dorsal entry says neither reading matches the drawing, but drops my remark that (b) is closer.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 slice height | **Partly resolved.** Sensitivity was run, but the direction of the likely error is not faced (below). |
| B2 image scaling | Resolved. Figure S6's axes support unscaled images. Only C7 under cord scaling changes. |
| B3 TFCE setting | Resolved. One rule with a reason, and eleven dependent outcomes named. |
| B4 dorsal-ventral line | Resolved for the outcomes. An in-plane offset remains (below). |
| B5 14 s blocks | Resolved by disclosure. |
| B6 mask versions | Resolved. The first volumes are identical in all 104 files (cell 9). |
| B7 second-session placement | Resolved. The two halves differ by at most 1.5 mm. |
| B8 cardiac peaks | Resolved. This was a real error, and it is fixed. |
| B9 seed spread | Resolved. |
| B10, B11, B12 | Resolved or disclosed. |
| Leave-one-out and t map for %MVC L<0 | Resolved. The cluster survives in 26 of 26. |

**What remains and bears on a conclusion**

1. **The slices are probably too low in the template.** Four signs point the same way:
   - The C7–T1 lines lie above the discs in cell 17.
   - SCT's labels lie below the fit, by a median of 1.6 mm at C2–C3 and 0.9 mm at C7–T1.
   - The paper's volume position puts the lowest masked slice at 745. All 26 reference scans are below that, with a median of 734, or 5.5 mm.
   - The lower edge in Figures S3 and S4 is 4.5 mm higher than here.

   Higher slices would make four partial results reproduced: sample size at +1 mm, C7 share and direct contrasts at +2 mm, and C8 at +4 mm. SCT's own labels do not help the C7 claims, so the matter is open. Cell 43 rejects a shift as "tuning to the result", but these signs do not depend on the claims' outcomes. The conclusions should say that these four may understate agreement.
2. **In-plane offset.** In every segment the gray matter fits best one voxel further back (cell 19), and no text discusses this. One row is the step between lines (b) and (c), which moves the indices by 0.11 to 0.35. The outcomes hold under (c), but "three of four within 0.1" and "the left hand is about balanced" do not.
3. **No reference for the ventral-dorsal index.** From the voxel counts in cell 62, evenly spread activation would give +0.15 with masks (b). Ideal L>R (0.186) is close to that, and %MVC L>0 (0.028) is below it.
4. **The deactivated cluster lies at the ventrolateral edge of the cord** (cell 48), where partial volume or vessels are plausible. The text does not say so.

## 4. Findings rated `critical`

**Finding 1, shared position matrix (cell 15): shown, and `critical` is right.** An analysis that registers through the headers goes wrong without warning.
- The output shows 26 of 26 identical functional matrices, 0 of 24 identical T2 matrices, a maximum of 2.6 mm in the fitting session, and a median of 7.3 mm and maximum of 222.6 mm in the other.
- "Fits session 1 in 24" includes sub-04 and sub-05, which have no second T2 image to compare. In sub-14 both sessions fit (0.75 and 1.24 mm).
- Versions: cell 15 tests 1.1.1 only. Cell 9 shows that 51 of 52 functional images are unchanged since 1.0.0, which supports the earlier versions indirectly. The header of the cut-off sub-09 file and the earlier T2 images were not checked.

**Finding 4, event onsets in 1.0.0 (cell 9): shown, and `critical` is right.**
- Every later event is shifted by −1 s in all 52 scans. The half-rise of force is 3.59 s in 1.0.0 against 2.59 s in 1.1.1.
- The fix in 1.1.0 is shown, as 0 of 52 events files differ between 1.1.0 and 1.1.1.

No other finding is rated `critical`. Finding 8 (minor) names no cell, although cell 14 shows it.

## 5. Plots

I opened every plot of the claims' cells and of the `critical` and `major` findings. None contradicts its printed numbers, apart from the disc lines in cell 17.

**Misleading or incomplete**
- **Cell 17:** the disc lines do not lie on the lower discs, and the panels are too small to check without enlarging.
- **Cell 42:** the tSNR row shows outcomes for 15 s, scaled and 2D that were not computed. They should be blank.
- **Cell 60:** the left panel uses the ordinary residual, while the record's values use the prewhitened one. The plot does not say which.
- **Cell 94:** unsmoothed C5, the panel that decides the outcome, omits n = 22 (4 voxels) without saying so. Smoothed C5 is blank with no note.
- **Cell 74:** it shows C8 only, so the failed "minimal" part cannot be seen.
- **Cells 65 and 68:** there is no line for an even spread (+0.15).

**Hard to read**
- **Cell 106:** eight lines overlap near 1, and solid and dashed cannot be told apart in the legend.
- **Cell 15:** the "one slice" label covers a point, and the missing second sessions of sub-04 and sub-05 are not marked.
- **Cell 97:** the empty smoothed C5 panel has a meaningless axis of ±0.05.

**No plot of the result**
- **Cell 110, aih-minimal-effect:** it plots mean estimates, not the 40 and 32 significant voxels or where they lie.
- **Cell 37, blocked claim:** the right-hand MVC decrease could be plotted.
- **Finding 5, cut-off image:** cell 9 plots only the events.
- **Finding 3, missing MVC:** there is none, and the reason given in cell 11 is acceptable.
