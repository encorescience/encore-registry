The round 1 revision of `cano-astorga-2021-01` is finished. The entry re-ran cleanly in 206 s, its checks give 0 errors, and the round is recorded under `verifications` for all 32 claims. Nothing is committed.

## Outcomes
**No outcome changed.** The record still has 1 reproduced, 7 partially reproduced, 3 not reproduced and 21 blocked, and the verifier agreed with all 32. It called two of them right "by the letter of the criterion only": `suppfig4-random-spatial-distribution` and `fig8c-as-size-same-autopsy-biopsy`. Their conclusions now state that limit.

## Added or corrected
AS and SS are asymmetric and symmetric synapses.

- **Random placement (`suppfig4`):**
  - Simulated random synapses now go through the same counting rule and test. Only 33% pass for counted synapses, and 4 or 7% for all synapses, so the rule could never give the paper's 21 of 22.
  - For counted synapses, 0 of 10 would still be unlikely if placement were random (chance 0.018). I therefore wrote that the rule cannot tell whether the finding holds, which is weaker than the verifier's reading.
  - I also added a version that avoids the thinned edges: 1 of 10 stacks passes.
- **Size of AS in autopsy and biopsy (`fig8c`):** the notebook now prints the smallest P each test can reach. With 3 against 2 cases it is 0.2, so that test carries no weight. The test on stacks could have found a difference and gives P = 0.38.
- **Unfinished stack AB1-S2:** its segmented part is also sparse, at 0.286 per µm³. Counted over that part only, the overall density is 0.495 or 0.492, still within tolerance.
- **Few SS:** the autopsy results rest mostly on case AB2. Without it, P is 0.055 for AS being larger than SS, and 0.21 for the size distributions.
- **Image position:** its uncertainty changes a stack's count by at most 6 synapses, and no comparison with the paper changes.
- **Area measure:** it is now also tested on a ring and on curved caps. It is up to 15% too small on the most curved cap, whereas the verifier found 11% too large on its own cap.
- **Blocked density and neighbour claims:** the autopsy means are now compared with the paper. Density is within tolerance and nearest-neighbour distance is not.
- **Handover:** the outcome table had been left in the verifier's copy by mistake, so round 1 was not blind. The summary now has its own cell, and I confirmed the handover removes it.
- **Sources:** I checked the case values against the supplement. The dataset's data descriptor says nothing about counting frames or the unfinished stack.

## Not done
- **Comparison with EspINA's own areas:** the files contain none.
- **Questions to a reader:** I added none, because the verifier found no misreading of the paper. Two claims lack a criterion or an outcome rule, but both are blocked, so no outcome depends on it.

No finding is rated `critical`, so round 2 has none to review.
