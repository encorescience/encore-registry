**The round-2 revision of `jepma-2016-01` is finished. The verifier agreed with all 36 outcomes, none changed, and none is proposed for change.** `python tools/entry.py all entries/jepma-2016` passes with 0 errors. Cells I did not edit print the same numbers as before. Nothing is committed.

**Corrected**
- **Summary, learning rates of 1:** the sentence that leaving them out removes the mediation while any finite value keeps it now gives its limits. It holds for the printed formula, precision weights and the values tried, and the readings that differ are named.
- **`atx-no-effect-hazard-rate`:** the statement that the three missing participants cannot explain the placebo mean now covers the free-running fits only. One step ahead they could: the mean would be .319 if all three had a rate of 0.
- **`fig3d-path-b`:** the standard-logit p range now comes from this claim's own seed (.00007 to .0017).
- **Round-1 record:** the verifier's own words for points B7, B9 and B10 are now quoted.

**Added**
- **Class boundary:** the notebook lists the distance of all 39 change points from the obvious/nonobvious boundary. It also shows the results when those within 10 units change class.
    - `normative-learning-rates-change-points` is fragile. Moving trial 51 of the SD 10 block alone gives .255, which would meet the criterion.
    - I kept "partially reproduced", because the verifier's own measurement supports the class used. The result, notes, Summary and README say the outcome is fragile.
    - `change-point-trial-classes` stays partially reproduced in every case.
- **Bootstrap null:** it now runs for all three predictors, and also with only path b removed. The mediated effect then has p < .05 in 6.4 to 8.2% of sets, so the bootstrap p-values are slightly too small, as already stated.
- **Finding on Figure 1A:** it now says trial 51 is only 2 units past the boundary, about the accuracy with which the means were read.
- **Round 2** is recorded under `verifications` for all 36 claims. No finding is rated critical, so there was no critical rating to review.

**Not done**
- The cause of the hazard-rate mismatch with the paper is still unknown. It stays as a question for the paper's authors.
- The support for `fig3b-p3-saturates` is still weak: the slope difference is absent under placebo. This was already stated, so I changed nothing.
- I added no question for a reader, because the verifier found no misreading of the paper in the claims file.

The notebook now takes about 1.5 minutes, up from under one, because of the added null simulation.
