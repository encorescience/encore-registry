I checked `claims/mongin-2022.yaml` against the paper and its linked code. It is ready for an attempt: the new check entry says `ready: true`.

**Checker result:** `claims/mongin-2022.yaml: 19 claims, 15 quotes, 19 statistical values, 0 problems`. That is the result after my edits; it was 17 statistical values before.

**Code and figures.** I read the paper's code at the commit the file cites. It matches what the criteria say about it: cleaning, windows, model fits, VO2max, maximum power, HRR, the Table 3 Pearson correlations and the Fig 4 selection. I also viewed the authors' Fig 4 and S1 Fig image files in that repository. They confirm the file's Fig 4 count: 22 of 26 window sizes from 51 to 101 have p < 0.05, all negative. I did not open the data files.

**Changes, by claim**
- **table1-cohort:** the statement now gives the median age and the 12 males, which the expected values already held. The criterion also names the age of 15.2 from the Methods and abstract.
- **detrending-r2:** the tolerance was cut to 0.03 "so the bound stays below 1", which is not a reason from the paper. I restored the default 10% (0.097).
- **fig3-hr-aligns:** the residual measure was not from the paper but had to agree for the claim to hold. It is now only reported, and the claim is judged on the redrawn figure.
- **table3-tau-vo2max:** the Methods define VO2max as a 5-breath average, but that was only a variant. It is now one of the deciding readings where the data allow it.
- **table3-b-no-linear:** added b_HR against peak HR (r = 0.20, p = 0.42) and against HRR (r = -0.42, p = 0.08). The Table 3 legend counts both as fitness indices.
- **b-rank-correlation:** "have higher SDRR" is now "tend to have", as the paper says.
- **males-tau-correlations:** added the paper's point that the coefficients are higher within each sex; it is reported but does not decide. The response letter supports reading the ρ symbol as Pearson. Which correlations "the same analysis" covers is now named as open.
- **fig4-sensitivity-order0:** the made-up threshold of "at least 14 of 26" is now at least 20 of 26 (the figure's 22 less 10%). Added VO2max per kg as a second reading.
- **s1fig-other-orders:** "at most window sizes" was not true for PVT1 and PVT2 at order 1. The statement now says the correlations are all negative and many are significant, while order 2 has fewer significant sizes for every index.

**Still open**
- The cleaning fractions keep the default 10% tolerance, which is finer than the printed 0.02%.
- Fig 4 and S1 Fig come from the authors' repository files, since the paper's own images were not supplied. The response letter says those files were updated with the revision.
- The Methods say 10 males and Table 1 says 12. Both are reported, and the by-sex claim uses sex as recorded in the data.

Nothing was committed or pushed.
