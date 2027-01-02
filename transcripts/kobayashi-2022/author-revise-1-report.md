The round-1 revision of `kobayashi-2022-01` is done. Of 25 claims, 19 are now reproduced, 2 partially reproduced, 4 not reproduced and none blocked. Both notebooks pass in a clean environment (the imaging one takes 53 minutes), and the entry check gives 0 errors. Nothing is committed.

## Changed outcomes
Both changes match what the verifier would give.

| Claim | Before | Now | Why |
|---|---|---|---|
| `fig2b-mentalizing-trait` | reproduced | partially reproduced, seed-sensitive | The TPJ's printed peak is in a significant cluster, but the STS's is not (P .055). Both regions pass only if a significant voxel within 10 mm counts. |
| `fig2b-frontal-trait` | reproduced | partially reproduced | The right PMC is not found in the adopted reading (P .080), under any seed. |

The verifier agreed with the other 23 outcomes, and they stand.

## Corrected
- **Signal mask:** my undocumented 0.3 cut is replaced by SPM12's default mask, now stated. No mask and the old cut are shown as variants, and neither brings the OFC back.
- **Adopted reading:** it is now gray matter above 0.1 with the training run's covariance. I fixed the rule before seeing group results: take the reading that agrees best with the authors' deposited maps (median r .773). The claims file's main reading is shown beside it under five seeds.
- **Wording:** the OFC failures are described as failures of this substitute pipeline, not evidence against the paper. `fig1c-disadv-competence-stronger` now says the number matches but the threshold is missed.

## Added
- **OFC coverage:** images of each participant's scan at the OFC peak, with the number of voxels lost to the mask.
- **Timing:** the analysis with events moved by −2 s. Agreement with the deposited maps falls from .760 to .465, which supports the stored timing.
- **Motion:** the group test without the three participants over 2 mm; the same regions pass.
- **Clusters:** a full cluster list. My maps have large visual-cortex clusters that the deposited maps lack; the cause is unknown.
- **Choice analysis:** the trait signal in the voxels it uses, which is weakest in the OFC, and nonlinear mask placement. The OFC's corrected P is .910, and no variant goes below .297.
- **Questions for a reader:** two, in `questions/kobayashi-2022.yaml`. One is about the code's rule for repeated pairs, the other about using the deposited maps as masks.

## Not done
- **SPM12, FSL and T1 images:** the first two cannot be installed here and the T1 images cannot be read, so the cause of the OFC difference stays open.
- **Hand-area timing:** the button-press effect still peaks at −2 s. Early motor preparation is a possible cause that I did not test.
- **README memory figure:** it says 3 GB per process, but the final run peaked at 3.9 GB. Fixing it would force another 53-minute run, so I left it for the next revision.
