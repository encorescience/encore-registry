The round-1 revision of `heller-2024-01` is finished. One outcome changed, the full run and the entry check pass, and nothing is committed. The count is now 18 reproduced, 3 partially reproduced, 9 not reproduced and 1 blocked.

## Outcomes
- **Changed:** `fig2s2-dpeg-discriminable-neurons` goes from partially reproduced to not reproduced, as the verifier had it. The claim rests on two counts, and the active one fails under every seed and reading.
- **Kept, with the disagreement recorded:**
  - `fig3c-a1-distractor-smaller-than-target`
  - `fig3f-dpeg-selective-enhancement`
  - `fig3s2-dpeg-selective-without-pupil-correction`
  - `fig5cd-dpeg-gain-sufficient`

  The verifier did not have the protocol and credited a result if any reading held. The protocol asks for the outcome of the adopted assumption, which here is z-scoring.
- **Now marked seed-sensitive:** `fig5d-only-null-model-worse`.

## Added or corrected
- **Choice decoding:** with the left-out trial kept out of the plane, choice probability is 0.564 in A1 and 0.577 in dPEG. That is above chance but not "well above", and the conclusion now leads with this.
- **Duplicate units:** the factor analysis, alignment and simulations were rerun without them. Under the claim's own seed only, `fig5cd` would become reproduced and `fig5d` partially reproduced; no other outcome changes.
- **Reminder targets:** the mislabelling the verifier suspected does not occur. Checking it exposed a different error in my recomputed behaviour, now fixed: the A1 correlation falls from 0.456 to 0.368, still above the null.
- **Figure 5B:** the authors' script, run on their deposited files, gives the paper's p < 0.001 for A1. It also gives a significant fall in dPEG (p = 0.039).
- **Smaller additions:**
  - counts using the z-scored d-prime
  - the trial-start check
  - why 44 dPEG pairs cannot be reached (the files hold only 40 targets)
  - medians over seeds for the borderline A1 claim
- **A problem the verifier did not report:** the simulation results differed between processors under the same seeds. I fixed this, so the Figure 5 simulation numbers and some factor-analysis values are new.
- **Findings:** two new ones are at the end of the list: unexplained catch-trial labels, and the dPEG fall in Figure 5B.

## Not done
- **No question for a reader:** the verifier found no misreading in the claims file that changes an outcome.
- **`choice-gain-sufficient` stays blocked:** both readings were run, but the paper gives no basis for choosing between them.
- **Repository unit tests not run:** `pytest` is not installed here. The record does validate against its schema.
