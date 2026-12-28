The claims file mostly matched the paper, but one claim had wrong numbers and several had wrong paragraph references; both are fixed. The checker's result line after my edits is `claims/walch-2019.yaml: 19 claims, 17 quotes, 0 statistical values, 0 problems` (it was the same before them). I committed nothing.

**Changes, by claim**
- **mesa-sleep-wake:** The heart-rate-only and motion-only AUCs (0.699, 0.768) were the accuracies from Table 8's sleep-correct-0.8 row, not the AUCs. They are now 0.718 and 0.822, and I added the motion-plus-heart-rate AUC, 0.827. The statement says more features improve sleep/wake, so the criterion now also requires the all-features set to have the highest AUC (Table 8 gives 0.845).
- **mesa-three-class:** The statement says the MESA kappas beat the Apple Watch ones. The paper says this for sleep/wake (0.525 against 0.455) as well as three classes, but the criterion only tested three classes. I added the sleep/wake comparison, a rule for partial reproduction, the Discussion paragraph as a source, and the three claims whose values it uses under `depends_on`.
- **sw-all-features-best:** The statement limited the finding to sleep/wake, which the paper's sentence does not. I restated it as the paper says. The criterion still judges on sleep/wake, and now lists the Table 6 three-class values that go against the finding, to be shown alongside.
- **sw-nn-headline, table6-three-class:** The Discussion paragraph numbers were wrong. They are now paragraphs 1 and 8, and 4 and 8.
- **three-class-hr-improves-nrem-rem:** The source paragraph was 6; it is 8. The relative-gain reading from Table 6 is 39% to 49%, not 39% to 47%.
- **three-class-motion-weakest:** The source paragraphs were 4 and 5; they are 5 and 7. The criterion now uses the paper's threshold steps (0 to 1 in steps of 0.05), with the code's 0 to 0.95 as a variant.
- **sw-hr-adds-little:** The largest change in wake correct from adding heart rate is 0.014, not 0.013.

**Still open (listed in `checks`)**
- Several criteria use thresholds or measures the paper does not give. Each is named in its criterion as this file's reading:
  - an AUC change below 0.03 (sw-hr-adds-little)
  - a tie within 0.005 (sw-auc-nn-best)
  - the median per-subject specificity (loo-specificity-falls-with-tpr)
  - Spearman correlations of error with WASO and SE (bland-altman-wake-error)
- In sw-all-features-best, the paper's general sentence is contradicted by its own Table 6 for three classes, so the claim is judged on sleep/wake only.
- I did not check the code details cited from the repository (hyperparameters, filter scaling, the clock proxy floor, the REM threshold rule).

Every main finding has a claim, and every claim comes from this paper. I checked every expected value against the tables and text.

**Ready:** yes; the new `checks` entry says `ready: true`.
