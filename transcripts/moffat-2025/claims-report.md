I've written `claims/moffat-2025.yaml` with 16 claims. The quote checker passes: 15 quotes, 40 statistical values, 0 problems. Nothing is committed.

**Text read:** the version of record from Europe PMC (PMC12556691, open-access JATS). That covers the main text, Methods, figure legends and Table 1. I also read the supplement (`IMAG.a.962_supp.pdf`: Supplementary Table 1 and Supplementary Figures 1 to 6). Nothing the results rest on is missing.

**Code:** the paper links no analysis code repository, only OSF projects: the preregistration 2jn73, the original dataset e7w4v, the target wh2m3, and 6s73d, the stimulus code. The archive metadata shows a "Data and Code" folder inside wh2m3. Because it is a dataset file I did not read it. The author is asked to report which open reading it uses.

**Counts:**
- **Quotes:** 15 of 16 claims. The descriptive-statistics claim is `inferred` from Supplementary Table 1.
- **Statistics:** 13 claims. All are Bayesian brms/emmeans estimates with a 95% HPD (a credible interval); the paper reports no p-values.
- **Expected values:** 10 claims. Each tolerance is the larger distance from the estimate to its HPD bound, or 10% for the descriptives.
- **Criteria:** all 16.

**Details the paper leaves open, with the readings named:**
- **Priors** ("weakly informed", not given): brms defaults, or Normal(0, SD of the outcome) on the slopes.
- **What "trend" means:** the table note says under 10% of the 95% HPD crosses 0. Figure 2B suggests a second rule, that the 89% interval excludes 0. The paper's autistic-traits trend fits only the second rule.
- **Trait slopes:** averaged over the two conditions, or taken in the reference condition.
- **Models for enjoyment, complexity and recognition:** no formula is given. Either a separate model `predictor * condition + (1|ID)`, or the predictor added to the trait model.
- **Scale of complexity:** raw or z-scored. The reported slope of -35.6 only makes sense on the raw scale, although the Methods say kinematic measures were z-scored. Enjoyment is likewise taken in raw units, with z-scored as a variant.
- **Coding of recognition:** correct recognition, or responding "performed". The same choice applies to the "recognition rate" in the brain model.
- **Brain model:** mean estimation error per participant and condition, or per participant only; error raw or z-scored; HbO-HbR using all values, or only those where HbO and HbR have opposite signs.
- **Body-competence exploratory model:** never specified. Either a full interaction, or body competence interacting with error and condition only. Which ROIs "the negative associations" refers to is also open.
- **Supplementary Table 1:** the stimulus variables could be averaged over the 40 videos or over trials.

**Problems in the paper:**
- **Per-condition brain slopes:** they appear only as bars in Figure 3A. The claims on the performed and unknown conditions therefore test only whether each HPD excludes 0, with no expected values.
- **Table 1 vs text:** the table shows right motor cortex as a substantial performed-minus-unknown contrast, but the text calls it a trend. I followed the table and recorded the inconsistency.
- **Sign label:** Supplementary Table 1 labels estimation error with the opposite sign to the Methods. I followed the Methods, since the table's own means (85 − 68 = 17) match the Methods' sign.
