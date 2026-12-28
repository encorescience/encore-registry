**Verifier report, round 2: Bjerke et al. (2021), doi:10.1016/j.isci.2020.101906**

The claims file and the attempt record both list the same 57 claims. The record has 46 reproduced, 3 partially reproduced, 2 not reproduced and 6 blocked. Cell indices are those of the round-2 notebook, counted from 0. I did not re-run the notebook.

## 1. Outcomes and assumptions

**I agree with all 57 stated outcomes.** Each follows from its criterion and the printed outputs. For fig6-mouse-por-increase my confidence is low, and the record says the same.

**Assumptions (`assumed: true`, 7 claims).** All are stated.

| Claims | Assumption | Reasonable? |
|---|---|---|
| Five fig6 claims | Spearman p < 0.05, serial position, corrected counts, every level kept | Yes. It is now justified honestly, and the paper does not favour it over halves. Keeping levels from 1 or 2 animals is the weak part, and it decides the POR results in both species. |
| fig7-similar-trends-to-kim | Two Spearman correlations stand in for comparing bar charts | Yes |
| fig7-literature-comparison | Ranking by absolute difference | Yes, but a weak test, as stated |

**Assumption flags are applied unevenly.** The README and Summary say an asterisk marks an outcome that rests on "an assumption about a method the paper leaves open". Four unmarked outcomes also depend on which open reading is taken:
- **figs2-intrarater-reliability:** reproduced under 1 of 4 readings (cell 179). Its record entry has no `deviations` at all, so it needs at least that.
- **figs3-interrater-reliability:** the measure is undefined in the paper.
- **fig5d-parahippocampal-order-retained:** holds only under reading (b).
- **fig7-pv-lower-than-kim:** the best of 18 combinations is used.

The criteria allow "under one reading", so the outcomes stand.

**Claims file misreading (fig7-pv-lower-than-kim).** The statement says densities are lower "by on average 57% … 21%". The paper says they are "generally lower", and separately that "Differences … were on average 57% …". An absolute mean difference fits that wording. My round-1 problem 5 made the same mistake. The signed means remain useful, but they do not contradict the paper's sentence.

## 2. Sentences the outputs do not support

**Bearing on how a conclusion reads**

1. **Cell 154 and the record's notes (fig6-rat-no-gradient-prs-per):** "The size of the PrS change (1.31 times) is close to that of POR (1.27), which the paper calls a decrease."
   - This holds only with every level kept. The few-animal zero levels that the author blames for the POR result also shrink the POR ratio.
   - From the densities in cell 148, with only four-animal levels, I get POR 1.94 (1396 to 720) and PrS 1.16 (2630 to 2261). With at least three animals they are 1.72 and 1.24.
   - So PrS changes much less than POR, which favours the paper's "no clear gradient".
   - The same comparison is in the Figure 6 question in `findings`: "a decrease about as large as the one reported for the postrhinal cortex".
   - The outcome stands, because PrS stays significant.
2. **Cell 172 and notes (fig7-similar-trends-to-kim):** "The agreement is mostly between groups."
   - Cell 171 shows strong agreement within groups: hippocampal 0.92, striatum 0.90, thalamus 0.85, olfactory 0.70, isocortex 0.55 and subplate 0.49.
   - It is weak only in pallidum, hypothalamus and midbrain.
3. **Cell 163 and notes (fig6-mouse-por-increase):** "One level decides the test for POR."
   - This is true only for corrected counts. With uncorrected counts and shared levels, POR is still not significant (0.49, p = 0.13; merge b 0.59, p = 0.056; cell 162).
   - Summary, cell 193, "the levels averaged from few animals decide", needs the same limit for the mouse.
4. **Record, deviations of fig7-literature-comparison:** "The outcome is the same with 11" and "the result without them is shown as a variant".
   - Cell 174 runs only "method N". Neither variant is shown.
5. **Cell 169 and notes (fig7-pv-lower-than-kim):** "it is lower by 2.1% …, where the paper says 41%, 35% and 21%".
   - The paper gives these as differences, not as how much lower it is (section 1).

**Coverage statements**

6. **README:** "Each claim was also run with the diameter of the authors' spreadsheet and without the section corrections, and broken down by animal." Cell 16 similarly says "Two variants run beside it for every claim."
   - Neither variant is run for fig7-literature-comparison or the reliability claims.
   - The fig6 claims have no D = 11 run.
   - There is no per-animal breakdown for fig3-hypothalamus, fig5d-mouse-density-above-rat, fig7-pv-lower-than-kim or fig7-literature-comparison.
7. **README:** "Every count in the three spreadsheets was compared with the raw Nutil reports."
   - Cell 4 skips neighbour averages, "other" formulas and four sections without a report.
   - In rat 25204, 214 cells are corrected (cell 3), but only 36 of them were checked (cell 4).

**Minor**

8. **Cell 180 and notes (figs2):** "all seven groups give the printed ranges". The hippocampal range is 2–3% against the printed 1–3%, and it passes only by tolerance.
   - "Regions the text does not mention vary more" holds only for the inferior colliculus and brainstem (cell 179).
9. **README table:** "Parahippocampal region, density order kept between species | Reproduced" has no caveat. The printed order fails in both species, which the notebook and record do say.
10. **Cell 77 and notes:** these omit that MPN then VMH come first in only 1 of 5 mice (cell 76). Other claims report such counts.
11. **Record response, fig6-mouse-por-increase:** "VISpor rises as well in most readings". It rises in all 16 halves rows but only 2 of 16 Spearman rows.
12. **Record response, fig7-pv-lower-than-kim:** "VISpor has no counterpart in the Kim et al. table". Cell 168 lists only what was left unmapped and shows no search for one.
13. **Finding on the calbindin animals:** the six mice of the Methods and the "four sets" are only in a code comment in cell 13, not in its output. The claims file supports both.

All other "**Result:" conclusions, Summary sentences, README statements and notes match the outputs.

**My round-1 reasons.** All 57 are reproduced word for word, with the right outcomes. The appended problem texts are shortened but fair, and the `reviewed` paragraph is accurate.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 adopted reading decides outcomes | Resolved: marked as assumed, split of readings given |
| B2 mixed measures for VISpor | Resolved: a second count gives 8, 17 and 7 |
| B3 few-animal levels | Resolved for POR, but not carried into the PrS comparison (item 1 above) |
| B4 weak literature criterion | Resolved |
| B5 signed against absolute | Addressed as I asked, but my reading of the paper needs correcting (section 1) |
| B6 overwritten column | Resolved |
| B7 strict order fails | Resolved in the notebook and record, not in the README table |
| B8 name matching | Resolved: 7 regions mapped by hand, striatum unaffected |
| B9 incomplete variant | Resolved in `quint.uncorrected` |
| B10 scope | No change was needed |
| C: Figure S1 QUINT counts, animals per level, rho and p, mouse volumes | Resolved |
| C: rat volumes against an outside source, colour rows against Figure 6, manual counts | Still open and disclosed |

**What remains that bears on a conclusion**
- The PrS and POR size comparison (item 1) should be corrected in cell 154, the notes and the author question.
- The sentence on agreement with Kim et al. (item 2) should be corrected.
- The false variant statements for fig7-literature-comparison (item 4) should be removed, or the variants run.
- fig6-mouse-por-increase stays undecided until the authors explain how levels were matched.

None of these changes an outcome.

## 4. Critical findings

**No finding is rated `critical`.** The seven findings that carry a severity are one `major` and six `minor`, and I would not raise any of them.

- **Finding 1, manual counts missing (`major`):** the right rating, since it blocks six claims. Cell 188 supports it only through file names in the six datasets. It does not print a check of the supplement or of the uncleaned segmentations. The sheet names of Data S1 show no manual counts.
- **Finding 3, Hippo sheet postrhinal cortex (`minor`):** the closest to a hidden error, because the sheet does not say that VISpl is left out. Cell 11 shows it. `minor` is fair, because the raw counts in the same file reveal it and no outcome changes.
- **The other five minor findings:** cells 10, 12, 13, 14 and 15 show what they state, except for item 13 above.

No finding gives `versions` or `fixed_in`.
