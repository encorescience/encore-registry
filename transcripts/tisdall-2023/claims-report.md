I wrote `claims/tisdall-2023.yaml` with 38 claims. It passes the schema, and every quote was checked, though five of them only against text I extracted from the supplement PDF. Nothing was committed.

**Text read**
- **Main text:** version of record from PubMed Central (PMC10390623). It has no PDF, so I read Figures 3 to 6 from their legends and the Results.
- **Supplement:** MOESM1, Appendices A and B, supplied only as a PDF. I also viewed Figures B5 and B6 as images.
- **Code:** the five R scripts on OSF `fwezy` (version 1, 2022-12-12). I did not open the data tables or the codebook there, or look at the dataset.

**Claims**

| | Count |
|---|---|
| Claims | 38 |
| With quotes | 38 |
| With statistics | 8 |
| With expected values | 22 |
| With criteria | 38 |
| Marked `with_inputs` | 19 |

Five group-map quotes (`figb5-*`) come from the supplement. `claims_check.py` reports them as not found against the main `.txt` alone. It reports 0 problems when the text extracted from the PDF is added as a second file. The file's opening comment says so.

**Details the paper leaves open, with the readings named**
- **BART model:** whether pump number is demeaned over all displays of a balloon type or within each trial; whether the two runs are joined as one session or modelled as two.
- **Delay discounting model:** one model with four onset vectors, or a model per contrast; whether the removed 4 v 6 week trials are modelled as no interest or left out.
- **Task indices:**
  - adjusted pumps pooled over trials, or averaged over the two balloon types
  - total pumps with or without the exploding pump
  - trials without a response in or out of the denominator
  - BART reaction time with or without cash-out choices
- **Earnings:** recorded by the task, or computed from the supplement's equations. The equations give about 3.7 CHF for linear balloons, not the printed 7.00.
- **Correlations:** pairwise cases (Methods) or complete cases, n = 168 (the code for Figure B6).
- **Parametric group map:** the sign in ventromedial prefrontal cortex; the text suggests an increase, the figure shows a decrease.
- **Outcome against covariates:** the paper names no measure for this comparison, so two readings are given.
- **Standard choices:** slice reference, voxel size, SPM defaults, explosion duration, motion parameters for delay discounting, and mask resampling.

**Contradiction in the paper**
- The Results call the age effect on medial prefrontal cortex for linear against exponential balloons positive. The Discussion, Figure B6 and the Table 1 counts make it negative, so I fixed it as negative and recorded the contradiction.

**Missing from the paper**
- There is no code for task scoring, SPM preprocessing, first-level models, region extraction or group maps.
- There is no coordinate table for the group maps.
- The covariates (education, income, numeracy, working memory) are on OSF `fwezy`. The same table also holds the paper's own outcome values, so the file says to take only covariates from it.
