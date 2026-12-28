I wrote `claims/liu-2024-object.yaml`. The quote checker reports 24 claims, 24 quotes, 75 statistical values and 0 problems. Nothing is committed.

**Text read:** the version of record, open access, from Europe PMC (PMC10799025): main text and Methods, plus the publisher's Supplementary Information (MOESM1 docx). There was no PDF, so I saw the figure legends but not the figures. The paper links no code repository. Its only code is the "supplemental scripts" on OSF:q4yce, which is the dataset itself, so under the rules I did not open them. They may settle several of the open details below, and the author should read them.

**Claims:** 24 in all, each with a quote and a criterion; 21 have statistics and 16 have expected values. They cover:
- **Humans against ground truth:** the safe-side bias; adults more accurate than children.
- **Models against ground truth:** models score above the ground truth and closer to it than humans.
- **Human trends and object tests:** linear trends in 1A and 1B; no object effect in 2A; the object by age interaction in 2B; the age-group analyses from the supplement; no difference between 5- and 6-year-olds; no order effect in adults; the height check.
- **Model results:** model trends in 1A and 1B and model differences in 2A and 2B; the regression of human responses on the geometric models; variance partitioning; the ResNet-50 regression and variance partitioning; the ResNet-50 principal-component correlations.
- **Reaction times (supplement):** two claims.

The six ResNet-50 and all-model claims are `data: with_inputs`, because they need the pretrained ImageNet weights.

**Details the paper leaves open, and the readings named:**
- **Exclusions:** the dataset's own exclusion marks, or children with no PSE inside the tested tilt range.
- **PSE:**
  - Function shape: quickpsy defaults (cumulative normal), or logistic, since the paper calls the functions GLMs.
  - Value used: the fit's point estimate, or the mean of the 1000 bootstrap PSEs.
- **Trend analyses:**
  - Object order: the order of Figure 3A, which I could not see, so the dataset's object labels or descending critical angle.
  - Contrast scale: R's contr.poly or integer steps.
  - Model: ordinary least squares or repeated measures.
- **Ground-truth tests:** the unit is either each participant-object difference or each participant's mean. The test for "models closer than humans" is not named.
- **Model PSEs:**
  - The SVM settings are not fixed: C, how "leave-one-out" and "k-fold = 5" combine, what is resampled, and whether the PCA applies to the geometric features too.
  - The significance test for model differences: a t-test over resamples, or whether the bootstrap CI excludes zero.
- **Regressions:** human proportions pooled over trials or averaged over participants; rows taken over all 138 object-tilt pairs or per experiment.
- **Variance partitioning:** the permutation scheme; whether the unique-variance differences are shares of explained or of total variance; what counts as "shared" with three predictors.
- **ResNet-50 correlations:** absolute or signed correlations; how the weights are normalised; post hoc test taken as Tukey (a standard choice).
- **Accuracy (Supplemental Figure 1):** not defined; tested by a one-way ANOVA or a mixed ANOVA.
- **Order effect:** the dependent variable is not named.
- **Height check:** test against chance over 22 children or the 20 kept.
- **Reaction times:** the unit of analysis (df of 2677 is far below the trial count) and which experiments are included.

**Missing or inconsistent in the paper:**
- No object dimensions or ground-truth critical angles are printed, apart from the 8.5° difference in 2B; they are said to be on OSF.
- The supplement gives p = .792 for the 1A object effect; this is a typo repeating its effect size.
- The 2A object F is 0.83 in the main text and .023 in the supplement; I used the main text.
- In 2B, a corrected p below .001 does not fit t(39) = -2.99.
- The 2A children's difference is +0.2° but t = -0.23.
- The sign convention for the object differences depends on Figure 3A, which I could not see.

These are noted in the criteria.
