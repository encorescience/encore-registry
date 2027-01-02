The revision for round 1 is finished. The clean run with `tools/entry.py all` passed: 38 and 24 minutes, 0 errors in the checks, and its results match every conclusion. Nothing is committed.

The 37 claims now stand at 4 reproduced, 10 partially reproduced, 15 not reproduced and 8 blocked because data are missing.

## Errors found and fixed
- **Alignment:** a per-run check the verifier asked for showed the functional images 1 to 3 mm too low against the T1 in most runs. A second alignment pass fixed this and shifted many resting and task numbers.
- **Seed maps:** my submitted cluster-enhancement (TFCE) code had a sorting error that produced single "significant" voxels. One of them had decided the insula claim.
- **D1 contrast:** corrected as the verifier described.

## Outcomes that changed

| Claim | Before | Now | Verifier |
|---|---|---|---|
| `fig3-nbs-dmn-decrease` | partial | not reproduced | reproduced |
| `fig4a-sign-within-between` | reproduced | partial | reproduced |
| `inter-hippocampal-fc-delayed-memory` | reproduced | partial | reproduced |
| `pcc-cpos-fc-negative-in-tle` | not reproduced | partial | partial |
| `fig6c-insula-seeds` | partial | not reproduced | not reproduced |
| `fig6c-hippocampal-seeds` | not reproduced | partial | not reproduced |
| `fig5b-retention-activation` | blocked | reproduced | reproduced |
| `fig5c-iprg-iins-lower-in-tle` | blocked | partial | reproduced |
| `contralateral-frontal-operculum-greater` | blocked | not reproduced | not reproduced |
| `fig5c-controls-greater-everywhere` | blocked | reproduced, fragile | reproduced, fragile |
| `fig6a-bold-score-correlation` | blocked | partial | not reproduced |
| `fig6b-bold-score-group-interaction` | blocked | not reproduced | not reproduced |
| `fig6b-positive-in-tle-only` | blocked | not reproduced | not reproduced |

Six outcomes differ from the verifier's, and the record gives the reason for each:
- **Four follow from the corrected images or code:** the two Figure 4 claims, the hippocampal seeds and `fig5c-iprg-iins`.
- **`fig6a`:** this follows from the reading the verifier asked me to add.
- **`fig3-nbs-dmn-decrease`:** this is the one to look at in round 2. The component has p = 0.068 over the whole matrix, which the criterion calls the plain reading, but passes within the DMN alone. I kept the plain reading.

## Added
- **Alignment and data checks:** left/right and alignment checks, event timing, and a map of the voxels tested.
- **Motion:** sensitivity checks for the Figure 5C group differences.
- **Extra readings:** every resting-state claim under all four pipelines, the region-level interaction, and the BOLD-first model.
- **Reasons and findings:** C-PAC's defaults as the reason for the main pipeline, and a finding that the C-PAC version the paper names has no release tag.

## Not done in full
- **Seed-map permutations:** the main maps have the 5000 the criterion asks for. To stay within the time, the `r` scale and Power's framewise displacement have 500, and the other variants 200 to 500. For the insula seeds I also ran those two at 5000 in development, with the same outcome.
- **Load and error regressors:** these cannot be built from the files, so the task results remain an approximation of the paper's model.
