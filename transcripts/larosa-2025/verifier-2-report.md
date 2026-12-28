# Verifier report, round 2: larosa-2025-01

"cN" is the index of the cell in the round-2 notebook. The record's quoted round-1 reasons use the round-1 indices.

## 1. Outcomes and assumptions

**I agree with all 38 outcomes.** The attempt record has 22 reproduced, 2 partially reproduced, 6 not reproduced and 8 blocked (data_missing). The README and Summary tables match it row by row.

*Correction to my round-1 report:* its opening sentence said "21 reproduced, 3 partially reproduced". Its own table has 22 and 2, and the table is right.

**The one outcome I disputed is fixed.** `fig4b-stressed-more-escapes` is now `not_reproduced`, `assumed: true`. All eight readings of the criterion fail (c119), and the limits of the rule are stated.

**Assumptions.** Eleven outcomes carry `assumed: true`, and each states its assumption in the deviations. All are reasonable, with these limits:

| Claim | Assumption | Comment |
|---|---|---|
| figs1b, figs1c | Zones applied to the tracked head, field placed from the nose range | Reasonable. Its weak agreement with TopScan is now shown (c31, c34). |
| ensemble-csi-above-shuffle, ensemble-csi-other-vectors | Reading (b) carries the outcome | Allowed by the criterion. The first margin is narrow (0.173 against 0.1665, c73). |
| fig2d-ensemble10 | Paired t-test of Figure 3A | Set by the criterion. |
| fig3d-half, fig3d-ensemble, fig3e | Definition of reactivation, CellReg rewrite, 5° search, 0.93 µm per pixel | Stated. This is the weakest group, and the conclusions say so. |
| fig4b approaches | Own-movement rule | Well supported (r = 0.74 to 0.84, c116). |
| fig4b escapes | Same kind of rule | Stated as weak evidence, which is right. |
| fig4c-sit | Frames of the whole recording, reading (a) | Reasonable. Reading (b) fails (p = 0.11, c125). |

**Claims file.** I found no misreading of the paper that changes a test.

## 2. Sentences the outputs do not support

I checked the "Result" conclusions, Summary, README and record notes against the printed outputs. The numbers in all the "Result" conclusions agree with their cells. These sentences do not hold as written:

1. **c0 and c127, the window of Figure 4C.**
   - c0: "Figures 1D, 4A and 4C on the sessions as marked in the files, as the paper's code has them." c127: "Figures 1D, 4A and 4C take the sessions as marked in the files, as the paper's code does."
   - This is wrong for 4C. In c125 the paper's exact statistics (F = 4.656, p = 0.0163, res-sus 0.0263) come from "session 2 to the end of the recording". The sessions as marked give F = 4.087, p = 0.0257.
   - The `sit_mask` docstring in `csds.py` also says that in `ensemble.m` the second session runs to the end of the recording.
   - The outcome does not change: the end-of-recording window gives p = 0.019 and res-sus 0.017 under (a). The record should list this as a deviation of `fig4c-sit`, and does not.

2. **Record, deviations of `fig4c-sit` and `fig4b-stressed-more-escapes`:** "its test decides the outcome and one value per mouse is shown."
   - Neither c125 nor c119 prints a result with one value per mouse.
   - c0 has the same problem: "the same comparison with one value per mouse is printed below it."
   - For `fig2a-susceptible-facing-increases`, c61 prints only a paired test on five mice.
   - The Summary's list of results that lose significance with one value per mouse (c130) therefore cannot cover `fig4c-sit`, and should say so.

3. **Record, the same deviation on the SIT claims** (`fig1d-sit-resilient-closer`, `fig4a-susceptible-fewer-sit-bouts`, `fig4c-sit`): "although most mice give three". In the SIT every mouse gives two values.

4. **c99:** "In the data such rotations are not seen: 62 of the 67 alignments used turn by 2 degrees or less".
   - Those 67 come from the 5° search, which cannot show a larger rotation.
   - The 30° search gives -20.5° (1183 Def2), -8° (1188 SIT), 14.5° (1049 Def5), 13° (1255 Def5) and -28.5° (1255 SIT) in c97.
   - These may be false peaks. The supported statement is that 61 of 67 are the same with either search.

5. **c5:** "the mouse stays within a strip of about 11 cm" (1049 Def8). c4 prints a head range of 7.6 by 9.6 cm.

6. **c26 and finding 3:** the enclosure of 1035 is "at another wall than in the rest" / "than in the other recordings". c25 prints the position for 1035 and one other mouse (1049) only.

7. **README:** "(2.5 GB, streamed)". The only printed size is 3.17 GB for all files (c2). The lower figure may leave out the duplicate SI2 files, but it is not shown.

**An omission in c120 and the record.** The text gives r = 0.24 to 0.43 for the escape rule. When only movements above 2 cm count, r rises to 0.58 and 0.59 for the two (a) readings after the event (c119). There is still no group effect (p = 0.96 and 0.38). This makes the failure slightly more informative than the text says.

**My round-1 reasons.** The record states all 38 in my own words. The table reasons match my report, and the added quotations are verbatim.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 SIT window | Resolved. c128 applies every SIT criterion under both windows, and the 4A confound is in the conclusion, Summary and README. The 4C wording remains (section 2, item 1). |
| B2 CellReg rewrite | Resolved as far as possible without CellReg. Added: a synthetic test, alignment agreement, the 30° search, overlays and the per-mouse comparison. The conclusions say the outcomes cannot be separated from the matching. |
| B3 Escapes | Resolved. |
| B4 fig3c | Resolved. The conclusion says the authors' own rule reproduces the figure. |
| B5 Zones against TopScan | Resolved (c31, c34). |
| B6 Selection on the tested bouts | Resolved (c83). |
| B7 10% ensemble on 69 recordings | Resolved. All 72 now give p = 3.8e-06 (c82). |
| B8 Spatial information mismatches | Resolved. 68 of 69 match, and the last looks like a slipped decimal in mmc2 (c10, c122). |
| B9 Pseudoreplication | Resolved except for `fig4c-sit` (section 2, item 2). |
| B10 Mouse 3408 | Resolved (c18). |

**What remains that bears on a conclusion:**
- **Reactivation (three claims).** Only 48 of 75 alignment triples agree (c97), and per-mouse agreement with the paper is weak (r = -0.40 to 0.43 over the listed readings). The pass of `fig3d-ensemble` under (i)(c) fails without the three unconfirmed mice, where (i)(a) passes instead (c104). This is stated, and only the authors' definition and settings can settle it.
- **`fig4c-sit`.** The window description needs correcting, and a result with one value per mouse should be printed or the deviation removed. Neither is likely to change the outcome, which follows the paper's test.

Nothing remaining changes an outcome.

## 4. Critical findings

**No finding is rated `critical`.** Five of the 16 findings carry a severity: four `major` and one `minor`. None gives `versions` or `fixed_in`.

I also considered whether any should be `critical`:
- **Finding 4 (each SIT deposited twice):** c13 shows it for all 22 mice, data and `_seg` files alike. This is one recording under two names, but the files are byte-identical and the session limits in the `_seg` file reveal it. `major` is right.
- **Finding 1 (unequal SIT sessions):** c15 shows it. The limits are in the files, so a user can see it. `major` is right.

The cells named by findings 2, 3 and 5 (c18, c25, and c21 with c22) show what those findings state, except the wording on mouse 1035 in finding 3 (section 2, item 6). Their ratings are right.
