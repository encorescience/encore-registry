I checked `claims/jernigan-2026.yaml` against the paper and corrected it; I'd call it ready for an attempt. Nothing is committed.

**Checker:** `claims/jernigan-2026.yaml: 45 claims, 44 quotes, 17 statistical values, 0 problems`. I got the same result before and after my edits.

**Changes, by claim**
- **fig1-example-units:** The Methods run the ANOVA on each image's rate averaged over its repeated showings, not on single presentations; the criterion now says so. Which categories enter the test is now listed as open: the six in Figure 1 or all nine in set 1. The requirement that front wasp differ from every other category came from a figure nobody read, so it is now reported but not used to judge. The statement is softened to match.
- **figs4-body-context-population:** The criterion claimed the head-only faces were shown in more than one recording. The Methods say they were shown "for one wasp cell". What counts as one observation, and how rates are z-scored, are now listed as open readings.
- **fig2a-other-categories-near-zero:** The criterion now says its test for "few" was chosen by the claims writer, not taken from the paper.
- **fig4a-strongest-trial-colored:** The statement said the cells fire more to silhouettes. The paper only says they "tended" to, and the statement now says that.
- **figs3a-silhouette-selective-broad:** The paper says 24% "of all visual neurons recorded", and the statement no longer limits that to set 1. The criterion now lists set 1 or all sets as the base. I noted that the preprint table gives 17.6% for set 1.
- **fig4d-scramble-si-declines:** Treating each cell as a random effect in the population model was invented. Pooled and random-effect fits are now both listed as readings.
- **fig4f-scramble-u-shape:** The Methods don't say how many tests the Bonferroni correction covers. Both options are now listed: 15 pairs of scramble levels or 8 cells.
- **fig5e-neural-face-dimensionality:** The expected value is now 9.55, so the tolerance covers the claim's own stated range of 8.1 to 11. The old value of 9.5 did not reach 11.
- **fig5f-mantel-neural-face:** The paper doesn't name the distance measure, so Euclidean distance is now marked as an assumption.
- **si-positive-units-face-variation:** The preprint table has exactly 242 set 1 units with SI above 0 in the lateral protocerebrum. That matches the paper's 242 and supports the first reading.
- **fig6-set3-face-discrimination:** The first reading now uses the Methods' model as written, including the wasp ID term.
- **set4-pigment-location:** The time window "200 ms before and after stimulus onset" can be read two ways, and both are now listed.

The other claims, the main-findings coverage and the sources stood up. Every claim comes from this paper or its preprint's tables.

**Still open**
- The 24% front-silhouette share doesn't match the preprint table under either base. The Cell version of that table may differ.
- The Cell supplement was not supplied: Figures S1 to S12, Tables S2 and S3, and Data S1 to S9, including the R script. Several windows, kernels and unit selections therefore rest on the listed readings.

**Ready:** yes, and the entry under `checks` records `ready: true`.
