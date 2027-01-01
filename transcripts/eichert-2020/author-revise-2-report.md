The round-2 revision of `eichert-2020-01` is finished. I have not committed or pushed anything.

The full run passed from a clean environment in 23 minutes, and the entry check gives 0 errors. I compared the conclusions with the new outputs, and the numbers they quote still hold.

## Outcomes
**No outcome changed, and none is proposed for change.** The verifier agreed with all 41:

| Outcome | Claims |
|---|---|
| reproduced | 28 |
| partially reproduced | 7 |
| not reproduced | 4 |
| blocked | 2 |

## What I corrected
- **`clean-no-interaction`:** the text now says a few maxima are enough to change the result, and that a likely cause of the mismatch was found, not "traced".
- **Excluded subject:** dropping sub-19 instead of sub-16 would make `clean-no-interaction` reproduced (p = 0.064). `lda-larynx-accuracy` would then miss its tolerance under all three readings. The conclusions, summary and README now say so.
- **`figs1-vowel-gyral-is-breathing`:** the double gamma response would change this outcome only by the subject counts, not in the group map.
- **`reliability-across-tasks`:** displaced maxima account for the left ventral median. For the right one the checks disagree, because starting from the authors' own maximum raises it to 14.1 mm.
- **Smaller points:** I fixed all the minor wording items in the report. On `maxima-below-threshold`, the output shows one left lip maximum below threshold with the Destrieux labels, besides the two the verifier listed.

## What I added
- **Peak memory:** at most 13.4 GB in total, not the 9 GB the README gave.
- **Sub-19 variant:** I ran it for the microstructure claims that lacked it. Only the two outcomes above change.
- **Other outputs:**
  - how the differences from the authors' values correlate between maps
  - the model with values z-scored as the Methods describe, which leaves no ROI effect
  - a split of the reliability variant by subject
- **Findings 12 and 13:** each now names the cell that shows it.
- **Round 2 in the record:** every claim has the verifier's view and my reply. I also corrected two of my round-1 replies that overstated results.

## What I did not do
- **R check:** lmerTest and emmeans are still not run, because R is not available. The verifier called the match with the printed F values adequate support.
- **FSL and count-map resampling:** these substitutions remain as stated limits.
- **Finding 14:** it still names no cell, because the notebook does not read that script.
- **Critical findings and reader questions:** there were none to record. No finding is rated critical, and the verifier found no misreading that changes an outcome.
