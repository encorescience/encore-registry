# Verifier report, round 2: Perrenoud et al. 2022 (Dryad 37pvmcvp1, version 184668)

Cell numbers are 0-based positions in the re-executed notebook. I did not re-run anything.

## 1. Outcomes and assumptions

The claims file has 28 claims. The attempt record has 28 outcomes: 21 reproduced, 7 partially reproduced, none blocked. The README and Summary tables match the record.

**I agree with all 28 outcomes.** Those that need comment:

| Claim | Record | My view |
|---|---|---|
| fig2e-scrambling | reproduced, `seed_sensitive` | **Agree now; in round 1 I said partially reproduced.** The claim's own seed meets the criterion in full. The instability is now stated: 2 of 5 seeds, and 49 of 100 further runs (cells 57 and 58). I rely on the record's account of the own-seed rule, because I was not given `docs/protocol.md`. |
| fig3e-correlational-structure | partially_reproduced, `assumed: true` | **Agree, under the literal criterion.** Round 1 said reproduced. Cluster 1 has p = 0.0413 when only values above the observed count, and 0.0666 with ties (cell 80). See the assumption below. |
| histo-pv-fraction, histo-rostrocaudal, both partial fig3a claims, fig4c-projection | partially_reproduced | Agree. These criteria have no partial level, and the record now says so. |
| fig4ab-cortex-four-clusters | partially_reproduced | Agree. The criterion defines this partial level. |

**The one outcome with `assumed: true` is fig3e.** The assumption is that permuted values equal to the observed one do not count. It is stated, and it is reasonable as a reading of the criterion ("above the observed") and of the code (`>`). Three things are missing from the conclusion and the notes:

- **The paper's Methods point the other way.** The record says "The paper does not mention ties". The Methods do give a rule: significant "if the real eigen value variance was superior to 95% or more of the H0 distribution". A tied value is not one the observed value is superior to. In cluster 1 the observed value exceeds only about 93.3% of the null (94.5% at most over the five seeds). By that rule cluster 1 is not significant and the claim would be reproduced.
- **The 1000-draw variant crosses the threshold.** Cell 80 prints p = 0.051 for cluster 1 with 1000 draws, the number the Results give. The record says only that 1000 is "shown as a variant".
- **There is no partial level in this criterion either.** The other five such claims say so; this one does not. A strict reading gives not_reproduced.

**Where the claims file misreads the paper** (reported, not corrected):

- Header, detail N, says the legend of Fig 3E gives 1000 iterations. The legend says "shuffling marker expression values 10000 times". The Results say 1000. No outcome changes, since 10000 is the main reading.
- The fig3e criterion follows the code's `>` and does not mention the Methods wording quoted above. This bears on the outcome.
- The author list in the header is still wrong. The record says a question has been filed.

## 2. Sentences checked against the outputs

**Not supported by the numbers**

1. **Cell 6:** "All 2,304 cells of the workbook's own sum and mean blocks equal the parsed tables".
   - Cell 5's table adds to **2,448** (1,152 count and 1,296 density), all equal.
   - The same wrong number is in the README ("Every cell of the workbook's own sum and mean blocks (2,304)") and in the record's response for histo-gad-fraction-hilus.
   - "All" and "every" also overstate the check. `workbook_blocks` skips the NeuN density columns of the GCL.
2. **Cell 101 and the fig4d notes:** "below 0.001 in 9%".
   - `split_calibration` uses 300 draws, so the smallest non-zero p is 0.0033. The 9% is the share of splits with no null value beyond the observed one, not a measured rate below 0.001.
   - The same limit applies to the "p < 0.001, %" column in cell 107.
3. **Cell 101:** "cells outside the reference **always** fit it less well than its own subsamples". The output shows a tendency (28% of splits below 0.05), not "always".
4. **Cell 72 and the fig3a-cluster2 notes:** "the electrophysiology, but for a high input resistance, does not [hold]".
   - This leaves out the time constant. It is also higher than in cluster 3 (56.3 against 30.5 ms, p = 0.0004; cell 71), in the direction the paper describes.
   - Its mean still misses the tolerance, so the outcome stands.
5. **Finding 3:** "No other pair shares more than 4 values". Cell 13 prints this count with RMP left out, and the finding does not say so.
6. **Finding 1:** "any total or mean over the sheets counts a slice twice". This is too broad for CR, where only the density table repeats and the counts differ.

**Cannot be checked from the outputs**

- The earlier results: p = 0.064 and then 0.058 for fig3e, and the partial outcomes before the reader's answers.
- "S5 Fig is probably affected too" (finding 9), which is an inference and is worded as one.

Every other number I compared in the Result cells, the Summary, the README and the notes agrees with the outputs. The README's run time of two to three minutes fits the cell timestamps (about 2.5 minutes).

**My round-1 reasons.** They are given in my own words. A sentence-by-sentence comparison found only formatting differences and the added problem numbers. Two points of status:

- For fig3e, `agrees: true` with "reproduced" refers to the outcome at that time. The `reviewed` field explains this.
- The fig2e note "The verifier would call the claim partially reproduced" was true of round 1 and should now be dated to it.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. fig2e seed dependence | Resolved. Stated in the result, notes and Summary, with 100 more runs. |
| 2. Script2 row indexing | Resolved. Both conclusions say the match does not count towards the outcome. |
| 3. fig4c weak failure | Resolved. Corrected p is 0.24, and the SOM test is said to rest on one cell (cells 96 and 97). |
| 4. Corrections to copied and swapped slices | No change was needed. |
| 5. Six further PV tables and the eighth mouse | Resolved. No reading comes within tolerance for both fractions (cell 26). |
| 6. Count and density sheets disagree | Resolved. One more reversed column was found (NOS1 br3_r) and tested. |
| 7. CR cells with GFP | Resolved (cell 39). |
| 8. fig3e variants | Resolved. Both contradicting variants are stated (cell 81). |
| 9. CL512 and CL522; single-marker cells | Resolved (cell 69, findings 3 and 6). |
| 10. Anti-conservative resampling tests | Resolved in substance (cells 100 and 107, finding 16), apart from the "below 0.001" wording. |
| 11. Circular axis test | No change was needed. |
| 12. Author list | Open in the claims file. No effect on any outcome. |
| 13. msat and Csat exchange in the Methods | Resolved (cell 17, finding 17). |
| Section C: workbook parsing | Resolved, apart from the wrong cell total. |

**What remains that bears on a conclusion:**

1. **fig3e.** The conclusion should quote the Methods rule, give the 1000-draw p of 0.051, and say that the criterion has no partial level. Whether this claim is reproduced depends on the tie rule, and the paper's text favours the rule under which it is.
2. **fig4d.** The label-shuffling check gives p = 0.0011, just above the claim's 0.001. This is already disclosed and does not change the outcome, which rests on the paper's own test.
3. **fig5, NOS1.** The label-shuffling check gives p = 0.050. This is also disclosed and does not change the outcome.

The remaining wording errors in section 2 do not change an outcome.

## 4. Critical findings

Three findings are rated `critical`: numbers 1, 2 and 3. None gives `versions` or `fixed_in`, so there is nothing to check across versions.

| No. | Finding | Does the named cell show it? | Is `critical` right? |
|---|---|---|---|
| 1 | Four histology slices repeat another | **Yes, cell 7** (`finding-copied-slices`). It shows VIP br2_c and br3_c in both sheets, NeuN br9_c with br8_c counts and br5_c densities, SOM br9_c with br8_c counts and br1_c2 densities, and CR br2_c and br7_c densities. The SOM hilar GFP counts differ by 1 or 2 per bin, as stated. That the original data are missing is an inference. | **Yes.** One slice is deposited as two under different mice, and nothing in the files says so. The effect on the results here is small. |
| 2 | PV br7_r has GFP and PV counts exchanged | **Mostly, cell 10** (`finding-swapped-columns`). It shows PV above GFP in 26 of 32 bins, and none after the exchange. Bin areas then agree to 2.1e-6 and no zeros mismatch. The last sentence (42.7 and 22.0% becoming 35.6 and 16.5%) is **not** in cell 10. It is in **cell 25**, and the finding should name that cell too. | **Yes, though it is the closest call.** The values do hint at it, since double-labelled cells cannot outnumber GFP cells. But the file does not flag it, the data sit under the wrong label, and the workbook's own summary, whose values the paper prints, carries the error. |
| 3 | CL512 and CL522 share a recording | **Yes, cell 13** (`finding-shared-recording`). 12 of 16 values are identical, the four named ones differ, and so do the markers. The "more than 4 values" comparison leaves out RMP. | **Yes.** It fits "one recording deposited as two", and "seems" is suitably cautious. Neither cell has GAD, so only claims that use all 147 cells are touched. In figs6, removing either cell changes 6 of 7 to 7 of 7 (cell 68). |

I would not raise any other finding to `critical`. Finding 16 has a similar gap to finding 2: it names cell 107, but its angle figures (28% and p = 0.0011) are in cell 100.
