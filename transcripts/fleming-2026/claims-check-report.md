The file is ready for an attempt. I made six changes, and three questions stay open but don't block it. I did not commit anything.

**Checker:** `claims/fleming-2026.yaml: 25 claims, 25 quotes, 47 statistical values, 0 problems` (the same before and after my edits).

**Changes, by claim:**
- **figs4bc-test-phase, criterion:** It required the ANOVA p to be at or below .001. The paper's own F(2,94) = 7.29 gives p = .0011, printed as .001, so the paper itself would have failed. The limit is now p at most .002, which is the p at the low edge of the F tolerance.
- **fig4cd-iauc-phq9, criterion:** Added the condition that the 90% HDI includes 0. The Results and the Figure 4 legend both say it does, and without it a credible effect could pass as this weaker finding.
- **fig4cd-iauc-phq9, statement:** Changed "inconclusive" to "less conclusive", which is the paper's wording.
- **table1-demographics, source:** The quoted sentence is in Discussion paragraph 9, not 8.
- **model-fit-diagnostics, source:** The sentence is in Preregistered Analyses paragraph 6, not 5.
- **Header O7:** Added an open detail with two readings: iAUC and reward learning rate are tested as moderators in separate models or in one model. The paper doesn't say, and affect-engagement-reward-lr depends on it.

Everything else matches the paper: statements, quotes, statistics, tolerances (each recomputed from the 90% HDIs) and methods. Every main finding has a claim, and none comes from another source.

**Open (recorded in the `checks` entry):**
- **affect-decline:** If the trial index runs 1 to 360, an engagement decline of 0.21 per trial would take ratings below 0. Numbering each rating type's ratings on their own fits the numbers better. The attempt runs both readings.
- **iauc-adiposity-none:** The primary-sample interval is printed as 0.01 to 0.04 with a mean of 0.01, which looks like a lost minus sign. The claim judges absence on the combined-sample HDI, a reading the paper doesn't state outright.
- **iauc-other-symptoms-none:** Scoring the impulsiveness scale (I-8) by its four subscales gives four tests where the paper reports one. Absence is clearest with the single overall score.

**Ready:** yes (`ready: true`).
