**Round 3 revision of `volfart-2020-01`**

The verifier agreed with the one proposed change, so one outcome changed and no proposals stand. The entry passes its checks with 0 errors. The notebook re-ran cleanly in 54 s, and the noise results behind the change are the same as before.

**Outcome changed**
- `exp2-roi-noise-equal` goes from `partially_reproduced` to `not_reproduced`, and is still marked as resting on an assumption.
- The criterion needs no left-right noise difference in all three conditions. With noise measured around 0.571 Hz alone, all four versions find one in Face Only and Name Only.
- The outcome depends on that reading. With the noise summed over six harmonics, three of four versions would reproduce the claim.

The counts are now 26 reproduced, 3 partially reproduced, 1 not reproduced and 9 blocked.

**Text corrected, as the verifier asked**
- **Support for the other reading:** the notes and notebook now say that the summed noise comes closer to the paper's printed p-values in Experiment 2a.
- **Basis for the assumption:** it now rests on the paper's wording. The match to the F printed for Experiment 1 is described as weak support, with all four values given.
- **Verifier's reason:** the notebook no longer misstates why the verifier accepted the partial label.
- **Timing of the choice:** the notes and notebook now say that the reading was changed after round 1, when both sets of results were known.
- **New outcome:** the notebook summary, entry README and attempt notes all give it.

**Round 3 record**
- Round 3 is recorded under `verifications` with one result, for this claim.
- The verifier did not have the protocol and could not confirm the rule the proposal cited. I checked it: `docs/protocol.md` says a claim of absence is not reproduced when the test finds the effect.

How the authors measured the noise in Experiment 2a remains a question for them, and their answer could change this outcome. Nothing was committed or pushed.
