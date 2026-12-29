# Verifier report, round 3: doi:10.1016/j.isci.2025.112104 on DANDI:001349 (0.250604.1510)

**Scope.** The attempt record holds 46 outcomes. One has a `proposed` entry, figs6efg-cno-topography-unchanged, and I reviewed only that. I read the notebooks, helper modules, claims file and paper. I did not re-run anything or download the dataset. `docs/protocol.md` is not among my materials, so I could not check the proposal against its wording.

| Claim | Proposed | Agree? | My outcome if different | Reason |
|---|---|---|---|---|
| figs6efg-cno-topography-unchanged | reproduced (now not reproduced) | **Agree, if it is marked `assumed: true` and keeps its "undetermined" caveat** | – | Under the adopted reading, 11 of 20 k-means seeds have p ≥ 0.05 for all three distances (`kmeans_seeds_dreadd.ipynb`, cell 13). The stated rule takes the majority outcome (cell 0). All 9 failures are centroid distances in males, which rest on two animals. The other three readings mostly give not reproduced. |

## Checks

**The numbers derive from the data.**
- `subnet.analyse_seeds` reruns the k-means on each dataset's events and changes only the seed. All seeds use the same 56 datasets of 7 subjects (cell 3).
- Seeds 0, 1 and 2 give the same estimates and p-values as `reproduce_huang_2025.ipynb`, cell 137.
- I counted the printed rows. Seeds 1, 2, 4, 6, 7, 8, 9, 15, 16, 17 and 18 reproduce the claim. Seeds 0, 3, 5, 10, 11, 12, 13, 14 and 19 do not. This matches the printed 11 and 9.

**The criterion is applied as written.**
- The claims file asks for p ≥ 0.05 on the before-against-after contrast for each of three distances, and not reproduced if any is below. The function `figs6efg` (cell 5) does this in all four sex-by-layer groups.
- The criterion does not say what to do when the k-means seed changes the answer. The majority rule is the author's addition.
- I found no misreading of the paper in this claim. The text cites Figures S6E to S6G and the legend has S6D to S6F, which the claims file notes.

**I see no sign that the rule was chosen to reach the result.**
- Cell 0 says the rule was written before the seeds beyond the third were run. The outputs cannot prove this. The first three seeds were already known, and two of them reproduced this claim.
- The same rule covers six claims in the two seed notebooks. It keeps fig5fgh at not reproduced, although two of its first three seeds gave partially reproduced. It changes only figs6efg.
- The first 10 seeds alone would give 7 of 10, so extending to 20 weakened the case for the change.

**The failures are weak evidence of an effect.**
- The 9 failures all come from fits that keep a CNO-by-sex term. In seed 14 the failure is in male L4 only.
- With the first seed, centroid distances fall in both males, by 31.9 and 50.0 pixels (main notebook, cell 117). When two animals move the same way, resampling them almost never changes the sign, so p is near 0 whatever the size of the effect.
- Without the CNO-by-sex term, the first seed gives 11.7 pixels, p = 0.3570 (cell 137).
- The paper's own values for the same datasets reproduce the claim (cell 137).

## Limits on the agreement

1. **The majority is not decisive.** With 11 of 20, the 95% interval for the share of seeds that reproduce is about 32 to 77%. The outcome follows from the rule and does not show that the claim holds.
2. **It depends on the adopted reading.** The other readings give not reproduced:

   | Reading | Seeds giving not reproduced |
   |---|---|
   | 10 runs, code's test | 13 of 20 |
   | 100 runs, 95th percentile (claims file's main reading) | 15 of 20 |
   | 10 runs, 95th percentile | 16 of 20 |

3. **Not every failure in the other readings comes from the two males.** With 10 runs and the 95th percentile, the first seed fails on both within-subnetwork distances in all groups (p = 0.0352 and 0.0069; main notebook, cell 137). The proposal's statements that these distances "change with no seed" and that each failure is in males are true only for the adopted reading, and should say so.
4. **It is weak evidence of absence.** The first seed's female interval for centroid distances is −33 to 31 pixels (cell 137).

## Changes needed if the outcome is adopted

- **Record, this claim:**
  - Set `assumed: true` and add the assumption text used for the other assumed claims.
  - Replace the deviation "The outcome is that of the first seed" with the majority rule. The first seed's result should stay visible in the note.
- **Counts of assumed claims:** they go from 13 to 14, and those that differ from the claims file's main reading from 12 to 13. This affects the README, the Summary (main notebook, cell 144), the assumption text and the finding that says "13 outcomes".
- **README and Summary:**
  - Add this claim to the tables of outcomes that differ from the main reading.
  - Change the Summary's "The outcome recorded is that of the first seed", which would no longer hold for this claim.
  - Keep the statement that the claim is not settled.
- **Minor, `kmeans_seeds_dreadd.ipynb` cell 4:** it says "the same bootstrap seed for each measure", but `contrasts` in cell 5 gives each k-means seed its own bootstrap seed. The spread between seeds therefore includes a little bootstrap noise. This should not matter here: the lowest passing p is 0.0641 and the highest failing p is 0.0086.
