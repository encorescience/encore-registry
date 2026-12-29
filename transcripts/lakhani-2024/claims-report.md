I wrote `claims/lakhani-2024.yaml` with 51 claims. It passes the schema and `claims_check.py` with 0 problems, and I didn't commit it.

**Text read**
- **Paper:** the bioRxiv preprint posted 24 September 2024, with Methods, Figures 1 to 6, Table 1 and Supplemental Figures 1 and 2. I read the figures on the PDF pages for their significance marks and unit counts.
- **Code:** `lakhanialishah/WhiskerAnalysis` at commit `c501fff`. I did not open its `stim_matrices_for_each_day.mat`, because it holds recorded data. Its README says it gives the columnar whisker and condition for each recording day.

**Claims**

| | Count |
|---|---|
| Total | 51 |
| With a quote | 40 |
| Inferred (Table 1 and supplemental panels no sentence describes) | 11 |
| With statistics | 26 |
| With expected values | 9 |
| With a criterion | 51 |

**Settled by the code or the printed counts**
- **Response test:** the code gives a 0 to 50 ms window, p < 0.0056 for the columnar whisker, and p < 0.05/7 for velocity thresholds.
- **Proportion test:** it must be two-sided. The printed counts match the figure marks that way, and a one-sided test would star Figure 3H.

**Left open, with the readings named**
- **ANOVA:** the difference between curves could be the main effect of condition or the interaction.
- **Tukey family:** within each velocity, or over all cells.
- **Spontaneous rate units:** all L5/6 regular-spiking units, those with a best whisker, or those recorded in a barrel. The Mann-Whitney test's sidedness is not stated, so I took it as two-sided.
- **Table 1 test:** none is named, so Mann-Whitney or an unpaired t-test.
- **Table 1 units:** columnar-whisker responders (the legend) or best-whisker units (the active code). From the printed means and SDs, a t-test reaches the P21 marks only with the best-whisker counts.
- **"Smaller increase" in the KO:** the level reached, or the size of the increase.
- **KO after deprivation at low velocities:** compared with deprived or undeprived WT, and using all units or responders only.
- **Waveform overlap:** component curves unweighted or weighted. For "results remained similar", either the same significance or the same direction.

**Where the Methods and code disagree:** the Methods lead and the code is a named variant. This covers the columnar-whisker baseline (1 s against 50 ms), the best-whisker rule and the missed-spike measure.

**My own choices, not the paper's**
- **Partial outcomes:** the rules for "partially reproduced".
- **Table 1 tolerance:** 10% of each mean, because the printed SDs would pass almost any value.
- **Overlap tolerance:** 2.5 points.

**Missing from the paper**
- The number of mice per condition, and the unit counts behind the spontaneous rates.
- Any ANOVA F or p values, or exact p-values. Non-significant results have no p at all, so those claims carry no statistics.
- Denominators for Supplemental Figure 1.
- The layer limits for each recording, and the code for the statistical tests; neither is in the repository.

The text also contradicts itself in two places, both noted in the claims. Figure 6A is "not significant" only in the Discussion, and the Discussion cites the WT fast-spiking result as 6F when it is 6D.
