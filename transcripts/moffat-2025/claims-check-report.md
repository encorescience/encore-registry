I checked the file, made ten corrections from the paper and supplement, and logged two open problems. I judge it ready for an attempt (`ready: true`). Nothing is committed.

**Checker:** `claims/moffat-2025.yaml: 16 claims, 15 quotes, 40 statistical values, 0 problems`, both before and after my edits. Every quote and every interval matches the text. All expected values and tolerances are the paper's numbers, with each tolerance set to the larger distance from the estimate to its 95% HPD bound.

**Changes, by claim**
- **Header, note O2 (what counts as a "trend"):** it said the autistic-trait trend counts as a trend under reading (b). It does not: the 89% interval reaches about -0.39, and self-esteem's reaches about -0.03. I added reading (c), that less than 10% of the posterior lies on the other side of 0. I also recorded that no single reading makes both of the paper's trait trends into trends.
- **self-esteem-autistic-trends:** the criterion required a trend rule that the paper's own values fail. It now decides on sign, tolerance and the HPD including 0, and only reports the trend rule.
- **underestimation-both-conditions:** the model's rows (one per trial, or one mean per participant and condition) are not stated in the paper. This is now named as open, with both readings.
- **enjoyment-negative, complexity-negative:** the text does not give the direction of the between-condition contrast of slopes. The sign is now open and the size is compared. For enjoyment, I also recorded that the Discussion's summary gives the opposite sign from the Results; the Results are followed.
- **brain-contrast-performed-unknown:** I recorded a second inconsistency. The Discussion names right IPL and leaves out left MFG, which contradicts Table 1; the table is followed.
- **brain-aggregated-ipl-trends:** Supplementary Figure 6 plots raw estimation error, and its slopes are the same size as Table 1's. So the expected values apply to raw error, and z-scored error becomes a variant.
- **brain-inverted-responses:** the paper gives no test for this statement, so the criterion's points of comparison are now named as the reader's choice.
- **body-competence-moderation:** Supplementary Figure 6 settles the ROIs (left IFG, left STG, right IPL, right MC). The "three negative associations" are the three body-competence levels, and body competence is z-scored.
- **sample-descriptives:** I added the reasons for the tolerances, as the protocol requires.

**Still open**
- **Not fixed by the paper or supplement:**
  - the priors (O1)
  - how slopes are averaged across conditions (O3)
  - the trend rule (O2)
  - the rows of the behavioural models
  - the formulas for the enjoyment, complexity, recognition and body-competence models
  - the readings for the brain model

  The analysis code is said to be in the target dataset, which I was not allowed to read, so it may settle some of these.
- **Default priors:** the claims that test for an absent effect use brms's default priors, but the paper used weakly informed priors that it does not specify.

Every main finding in the paper has a claim, and no claim comes from outside the paper.
