# Trepka, Zhu, Xia, Chen & Moore (2022) from DRYAD:x3ffbg7p2

Tests the findings of [Trepka et al. (2022)](https://doi.org/10.7554/eLife.79322) on
[their Dryad dataset](https://doi.org/10.5061/dryad.x3ffbg7p2) (version 205977): spike trains from five Neuropixels
recordings in single columns of macaque V1 under drifting gratings.

| Claim | Outcome |
|---|---|
| 802 neurons and 68,579 pairs in five sessions | Reproduced |
| 236 simple and 566 complex neurons | Reproduced |
| 10,246 pairs have a significant CCG | Reproduced |
| Significant troughs are far rarer than peaks | Reproduced |
| Peak lag grows with vertical distance (Figure 2b) | Reproduced |
| Peak efficacy decays with vertical distance (Figure 2c) | Reproduced |
| Both hold in every session, and within and between layers | Reproduced (two claims) |
| Distance matching is close | Reproduced |
| The silhouette peaks at 3 to 4 clusters (Figure 4a) | Reproduced |
| Four classes of CCG (Figure 4c) | Partially reproduced |
| Sizes of the classes | Not reproduced |
| Synchronous classes have higher peak efficacies | Reproduced |
| Asynchronous pairs are farther apart than synchronous, and broad than sharp (Figure 5a) | Reproduced (two claims) |
| Classes differ across layer pairings | Reproduced |
| Share of each class within a layer (Figure 5c) | Not reproduced |
| Being in the same layer predicts the class at a given distance (Table 1) | Not reproduced |
| Distance predicts the class (Table 1) | Reproduced |
| Most significant pairs join two complex cells | Reproduced |
| Simple cells lead complex cells (Figure 5d) | Partially reproduced |
| Sharp synchrony dominates within input layers (Figure 6b) | Partially reproduced |
| No class dominates between 4c-alpha and 4c-beta (Figure 6c) | Reproduced |
| Distances of input-layer pairs | Reproduced |
| Layer 6 leads layer 4c (Figure 6d) | Reproduced |
| Forward interactions into layer 2/3 (Figure 7b) | Partially reproduced |
| Both synchronous classes are common within layer 2/3 (Figure 7c) | Reproduced |
| Most asynchronous CCGs are narrow | Reproduced |
| Findings on orientation tuning (Figure 3, Figure 5b, regressions; 13 claims) | Blocked: metadata insufficient |
| Contacts per neuron; double-counted spikes | Blocked: data missing (two claims) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the
paper's method.

The seven outcomes that fall short rest on two random steps: the t-SNE behind the clusters, here a substitute for MATLAB's, and the
direction in which each pair is read. Under other seeds each of these claims is reproduced, and with the clusters the authors stored
in their repository all of them are. They are not evidence against the paper. With the clusters of the
claims' own seed held fixed, three outcomes turn on the direction draw: 144 of 200 other draws reproduce the layer effect of Table 1 and 183
reproduce Figure 7b, and 136 make the distance effect of Table 1 only partly reproduced. The clusters matter for Table 1 too: with those of one
other seed all 200 draws reproduce both effects, and with those of another 64 and 9 do. The CCGs themselves equal the authors' stored ones for every pair.

The trials have no stimulus labels, so no claim on orientation tuning can be tested. The notebook shows what those claims
would give with the tuning the authors stored; it decides nothing.

Checks made: the file digests; counts of units, trials and samples; whole-number spike counts; the response after the stated
onset; repeated units or trials; the layer codes against the borders in the paper's code; the firing rates against the stated minimum.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/trepka-2022-01.yaml`](../../attempts/trepka-2022-01.yaml).

- `reproduce_trepka_2022.ipynb`: the analysis. It takes about 20 minutes, most of it six t-SNE runs. It reads the
  dataset's files where the registry places them after downloading them from Dryad, and downloads 432 MB from the paper's repository for
  the comparison at the end.
- `v1ccg.py`: loading, jitter-corrected CCGs of all pairs, significance, clustering and the measures of the claims.
