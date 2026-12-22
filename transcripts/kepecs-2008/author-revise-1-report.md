I've finished the revision after round 1. No outcomes changed: 23 reproduced, 9 partially reproduced, 1 not reproduced, 3 blocked. `tools/entry.py all` passes with 0 errors (notebook about 6.5 min), and I checked the revised conclusions against the new numbers.

**Disagreements kept**
- The verifier would call `fig4g-negative-count` and `positive-count` not reproduced; I kept both as partially reproduced.
- The criterion only defines "reproduced". The protocol, which the verifier did not have, calls an effect that is present but weaker "partially reproduced".
- The fractions are 0.178 and 0.102, against 0.236 and 0.187 in the paper and 0.025 expected by chance.

**Corrected**
- **Error labels (B7):** I had argued that the paper's count of 310 units is met only if the 150 rewarded "Error" trials count as errors. That was wrong: relabelling them as correct also gives 308. It is fixed in the notebook, the deviations and finding 1.
- **`suppfig3c-concordant-sides`:** I had said one reading meets the rule under all five seeds; it fails under one, where another reading meets it.
- **`history-model-comparison`:** now marked seed sensitive. With outcomes coded 1/-1, two of the five seeds would make it reproduced.

**Added**
- **Seeds and chance levels:** results for every criterion reading under five seeds, and corrected chance levels. The positive units in `fig3e-selectivity-5644` are at chance.
- **History comparison:** all four tests under five seeds for each coding.
- **Coefficient test (B6):** with shuffled rates it still finds a previous-outcome effect in 30% of fits, so the 40% found says little.
- **Top 5% of rates (B4):** a per-unit table. Accuracy is significantly above 50% in 47 of 100 units, so the paper's sentence is not supported as written.
- **Other checks:** the population patterns using the same units at every point, and five rules for which trials count in N1-040708. None matches all three accuracies, so that example stays blocked.
- **Narrow outcomes (B5):** the conclusions now say which outcomes depend on a reading other than the primary one.

**Questions for a reader** (`questions/kepecs-2008.yaml`)
- Can the anticipation period end at the start of the programmed delays? That would make `fig2ef-difficulty-counts` reproduced.
- Is the weakest reading of `methods-top-rates-chance` a fair one? The claim holds only under that reading.

**Not done**
- I did not use the longer windows or two-at-a-time changes of reading to decide any outcome, because the claims file does not allow it.
- For neuron group (b), I ran only the primary and 1/-1 codings in the final notebook, to save time.

Nothing is committed. `git status` also lists sandbox placeholders such as `.bashrc`, `.mcp.json` and `scripts`, which should stay out of the commit.
