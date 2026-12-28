# Wu, Zhou, Agrochao & Clark (2025) from dandiset 001063

Tests the findings of [Wu et al. (2025)](https://doi.org/10.1073/pnas.2410768122), "Broken time-reversal symmetry in visual motion detection". [DANDI:001063](https://dandiarchive.org/dandiset/001063/0.250125.0601), version 0.250125.0601, holds the turning of flies shown 24 edge-tile stimuli (Figures 4, 5, S3 and S4). The rest comes from the paper's [code repository](https://github.com/ClarkLabCode/TimeReversalSymmetry) at commit 7ebd6d6.

Of 38 claims, one of them a link the registry added, 33 are reproduced, 4 partially and 1 is not.

| Claim | Data | Outcome |
|---|---|---|
| stimulus-label-link | dandiset, with names | reproduced |
| fig1e-sinusoid-obeys-symmetry | repository | not reproduced (seed sensitive) |
| fig1f-stationary-sawtooth | repository | reproduced |
| fig1g-light-edges | repository | reproduced |
| fig1h-uneven-square-wave | repository | reproduced |
| figs2a-drifting-sawtooth | repository | reproduced |
| figs2b-jittered-sawtooth | repository | reproduced |
| figs2cd-opposing-alternating-edges | repository | reproduced |
| figs2cd-opposite-directions | repository | reproduced |
| fig3-symmetry-suite | repository | reproduced |
| figs3-mean-responses | dandiset, with names | reproduced |
| fig4a-s2-time | dandiset, with names | reproduced |
| fig4b-s20-time | dandiset, with names | reproduced |
| fig4-s2-s20-contrast-and-contrast-time | dandiset, with names | reproduced |
| fig5a-many-break-time | dandiset, with names | reproduced |
| fig5b-many-break-contrast-time | dandiset, with names | reproduced |
| figs4c-many-break-contrast | dandiset, with names | reproduced |
| fig5a-s14-net-zero-edges | dandiset, with names | reproduced |
| fig5a-contrast-symmetric-stimuli-break-time | dandiset, with names | partially reproduced |
| fig5b-strongest-contrast-time-net-zero | dandiset, with names | partially reproduced |
| fig5c-edge-model-time | dandiset, with names | reproduced |
| fig5e-edge-model-contrast-time | dandiset, with names | reproduced |
| fig5d-symmetry-model-time | dandiset, with names | partially reproduced |
| fig5f-symmetry-model-contrast-time | dandiset, with names | reproduced |
| fig5f-net-turning-to-contrast-time-symmetric | dandiset, with names | reproduced |
| figs4cf-contrast-models | dandiset, with names | reproduced |
| appendix2-space-time-symmetric-null | dandiset, with names | reproduced |
| fig6-model-performance | repository | reproduced |
| fig6g-models-edges | repository | reproduced |
| fig6hi-models-sawtooth-s14 | repository | reproduced |
| fig6-models-same-direction-as-flies | dandiset and repository | reproduced |
| fig7bc-contrast-reversed-training | repository | reproduced |
| fig7ef-symmetric-training-preserves | repository | reproduced |
| fig7dg-s14-training | repository | reproduced |
| fig7ij-depth-restores-symmetry | repository | partially reproduced |
| fig7k-depth-s14 | repository | reproduced |
| appendix1-classical-models-obey | none (derivation) | reproduced |
| appendix2-pairwise-estimators-obey | none (derivation) | reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

**Networks.** None was trained here. The claims on Figures 6 and 7 are tested on the outputs of the authors' own networks, so they check what the paper concludes from the networks and not the training.

**The claim not reproduced** (the sinusoid of Figure 1E) rests on a random split of each fly's trials. It fails under the seed the protocol fixes (p = 0.046) and holds under four others, and 4.2% of 1000 further splits fail, about what chance gives.

**Checks of the data.** Units, sampling rate, missing samples, flies per stimulus, epoch durations, and the clock of the epoch codes against the turning to a sinusoid. The per-fly responses were compared with the authors' own. Problems found are in the attempt record, [`attempts/wu-2025-01.yaml`](../../attempts/wu-2025-01.yaml). The main one is that every recording is in the dandiset twice.

- `reproduce_wu_2025.ipynb`: the analysis. It takes about three minutes, most of it streaming the files.
- `trsym.py`: loading, metrics, tests, models and motion estimators, with the source of each parameter. Other notebooks on this dandiset can import it.
