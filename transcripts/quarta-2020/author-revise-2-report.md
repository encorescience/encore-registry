The round-2 revision of `quarta-2020-01` is done. The verifier agreed with all 34 outcomes and none has changed: 11 reproduced, 9 partially reproduced, 11 not reproduced, 3 blocked. The clean re-run passes (783 s), the entry check gives 0 errors, and the record, README and notebook summary agree. Nothing is committed.

## The open issue: which pixels are factorized
The verifier said that running the matrix factorization (NMF) on the whole frame is at least as literal a reading of the Methods as our 44 areas. It also said our whole-frame variant was not a full test, so I added one that judges the components over the whole frame.

- **Result:** 13 of the 30 outcomes on the neural signal change, and 11 of them move towards the paper. For example, the Ward distances become 7.80, 3.23 and 8.04, against the paper's 7.8, 2.8 and 10.6.
- **Why I propose no change:** I found this after the outcomes were verified. It uses a component-removal rule of my own, and that reading has no random starts or filter variants yet.
- **What should follow:** a new attempt should use the whole frame as its main processing. The notebook, README, record and the question to the paper's authors all state this result.

## Corrected
- **Assumption flags:** `fig4b-half-peak-before-onset` is now marked `assumed`, as the verifier asked. So are `fig7b-peakmax-speed-peaks-ipsilateral` and `fig7d-peakmax-pathlength-cfa-ipsilateral`, which the new variant changes.
- **"Rounding" explanation:** withdrawn. Neither double precision nor a tiny change to the input leads to another solution, so why the numbers changed before round 1 is not known.
- **Last digits:** they differ between machines, so the affected numbers are now worded to fit either printout.
- **Smaller fixes:**
  - the power ranges, the run time and the filter named for the premovement claim
  - the direction of the undenoised Figure 7B correlations
  - the `fig7a-only-eight-areas` measured value, now 1 instead of 0
  - an unsupported sentence, removed

## Added
- **Midline-vessel component:** our rules removed it in two mice but kept it in the third. Keeping it in all three changes 6 outcomes; removing it in all three changes 1.
- **New outputs:** power for every coefficient in the paper, a list of what changes each outcome, and separate cells for findings 5 and 7.

## Not done
- **Component choice and random start:** neither can be settled from the paper. 15 of the 30 outcomes still change with at least one random start.
- **Snout labels:** their fit to the Allen atlas is still untested, and the finding now says so.
- **Critical findings and reader questions:** there are none, as the verifier rated no finding critical and found no misreading in the claims file.
