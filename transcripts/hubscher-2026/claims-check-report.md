The checker reports `claims/hubscher-2026.yaml: 29 claims, 29 quotes, 6 statistical values, 0 problems`. I recorded the file as `ready: true`, so it is fit for an attempt. Table 1 matches the header's counts (56 participants, 35 M and 21 F, AIS 33/13/9/1, level groups 24/15/12/5), and B24 is the only match for the Figure 1 participant.

**Changes**
- **Header, baseline:** reading B2 for ARM was identical to B1. It is now the seated value after catheter insertion, which the Figure 6 legend lists.
- **Header, claims of absence:** `arm-no-sbp-hr-correlation`, `no-sex-difference`, `arm-symptoms-no-sbp-difference`, and the AIS and level claims that refer to them listed several readings without saying which decides. The main reading is now B1 with N1, and the others are variants.
- **Header, disagreements in the paper:** I added two.
  - The orange bars in Figure 2B are insertion only in the legend, but insertion or withdrawal in the Results.
  - The CMG trigger is "first sensation" in the Abstract, but "bladder sensation" in the Results.
- **`no-symptoms-above-60`:** the statement fixed a denominator that the Results sentence leaves open. I reworded it.
- **`silent-ad-majority`:** the decision rule contradicted itself. Reading (a) now decides when the two differ.
- **`questionnaire-bladder-more-symptoms`:** I noted that the printed counts give p < 0.001 only without the continuity correction (0.0005 without, 0.0011 with).
- **`fig3abc-cmg-arm-comparable`, `upper-cervical-less-hr-reduction`:** the decision rules are now marked as this file's, since the paper gives none.
- **`fig4b-cmg-hr-by-level`:** the Bonferroni correction is not in the paper, so it is now only a variant. The source now cites the legend, where p < 0.05 is given.
- **`fig5a-cmg-symptoms-larger-sbp`, `fig5b-cmg-trigger-events`, `fig2b-arm-trigger-events`:** I corrected the source or legend wording.
- **`cmg-pressure-most-common-trigger`:** new claim, for the Discussion's finding that high detrusor pressure was the most common CMG trigger.

**Still open** (named in the file)
- The paper does not say which rest is the baseline.
- Symptom counts during CMG are given as 43.6%, 30/56 and 25/56, and the paper does not reconcile them.
- The denominators and missing values behind the percentages are not described.
- The pairwise test behind Figure 4B is not stated, nor is how close in time two events must be to concur in Figure 5B.
- No PDF was supplied, so values shown only in Figures 2 to 5 could not be checked.

I did not look at the dataset's data, and nothing was committed or pushed.
