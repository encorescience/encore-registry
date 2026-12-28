The round-1 revision of `montero-crespo-2020-01` is finished, and one outcome changed. The entry runs in about 4 minutes, its checks show 0 errors, and nothing is committed or pushed.

## Outcomes
The 59 claims now stand at 12 reproduced, 30 partially reproduced, 7 not reproduced and 10 blocked.

- **`fig2a-density-by-layer` changed from reproduced to partially reproduced**, as the verifier judged. The files hold no corrected volumes, so I now use the paper's printed ones. With those, dSP also differs from sSP, and the sSP density is above tolerance.
- **The other 58 outcomes match the verifier's** and are unchanged.
- **`density-overall` stays reproduced**, but its measured value is now 0.698 (printed volumes) in place of 0.636.

## What the added outputs show
- **Missing tags (problem 3):** I listed every tag in the 18 `.seg` files of 6HRE-F2Y. No sSP file has a target or shape, and no SR file has a target. The claims blocked for this stay blocked.
- **SR counting frame (problem 1):** the dSP against SR test gives p from 0.003 to 0.041 across all 45 deposited frames, never below 0.001. The verifier's p of 9.9e-5 comes from adding stack AB2 S4, which has no usable frame.
- **`fig6a-as-larger-than-ss` (problem 4):** the paper's own printed values give p = 0.056 on the layers held, and 0.032 once SR is added. The miss is not evidence against the paper.
- **dSP AB2 targets (problem 5):** the paper's mean SAS area for these synapses matches the files only with all 92 included, yet its count table says 44. That finding is now about the paper, with a question for its authors.
- **Multisynaptic spines:** one tag note had been missed. Using it gives 1.897%, still just under the 1.899 bound.
- **New minor finding:** the `.seg` file of sSP AB1 S1 holds 450 of its SAS twice. The results are not affected.

I also added:
- agreement for all 64 frame rules
- a check that each synapse is matched to the right SAS
- a run of sSP distances with SAS centroids
- the artifact factors left out of the shrinkage-only densities
- how many random stacks would be expected to pass the spatial test

The conclusions, summary, README and record match the new numbers, and the round is recorded under `verifications`.

## Not done
- **spatstat comparison:** R was not available here, so the F, G and K functions are still unchecked against spatstat itself. The record says so.
- **Questions for a reader:** none added, because the verifier found no misreading in the claims file.

`git status` also lists `scripts` and dotfiles such as `.bashrc`. They look like sandbox placeholders, not part of this work, and should not be committed.
