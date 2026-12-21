I checked `claims/hahn-2022.yaml` against the paper and corrected it, and the file is ready for an attempt.

**Checker result** (after my edits): `claims/hahn-2022.yaml: 32 claims, 30 quotes, 60 statistical values, 0 problems`. Before the edits it was the same with 58 statistical values.

**Changes, by claim** (each is also listed under `checks`):
- **Opening comment**: the paper doesn't say which type of sums of squares its Figure 2D and 2E ANOVAs used. The four groups are unequal in size, so the type can change the results. I added this as an open detail, with type III and type II as the readings.
- **proficiency-matches-first-block**: the tolerances had been capped at the distance to 1, which also narrowed the lower side. They are now 10% (0.098 and 0.097). I removed the reading of a 67-person sample: the error df of 65 with four groups gives 69 participants.
- **fig2d-learning-curve-steeper-after-sleep**: added the direction as the Figure 2D legend states it, next to the change-score reading. It now points to the open sums-of-squares type.
- **table5-morning-steeper-learning-curve**: removed the age-group statistic, since it is not the finding. Added Table 5B (first test only), which the Results cite alongside 5A, to the statistics, expected values and criterion.
- **pvt-no-circadian-effect**: added Table 5F, which the Results also cite.
- **table6-time-of-day-and-sleep**: added the missing reported p = 0.789.
- **fig2f-proficiency-vs-learning-curve**: the outlier part now uses the same three readings as fig3s2fg instead of a single rule of its own.
- **fig3s1a-power-higher-adolescents**: the criterion now requires the power cluster to cover the whole tested range, as the paper says it does.
- **fig3a-topography**: the electrode grouping is now presented as an assumption, not as the only grouping possible.
- **fig3s1c-cooccurrence**:
  - The eta squared tolerance is now 10% (0.096).
  - The age effect is judged at p < 0.05, because the paper's p = 0.001 is a reported value, not a cutoff.
  - The co-occurrence denominator and the sleep stage of Table 2 are named as open. Table 2's counts support spindles as the denominator.
- **fig3b-spindle-locked-amplitude**: dropped the 0.2-s window tolerance, which the paper doesn't give. The test is now that a significant cluster overlaps each reported window. Added which groups are compared.
- **partial-age-and-pvt**: the age covariate is open (age in years or age group).
- **fig3s4b-coupling-not-event-number**: the electrode is open (C4 or each electrode).
- **table1-learning-night-architecture**: the p thresholds had been copied from the table's exact values; they are now p < 0.05. Added the check that means fall within tolerance.

**Still open:**
- The authors' scripts are in the Dryad dataset, which readers don't open. They may settle the details named open: the sphericity correction, sums-of-squares type, electrode neighbourhood, filters, co-occurrence window, outlier rule and covariates.
- Table 6B prints p = 0.011 for t(202) = 2.252, which gives about 0.025. The attempt reports its computed p against both.
- No PDF was supplied, so the figures were not seen. Figure 3D's cluster extent and the covariate lists of Figure 3, supplements 3 and 4A rest on the text and Table 7.

Every main finding has a claim, and all claims come from this paper. Nothing is committed.
