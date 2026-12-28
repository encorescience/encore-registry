# Round 3 verifier report: teng-2026-01 (doi:10.1038/s41467-026-76247-3)

**Counts.** These come from the files themselves:
- The claims file `teng-2026.yaml` has 33 claims.
- The attempt record `teng-2026-01.yaml` has 33 outcomes: 30 reproduced, 2 partially reproduced and 1 not reproduced.
- Only one outcome has a `proposed` entry: fig3efg-dee-reproduces-behavior.

My round 2 report gave the counts as "29 reproduced, 2 partially, 1 not, 0 blocked". That adds up to 32, so it was a miscount on my part. The record lists 30 reproduced.

| Claim id | Proposed outcome | Agree | My outcome if different | Reason |
|---|---|---|---|---|
| fig3efg-dee-reproduces-behavior | not_reproduced | Yes | — | See below. |

**Reason for fig3efg-dee-reproduces-behavior**

1. **The numbers come from the data (Cell 80).**
   - The simulated reports are the deposited DEE simulations (`pred_ws_m`, `pred_ms_m`, `pred_sds_m`), lined up with their trials.
   - The simulated means correlate with the sample means at 0.995, 0.982 and 0.999 in Experiments 1, 2 and 3.
   - In Experiment 2, the simulated mean is closer to its own trial than to its twin trial on 2094 of 2240 trials (0.0107 against 0.0947 screen heights).
   - Each human and simulated value is computed per participant, then summarised across participants.
   - The printed table gives 20 of 34 comparisons within 2 SEM (58.8%). All 7 correlation signs match the human data. The sample-size effect on cluster number goes the same way in Experiments 1 and 3.
   - The record and Cell 81 give the same numbers.

2. **The measure was not chosen to get this result.**
   - The rule (2 SEM, 80%) comes from the claims file, which says the outcome rests on it.
   - The notebook applies that rule as written. The two other rules are shown only as alternatives, and the outcome does not use them.
   - Neither alternative would rescue the claim:
     - Adding the SEM of the simulated means gives 27 of 34 (79.4%), still below 80%.
     - Using the paired per-participant difference gives 12 of 34 (35.3%).
   - Under all three rules, the simulated slopes are too steep for SD and skewness in Experiment 1 and for SD in Experiment 2. For example, the Experiment 1 SD slope is 0.88–0.90 simulated against 0.62–0.71 human.

3. **The criterion as written leads to "not reproduced".**
   - The criterion only says when the claim is reproduced: when all three conditions hold. It has no rule for a partial outcome.
   - Other claims do have one (fig3d-dee-best-model and fig4c, plus the claim the record calls fig3c-expansion).
   - Here the agreement condition fails, so the claim is not reproduced.
   - The two conditions that hold (correlation signs and sample-size direction) do not make up for it. The failure falls on the moments the paper's quoted sentence names: "but also in the moments of the structured densities".
   - So the proposed outcome applies the criterion correctly.

**Caveat.** The outcome depends on the claims file's own measure. The criterion says so itself, and the record and Cell 81 both report it.

**Possible misreadings of the paper by the claims file.** I found none new for this claim.
