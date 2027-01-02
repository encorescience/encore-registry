The round 2 revision is done. No recorded outcome changed, and I proposed one change for a third round. The final run passed in 48 minutes, the entry check reports 0 errors, and nothing is committed.

## Why the text and outputs disagreed
The verifier was right that the same seeds gave different EEG values. The draws of A trials were the same, but the ICA step that removes blinks was not:

- **Cause:** the fit stopped before converging, and most recordings have several possible solutions. Rounding differences between processors could send a recording to a different one.
- **Fix:** the fit now converges, its input is in double precision, and the numerical routines are fixed.
- **Check:** two full runs of the new code printed the same numbers on every line. Both ran on one machine, so agreement between processor types is only partly tested, and the notebook states this limit.

## Outcomes
| Claim | Recorded | What changed |
|---|---|---|
| `table3-eeg-reliability` | partially reproduced | **Not reproduced is proposed.** At the claim's seed, mTBI bilateral synchrony is more reliable than power under both blink rules (0.179 against 0.132, and 0.261 against 0.127). Seven of ten runs still give partial. |
| `suppfig7-recovery-by-hemisphere` | not reproduced | **The verifier's disagreement (reproduced) is recorded.** The claim now fails narrowly under both blink rules, but would pass under the adopted one with a second ICA solution. |
| `fig4ac-theta-power-cue-effect` | partially reproduced | Now marked as resting on an assumption. |
| `fig4eg-theta-synchrony-cue-effect` | not reproduced | No longer rests on an assumption. |

`fig4h`, `table3-right-synchrony` and `table3-eeg-reliability` are now also marked as depending on the seed.

## Added or corrected
- **Text:** I rewrote every EEG conclusion and note, the affected findings and the round 1 responses from the new outputs. The README is updated too.
- **ICA checks:** one new section shows how far the ICA can move a result. Another repeats nine of the eleven EEG claims with a second solution; only `suppfig7` changes outcome at the claim's seed.
- **Plots:** I added or redrew plots for event labels by trigger code, the exchanged reliability rows, reliability in each run, and the posterior sites with p values. I looked at each one.
- **Critical findings:** the verifier agreed with both. The event-label finding now says which recordings its counts leave out.

## Not done
- The two cluster claims (`fig4ac`, `fig4eg`) were not repeated with the second ICA solution, because that needs the full time-frequency maps and would have lengthened the run.
- I added no question for a reader, since the verifier found no misreading of the paper. The claims file's header is still out of date on two scripts.
- Sessions the authors marked BAD still cannot be left out, because their list is not in the dataset.
