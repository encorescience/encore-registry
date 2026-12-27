I've written `claims/ammann-2025.yaml` with 30 claims, and nothing a claim needed was missing from the paper. The quote checker finds all 29 quotes, but it still exits non-zero with 64 "VALUE NOT FOUND" flags. Those are p-values and interval bounds from Table S2, which exists only as a picture in the supplement. I confirmed each one against an enlarged copy of the picture.

**Text read**
- I read the published open-access article (PMC12160977), including the Methods, Data S1 and Tables S1 and S2.
- The main figures were not supplied as images, so I read only their legends.
- The paper links no code. I read the dataset's Zenodo title and description, and opened none of its files.

**Counts**

| Item | Claims |
|---|---|
| Total | 30 |
| With a quote | 29 |
| Marked `inferred` (motor threshold and test pulse size, Table S2 only) | 1 |
| With statistics (49 entries) | 23 |
| With expected values | 22 |
| With a criterion | 30 |

Bayes factors are judged by the paper's own evidence levels, except the mediation model ratios, which have expected values. The statistics hold the equivalent p-values from Table S2.

**Details the paper leaves open, with the readings named**
- **Bayesian ANOVA:** random slopes, or a random intercept only.
- **Regressions:** age in every model or as a candidate predictor (group too, in the joint regression). For the moderation models, only the tested interaction or all two-way interactions.
- **Mediation:** delta-method or bootstrap standard errors.
- **Lateralized UPDRS-III:** the deposited score, or the sum of side-scored items.
- **ICF and SICF (facilitation) analyses:** whether the SICI outlier was excluded.
- **One reading only:** no trial rejection is stated, so all trials are used. "Mean" motor threshold and test pulse size are read as the average of both hemispheres. The more-affected hemisphere is read as contralateral to the more-affected side.

**Inconsistencies in the paper, recorded in the file**
- The moderation Bayes factor without the outlier is 0.07 in the Results and Table S2, but 0.05 in the Figure 5 legend.
- The controls' partial tau is -0.17 in the Results and -0.18 in Table S2.
- The 9.3% of controls with anosmia is not a whole number out of 35 (3 of 35 is 8.6%).
- The direction label on the SICI group test differs between the Results and the Figure 2 legend.
- The direct effect for model 2 is written the wrong way round in the Results.

**For the author to check:** the Zenodo description does not mention age, gender, levodopa status, more-affected side, SST-12 subitems or lateralized UPDRS-III. Several claims need them.

A command to delete my temporary files was blocked, so they remain in `/tmp/claude-1001`, outside the repository.
