The round-1 revision is finished. The verifier's concern about the EEG pipeline was right: I had made an error, and correcting it changed three outcomes. The notebook ran cleanly from a fresh environment (884 s, no errors), and the entry check passes. The notebook, README and attempt record agree on all 33 claims. Nothing is committed or pushed.

## The error
My code filled in bad EEG channels with a different formula from the one EEGLAB uses. With that fixed, left synchrony matches the authors' deposited values at r = 0.81 over 58 participants. With the old formula it is 0.18. I recomputed all EEG results.

## Outcomes that changed
| Claim | Before | Now | Why |
|---|---|---|---|
| `fig4ac-theta-power-cue-effect` | reproduced | partially reproduced | The effect is clear, but its peak is at 3.95 Hz, just below the 4 to 8 Hz band |
| `table3-left-synchrony-group-by-session` | not reproduced | partially reproduced | The group by session interaction now appears (p = 0.029 and 0.006 under the two blink-removal rules), but the group effect does not |
| `suppfig7-recovery-by-hemisphere` | reproduced | not reproduced | The left side is not the stronger one; the verifier had also given this outcome |

- **Dependence on the random draw:** six of the eleven EEG claims change outcome with the random draw of A trials, under at least one blink rule. These are the three above plus `fig4eg`, `fig4d` and `fig5`, and the record marks them.
- **`fig4eg` is the least settled:** it stays not reproduced under the blink rule I adopted. The other rule would make it partially reproduced, so it is now also marked as resting on an assumption.

## What I added
- **Pipeline checks:** a comparison with one processing step changed at a time, a fuller fit of the blink-removal step (ICA), and the channel labels.
- **Robustness checks:** the outcome of every EEG claim in all ten runs, and models without extreme recordings or those with uncertain trigger timing.
- **Clearer conclusions:**
  - `table3-no-control-specific-deficit` holds only with a slip in the authors' probe codes.
  - `suppfig8-no-subject-specific-abnormalities` was checked only at its last step.
- **Two new findings about the paper:**
  - One script pairs F5 with AF8, where the paper says F6.
  - Estimated pre-morbid IQ (TOPF) correlates with the change in FrSBe score in the joint ICA patients (r = -0.49, p = 0.009), where the paper reports no correlation.

## Not done
- **Sessions the authors marked BAD** could not be left out, because their list is not in the dataset.
- **Eight claims stay blocked:** there is no FA map for any participant. The extra file the verifier pointed to holds only group maps.
- **The posterior sites in `suppfig11`** are still assumed, because the supplement was not available.
- **The claims file** is unchanged and I added no question for a reader. Its header is out of date about two scripts, but it does not misread the paper.
