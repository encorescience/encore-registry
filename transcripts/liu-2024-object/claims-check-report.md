I made 11 corrections to `claims/liu-2024-object.yaml` and added a `checks` entry with `ready: true`. Nothing was committed.

**Checker:** `claims/liu-2024-object.yaml: 24 claims, 24 quotes, 75 statistical values, 0 problems` (the same before and after my edits).

**Changes, by claim:**
- **fig3b-exp2a-no-object-difference:** The paper prints "p corrected" for Experiment 2A without saying which correction. The `corrected` field no longer reads "Bonferroni" as if the paper printed it; the criterion now borrows Bonferroni from Experiment 2B and marks it as an assumption. I also noted that the paper gives the children's mean difference (0.2) and t (-0.23) with opposite signs.
- **fig3b-exp2b-object-by-age:** Noted that the main text and supplement disagree on the interaction's effect size (0.29 and .039). The interaction's BF10 is the same number as the object effect's. The main text's F and p are the ones judged.
- **si-exp2b-children-lower-both:** The two values had been matched to the objects "either way". The paper's own numbers fix the match: -1.13 - 3.80 = -4.93, and -9.72 - (-4.79) = -4.93. So -9.72 belongs to the object with the higher adult PSE. The expected quantities now say so.
- **fig2-adults-more-accurate-than-children:** The Welch t-test was not the paper's test and could change the outcome. It is now named as one open reading, and a second reading, per experiment as in Supplemental Figure 2, was added.
- **sfig1-adults-more-accurate:** The definition of a correct trial now cites the supplement's own definition of correct trials.
- **si-exp1a-age-interaction:** The paper does not define aspect ratio, so the criterion now names both readings (height over base, and base over height).
- **si-children-age-no-difference:** Taking each child's age rounded down would create a third group of 7-year-olds (the ages run up to 7.12), but the paper names only two groups. The split is now under 6 against 6 or over, stated as a choice the paper does not make.
- **geometric-regression:** The statement left out the paper's finding that the centroid explains the most unique variance. I added it to the statement and the criterion, measuring unique variance as the drop in R2 when a predictor is removed. That is the comparison the paper's Bayes factors make.
- **si-rt-proportion-of-falling:** The statement left out the correct-trials result (2.30 against 2.11 s), although the claim's statistics and expected values already carried it. Added.
- **fig5-resnet-geometry-correlation:** The paper does not name its post hoc test. Tukey's HSD is now labelled a standard choice, with Bonferroni-corrected pairwise t-tests as a variant.

**Still open (recorded in the checks entry, with readings named in the criteria):**
- the rule for excluding children
- the shape of the psychometric function, and whether the PSE is the fit's estimate or the bootstrap mean
- the SVM settings: the value of C, how folds and resampling work, and whether PCA was applied to the geometric features
- the object order in Figure 3A, which I could not see
- the contrast scale in the trend regressions
- the rows and permutation scheme for the regressions and variance partitioning
- the unit of analysis in the reaction-time ANCOVAs

The paper's scripts on OSF may settle some of these. Two of the paper's own errors are kept as printed and judged at p < 0.05: the supplement's p = .792 for the Experiment 1A object effect, and a corrected p < .001 alongside t(39) = -2.99 in Experiment 2B.

**Coverage:** every main finding has a claim, and every claim comes from this paper.

**Ready:** yes. The file is fit for an attempt.
