**Checker result:** `claims/ciaramelli-2021.yaml: 20 claims, 20 quotes, 44 statistical values, 0 problems` (same before and after my edits). The paper text is `paper/10.7554-elife.67387.txt`, not `paper/ciaramelli-2021.txt`.

**Changes**
- **r2-condition:** I reworded the statement. The paper says the Group by Condition interaction (p = 0.050) "just failed to reach statistical significance" and only "suggests" that patients drive the drop. The old wording ("at the threshold", "reflects") claimed more than that.
- **Opening comment (site control):** I removed the line saying the post hoc means 0.37 and 0.35 differ from the main analysis's raw means. The paper prints no raw patient means for large and small rewards, and a difference of 0.02 agrees with the printed 0.01 within rounding. Both readings of these means (least squares or raw) are kept.
- **eft-ability-italy:** The criterion now says how the past and future means (18.19 and 15.37) are formed. Each is the mean of internal and external details, weighted over all 15 participants, which I confirmed from Table 2.
- **lesion-overlap:** The criterion no longer requires BAs 11, 10 and 32 to have the largest mean lesion volumes. The paper calls them the region of maximal overlap, which is a different measure.

**Checked and found correct, no change:**
- The chi-square of 2.12 is the uncorrected Pearson value for the 8/4 and 35/6 counts.
- Table 1 gives mean age 57.42 and mean education 13.42, matching the paper.
- The overall R2 means (0.64 and 0.54) are the group means weighted by participant count.
- Every Table 2 mean behind the two cue-word claims matches.
- The confined and lateral magnitude effects (−0.04 and 0.10) combine to the patients' overall 0.01.
- Every main finding has a claim, and every claim comes from this paper.

I added an entry under `checks` recording these changes.

**Open**
- The text does not say which four patients have lateral prefrontal damage. `auc-without-lateral` and `lateral-vs-confined-magnitude` are blocked unless the dataset says.
- The cue-word scores of the 29 comparison controls and the lesion maps may not be in the Dryad deposit. `eft-ability-italy`, `eft-ability-canada` and `lesion-overlap` depend on them.
- These details are left open by the paper, and the file already names its readings for each:
  - the delays in days for the hyperbolic fit
  - how R2 is defined for the nonlinear fit
  - whether the AuC curve starts at delay 0
  - how the Fisher post hoc tests are run
  - the sums of squares in the site control
  - the JASP prior for the Bayesian tests

**Ready:** yes (`ready: true`). Nothing was committed.
