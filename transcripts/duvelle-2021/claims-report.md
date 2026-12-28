I wrote `claims/duvelle-2021.yaml`. It has 35 claims and the quote check passes (`tools/claims_check.py`: 0 problems). Nothing is committed.

**What I read.** The version of record, open access from Europe PMC (PMC7988036): main text, Tables 1 to 3 and the STAR Methods. I also read both supplements: Document S1 (Figures S1 to S7, Tables S1 to S4) and Document S2 (the article plus its supplement). Three equations are missing from the main text (bridge index, decoder, confusion matrix), so I took them from the Document S2 text. I rendered a few PDF pages to read figure panels: Figures 1, 2N/O and 4, and Figures S3, S5 and S6. I did not watch Videos S1 and S2.

**Code not read.** The paper's MATLAB code is stored inside the same EBRAINS dataset, and I was told not to open the dataset's files, so I did not read it. No other repository is linked. Every criterion therefore comes from the Methods, legends and tables. The opening comment asks the author to say wherever the deposited code settles a detail left open below.

**Counts.**
- **Quotes:** 34 claims have a quote. The other one, Table S2's cluster-quality numbers, is marked as inferred because no sentence of the text states them.
- **Statistics:** 26 claims have statistics, 72 values in all.
- **Criteria:** all 35 claims have one.
- **Expected values:** 7 claims have them.

**Details the paper leaves open, and the readings named:**
- **Figures 2C and 2I:** the text says O2-C1 correlations were "not different" from O1-O2, but Table 2 prints F(1,509) = 6.0, p = 0.015. Row I (One-Way) is identical to row C, and 161 One-Way cells cannot give 509 degrees of freedom, so row I is probably a copy of row C. The claim is tested as "O2-C1 not lower than O1-O2".
- **13 connectivity-remapping cells "(4.5%)":** 13 of 261 is 5.0%. The count is the target; the percentage is read either as of 261 cells or of a total the paper doesn't give. The patterns 0100 and 0101 come from the red labels in Figure 2N.
- **Field region connectivity:** 8 or 4 neighbours.
- **Figure 4A:** "more than 50% of cells" read either per session or pooled.
- **Figure 4B, t(182):** the unit of the test is unclear; two readings of the correlation matrix entries.
- **Decoding "above chance":** the paper names no test. I used the Methods' general rule (one-sample t tests with Holm-Bonferroni). Quadrant boundaries are read as either the box diagonals or the midlines.
- **Push rate normalisation, Figure 1D/E:** two readings of how pushes per door side are averaged.
- **Figure 1I:** a two-way ANOVA (as Table 1's terms imply) or the "univariate ANOVA" the text names.
- **Figure S6C/D:** the KS tests compare either all session pairs or only O2 against C1.
- **Figure S4N:** the z-score is taken either over the session or over the window.
- **Smaller points:** the waveform-quality firing rate is from either the peak session or the mean over sessions. Bins on a door line in the bridge index are left out, and the number of door-push shuffles is set to 1000; both are standard choices, stated as such.

**Missing from the paper:**
- The Figure S5 t-tests appear only in the figure image (t(196) = -1.9, p = 0.056; t(115) = 1.1, p = 0.288). I put them in that claim's criterion so the checker passes.
- No test is named for the field-shift comparison in Figure S5B/E, so that comparison is judged on the means.
- Table S4 labels both of its C rows "One-Way", so the Closed-Door firing-rate statistics are ambiguous; no claim relies on them.
- The paper's chi-square for the place-cell proportions (χ²(1) = 0.021) looks too small for the reported counts; the criterion runs the test as written and reports both.
