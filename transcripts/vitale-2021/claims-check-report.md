**Checker result:** `claims/vitale-2021.yaml: 29 claims, 28 quotes, 66 statistical values, 0 problems` (the same before and after my edits).

I checked every quote, p-value, mean and spread against Tables S2 to S4, Table 2 and Table 3, and they all match. Supplementary Table S1 is only an image inside the supplement file, so I decoded it and read it directly. Its Tukey mean differences and which comparisons are significant match `fig1b-abeta-load-rises`.

**Changes, by claim:**
- **`fig3a-sag-10m-smaller`:** to count as reproduced, there must now also be no significant difference at -150 and -100 pA. The statement and the Results both say there was none; before, the criterion only reported those comparisons.
- **`fig4c-dvdt-unchanged`:** it now counts as reproduced under reading (a) or reading (b), not only when both hold. The protocol says a claim is reproduced if it matches under any reading the paper allows.
- **`fig6b-instfreq-1m-lower`:** the early intervals that must show no difference are now 1 to 6, not 1 to 4. "From pulse 7 to 10" puts the start at interval 7, and Table S4 shows intervals 1 to 6 as not significant.
- **`discussion-apwidth-narrowing-size`:** the criterion now lists Table S3's narrowing under reading (b), 10.6% at 4 months and 8.4% at 10 months. It also says the paper's own means sit at the lower edge of the "about 10 to 15%" range. That sentence also cites other mouse models, so it is marked open.

I added a `checks` entry at the end of the file with these changes and the open points.

**Still open:**
- No claim covers Supplementary Figure 1, a model result showing the time constant without I_h, flat across currents. It supports the main results but is not one of them, and its legend states no result.
- The unit for input resistance is garbled in the text as "(G )". MOhm is the plausible reading, as the claim already says.
- The thresholds for "partially reproduced", such as 6 of 8 currents or the ratio bands in the I_h model claims, are the first reader's own choices. The paper gives none.

**Ready:** yes (`ready: true`). Nothing was committed.
