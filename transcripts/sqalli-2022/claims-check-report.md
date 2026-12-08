I ran the checker on the original file and again after my edits: `claims/sqalli-2022.yaml: 9 claims, 9 quotes, 2 statistical values, 0 problems`.

**Changes, by claim**
- **accuracy-by-category** (criterion and header): I removed the "senior students only" reading. Seniors give 100 answers, so their accuracy cannot be 52.2%. The two readings left fit the number: juniors only (47/90) and all 19 students minus any answers the dataset marks missing (94/180).
- **total-fixations-kruskal-wallis** (statistics): I removed `n: 63 participants in five categories`. The paper does not state the n for this test.
- **revisitations-anova** (criterion and header): the file said the critical F of 2.36 is the 0.05 level and implies a large error df. That is wrong. With 4 numerator df, the 0.05 critical F is never below 2.37, and it is 2.53 at df 4, 58. A value of 2.36 fits 5 numerator df with about 63 error df, which means six groups (students split as in Table 1) and one value per participant. On that design, F = 30.56 would give an eta squared of about 0.73, not 0.36. I added the six-group reading and noted that the three reported numbers do not fit any one design.

The other claims check out against the paper. Their statements, sources, values and tolerances match, and each main finding has a claim: accuracy, the chi-square, total and per-lead fixations, the Kruskal-Wallis test, revisitations, the ANOVA and the heat-map strategies.

**What remains open** (recorded under `checks`)
- **ANOVA:** the paper does not say what unit or grouping it used, and its F, eta squared and critical F contradict each other.
- **Chi-square:** the paper does not say what was tabulated. V = 0.36 with P = .02 fits neither a table of all answers (P would be far smaller) nor one outcome per participant (P about .09).
- **Undefined in the paper:** the fixation filter, "SD from the IQR", fixation count per lead, how revisitations are counted, the grid of lead areas, and the answer key. The criteria name the possible readings.
- **Invented measures:** accuracy-by-ecg and heatmap-strategies use a threshold and measures the paper does not give. These are labelled as readings.

**Ready:** yes. The file is fit for an attempt, and I set `ready: true`. Nothing is committed.
