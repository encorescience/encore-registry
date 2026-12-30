Round 2 is recorded and no outcome changed. The verifier agreed with all 14, and I propose no changes, so a third round isn't needed. The final re-run passed in about 18 minutes, `entry.py check` gives 0 errors, and the claim results match the verified run.

**Outcomes:** 6 reproduced, 3 partially reproduced, 1 not reproduced and 4 blocked.

**Assumption flags**

The verifier asked for one policy on which outcomes count as resting on an assumption. An outcome is now flagged in either of two cases:
- Another plausible reading of something the paper leaves open would change it, even if my choice follows the authors' code.
- The claims file had to supply the measure.

This flags two more claims:
- **`fig3-alignment-decodable`:** it depends on pooling partial and full images, and on smoothing.
- **`object-category-peak-after-illusion`:** applying the policy showed that, without smoothing, one combination of readings would make this claim reproduced. The verifier has not seen this result. The criterion asks for smoothed curves, so the outcome stays partially reproduced, and the record says all this.

**Corrected text**
- The alignment result no longer calls a Bayes factor of 86.5 low evidence, and says that without smoothing it would be not reproduced.
- The category onset section now mentions the narrower-band variant, which would still be partial.
- Agreement with the onsets printed in the authors' notebook is now limited to the 12-fold variant.
- I also corrected the wording on the stimulus clock, the README's sentence on partial against full images, and the running time.
- In the round-1 record, I added a map from old to new cell numbers and restored a missing subject.

**Added outputs**
- The authors' code lines showing that alignment decoding uses the 24 sequences.
- The group's Bayes factors before stimulus onset.
- `time_stimoff`, the README's sentence on the behavioral experiments, and the contents of `participants.json`.
- Unsmoothed variants for the brief object advantage and the peak claims.
- A new finding, placed last, asking the paper's authors about pooling and smoothing.

**Not done**
- **No question for a reader:** the verifier found no misreading of the paper in the claims file.
- **No review of critical findings:** none is rated critical.
- **Limits that remain:** there are 27 participants where the paper has 29, the paper states no thresholds or durations, and the published figures were not available to compare.
