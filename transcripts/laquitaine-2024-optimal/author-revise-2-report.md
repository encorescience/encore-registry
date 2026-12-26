# Round 2 revision of `laquitaine-2024-optimal-01`

**No outcome changed, and none is proposed for change.** Of 53 claims, 23 are reproduced, 5 partially reproduced, 3 not reproduced and 22 blocked. The verifier agreed with all 53, including `fig4e-dmpfc-theta-model`, where it disagreed in round 1. The entry re-ran cleanly in about 9 minutes with 0 check errors. Nothing is committed.

## Main problem: drift diffusion numbers from another run
- **Cause:** the model chains took a different path on different processors, because the linear algebra library rounds differently.
- **Fix:** the sampler no longer uses that library and is compiled for a generic processor. Test fits of two models gave identical DICs under settings that imitate an older processor. I have not run it on a second machine.
- **Effect:** the model values moved by about as much as between seeds. All drift diffusion numbers in the record and conclusions now come from the final run.

## Corrected
- **Convergence:** the largest R-hat for the controls is 1.015 (the `a` model), and 1.010 for the `z` model that `figs13-healthy-starting-point` rests on. The unsupported 1.08 is gone.
- **`fig2c-dmpfc-theta-peak-timing`:** the outcome depends on the search interval more than the record said. It fails for a start of -1.0 s, or an end of 0.6 s or later.
- **Link function:** for `fig4f-dmpfc-theta-z-negative` and `fig4h-stn-theta-z-negative`, the text now says when the choice of link decides the outcome.
- **Deposited power (finding 5):** it is scaled to unit variance in the epileptic patients, but only centred in the OCD patients.
- **Smaller points:** the smallest p for dmPFC theta, the edge-peak wording, the rounded values and the README run time are also fixed.

## Added
- **Timing claims:** the full criterion is now applied to every search interval. This also showed that `fig2ce-gamma-follows-theta` is lost with an end of 0.6 s or later, which the verifier had not raised.
- **Response-locked claim:** the notebook counts the passing pairs under both nulls.
- **Other outputs:** it also prints the headers of all eight time-course files, the archive description and the share of samples for the controls' variant. The description is the paper's abstract with four verb tenses changed.

## Critical finding
The verifier agreed that finding 1 (columns headed `nswe` hold incorrect switches) is critical. I kept the rating and now state that the match is an inference from two of the eight files.

## Not done
- **Reader question on `figs8a-dmpfc-beta-anticipation`:** it was already filed in round 1 and stays open. I only noted that the verifier raised it again.
- **Limits of the deposit:** the paper's own cluster null needs single trials, and the neural model settings are not fully published. No refit matches the deposited neural fits, so those outcomes still rest on stated assumptions.
