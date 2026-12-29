**Verifier report, round 2: Feyerabend, Pommer et al. 2026 on DANDI:001776 (0.261007.1914)**

The claims file holds 39 claims, and the attempt record gives an outcome for each:

| Outcome | Claims |
|---|---|
| Reproduced | 13 |
| Partially reproduced | 5 |
| Not reproduced | 11 |
| Blocked, data missing | 4 |
| Blocked, metadata insufficient | 1 |
| Blocked, other (not attempted) | 5 |

A correction to my round-1 header: its counts (14 reproduced, 3 partial, 13 not reproduced) are wrong. My own round-1 table gives 13 reproduced, 2 partial, 14 not reproduced and 9 blocked.

### 1. Outcomes

**The choice of labels, which decides several outcomes.** The record now uses the labels from Source Data sheet "Figure 4" for the cross-area claims, where the claims file's opening comment names each cell's majority classifier label (Figure 3E legend), which is sheet "Table 1". The two sheets differ for 16 cells. The choice is stated (`assumed: true`) and I find it reasonable, for three reasons:
- The "Figure 4" counts equal Supplementary Table 1 exactly (cell 20).
- Methods, Classification, says "Cells that had a spiny dendritic type were considered EXC" (paper text, line 477).
- Cell 119 shows that the 7 typed "Table 1" NFSI that are EXC in "Figure 4" are all spiny.

I report, without correcting, that the claims file's opening reading ("majority e-type label") seems to miss this morphology override. Finding 12's "the paper does not say that any label was changed" therefore overstates the case. The label choice flips etype-labels, table1-exc-rin-rheobase, table1-fsi-rin-rheobase, table1-other-area-differences, fig4b-exc-length-rin and fig5d-burst-adaptation-correlation.

**Outcomes I agree with:**
- **etype-labels, reproduced (assumed).** The value link is now well supported: the 7 cells named in their SWC tables all link to the same file (cell 19), and area agrees in 453 of 456 pairs (cell 18). Under the "Figure 4" labels the count check is close to circular, because those labels define the 450 cells. The record says the outcome rests on that assumption.
- **table1-fsi-rin-rheobase, reproduced (assumed).** It meets the criterion in the main set (cell 43, Rin corrected p 0.047), but it is fragile:
  - On the paper's own 450 cells (22 and 16 FSI) the Rin test fails (corrected p 0.061).
  - The main set drops 3 of those FSI because the files place them in layer 4 or deeper (cells 20–21). Cell 21 shows 4 of the 450 cells in deep layers; cells 20–21 show all 38 FSI of the 450 are linked, while the main set keeps only 35, so 3 of the 4 are FSI.
  - The notes report the failure in the variants. They do not say why the main set and the paper's set differ.
- **table1-other-area-differences, partial.** 4 of 7 comparisons hold (cell 61), which meets the criterion's partial rule.
- **fig5d-burst-adaptation-correlation, partial.** Under reading (b) the EXC pattern holds and the FSI part fails (cell 91). This is the criterion's partial rule.
- **fig5f-rheobase-model-fit, reproduced.** The "all classified cells" reading is one the criterion names (cell 100).
- **fig5b-adaptation, not reproduced.** Correct under the claims file's readings. Cell 88 shows that the paper's measure is 1 − AdaRatB1BLast (51 of 51 "Figure 3" cells). The claims file's reading (a) has the scale inverted: this is a claims-file gap, which the record correctly puts to a reader.
- **The 5 blocked claims and the 5 not-attempted claims, and the remaining outcomes:** I agree with all of them.
- **fig6b-exc-soma-depth and fig6c-soma-depth-basal-length, now data_missing.** I accept this. Cell 112 shows the SWC coordinates are not referenced to the pia, so a measurement is missing, not a description.

**Outcomes I disagree with:**
- **table1-exc-rin-rheobase (partial) and fig4b-exc-length-rin (partial).** Neither criterion has a partial rule, and the record says so in both notes. For fig5f-residual-burst-correlation it took the same situation as making the outcome not reproduced. The three claims should be treated alike. On the criteria as written, these two are **not_reproduced** under the main labels:
  - EXC: the V1 rheobase median is 30 against 25 ± 2.5 (cell 40).
  - fig4b: tau is −0.614 against −0.715 ± 0.0715 (cell 67).
  - Under the "Table 1" labels both are reproduced. That should be said as the dependency it is.
- **fig3e-dendritic-type-by-prediction** rests on the value link, as its own deviation states, but lacks `assumed: true`.

### 2. Text against the outputs

- **Cell 0 (the claims table):** "fig6f…, fig6e…: blocked: no LPFC FSI reconstruction in the dataset". Cell 115 prints `{'V1': 2, 'PFC': 1}`, and the Summary (cell 121) says "one of them of an LPFC FSI". The block itself still stands, because 1 and 2 cells are too few for any test.
- **No "**Result:" cells for three blocked claims:** fig6f-fsi-axon and fig6e-fsi-dendrite-no-difference (after cell 115) and sfig2-amplifier-ap-height (after cell 117).
- **Cell 65:** "The lengths, RinHD and AP widths of 18 reconstructions equal the paper's values." Cell 64 shows RinHD within 1% for 16 of 18 (M08G 312.5 against 271.6; M13G 298.2 against 350.2). "The others differ through tau" also misses these two Rin differences.
- **Cell 4:** "…recorded currents, not generated ones, hence a difference under 1 pA". Cell 3 prints a largest difference of 5.15 pA.
- **README:** "24 of the paper's 45 reconstructions are present". Only 18 (Figure 4B) and 20 (Figure 6) are matched to the paper's values (cell 64). The 3 FSI and the apical-less A19W cell are not checked.
- **table1-nfsi-rin notes:** "RinSS does not (corrected p 0.035 to 0.082…)". With the "Table 1" labels the RinSS corrected p is 0.035, which is significant (cell 46). The claim fails there only on the medians, so the sentence should say that.
- **Everything else matches the printed numbers:** all other Result sentences, the Summary, the README and the record's notes. I checked each against cells 18–120.
- **My round-1 reasons** are stated faithfully in my words under `verifications`. Some are merged with the related Problems, without distortion.

### 3. Round-1 points

**Resolved:**
1. The link: identifier check added, LPFC FSI shortfall and unlinked rows explained.
2. The paper's 450-cell set is now a variant of every claim.
3. Vrest definitions compared and run as variants.
4. Tau definitions compared; Supplementary Table 2 tau agrees for 0%.
5. The adaptation measure identified.
6. The burst finding.
7. The monotone-transform note.
8. Amplifier levels.
9. Benjamini-Hochberg family.
10. Six-feature BH family, and EXC-only variant.
11. Western-only dendritic type stated.
12. Not attempted, recorded as far as the schema allows.
13. Text count corrected.

Section C items done: soma coordinates and the surface/capacitance check.

**What remains that bears on a conclusion:**
- **Partial outcomes without a partial rule:** table1-exc-rin-rheobase and fig4b-exc-length-rin (section 1).
- **Label source:** it decides six outcomes. Recommended check: whether all 16 relabelled cells are spiny or aspiny in the Source Data.
- **FSI Rin cell set:** the reproduced outcome depends on dropping 3 FSI that the paper used.
- **NFSI tau:** it is still significant only under MATFX tau (corrected p 0.0385, cell 36). It contributes to the NFSI count of 5 in table1-feature-counts, which is not reproduced anyway.

### 4. Critical findings

None of the 13 findings is rated `critical`, and I agree none should be. Nothing printed shows a merged or split recording, misfiled subject, session or area, mixed clocks, or a contaminated spike train:
- Cell 7 shows no duplicates.
- In cell 7, 478 of 483 cells step at the table's onset. The 5 exceptions still step at onset; their 2–3.6 mV change 0.3 s earlier is not a clock offset.
- The 4 cells of the paper's 450 that the files place in deep layers (cell 21) may be layer errors on either side, but nothing shows which side is wrong.

On the other findings:
- Finding 11 names no notebook cell. Cell 3 shows it (105 files, offset up to 433.6 pA).
- The major and minor ratings of findings 1–7 and 11 are appropriate.
