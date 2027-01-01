I wrote `claims/pavlov-2020.yaml` with 28 claims. The quote checker reports 0 problems, and nothing is committed.

**Text read**
- **Main text:** the PubMed Central copy (PMC7527344), including the full Methods.
- **Supplement:** the docx, with Figures S1 to S5, Tables S1 to S4 and the model formulas. I read the Figure S5 correlations from the text inside its embedded vector image.
- **Code:** the paper links none, so I read none.
- **Dataset:** I looked only at its title and archive summary, not its data or files.

**Counts**

| Field | Claims |
|---|---|
| Quote | 19 |
| `inferred` note instead of a quote (values only in the supplement) | 9 |
| Statistics | 18 |
| Expected values | 16 |
| Criterion | 28 |

**Details the paper leaves open, and the readings named**
- **Baseline normalization:** each trial by its own baseline, or by the participant's average baseline for that condition.
- **Artefact rejection:** done by eye, with no reported rule. Use the dataset's cleaned data or marks if it has them; otherwise any rule is an assumption.
- **Participant's power per task:** mean over trials, or mean of the three load means.
- **Trials without a response:** counted as incorrect, or left out.
- **Mixed-model coding:** effect codes of ±1 or ±0.5. From Tables S1 to S3 I inferred that Load is numeric, Performance is standardized, and Retention is coded positive.
- **Pairwise accuracy tests:** uncorrected, Bonferroni, Holm or Tukey, each at 0.005 and 0.05.
- **Bayesian regression prior:** the default scale of the BayesFactor package, or its two other preset scales.
- **Residual change score:** not defined; read as the residual of Manipulation power regressed on Retention power.
- **Alpha load slope:** single trials are judged and load means shown. The accuracy measure for the retention-only test is also open.
- **"Accuracy" in the 5-letter theta test:** overall accuracy is judged, and 5-letter accuracy is shown.
- **Reliability items:** single trials, or load means.
- **"Maximal power" by channel:** largest change in the direction shown, or highest signed power.
- **My own standard choices:** the paper gives no measure for the ERP spikes or for comparing regions with other channels, so those criteria use choices of mine. The spike choice is labelled as standard; the author should record both as deviations.

**Missing or inconsistent in the paper**
- **Main figures:** images of Figures 1 to 4 were not supplied. No claim takes a number from them, but the mean accuracy per condition (Figure 1B) appears nowhere in the text, so no claim tests those values.
- **Alpha main effect of Performance:** the Results print p = 0.359 and Table S2 prints 0.395. The table's t value (-0.85) fits 0.395. Both are recorded in the claim.
