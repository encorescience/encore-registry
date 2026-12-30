All 16 outcomes are unchanged after round 1: 15 claims reproduced and 1 not reproduced (`behaviour-foil-false-alarms`). The verifier agreed with each of them. The entry was re-run cleanly in 7 min 38 s and passes its checks. The earlier numbers all came out the same, and the conclusions match the new outputs.

## Added at the verifier's request
- **Foil shortfall:** I compared the `sourcedata/` tables with `events.tsv` for all 20 participants. Presses, scores and times are identical, so they give the same rates. The notebook now also shows counts per participant:

  | Condition | Foils with a response | Extra responses needed to match the paper's mean |
  |---|---|---|
  | Constant interval | 88 of 955 | about 18 |
  | Varied interval | 80 of 965 | about 15 |

  The cause is still open, and the record no longer leans towards any explanation.
- **Decoder check:** run on the authors' preprocessed files, my classifier gives the accuracies they stored on OSF in all 27,000 values, to rounding error. These OSF files are now listed under `inputs`, are pinned by checksum, and feed no outcome.
- **Preprocessing scale:** channel by channel, my data match the authors' in scale to within 0.2%.
- **Epoch alignment:** this is now checked in all 20 participants and is identical at the first three time points.
- **Authors' code:** the lines the method rests on are now printed in the notebook.

## Conclusions reworded
- **Maintained coding:** the result supports stronger and longer cued coding, not level coding. The second reading still holds on average with three wider baselines, but every interval includes zero.
- **Temporal expectation:** there is no reliable effect by the paper's majority rule, which is not evidence of absence.
- **Attention onsets:** the gap between interval conditions ranges from -4 to 44 ms when one participant is left out, so it should not be interpreted.
- **Interaction, "few points":** the claim sits at the minimum count, and two of the five weaker points come before stimulus onset.
- **Longer windows:** these are now labelled as not being readings of the paper.

Round 1 is recorded under `verifications`, and the findings keep their order.

## Not done
- **Cause of the foil shortfall:** this stays a question for the paper's authors. None of the other scoring windows I tried, including some outside the notebook, gave the paper's means and ranges together.
- **Figure curves:** these could not be checked, as no figure images were supplied.
- **Coarse press times and weak or noisy participants:** no change was needed. The notebook already covers both, and the paper excludes nobody.
- **Questions for a reader:** none were added, because the verifier found no misreading that changes an outcome.
