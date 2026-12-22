**Checker result:** `claims/jepma-2016.yaml: 35 claims, 35 quotes, 42 statistical values, 0 problems`, the same before and after my edits.

**The file is ready for an attempt** (`ready: true`). Each of the paper's main findings has a claim, and no claim comes from outside the paper. I changed no ids, quotes, recorded statistics, expected values or tolerances.

I also re-read the published images of Figures 2 to 5 and the toolbox code at the commits the file names. The values the file takes from them are correct.

**Changes**
- **Header, rule for readings:** it said a claim holds if any one reading gives it. The protocol allows that for ambiguous reported numbers, not for open method details, so I replaced it with the protocol's rule for those.
- **Header, transform, weights and coding:** claims of absence rest on the "best supported" reading, but the file never said which that was. It is now named, with the supporting passage.
- **Header, model start:** the first relative uncertainty of .5 is now marked as an assumption, because the paper gives no starting value.
- **`fig3b-p3-saturates`:** I removed "above about 80" from the statement. The paper gives ~80 only in a possible explanation, so the split at 80 is now marked as an assumption.
- **`model-variables-correlations`:** which trials enter the correlations is open. The two readings, all trials or only those with a P3, are now named.
- **`atx-no-interactions`:** it now says why the regression on the two model variables is included, and that the paper does not print its results.
- **`atx-no-effect-hazard-rate`:** I added the paper's constrained search (`fmincon`), which the file had left out.
- **`pitman-variance-learning-rate`, note on t:** the file said the printed numbers imply t of about 1.6 for obvious change points, so the paper may have used another test. The equation has a second solution, about 3.4, which agrees with the printed 3.3.
- **`pitman-variance-learning-rate`, outcome:** matching test results with a variance outside tolerance now count as a partial reproduction. This is my judgement, to match the file's other claims.
- **`baseline-effect-controlling-subjective-state`:** I added that the printed R and p values fit 23 or 24 participants.

**Still open**
- **Nonobvious change points:** the printed variances, R (-.66) and t (2.6) do not agree with one another for 30 participants, even within rounding. An attempt may not be able to match all three.
- **Methods the paper leaves out:** it does not say how trials with a learning rate of 1 were transformed, how regressors were coded, which toolbox options were used, or how the normative model was started.
- **Thresholds:** the paper gives none for the permutation proportions (the file assumes .10) or for the search over all electrodes and time windows.

Nothing was committed or pushed.
