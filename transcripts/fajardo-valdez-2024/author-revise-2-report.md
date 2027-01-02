Round 2 is recorded and **no outcome changed**: the verifier agreed with all 37, and I propose no changes. The entry passes its checks, and both notebooks ran cleanly (38 and 20 minutes). The conclusions and the attempt record match that run.

**Cause of the stale numbers**
- The linear-algebra library (OpenBLAS) picks different code for different processors. The rounding differences shifted the image alignment slightly.
- With the AVX-512 version I got the key connectivity numbers the record had been quoting, such as r 0.536 and 66 pairs.
- The helper now fixes one version. A new cell recomputes the connectivity with another one, and none of the near-threshold results it checks crosses its threshold.

**Corrected**
- **Numbers and wording:** all the stale numbers and unsupported sentences the report listed are corrected, removed or now backed by printed output.
- **Assumption flags:** `fig4a-example-correlations`, `pcc-cpos-fc-negative-in-tle`, `s3-covariates` and `fig6c-hippocampal-seeds` are now marked as resting on the choice of pipeline.
- **`ihipp-iprg-fc-negative`:** now described as resting on a p-value at the threshold (0.00549 against 0.0055).
- **`fig6b-bold-score-group-interaction`:** the one reading that would count as reproduced is now stated, with the reason it is weak support.
- **Finding 2 (`hasMTS`):** lowered from `critical` to `major`, for the verifier's reason.
- **Plots:** every plot the report criticised was redrawn or extended, and I looked at each one.

**A problem the verifier had not seen:** in the side pipeline `joint`, 11 of the 46 resting runs have no usable signal left after filtering, so their correlations are rounding noise. No outcome rests on `joint`; its results are still shown, marked as carrying no weight.

**Not done**
- I added no question for a reader, because the verifier found no misreading in the claims file.
- The seed maps on the r scale still use 500 permutations, which the verifier said does not matter.
- The checks listed in the README as made while preparing are still not run in the notebooks, and are labelled so.
