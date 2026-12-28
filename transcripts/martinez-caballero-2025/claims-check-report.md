**Checker result:** `claims/martinez-caballero-2025.yaml: 23 claims, 23 quotes, 35 statistical values, 0 problems`

**The file is ready for an attempt** (`ready: true`). Nothing was committed, and no claim id changed.

**Changes**
- **Header, text read:** it now says why Table 1 is missing. Europe PMC holds it only as an image, and the publisher's page and image files could not be fetched.
- **Header, data:** "each mouse is one row of every test" described a table layout the paper does not give. It now says every mouse took every test. I also added the central platform measures, which the paper measured but does not report.
- **Header, M2:** p < 0.05 was called the "smallest" level in the legends; it is the least strict.
- **`fig3-cpp-only-running-group`:** the criterion said the reported degrees of freedom show the ANOVA's own error term. The simple effect has 44 and the ANOVA 43, so it now says the error is pooled and the mismatch is unexplained.
- **Added `fig2d-exercise-stress-grooming-like-non-stressed` and `fig2f-exercise-stress-di-like-control`:** the paper's main conclusion is prevention, but nothing covered the return of grooming and the discrimination index to non-stressed levels.

The ten outliers in Table S1 and the nine t tests in Table S2 match the supplement.

**Still open** (all recorded under `checks`)
- **Table 1:** its body was not read, so `table1-closed-and-total-entries-increase` keeps two readings. Any finding shown only there has no claim.
- **Figures 1 to 3:** the images were not read, so their significance marks are unchecked.
- **Open arm time:** F(1,45) = 3.911 gives p = 0.054, not below 0.05. `fig2a-visd-reduces-open-arm-time` therefore comes out partially reproduced even if the numbers match exactly, and the criterion says so.
- **Exercise and anxiety:** the abstract says exercise "attenuated" the stress effect on open arm time, while the Discussion calls its effect negligible; the claim follows the Discussion. The Discussion also mentions anxiogenic effects of exercise without naming a measure, so I wrote no claim for that.
- **Methods the paper leaves open:** how z-scores were grouped, which measures were screened, the Bonferroni family and the place preference exclusion threshold. The first three have listed readings; for the last, the readings cover which mice enter.
- **Partial outcomes:** the conditions for "partially reproduced" are the file's own, not the paper's.
