# Round 2 report: jankowski-2014-01

## 1. Outcomes

The claims file has 22 claims and the attempt record has 22 outcomes: 11 reproduced, 4 partially reproduced, 4 not reproduced and 3 blocked. **I agree with all 22.** The two I disputed in round 1 (`fig1-light-dark`, `cw-ccw-mean-direction`) are now not reproduced, as I had them.

| Claim | Agree | Assumption stated and reasonable? |
|---|---|---|
| fig1a-hd-cells | yes | Yes. The bound of 2 is read from the figure; the lowest labelled cell is at 2.01 (cell 20). |
| fig1a-peak-rates | yes | Yes. Both the 5-bin average and the choice for cell 12 are named; without that choice it is 16 of 17 (cell 24). |
| hd-cell-prevalence | yes | Yes. The dependence on bound and smoothing is given (cell 27). |
| theta-skipping-prevalence | yes | Yes. It rests on labels only, and the note says so. |
| other-cell-classes | yes, weak on the sixth count | Yes. 3 of 8 readings pass (cell 30). |
| units-recorded | yes, blocked | n/a |
| fig1c-recording-sites | yes, blocked | n/a |
| fig1-light-dark | yes | Yes, but see the note below. |
| fig2-arena-shape | yes | Yes. |
| fig2ad-example-peak-rates | yes | Yes. The uncertain match of panel D is stated. |
| stable-across-days-counts | yes | Not marked `assumed`. The use of a partial outcome is recorded as a deviation, which is enough. |
| no-remapping-across-days | yes | Yes. The choice of reading (b) is argued. |
| fig1d-sixteen-day-cell | yes | Yes. |
| fig2cf-first-minute | yes | Yes. Movement direction is a proxy, and this is stated. |
| cw-ccw-separation-half | yes | Yes. The bound decides the outcome, and this is stated. |
| cw-ccw-mean-direction | yes | Yes, but see the note below. |
| fig2be-no-spatial-modulation | yes, weak | Yes. The bound is shown not to separate place coding from sparse firing. |
| fig3-theta-skipping-cells | yes | n/a |
| theta-skipping-index | yes | n/a |
| theta-skipping-frequencies | yes | n/a |
| fig3a-skipping-cells-no-hd | yes | Yes. |
| skipping-cells-only-in-nre | yes, blocked | n/a |

**Note on the two angle claims.** The record says the treatment of angles "is taken as open, as the claims file has it". That is true. However, the claims file calls reading (a), degrees as they stand, "the test as written" for `cw-ccw-mean-direction`, and "as a t-test for means is written" for `fig1-light-dark`. The record should say this, because a strict reading of "judged on the paper's test" would give reproduced for both. I still prefer the short way round. A difference of −345° for a 15° turn is an artefact, and removing the wrapping cells makes the as-written test significant too (cells 34 and 63).

**Claims file.** I found no place where it misreads the paper's text. Values it took from the figure images could not be checked here.

## 2. Sentences against the printed outputs

Almost all numbers match. These do not, or are not fully supported.

**Bears on how a conclusion is read**
- **README and Summary (cell 92), `fig1-light-dark`:** "directions turn by 18 degrees in the dark and back (corrected p 0.001 to 0.004)".
  - The 18° is mean head direction. The p values belong to the *peak* direction from dark to light 2, a turn of 13.5° (cell 33).
  - For mean head direction the uncorrected p is 0.026 (light 1 to dark) and 0.007 (dark to light 2).
  - Corrected, those are about 0.13 and 0.035 with 5 tests, and about 0.39 and 0.10 with 15.
  - The 18° turn into the dark is therefore not significant after correction. The turn back is significant only with the 5-test family.
  - Cell 35 and the record's note give the smallest corrected p without naming its measure. Both should name it.
  - The outcome stands, because the peak direction is significant under both families.

**Not shown by any output**
- **Cell 35:** "The turn is small beside the width of the tuning, and the cells stay directional in the dark." No tuning width is printed, nor any directionality measure for the ten dark sessions. Only Rat_1_11/6 has a vector length in the dark (0.80, cell 53).
- **Record, linear-mean finding, and cell 92:** the "muHD columns of the authors' tables" are said to be linear means. Cell 14 tests only the means printed in the NeuroChaT reports. Cell 12 loads muHD but never prints or compares it.
- **Cell 85:** "a positive index picks 162 units, most with few spikes". No spike counts are printed for those units.
- **README:** "about five minutes, most of it reading the reports". Cell 1 prints 130 s for reading, which is less than half of five minutes. No total is printed.

**Overstated**
- **Cell 88:** "in its first light session (highest 1.33) or any other (highest 1.36), smoothed or not". Cell 87 gives the unsmoothed ratio only for the first light session (highest 1.62).
- **README:** with angles as they stand, "a few cells that cross 0/360 hide the differences". This holds for circular means. With the authors' printed means of head direction no cell wraps (cells 33 and 62), and the null result comes from the linear mean. Cells 35 and 64 make this distinction; the README does not.
- **Record, polar-plot finding:** "The other 78 polar plots show their folder's session." `nre.load_polar` silently leaves out plots with "day" in the path or "plot R11 44" in the name. The sentence covers only the 79 plots loaded, and neither the exclusion nor its reason is stated.
- **README:** "at least 90% of the arena was explored in all but 3 of 2691 sessions". The arena is inferred from the extent of the path itself (`nre.explored`), so an unvisited edge could go unnoticed. The caveat is only in the helper module.

**My round-1 reasons in the record.** They are stated faithfully, close to verbatim, with cell numbers removed and the relevant points from my section B merged in. `agrees: false` is correct for the two claims I disputed in round 1.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Treatment of angles | Resolved. Outcomes changed, both readings shown, wrapping cells identified (cells 34, 63). |
| 2. Sparse firing against place | Resolved by rewording and a count-matched simulation (cells 67, 69). |
| 3. Null too narrow | Largely resolved. Slow rate changes were added; independent spikes and the proxy direction are stated as limits. |
| 4. Cell 12 | Resolved. The plot is shown, and the 16 of 17 alternative is stated (cells 17, 25). |
| 5. Figure 2D match | Resolved as far as the deposit allows. Its own plots print 41.33, 48.50, 45.94 and 39.98 Hz (cell 41). |
| 6. Labels and rule | Resolved. The single lobe is tested: 39 of 39 (cell 27). |
| 7. Eight readings of maximum frequency | Resolved. |
| 8. TS > 0 is a weak test | Resolved: 64 to 69% of flat autocorrelograms pass (cell 74). |
| 9. 10 ms bins | Stated; cannot be changed. |
| 10. Sampling rules | Resolved (cells 3, 51), with the arena caveat above. One across-days session is under 90% (0.858); the conclusion does not mention it. |
| 11. Readings not run | Stated; valid. |
| 12. Archive README | Resolved. It is printed and supports the three blocks (cell 11). |
| 13. Duplicate unit, several tetrodes | Resolved. Separate clusters would give 64 of 598, outside tolerance (cell 27). |

**What remains that bears on a conclusion**
- `fig1-light-dark` and `cw-ccw-mean-direction` depend on the treatment of angles, which only the authors can settle.
- For `fig1-light-dark`, the p value must be attached to the right measure. The exact test with 15 comparisons gives 0.06; this is disclosed.
- `cw-ccw-separation-half` and `fig2be-no-spatial-modulation` depend on bounds the paper does not give. For the latter, 8 cells fail in the whole-session map against about 4 simulated, at the edge of the simulated range. This is neither evidence for place coding nor a clear failure of the paper.
- `fig2ad-example-peak-rates`: whether panel D comes from the deposited sessions stays open.

## 4. Findings rated critical

Two findings are rated `critical`. Neither gives `versions` or `fixed_in`.

**Finding 1, one unit deposited as two (`finding-duplicate-unit`).**
- **Shown:** yes, in cell 9. Units 151 and 178 of Rat_1_11 hold the same four sessions, with "identical contents: True" and 4 recordings filed twice. "Identical" means equal session names, tuning-curve sums and autocorrelogram sums, not a byte comparison, but that is convincing.
- The 482 distinct units follow from this and are printed in cell 27.
- **Rating:** `critical` is right, as this is the definition's own example. The practical effect is small: one low-firing unit in 483.

**Finding 2, misfiled polar plot (`finding-polar-plot-misfiled`).**
- **Shown:** yes, in cell 16.
  - The plot differs from its folder's session by 0.101 and from HD cell 2's session 101612_1_7_c1 by 0.0054.
  - Spike counts are 7770 against 5667, and peaks 19.86 against 15.11 Hz.
- The image in cell 17 shows "7770/7770 spks used" and 19.82 Hz printed on the plot, and the different direction. The finding should also cite cell 17, since cell 16 takes the 7770 from the table.
- "The other 78" needs the qualification given in section 2.
- **Rating:** `critical` is right. The plot is filed under the wrong unit and names no unit or session. The mismatch appears only when its count or curve is compared with another file. The paper's own Figure 1A cell 12 carries the same mix. Only this derived plot is affected; the unit's session report is sound.

I would not raise any other finding to `critical`. The linear-mean finding is correctly `major`, as the peak direction printed beside it exposes the problem.
