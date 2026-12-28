The round 2 revision of `fayat-2024-01` is finished. No outcome changed and none is proposed, so no third round is needed. The verifier agreed with all 56 outcomes: 29 reproduced, 6 partially reproduced, 2 not reproduced and 19 blocked.

The full entry ran from a clean environment: all four notebooks passed, with 0 check errors. Apart from timings, the only outputs that differ from the last run are the ones I added or corrected.

**Corrected from the report**
- **Run time:** the notebook text now points to the printed total instead of "about 5 minutes". The record gives the final run's figure, 3.1 minutes; the verifier saw 4.0 in the earlier run.
- **Findings 2 and 11:** the acceleration maxima are given per axis, and the reference recording is described as sharing "by far the largest share" of change points.
- **Fig 4B unit:** called most likely a misprint, not a certain one.
- **Sparse clusters in Figs 2A and 3A:** leaving them out is now stated as an assumption.
- **Hidden Markov model:**
  - The text now says that 277 to 280 of 300 Baum-Welch fits stopped at the 100-iteration cap.
  - The second part of the Fig 6B test now prints as undefined when a model has no state in a needed category.
  - That check exposed an error of mine the report did not mention: on the "most likely cluster" reading, that part holds in nine of ten models, not ten.

**Added**
- **`cluster-identity-link`:** now marked as resting on an assumption, with a new question to the authors (finding 23).
- **Fig 2B claims:** values with the sparse clusters counted.
- **`pca-30-components`:** a question for a reader about the criterion's wording. The questions on `fig4b`, `fig5c` and `fig6a` from round 1 already cover the verifier's other points.
- **Verification record:** round 2, plus two points the verifier said were missing from its round 1 reasons.

**Not done, and why**
- **`assumed` flag on the two Fig 2B claims:** the verifier noted it was missing. The new values give the same outcome either way, so I did not set it; the reason is recorded.
- **Open for the authors:** which HMM training was used, and how shake isolation was judged in S3 Fig.
- **Critical findings:** none is rated critical, so there was no such review to record.

Nothing was committed or pushed.
