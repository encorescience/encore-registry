The round 1 revision of `hahn-2022-01` is finished: one outcome changed, and the verifier's round is recorded under `verifications`. The entry re-ran cleanly with 0 errors in the checks. The record now has 15 claims reproduced, 3 partially reproduced and 14 blocked. Nothing is committed.

## Outcomes
- **`fig3s2fg-outlier-removal`** goes from reproduced to partially reproduced, as the verifier judged.
  - The effect sizes match the paper (0.348 and -0.436), but neither cluster reaches a two-sided p < 0.05 (0.062 and 0.094).
  - I had judged it on the p per tail. The paper's Methods and legends state a two-sided test, so all cluster tests are now judged that way.
  - It stays marked as resting on this choice, because it would pass per tail.
- **`fig3d-coupling-predicts-proficiency`** stays reproduced (two-sided p = 0.034, or 0.041 with 20,000 permutations). It is now marked as depending on the seed, since three of the five seeds exceed 0.05.
- **`fig3e-coupling-predicts-flatter-curve`** stays partially reproduced. It is no longer marked as depending on the seed, because it misses 0.05 two-sided under all five.

The verifier agreed with the other 31 outcomes.

## Added or corrected
- **Sensitivity:** the conclusions now say which p-value decides and what the other readings give. With no neighbouring electrodes, `fig3e` would be reproduced and `fig3d` would fail.
- **Missing variants:** the no-neighbour runs for `fig3s2fg` and the age-group partial correlations were added.
- **Figure 3B electrode:** the traces follow coupling strength at Cz (r = 0.55) and not at Fz (0.10). This supports the Readme's Cz but does not prove it, and finding 2 now says so.
- **Two adolescents without block counts:** their deposited fits allow only a few first-block counts. With any of them, `proficiency-matches-first-block` also holds for all 69 participants.
- **`fig3c-coupling-stronger-adults`:** it is now decided with 20,000 permutations, because 1,000 cannot give a two-sided p below 0.002.
- **Wording:**
  - The Figure 2F correlation is described as what fitting error alone would produce.
  - The `fig3s2a` text says its criterion was amended after a result had been seen.
- **Requested printouts:** the electrode order, the neighbour list and the plotting script's channel lines are now printed.

## Not done
- **Claims file:** its `checks` list still has no entry for the `fig3s2a` amendment. Only a reader may write that file, though its opening comment records the change.
- **Questions for a reader:** I added none, as the verifier reported no misreading of the paper.
- **Still open:** the printed 23 degrees of freedom in `fig3s2a` remain unexplained. Whether the paper's cluster p values are meant per tail is a question for its authors, recorded as a finding.
