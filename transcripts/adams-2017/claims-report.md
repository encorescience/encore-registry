I wrote `claims/adams-2017.yaml`. The quote checker reports 14 claims, 14 quotes, 2 statistical values and 0 problems.

**Text read:** the version of record from Europe PMC (PMC5708704, open-access JATS), with main text, Methods, Tables 1 to 9 and the figure legends. The paper has no supplement and links no code: the feature extractor (VB.NET with Math.NET) and the scikit-learn pipeline were never published. No PDF was available.

**Claims:** 14, all with quotes. Two have statistics, the Welch ANOVAs for Group A (F(1, 12.224) = 86.71) and Group B (F(1, 18.465) = 57.80), both p < 0.001. Twelve have criteria; the two Table 3 cohort-count claims are judged on their expected values alone.
- **Group A, the Tappy dataset:**
  - The full cohort: 217 participants, 162 PD and 55 without.
  - The analysis subset: 53 participants, 20 PD and 33 controls.
  - The classification result: 100% sensitivity, specificity and accuracy, AUC 1.00.
  - The Welch ANOVA on the predicted probabilities.
  - Latency features more accurate than Hold features.
  - The ensemble better than single models.
  - LDA improving accuracy.
  - Wt = 1.2 being the best weight.
  - Single features not being reliable.
  - "Less than 400 words" being enough.
- **Group B, neuroQWERTY on PhysioNet nqmitcsxpd:**
  - The subset of 50 (12 PD, 38 controls) is marked `data: elsewhere`.
  - The classification result (92%, 95%, 94%, AUC 0.97) and its Welch ANOVA are marked `with_inputs`.
  - The comparison with clinicians in Table 9 is also `with_inputs`.

**Details left open, with the readings named for each:**
- **O1, how Group A was evaluated.** Table 7 classifies all 53, but the text names both a 65:35 split and 10-fold cross-validation. Readings:
  - 10-fold CV with pre-processing fitted inside each fold;
  - 10-fold CV with pre-processing fitted once on all 53;
  - a 65:35 split with predictions for all 53;
  - a 65:35 split scored on the test 35% only.
- **O2, Eq 2, which was lost in extraction.** Readings: (H + 1.2L)/2.2 or (H + 1.2L)/2.
- **O3, scikit-learn defaults.** Readings: current defaults or those of version 0.19.
- **O4, latencies over 800 ms.** Readings: dropped or kept.
- **O5, the left/right difference features.** Readings: signed or absolute.
- **O6, the keystroke count used for the 2000 and 500 thresholds.** Readings: all recorded keystrokes or those left after exclusions.
- **O7, Group B's two visits.** Readings: first visit only or both pooled.
- **O8, Group B key-to-hand mapping.** Fig 3 is not in the text; the reading named is the standard touch-typing split.
- **O9, Group B scaling and LDA.** Readings: fitted on Group A, or scaling fitted per group.
- **Per-claim gaps:**
  - The Group B Welch ANOVA could group subjects by true or by predicted status.
  - The grid of weights tried is not given; two grids are named.
  - "Individual features unreliable" has no stated measure; two single-feature readings are named.
  - "400 words" has no supporting analysis; it is read as 2000 or 500 keystrokes, the two inclusion thresholds.
  - The paper claims "significant" differences between models, for LDA and against clinicians without naming a test; none is tested.

**Missing from the paper:** no supplement, no code, and the two display equations were lost from the text. Nothing a claim needed is missing beyond these, and each gap is named as open.
