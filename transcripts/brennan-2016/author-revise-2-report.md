I've answered round 2 of the verifier's report for `brennan-2016-01`: no outcome changed and none is proposed, so a third round isn't needed. The totals stay at 7 reproduced, 8 partially reproduced and 10 not reproduced. The full run, `python tools/entry.py all entries/brennan-2016`, passes with 0 errors in 675 s. Nothing is committed or pushed.

## Outcome kept with a condition
**`fig5-word-rate-localizer` stays reproduced, but conditionally.** The verifier pointed to an ambiguous sentence in Results 3.3 that may say Word Rate itself was residualised.
- I take the sentence to describe the three syntactic predictors, because Methods 2.6 describes that step only for them.
- If it means Word Rate was residualised against word frequency and breaks, the outcome would be not reproduced as sampled here, and reproduced at mid-volume.
- The notebook now quotes and weighs the sentence, and I added a question for a reader because the claims file omits it.

## Added
- **Why six region outcomes depend on the control predictors:** they change only because the regions move. Changing just the models changes none.
- **Regions from Word Rate alone:** these are now shown separately, and three claims would differ:

| Claim | Now | With Word Rate alone |
|---|---|---|
| `fig4-mg-node-counts-four-rois` | reproduced | partially reproduced |
| `table1-latl-cfg` | partially reproduced | reproduced |
| `table1-lifg-markov` | not reproduced | partially reproduced |

- **sub-38:** its T1 fits the template as deposited, so the functional image is the reversed one. Both critical findings keep their rating, as the verifier agreed.

## Corrected
- **Timing error:** taking the dataset's README at its word places events 20 s too early, not late.
- **The -0.54 correlation:** the text now says the match also needs the clitics left out.
- **Finding 7:** its statement about surviving clusters is now limited to the main model.
- **Unstated results:** the "no size limit" result and which reading of the Minimalist Grammar node-count claim holds are now given.
- **Entry README:** it now names serial correlation, which changes eight region outcomes, as one of the two details that matter most. The notebook summary calls those eight not firm.
- **Round-1 reasons:** eight had wording of mine added; they are back to the verifier's own words.

## Not done
- **sub-38's functional image was not compared with the template in the notebook.** I tried it beforehand, and it picked the wrong direction for three of six other participants.
- **Adding the clitics was not tested for the whole-brain maps.** The record now says so.
- **Two earlier points stay open, as disclosed:** head movement above 1 mm is still unexplained, and the paper's preference for non-contiguous peaks is not implemented.
