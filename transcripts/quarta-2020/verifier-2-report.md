## Verifier report, round 2: Quarta et al., EBRAINS:C8P7-6X0

**Scope:** The claims file and the attempt record both hold the same 34 claims. The record has 11 reproduced, 9 partially reproduced, 11 not reproduced and 3 blocked. 23 outcomes are marked `assumed` and 15 `seed_sensitive`. The summary (cell 126) and the README match the record on every outcome and flag. I did not re-run the notebook.

### 1. Outcomes and assumptions

**I agree with all 34 outcomes** as the criteria applied to the main processing. This includes the two that differ from my round-1 outcomes:
- **fig2ab-late-rostrolateral-increase, partially reproduced.** In this executed copy the left side falls from 1.58 to 1.50% (cell 31). In round 1 it rose by 0.02 points.
- **fig5-four-clusters-in-grasp, not reproduced.** The third merge is now at 3.87, below the cut of 4, so no reading gives four clusters (cell 83).

**Outcomes that carry little weight, although formally correct:**
- **All four random starts change four outcomes:** fig3cd-vigorous-and-modest-areas, fig4-threshold-crossing-time, fig5-snout-anticorrelation and fig5-seed-anticorrelated-networks. The summary says so.
- **fig5-snout-anticorrelation** rests on one pair at -0.00.
- **fig4-threshold-crossing-time** is within tolerance in 31% of resamples.
- **fig1d, fig3-homologous and fig4c-no-premove** pass on a weak criterion or through low power. The notes say so.

**One flag is missing: fig4b-half-peak-before-onset should be `assumed: true`.**
- The record says "the mean trace alone decides the outcome".
- With the whole frame factorized, the mean trace gives +0.231 s, with 33 of 44 areas at or after 0 (cell 48). On the mean trace alone that is not reproduced.
- The printed "reproduced" for that variant comes only from the single-movement reading, which the note rejects.
- fig2ab-bilateral-increase and fig4a-all-areas are marked `assumed` because this same variant changes them.

**Whether the assumptions are stated and reasonable.** All are stated, and most are reasonable: filter phase, disc size, smoothing, pooled Tukey error, best of the readings, and adopting NNDSVD. Two need a caveat:
- **Pixels factorized (cell 13).** The notebook reads the Methods as "a frame masked before the NMF".
  - The Methods give F 40,000 rows. They describe the mask that excludes medial and lateral cortex after the NMF, as applied to "the processed stacks". Neither the notebook nor the record mentions this order.
  - The whole frame is therefore at least as literal a reading, and it changes 10 outcomes (cell 123).
  - That variant is not a full test either. Its components are judged only on their weights inside the 44 areas (cell 14).
- **Component rules.** They treat similar components differently. Component 1 of gcamp31, a midline-vessel pattern with 0.66% of the response, is kept. The similar component 1 is removed in gcamp30 (1.40%) and gcamp39 (2.13%) (cell 16 maps). Cell 17 names only components 9 and 26 of gcamp39 as doubtful.

### 2. Sentences checked against the outputs

The notes repeat the "**Result:" text for every tested claim, so each point on a Result cell applies to both.

**Not supported, or contradicted:**

1. **Record, responses to fig2ab-late, fig3cd, fig4a-motor, fig4b-peak, fig4c-anova and fig4c-rest-to-premove:** "a change from single to double precision alone sends the NMF of gcamp30 to another solution".
   - Cell 14 shows the opposite. `double` for gcamp30 has 40 of 40 maps like main, the same residual (23.97) and the same number removed (19).
   - Cell 17 says "Double precision gives the main solution again", and cell 123 shows no changed outcome.
   - The "likely cause" given for the changed numbers therefore has no support here. Cell 13's "Rounding alone can change the solution" is also not shown by any output.
2. **Record, same responses:** "a second run on the same machine repeated every number". No output shows this, and this executed copy does not repeat every number in the record:

   | Quantity | Text | Printed |
   |---|---|---|
   | ANOVA window F (cell 61; output cell 60) | 448.98 | 448.97 |
   | Interaction p, start 1 (cell 61; output cell 60) | 7.5e-05 | 7.4e-05 |
   | MOp_L coefficient (cell 106; output cell 105; also `measured`) | 0.01 | 0.00 |
   | MOp_L interval, lower end (cell 106; output cell 105) | -0.35 | -0.36 |

   No outcome changes. "So that a re-run repeats the result" holds only to about the second or third digit.
3. **Cell 49, fig4b-half-peak:** "The outcome is the same in every variant ... the mean trace alone decides the outcome." These two statements conflict for the whole frame (section 1). The summary's "Eight claims on the neural signal have the same outcome in every variant" would then be seven.
4. **Power ranges that do not match the claim's own coefficients.** Cell 100 prints values only for 0.39, 0.41, 0.46, 0.49 and 0.54. My figures use its formula:

   | Claim (cell) | Paper's coefficients | Stated | Calculated |
   |---|---|---|---|
   | fig7cd-slope (112) | 0.51, 0.54 | 29 to 43% | about 34 to 43% |
   | fig7d-peak-latency (115) | 0.43, 0.46 | 14 to 23% | about 17 to 23% |
   | fig7c-peak-latency-speed (118) | 0.43, 0.47 | 14 to 23% | about 17 to 25% |

   The conclusion of low power stands.
5. **README:** "It takes about twelve minutes". Cell 125 prints 17.9 minutes.
6. **Cell 17:** the variance outside the areas is "mostly in the fur and the edge of the skull". Only the 42 to 52% share is printed.

**Supported but incomplete or loosely worded:**
- **Cell 106, fig7b.** It says the coefficients without denoising are positive, 0.40 to 0.57. It omits that they are significant in the direction opposite to the paper (lowest adjusted p 0.003 to 0.005, cell 105).
- **"All 13 processing variants" for pixel-based claims (cells 26 and 93).** Area definitions do not enter these claims, so only 7 of the 13 variants are distinct (cells 14, 25, 89 and 92).
- **Cell 68.** "Without denoising the MOs and RFA of both hemispheres are" significant holds for the zero-phase filter. With the causal filter, MOs_R is missing in the 34-area family (cell 67).
- **Summary, cell 126.** It sets a 0 to 0.5 s mean (1.44%) against the paper's peak (near 2%), which are different measures.
- **Record, response to fig1d.** "The chance that one recording passes" should read "at least one".
- **fig7a `measured: 0`.** The readings give 0 to 21 areas (cell 102), and the record does not say which reading the 0 comes from.

All other sentences in the Result cells, summary, README and notes agree with the outputs.

**My round-1 reasons** are stated faithfully, in my words, for all 34 claims, with my outcomes. The `reviewed` text says I found no misreading in the claims file. My report limited that to the passages I checked.

**Claims file:** I found no misreading of the paper this round, in the passages I re-read.

### 3. Round-1 points

| Point | Status |
|---|---|
| 1. Seed-pixel scored on one reading | Resolved |
| 2. Filter phase | Resolved; affected claims are marked and the causal results stated |
| 3. Component removal drives outcomes | Disclosed with maps and variants, but still open |
| 4. Third rule never acts | Resolved; stated, and a wider rule changes no outcome |
| 5. NMF not converged | Tested, not resolved; the tests show more instability |
| 6. NMF input differs from the Methods | Now stated and run, but the reason given is incomplete |
| 7. Absence claims and low power | Resolved |
| 8. fig1d by chance | Resolved |
| 9. Figure 7 power | Resolved, apart from the ranges in section 2 |
| 10. Doubtful recording gcamp31_0228_4 | Resolved; leaving it out changes fig3cd, four-clusters and fig7a, each stated |
| 11. Undershoot | Resolved |
| 12. Single-movement half-peak | Partly resolved; the rejected reading still decides the whole-frame variant |
| 13. 1.1 s variant pooled | Resolved |
| 14. Snout labels | Resolved; swapped seeds give the same outcomes |
| 15. Claims-file remarks | No action needed |

**What remains that bears on a conclusion:**
- **The factorization is not identified.** Random starts share at most 2 of 40 maps with the main one, at nearly the same residual, and 15 of 30 neural outcomes change with a start.
- **The choice of masked or whole frame** changes 10 outcomes, and the Methods' order of steps should be stated beside the reason given.
- **The by-eye component choice** cannot be recovered from the paper.
- **fig4b-half-peak-before-onset** needs `assumed: true` and a corrected note.
- **The explanation for the numbers that changed between runs** should be corrected or withdrawn.

### 4. Critical findings

**No finding is rated `critical`.** Of the 12 findings, four are `major`, three `minor`, and five `methods_unavailable` with no severity. None gives `versions` or `fixed_in`.

I would not raise any of them to `critical`:
- **Finding 1, misfiled coordinates (cell 5).** The output shows byte-identical files, lags of 10 ms in the right video, and 175 and -115 ms in the wrong one. The file names carry the correct recording, so a user can notice. `major` is right.
- **Finding 4, snout labels (cell 11).** The output shows the mismatch in all nine recordings. The tables are consistent with the pixels, and only the picture's lettering is wrong. `major` is right. The fit to the Allen atlas is stated in text and not tested.
- **Findings 2 and 3 (cells 125 and 95).** The outputs support them, and `major` is reasonable. The overlay cited in finding 3 is in cell 5.

**Pointer problem:** findings 5 and 7 name the output `sanity`, a tag shared by six cells (3, 5, 7, 9, 11 and 16). The evidence is in cell 3, and for finding 7's "common start" in cell 7.
