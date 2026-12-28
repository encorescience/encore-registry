I wrote `claims/jepma-2016.yaml` with 35 claims, and the checker reports 0 problems. I didn't open the dataset's files or commit anything.

**Text read**
- **Paper:** the open-access full text from Europe PMC (PMC5085041), including the Methods and figure legends. The article XML at PLOS lists no supplement and the text cites none.
- **Figures:** no PDF was supplied, so I read the published images of Figures 2 to 5 at journals.plos.org. The R and p values of Figure 5B appear only there.
- **Code:** the paper links no analysis code of its own, only the Multilevel Mediation toolbox. I read that toolbox and its CanlabCore dependency at current commits, which are recorded in the file. The paper gives neither a version nor the options used.

**Counts**

| | Claims |
|---|---|
| With a quote | 35 |
| With statistics (42 entries) | 25 |
| With a criterion | 35 |
| With expected values | 11 |

**Details the paper leaves open, with the readings named**
- **Learning-rate transform:** the Methods call it a logit but print ln(1/(1 - LR)). The readings are the printed formula or the standard logit. Trials where it is infinite are either left out or set to the participant's most extreme finite value.
- **Second-level weighting:** equal or precision weights.
- **Regression coding:** centred or 0/1 condition codes, with or without the three-way interaction.
- **Normative model start:** the first belief is the participant's first prediction or 150.
- **Averaging of learning rates:** the mean of participant means or all trials pooled.
- **Single-claim choices:** these cover the electrode-wise mediation threshold, Pearson or Spearman for the model variables, z-scoring in Figure 3C, the lower range for P3 saturation, zero-error trials in the P3 baseline correlations, and trials near a second change point.
- **Permutation test threshold:** the paper gives none but calls .07 "stronger than expected". I used .10 for partial outcomes and for the P3 absence claim, marked as an assumption.

**Missing or inconsistent in the paper**
- **Pitman's test:** for obvious change points, the printed variances and R imply a t of about 1.6 (about 2.1 at the edges of rounding), not the printed 3.3. The paper doesn't describe its form of the test, and the criterion says so.
- **Subjective state:** ratings exist for 25 participants, but the paper doesn't say how many are among the 30 analysed. The reported t(48) is a two-sample test on paired data.
- **P3 variance:** only "t < .5" is printed, with no p, so that claim has no statistics entry.

**Data some claims need:** three claims need the full EEG (`fig3a-p3-centroparietal`, `erp-mediators-specificity`, `erp-p2-negative`). Two need the subjective-state ratings (`baseline-effect-controlling-subjective-state`, `subjective-state-no-drug-effect`). The archive's description mentions neither.
