The round 2 revision is written and recorded, and `entry.py check` gives 0 errors. I did not complete `entry.py all`: it needs over 3 hours, and one foreground command is limited to 2. I ran five of the six notebooks one at a time with its command, in a clean environment.

## Outcomes
No outcome changed, and none is proposed for change: 21 reproduced, 6 partially reproduced, 2 not reproduced.

**`fig3d-history-differences` is the one disagreement.** The verifier would give reproduced; I kept partially reproduced and recorded the disagreement. It depends on one time point, -0.44 s, where the threshold is p < 0.002:

| Run (same code and seeds) | p at -0.44 s | Outcome |
|---|---|---|
| Copies the verifier read | 0.0012 | reproduced |
| This run | 0.008 | partially reproduced |

Redrawing 50 fits from this run gives partially reproduced in 67% of draws and reproduced in 33%, so neither outcome is firm.

## Why the text and outputs disagreed
- **Two runs:** this run printed the numbers of the old text again. The verifier's copies came from another runner, and fits differ slightly between runners after 100 epochs.
- **Likely cause:** the compiled training code uses approximate processor instructions that manufacturers implement differently. I did not test this on two processors side by side.
- **What I did about it:** I removed the claim of identical results on every machine. The text now names the processor and gives both runs' results where a conclusion differs.
- **Still open:** a small code change should remove the difference, but it would change every verified number, so I left it for a new attempt. A re-run on another processor can again differ from the text.

## Added or corrected
- **`figs1c-epochs`:** I added separate networks without the edge rule, and they also give partially reproduced. The claim now has its own notebook, `epochs.ipynb`, to stay within the time limit. Confidence stays low.
- **Edge-rule readings:** the record now says the first reading decides where they disagree, and that the readings have different numbers of fits.
- **Record:** findings 5, 7 and 8 are corrected, and the round 1 points the verifier said were left out are restored.
- **README:** the statement that all series share one clock is now also shown for the hyperparameter set.

## Not done
- **`networks.ipynb`:** its executed copy has the current outputs but the text from before my last edits. Another run would have passed the 22:40 cut-off. It took 64 minutes, over the 60-minute default, so it needs `--max-minutes 80`.
- **`classifier.ipynb`:** not re-run, as neither it nor its helpers changed.
- **More fits, for lack of time:** 50 fits for each reading, a second full seed at 100 epochs, more fits for `figs1c-epochs`, and 50 control fits.
- **Checks still missing:** no fit was compared with TensorFlow, and the neuron models were not re-run.
- **Questions for a reader:** none, as the verifier found no misreading of the paper.
