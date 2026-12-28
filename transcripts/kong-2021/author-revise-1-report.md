The round 1 revision of `kong-2021-01` is finished. The entry re-ran without errors and passes its checks. The totals are now 23 reproduced, 10 partially reproduced, 3 not reproduced and 19 blocked. Nothing is committed.

**Outcomes**
- **`fig4c-stimulation-remaps-distal`** changes from reproduced to partially reproduced.
  - The verifier noted that I had justified the uncorrected Kolmogorov-Smirnov (KS) test partly because it returned the printed p-values.
  - The Methods name Prism, whose documentation says it computes this test with Lilliefors' method, so every claim now uses the corrected test.
  - For spatial correlation that gives p = 0.22. The paper's 0.039 matches the parametric test, and the notes say so.
- **`figs2-3d-both-directions-remap`** stays not reproduced, where the verifier would give partially reproduced. With the corrected test, counting a cell once or once per epoch gives the same outcome. The disagreement is recorded.
- The other 53 outcomes are unchanged, and the verifier agreed with them.

**Corrected or added**
- **Pair selection:** it now uses the exported Peak Position, as the paper's program does. This adds one pair after the surge (133). The dHPC-led counts, 37 and 59, give the printed chi-square of 5.042.
- **Blank Peak Z-scores:** they occur only where a correlogram is flat or several bins tie for the highest value. I lowered that finding from major to minor.
- **Choice of Z-score:** the authors' own sheet lists the exported Peak Z-scores, which supports the main choice. Counting the blank pairs would put the Figure 1 counts outside tolerance, and the notes say this.
- **Readings:** more BA cell classifications and Z-score choices now run through the synchrony and pairing claims, and the two-way ANOVA covers every selection where it applies.
- **Other outputs requested:** I added counts with all BA cells, an 18-pixel cut-off for place cell types, the README's data section, all column headers and a 0 to 6 s description for `figs2-1c`.
- **New minor findings:** one correlogram bin is wrong (2459 where the exported maximum is 32.7), and one pair has two columns with different values.

**Not done**
- Outcomes based on peak distance still use the distance along the x-axis, as the Methods define it. The notes say where the two-dimensional distance would reproduce the claim.
- Robot attempts within 10 s of the previous one cannot be excluded, and the steps before the deposited tables cannot be checked from this dataset.
- I added no question for a reader, because the verifier found no misreading of the paper that changes an outcome.
