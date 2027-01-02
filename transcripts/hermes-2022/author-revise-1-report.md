The revision after verification round 1 is finished. `python tools/entry.py all entries/hermes-2022` passes with 0 errors (423 s), and nothing is committed or pushed.

## Outcomes
The record now has 30 claims reproduced, 8 partially reproduced, 1 not reproduced and 2 blocked. The verifier disagreed on four; I changed two and kept two.

| Claim | Before | Now | Why |
|---|---|---|---|
| `suppfig2-ecg-ppg-delay` | reproduced | partially reproduced | The Methods come before the code, so the third-order filter decides (0.1529 and 0.1937 s). The code's filter still matches the paper fully. |
| `fig8-individual-differences` | reproduced | partially reproduced | Region size explains part of the overlap gap, and only one of the two comparisons supports the claim. |
| `fig2de-csf-maximum` | partially reproduced | kept; verifier says not reproduced | The minimum/maximum rule is close to a coin flip for the ventricle voxel, but its peak stays at 0 s. Now marked as resting on an assumption. |
| `signal-equation-t1-sensitivity` | reproduced | kept; verifier says partially reproduced | The criterion puts relative sensitivity first. The conclusion says what the absolute measure would give. |

## Added or corrected
- **Minimum or maximum (B2):** heartbeats are now resampled. The cingulate and vein curves stay minima in every draw, while the ventricle curves are undecided.
- **Figure 5a (B1):** with three components per subject, even identical subjects would reach only about 69%, so the observed 67.4% is not evidence against the claim.
- **Figure 7c (B4):** splitting voxels at time zero gives the same "lead" inside white matter alone. The conclusion now calls that reading circular.
- **Group maps (B11, B12):** the notebook now shows where voxels are lost, the separations using matching signs only, and which times are too close to zero to call.
- **True-axis averages (B8):** the steps are gone, and the vein fall-to-rise ratio there goes from 1.9 to 2.7.
- **Alignment (B10):** finer shifts fit the stored timing to about half a second, and the text no longer claims more.
- **Resting-state claims (B5, B6):** the conclusions now say how weak the insula result is, and that the SMS comparison fails in two regions when both scans use the same statistic.
- **Scanner peaks (B9):** the conclusion now says the "misses some" part is not supported.
- **Questions for a reader:** `questions/hermes-2022.yaml` asks about reading (b) of `fig2fgh-arteries-early-minimum` and the 70% limit in `fig5a-components-consistent`.

I looked at each plot I changed.

## Not done
- **Archive figures not displayed:** the protocol bars figures read from files. Instead, the notebook shows that the archive's Figure 3d file contains only gray levels, so it has no blue flow trace. It also overlays the deposited response for the ventricle voxel, which matches ours.
- **Resting-state averages:** how they were smoothed is still undocumented, and it remains a question for the paper's authors.
- **Critical findings:** the record has none, so there were none to review.
