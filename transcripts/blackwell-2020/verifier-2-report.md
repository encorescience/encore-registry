# Round 2 verifier report: Blackwell et al. 2020, DRYAD:1t61c80 v78699

Counts taken from the claims file and `outcomes` in the attempt record: 49 claims, made up of 32 reproduced, 10 partially reproduced, 6 not reproduced and 1 blocked. The README and Summary agree. `docs/` is not in my directory, so I could not check the author's appeals to the protocol.

## 1. Outcomes and assumptions

**I agree with all 49 outcomes.** This includes the four where I said "reproduced" in round 1: fig4a-decrease, fig5c, fig8g and fig9g. SPARSENESS fixes 75 ms and does not list the window as open, so "partially reproduced" is the correct application of the criterion as written. All the tests hold in both windows, and only means miss at 75 ms. Fig 6b is not inconsistent with this, because its criterion does list the response window as open.

These agreements are conditional or weak:

- **fig3b, and also fig8b, fig8d, fig9b.** ABSENCE names reading (a), and under (a) each has a p < 0.05 (0.0013, 0.03, 0.045, 0.0063). For the last three, (a) can only be run on 196, 20 and 58 units. "Reproduced" rests on the header rule that the code settles open readings. The claims file contradicts itself here.
- **fig5b, fig9d.** The absence part also fails under (a). Fig 5b would become not reproduced and fig9d partially reproduced.
- **fig7b.** "Partially reproduced" is fragile.
  - It rests on 69.2% against 70.9% for negative lobes, which is 27/39 against 39/55.
  - That order fails under the main denominator in 2 of 5 seeds and in all four variants.
  - The conclusion says so.
- **fig2d-normal.** This depends on testing SD-normalized changes. Changes in Hz give p = 0.044 at 5 ms. This is stated.
- **fig8c, fig9e.** Not reproduced under the four-subset criterion only. See section 2 for how the evidence is described.
- **fig8e.** Weak evidence (7 of 11 units), and stated as such.

**Assumptions (`assumed: true`, 7 claims).** All are stated, and all are reasonable.

- **fig7b and both 7c claims:** the scramble scheme and the z-score. Three alternatives and the concatenated history were run.
- **fig8c, 8e, 9c, 9e:** SD over PSTH bins. The rule rebuilds 95 to 99% of feedback-cohort memberships (cell 14). For PV and SST it is supported only indirectly, by the row-shift argument (cell 16). Readings (a) and (b) are shown.

**Places where the claims file misreads or over-specifies the paper.** Every quote is verbatim.

- SPARSENESS gives "75 ms after onset" as method. The Methods paragraph on sparseness says only "tone-evoked firing rate". The 75 ms comes from the Unit selection and Response magnitude paragraphs. It is a fair inference, but it should have been listed as open. It decides four outcomes.
- The four-subset test for 8c, 9c and 9e is inferred from the Figure 8E legend. The criterion admits this. It decides 8c and 9e.
- ABSENCE's fixed reading (a) conflicts with the header's "the author follows the code".

## 2. Sentences the outputs do not support

Every "Result" text is identical to the corresponding note in the record, so each point below applies to both. The other numbers I checked match the outputs.

**Bearing on how a conclusion reads**

1. **README: "All units together show none."** Also cell 124: "this is no evidence for an effect of the laser … the 196 units together show no change (p = 0.2)".
   - This is true only for the 3 highest levels. Cell 123 also prints all 196 units at all 8 levels: +0.008, p = 0.019 (75 ms) and +0.011, p = 0.00068 (50 ms).
   - That is reading (ii) of the claims file, and no subset selection is involved. Neither text mentions it.
2. **Cell 164 (fig9e): "this is no evidence for an effect of the laser … one of eight subsets has p < 0.05 (0.033)".**
   - The one subset is magnitude decrease, the same subset and direction as the main result, with a similar size (-0.032 against -0.030, cell 163). The other half gives -0.001, p = 0.72.
   - The text should name the subset. "Weak or inconsistent evidence" fits better than "no evidence".
3. **Cell 72 (fig4b): "So their p-values are no evidence for an effect of ArchT."**
   - "Their" covers three subsets, but the label swaps explain only the two magnitude subsets. Spontaneous increase reaches p < 0.05 in only 0 to 12% of draws (cell 71).
   - For that subset, only the split halves (p = 0.92 and 0.17) support the sentence.
   - The swap and split-half checks used the 50 ms window, while the outcome uses 75 ms. The text does not say so.
4. **Cell 59 (fig3s1): "The tests find a decrease on both measures."**
   - This holds at -100 ms. Under the same reading, spontaneous correlations do not change at -20 ms (p = 0.78), at +8 ms (p = 0.99) or pooled (p = 0.14) (cell 58). The text omits this. The outcome is unaffected.
5. **Cell 116 (fig7c, decreased units)**
   - "Frequency width and size do not change either (p at least 0.39)" is true only for the main seed. Other seeds go down to 0.27.
   - Positive lobe size falls with the concatenated history (p = 0.038, cell 115). This is not mentioned.
   - "so the difference lies in the significance test" goes too far. The comparison swaps the whole lobe set, including the authors' matching and width measurement.
6. **Cell 113 (fig7c, increased units): "at least 0.27 for the negative ones".**
   - This is true for the four variants, but the sentence also covers the seeds, which go down to 0.066.
   - The "more than 50 of 100 runs" row, where negative temporal width changes (p = 0.014, cell 112), is not mentioned.

**Minor**

7. **Cell 26: "The means printed for 1 ms equal those found at 250 ms (5.65 and 4.83 Hz)."** The paper prints 5.6 and 4.9, and 4.83 does not round to 4.9. Finding 13 repeats this as fact ("the 1 ms means are those of 250 ms"). Only the ON mean supports it.
8. **Cell 181 and README: under (a) the absence would fail in seven claims, "and these sections say so".** The conclusions in cells 121, 127, 155, 161 and 173 give the p-values but not that the absence would fail.
9. **Cell 181: "the 75 ms window of the Methods"**, and the deviations' "The claims file and the Methods give 75 ms". See section 1. The README's "of the claims file" is correct.
10. **Cell 17: "the signs of their changes are close to an even split."** This is not so for SST-ArchT list 1 (15 up, 28 down) and list 4 (17, 9), or for PV-ArchT list 4 (5, 1) (cell 16).
11. **README, Summary and finding 5: "Five pairs of units …".** Cell 19 screened only three folders. The feedback cohorts and four of the other PV and SST folders were not screened, so five is a lower bound. The text does not say so.
12. **Cell 8 prints "all in sessions with a tetrode 10".** This is fixed text in the print statement and is not computed.
13. **Cell 117: "For AC everything is computed from raw spikes."** The outcome values of fig8s1-ac come from the authors' arrays (cell 151). The deviation says this, but conclusion cell 152 does not.
14. **fig1d note: "Its folder figs has only the drawn Figures 2 to 9."** Cell 4 prints counts by file type and no file names from that folder.
15. **README: "about seven minutes."** The execution timestamps span about 8 min 10 s.

**My round-1 reasons.** The record keeps my reasons word for word, apart from code formatting. It appends shortened versions of my numbered problems, which are faithful. Outcomes and `agrees` flags are correct.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1 STRF history | Resolved. The concatenated version was run and fits the deposited STRFs worse (0.80 and 0.82 against 0.92, cell 106). The cause of the 0.92 is still unknown, which is stated. |
| 2 Subset SD readings | Resolved (cells 123, 129, 157, 163). |
| 3 Circular subsets | Resolved by split halves and label swaps. The wording problems are items 1 to 3 above. |
| 4 Raw spikes against PSTHs | Resolved. 196, 20, 58 and 88 units match a row, and 24 files match none (cell 10). |
| 5 Ranking 50 or 35 frequencies | Resolved. No outcome changes. |
| 6 Outcomes that turn on the code | Resolved in the texts that matter most (3b, 4a, 5c, 6b, 8g, 9g, 2d). Partly for item 8. |
| 7 One scramble only | Resolved. |
| 8 Deposited lobes as evidence | Resolved. |
| 9 UNITS window | Resolved (cell 12: 95 and 129 pass). |
| 10 Inexact TOP7 rebuild | Resolved for the feedback cohorts (cell 8: same 7 frequencies wherever solvable). |
| 11 UNITS for Figure 2 | Resolved. |
| 12 Units not independent | Mostly resolved. Tests without M3222 were added for Figures 3A and 5A only. The Figure 4A and 5C sparseness falls, also largest in M3222, have only per-mouse means. |
| 13 Matched-rate means | Resolved (cell 90). |
| 14 Claims-file inferences | Open. The author says it is referred to a questions file, which I do not have. |

**What remains that bears on a conclusion**

- 8c: the all-units change at all 8 levels.
- 9e: the partial split-half replication.
- 8c and 9e: the observed changes are not compared with the size of the swap null. In 8c the magnitude-increase change is +0.042, against a null mean of about +0.021.
- 8b, 8d, 9b, 9d: these rely on "each condition's own TOP7" in the authors' arrays. In IC, that rule rebuilds exactly only about 45 to 75% of the PSTHs of units with raw spikes (cell 10). Other ranking rules were not tested on these cohorts.
- 7b: the outcome depends on the seed and the scramble.
- The claims-file questions on the 75 ms window, the four subsets and reading (a).

## 4. Findings rated critical

Three findings are rated `critical`. No finding gives `versions` or `fixed_in`, so there is nothing to check there.

| No. | Do the outputs show it? | Rating |
|---|---|---|
| 1 ArchT subset labels swapped | **Yes, cell 14** (the cell named). The lists of 58, 55, 7 and 30 units all change opposite to their labels. The ChR2 labels are right, with one exception among 36 magnitude-increase units. | **Critical is right.** Units are filed under the wrong label, and nothing in the file says so. |
| 2 PV and SST IC lists name the wrong units | **Yes, cell 16** (the cell named), for the main statement: list 1 of PV-ChR2 is 20 up, 19 down, 4 above 1 SD, and the shift counts are 85/93, 23/25, 69/74 and 104/109 against at most 48, 15, 44 and 55. "About equally" is too strong for some lists (item 10). The row-number mechanism and "labels also swapped" in three files are inferences from list lengths and shifts. The first is worded as such, the second is not. | **Critical is right.** |
| 3 Tetrode 10 labelled 1 | **Yes, cell 18** (the cell named): 7, 8, 3 and 9 units, and no other mismatch. That `CellInfo` is the correct side is assumed. "Deepest" and "shallowest" come from the paper's legend, not the output. | **Critical is right.** Deep units are filed in the superficial group. |

**Where I would rate otherwise**

- **Finding 5 (shared spikes, rated major): I would rate it critical.** Cell 19 shows the five pairs, with 20 to 48% of the smaller unit's spike times in common. This fits "a spike train that holds another unit's spikes", nothing in the files marks it, and a user would not notice. Its effect on 8b is small (p = 0.25 and 0.26 without four of the units, cell 120). The statement should name the three folders screened.
- **Finding 17 (24 unmarked raw files, rated major):** shown in cell 10. I would keep major.
- **Finding 8 (15 files with 4 repeats):** its `output`, `sanity`, is a tag on seven cells. Cell 3 is the one that shows it.
