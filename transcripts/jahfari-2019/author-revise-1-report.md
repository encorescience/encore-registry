The round-1 revision is finished. One outcome changed, and the final re-run passed (48 min, no errors). Every conclusion matches the new outputs, and `entry.py check` gives 0 errors. Nothing is committed.

## Outcomes
- **Changed:** `fig6d-random-region-last` goes from reproduced to partially reproduced, as the verifier judged. The sign of the random variable's importance changes from forest to forest, so the mean over five forests now decides, recorded as an assumption.
- **Unchanged:** the verifier agreed with the other 34. The totals are 20 reproduced, 6 partially reproduced and 9 not reproduced.

## Corrected or added
- **Decoding accuracy:** the text now says that it does not show decoding from BOLD. Over 20 other splits the forest never beats always answering "optimal". Adding BOLD raises accuracy by 1.6 points (4.3 in good learners) but lowers the AUC.
- **Time axis:** true sample times are used, so the 8.0 s sample is in the window. No main outcome changes. With covariates in the group model, `figs1-m1-ab-value` becomes partial, and its conclusion says so.
- **Localizer weights:** the negative OC effects with signed weights are called an artefact. A reading with the sign put back is added, and `fig5b-visual-signed-rpe` is reproduced under it.
- **`figs5b-isolated-sets-lower`:** both readings are recorded, including the partial one. The choice now rests mainly on the authors' script, and a like-for-like reference is added.
- **Single-trial correlations:** the text says the agreement is partly circular.
- **Forest rankings:** ranks over 20 other splits are given beside the five seeds. For `figs3b-ranking-all`, a partial match is the more typical result (14 of 20), but the claim's own seed decides, so it stays not reproduced.
- **New outputs:**
  - a registration figure and similarity numbers
  - results without sub-032
  - vmPFC coverage
  - the accumbens centre
  - the direction of `Q_choice`
  - the chains of sub-040

All 35 claims are recorded under `verifications`, with the verifier's reasons and my responses.

## Not done, and why
- **Q-learning fit not lengthened:** the main results use the event files' own values, so the fit decides nothing. The shorter chains are now listed as a deviation.
- **No question added to `questions/jahfari-2019.yaml`:** the verifier found no misreading of the paper. The protocol already settles the two gaps it noted in the claims file.
- **Good-learner count still unexplained:** I get 31 or 32, not the paper's 34. The authors' label follows neither rule, so this stays a question for them.

The round-2 package is in `executed/jahfari-2019/handover/`. The full executed notebook for that round is `executed/jahfari-2019/reproduce_jahfari_2019.ipynb`.
