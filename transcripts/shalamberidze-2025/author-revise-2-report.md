The round 2 revision of `shalamberidze-2025-01` is done. The verifier agreed with all 30 outcomes, so none changed (28 reproduced, 2 partially reproduced) and I proposed no changes. The full entry run passes with 0 errors in about 5 minutes, and I checked the changed conclusions against its output. Nothing is committed.

**The paper's 20% component limit**
- This was the verifier's main remaining point. The notebook now prints every predictor, and every claim's outcome, without the participants above the limit.
- **Effect:** without them, five claims would not be reproduced:
  - `fz-osc-eyes-open-not-closed`
  - `pz-osc-model-not-significant`
  - `pz-alpha-eo-bayes-inconclusive`
  - `combined-theta-fz-bayes`
  - `combined-power-theta-fz`
- **At Pz:** eyes-open alpha would also no longer be the only significant predictor.
- **Why the outcomes stand:** the paper's n of 46 includes these participants. The affected conclusions, the summary and the README now say so.
- **How components are counted matters:** two of the four participants with BIS scores are at 20.2%. With one component fewer per recording they fall under the limit, and `combined-power-theta-fz` holds again. Both counts are shown.

**Corrected conclusions**
- **`fig3-reliability-plateau`:** the table now shows which predictor passes, and the sentence is limited to the cases it covers.
- **`combined-theta-fz-bayes`:** it now names the readings that would raise the outcome as well as those that lower it.
- **`combined-power-model` and `table5-lateral-asymmetry-fffs-only`:** both now list the readings under which they fail that were missing.
- **Large amplitudes:** the overstated sentence about leaving out these participants is fixed.

**Findings**
- The comparison of snapshots 1.0.0 and 1.1.0 is now printed, and findings 1, 2, 3 and 6 have the evidence the verifier found missing.
- Finding 4 (direction of the TIPI score) was wrong about 1.1.0, which the verifier had not noticed. It is now recorded as fixed there.
- I added finding 16, rated minor, on the component limit.
- No finding is rated critical, so the round has no `findings` entries.

**Not done**
- The background fit, the sensors, the asymmetry formula, the Figure 3 sampling and how the 20% was counted can only be settled by the paper's authors.
- The paper's figures were not supplied, so the plots could not be compared with them.
- No question went to a reader, because the verifier found no misreading that changes an outcome.
