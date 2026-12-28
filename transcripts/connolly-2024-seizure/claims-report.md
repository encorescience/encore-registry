I wrote `claims/connolly-2024-seizure.yaml` with 22 claims. The checker finds every quote and reports 0 problems. Nothing was committed.

**Text read**
- I read the version of record (PMC11356443) in full, with its Methods, S1 File and S1 to S6 Tables.
- The stored paper has no figures, so I read Figures 1 to 6 as images from the PLOS site.
- I also read the published peer review, which adds no method details.
- The paper links no analysis code. I took the Chronux default settings from a GitHub copy, `jsiegle/chronux`.
- I read only the dataset's title and description, not its files or data. An earlier transcript in the repository, `transcripts/connolly-2024-seizure/claims.md`, came up in a search, and I did not open it.

**Counts**

| Field | Claims |
|---|---|
| Quote | 22 |
| Statistics | 20 (41 p-values) |
| Criterion | 22 |
| Expected values | 11 (3 on counts, 8 on coherence) |

Power means are quoted from the tables but not used as targets, because their arbitrary units depend on a normalization the paper does not describe.

**Details left open, with the readings named**

The first six are set out once, in the criterion of `fig2e-hpc-power-onset`, and the other claims refer to them.
- **Contact normalization:** z-score over the whole recording, or over each seizure's extract.
- **Hippocampal electrode in NHP 2:** the 12-contact electrode, or the chronic lead.
- **Tapers:** the Chronux default (3, 5), or (2, 3). The second is a common choice of mine that the paper does not mention.
- **Windows in each 3 s period:** wholly inside it (as Figure 3A suggests), or centred in it.
- **Dunnett's test after Friedman:** on ranks, or on values. Tukey's, named in the figure legends, is a variant.
- **Bonferroni family:** the three bands, or all tests of that kind on the signal. After Friedman, the readings are Dunnett's own adjustment, or that times three.
- **Comparison of offset patterns:** Mann-Whitney (Methods), or ANOVA on ranks with Dunn's test (legends). For the claim of no post-ictal difference, the legend's test decides.
- **Undetermined seizures in the chi-square tests:** included, or excluded.
- **What RHY is compared with in Figure 6E:** ARR alone, or both ARR and BS.

Some cut-offs for "partially reproduced" are mine; five criteria say so explicitly.

**Missing or inconsistent in the paper**
- **Seizure times and pattern labels:** these were assigned by hand with no numerical rule. If the dataset lacks them, the claims that need them cannot be rebuilt from the signal.
- **Onset chi-square of 0.22:** the counts in Figure 4C give p of about 0.75 or 0.89, so 0.22 is recorded but is not a target.
- **S6 Table:** it prints no significance marks, so those p-values come from Figure 6.
- **Text, tables and figures that disagree:**
  - S2 Table and Figure 3B give different coherence values.
  - S4 Table gives 44 RHY seizures where the text gives 21, and prints a BS coherence of 0.050 where Figure 5F shows about 0.50.
  - Some SI and SN power scales differ tenfold between tables and figures.
  - The text names only NHP 1 for the 8-12 Hz hippocampal increase at offset, while S1 Table and Figure 2E mark both animals.
