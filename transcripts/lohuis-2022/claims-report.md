I wrote `claims/lohuis-2022.yaml`. The quote checker passes: 25 claims, 24 quotes, 9 statistical values, 0 problems. Nothing is committed.

**Text read.** The version of record (J Neurosci 42(26):5229–5245), from the supplied PDF's text: main text, Methods, figure legends and Table 1. The paper has no supplement or Extended Data. It links no code; it says code and data are "available ... on reasonable request", so all methods come from the Methods and legends. The PDF could not be rendered here (no poppler), so numbers shown only inside figure panels were not read. That includes the Venn percentages of Fig. 3E; Fig. 3H's legend gives the three numbers the claim needs.

**Counts.**
- 25 claims; 24 have quotes and one is marked `inferred` (the Table 1 accuracies).
- All 25 have a criterion and 17 have expected values.
- 3 claims carry `statistics`, 9 values in all: the chi-square tests of Fig. 1E and 2C,D, and the corrected Wilcoxon test of Fig. 4I. The paper reports nearly every other test as a Bayes factor. The schema only takes p-values or intervals, so those Bayes factors and Cohen's d values are in the criteria and expected values.
- Claims cover: behaviour, responsive fractions in trained versus naive mice (Fig. 1–2), the encoding model (Fig. 3), decoding (Fig. 4, Table 1), TCA (Fig. 5), the check that silencing worked (Fig. 6), V1 and PPC inactivation (Fig. 7–8), the choice model (Fig. 9) and conflict trials (Fig. 10). The six PPC-inactivation results are claims of absence, judged on the paper's Bayesian tests.

**Open details and the readings named for each:**
- **Bayesian t-test prior scale:** r = 0.707 or r = 1. The Bayesian ANOVA and correlation use standard defaults, named as such.
- **Signal detection model fit:** maximum likelihood on counts, or least squares on response rates.
- **Error-rate denominator (10.5% / 14.9%):** three readings.
- **Pooling for the 324 / 407 ms reaction times:** all trained-mouse sessions, or control trials only in inactivation sessions.
- **Trials for counting a neuron as responsive (Fig. 1E):** all trials of the modality, or maximal changes only.
- **Continuity correction in the chi-square tests:** with or without.
- **Fig. 2E t-test:** paired or unpaired.
- **Encoding model:**
  - Neuron set: Fig. 3G says N = 483, but Fig. 1 counts 453 trained neurons.
  - EV window: fit on −0.5 to 2 s with EV taken on 0–500 ms, or EV over 0–500 ms bins only.
  - Kernel spacing: a standard choice.
- **Fig. 3D shares:** two ways of averaging.
- **Shuffle bounds for joint encoding:** 2.5/97.5 percentiles (Methods) or 1/99 (Fig. 3H legend).
- **Trials for the reward decoding contrast:** with or without catch trials.
- **First-lick alignment of unrewarded trials (Fig. 4I):** two readings. The significance level is 0.05 in the Methods and 0.01 in the legend.
- **TCA:**
  - Decomposition: nonnegative or unconstrained.
  - Meaning of "expressed in" for the 20% filter: two readings.
  - Tensor time window and number of permutations: standard choices.
- **Labelling neurons as inhibited or excited (Fig. 6):** two readings. The counts also differ between legends: 90/38 in Fig. 6E and 95/39 in Fig. 6F.
- **Fig. 7F points:** per session and difficulty, or per session.
- **Fig. 8 psychometric parameters:** how d'max, n and s50 map onto the named d', sensitivity and threshold.
- **Choice-model lambda rule:** lambda_1se, or the largest lambda with equal accuracy.
- **Conflict-trial choice fractions:** of all trials, or of trials with a response.

**Missing from the paper.**
- No analysis code, so every method detail above comes from the Methods or is open.
- No figure-panel values could be read from the PDF.
- The paper does not say which sessions of the much larger EBRAINS deposit (about 3000 neurons, muscimol experiments) are its PPC, naive-mouse and inactivation sessions; the file leaves that for the author to find.
