**Checker result:** `claims/panichello-2024.yaml: 44 claims, 43 quotes, 28 statistical values, 0 problems`, both before and after my edits.

**Ready:** yes, for an attempt. `ready: true` is recorded under `checks`. No claim id or expected value changed, and nothing was committed or pushed.

I checked the file against the full text, the Methods, the legends and the Peer Review File, including its figure pages 11, 14 to 19, 21 and 27. I also checked it against the paper's code at commit 06492ac and the MathWorks `fitclinear` documentation. The paper's main findings all have a claim, and every claim comes from this paper.

**Changes to the shared methods in the header**
- **Decoder, new open detail O11:** the file left out the solver. By default, `fitclinear` with logistic regression and more than 100 units makes a single pass of stochastic gradient descent, which may not converge. The default (base) and the converged fit are now both readings.
- **On and Off states:** added how the code builds the null for each shuffle.
- **CCG baseline:** lags are now strictly above 50 and below 100 ms.
- **O9:** the decoder series must run past fixation offset for `edfig2b` and `edfig2c`.
- **Findings without a claim:** the minor ones are now listed, including the hidden Markov model comparison.

**Changes by claim**
- **`edfig5-two-state-model`:** the minimum count is now 18 sessions. The file accepted 17, but 19 less 10% is 17.1.
- **`edfig6a`:** the outcome now depends on all four train and test pairings, as the statement does.
- **`edfig6b`:** the test is now for scores greater than zero, and the undescribed cluster test is named as open.
- **`fig5f-manhattan-on`:** "significantly" added to the statement.
- **`fig1b`:** the quote now covers "incorrect trials were rare".
- **`fig1b` and `fig3`:** thresholds the paper does not give are marked as the file's own.
- **`edfig2a`, `edfig4`, `edfig5-gaussian-mixture`, `edfig9a`, `edfig10a`, `edfig10bc`:** small additions to citations, context or what is reported.

**Still open**
- There is no PDF of the article, so the plots of Figs 1 to 6 and Extended Data Figs 1, 2a, 3, 8 and 9 were not seen. The numbering of cue locations 1 to 8 rests on `taskCode.m`.
- The `fitclinear` defaults come from the current documentation, because the paper does not name the release used for analysis.
- For `ccg-prevalence`, 1.36% of pairs and 12,740 CCGs do not agree if pooled (0.97%). The paper does not say how the eight cue conditions enter the percentage.
- `fig5d-example-session` cannot be settled unless the session is identified.
