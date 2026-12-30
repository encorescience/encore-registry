Round 3 is recorded in `liu-2024-02`: one outcome changed, and no proposals stand. All five notebooks passed in `entry.py all`, and `entry.py check` gives 0 errors. Nothing was committed or pushed.

## Outcome changed
**`fig3a-rslds-fit`: partially reproduced → not reproduced.** This was the only proposal, and the verifier agreed with it. At the assumed 10 s interval, the model explains 26.13% of the variance on held-out data, against 64.08 ± 6.8% in the paper. Predicting no change already gives 21.27%.

The attempt now stands at 7 reproduced, 9 partially reproduced, 7 not reproduced and 1 blocked.

## Limits the verifier asked for
These are now in the attempt record and the notebook:
- **Interval:** the outcome depends on it. At 5 s the rule would give partially reproduced, and somewhere between 2 and 5 s would match the paper. Predicting no change also passes through 64% in that span.
- **Scoring:** each held-out fold is scored on its own, which probably lowers the score. This is now listed as a deviation; a score pooled over the folds was not run.
- **Rule:** partially reproduced now needs at least half of the paper's value. The text says this rule was adopted after the result was known.
- **Weak support:** no mouse falls within the paper's range, but the paper does not say whether ± 6.8 is an SD or an SEM. Only one mouse (m930) was fit with other seeds, and K = 3 is assumed.

## Also corrected
- **Seed check for m930:** two of its four extra seeds do not repeat exactly between runs. The highest gave 55.0% today and 57.0% in the run the verifier saw. The text now gives both, and I ran the whole entry a second time after that edit. The outcome is unaffected.
- **Out-of-date notes:** the README and the notes for `fig5c`, `ed9j` and `fig5k` still said the full re-run had been cut off. I removed that, as those notebooks have now run in full and their numbers match the notes.
