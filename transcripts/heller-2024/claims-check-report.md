**Checker:** `claims/heller-2024.yaml: 31 claims, 30 quotes, 18 statistical values, 0 problems`. The result was the same before and after my edits.

I checked the file against the full text, the authors' code at the cited commit, and eLife's images of the panels the claims read numbers or marks from. I did not open any data. All printed counts, directions and significance marks are right, and no expected value or recorded statistic needed changing. Every main finding has a claim, and none comes from outside the paper.

## Changes
- **`fig5b-a1-alignment-increases`**: the two readings of the discrimination axis were in the wrong order. The Methods, the Results wording and `fig5b.py` all support the difference of mean responses, so that is now reading (a).
- **`fig5b-dpeg-alignment-unchanged`**: this absence claim was judged on the less supported axis. It is now judged on the difference of means.
- **`fig5s2a-a1-mean-gain-without-covariability`**: it had two readings, which the protocol does not allow for an absence claim, and no rule for "reproduced". It now rests on the paper's Wilcoxon test across sessions.
- **`fig2bc-a1-discriminable-neurons`** (also used by the other three Figure 2 count claims): the paper's own z-score definition of d-prime was missing. It is now a variant beside the code's formula.
- **`fig4s1-choice-early-late-same`**: a third time window that also comes before licking is allowed is now a variant.
- **`fig1b-psychometric-dependence`**: "near chance at the lowest SNR" said more than the paper does, so I reworded it. The mean at each SNR is now reported.
- **Header**: two-sided testing is now credited to the code, since the paper does not state it. Distractor vs. distractor now explicitly leaves out pairs with the catch.

## Still open
- **Z-scoring for population decoding:** the Methods use it without saying over which trials, and the code does not do it. Both are run.
- **`fig5s1a-loading-similarity`:** the dPEG p-value (6.9e-5) is impossible for an exact two-sided test on 12 sessions. The code tests single stimuli instead.
- **`fig2de-bidirectional`:** chance alone would give significant neurons in both directions, so reproducing it is weak evidence.
- **`choice-gain-sufficient`:** the paper gives no figure, number or test, and a function the code needs is missing. It may end up blocked as `methods_underspecified`.
- **Figure 4:** the paper does not say whether pupil correction applies. The file follows the code, which applies none.

**Ready for an attempt:** yes (`ready: true`). Nothing was committed or pushed.
