# Huang, Hess, Bajpai, Li, Hobson, Xu, Barton & Lu (2025) from dandiset 001349

Tests the findings of [Huang et al. (2025)](https://doi.org/10.1016/j.isci.2025.112104) on
[DANDI:001349](https://dandiarchive.org/dandiset/001349/0.250604.1510), which holds two-photon
imaging of L2/3 and L4 of mouse primary somatosensory cortex from P11 to P21, and of DREADD mice at
P15 before and after CNO: Suite2p ROIs with their fluorescence, dF/F, Z-score and detected events.

| Claim | Outcome |
|---|---|
| The repository's per-field tables (quiescent windows) can be linked to the files | Partially reproduced (88% and 58% of rows) |
| Event and synchrony frequency fall from P11 to P21 | Reproduced |
| Pearson correlation falls in females, not males; L2/3 above L4 at P11 | Reproduced |
| Five claims on mutual information | Blocked: methods underspecified |
| Subnetworks present at P11, similar number at P21 | Reproduced (assumed) |
| Silhouette value rises from P11 to P21 | Reproduced |
| tCC higher within than between subnetworks | Reproduced |
| Within-subnetwork tCC rises in L2/3 | Partially reproduced (assumed) |
| Subnetwork number unrelated to neuron number and window length: two claims | Reproduced (assumed) |
| Single-cluster neurons fall from P11 to P21 | Partially reproduced (assumed) |
| Non-cluster neurons rise | Reproduced (assumed) |
| Multiple-cluster neurons unchanged | Reproduced |
| Subnetwork size unchanged | Reproduced (assumed) |
| Centroids closer at P21 | Reproduced |
| Trajectories: synchrony (Figure 4B) and Pearson correlation (Figure S4A) | Reproduced |
| Trajectory of the silhouette value (Figure 4D) | Partially reproduced |
| Trajectories: event frequency (Figure 4A) and age of the tCC maximum (Figure 4E) | Not reproduced |
| More subnetworks at P15; tCC lower in L4 at P15; neuron configuration; distances (Figures 4C, 4E, 4F to 4H, S4C to S4E): four claims | Not reproduced (assumed) |
| CNO lowers event and synchrony frequency, raises silhouette and female tCC: three claims | Reproduced |
| CNO leaves the number of subnetworks unchanged | Reproduced (assumed) |
| CNO leaves correlation unchanged | Not reproduced |
| CNO shifts the neuron configuration | Not reproduced (assumed); 9 of 20 k-means seeds give partially reproduced |
| CNO leaves topography unchanged | Reproduced (assumed), but undetermined: 11 of 20 k-means seeds reproduce the claim, and the other 9, the first seed among them, find a change that rests on two male mice |
| About 25% of events clustered (Figure S7A) | Not reproduced |
| Clustering methods compared (Figures S7, S8): four claims | 1 reproduced, 2 partially, 1 not reproduced |
| Figure S5 cell-type counts | Blocked (not public) |
| Figure S9 histology, from the code repository | 1 reproduced, 1 partially |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The dandiset holds no behavioural data, so the quiescent windows in which the paper measures
everything come from the paper's code repository
([EdnaHuang/SubnetworkAssembley2024](https://github.com/EdnaHuang/SubnetworkAssembley2024), commit
28e1b6d). The Methods and the code differ on the synchrony threshold, the number of k-means runs and
the participation test. The paper's own tables match the code's participation test, are closer to the code's
synchrony threshold than to the Methods' without matching it, and do not decide the number of runs, for which
the Methods' 100 are used. The 14 outcomes marked "assumed" depend on the participation test or the number of
runs. The claims file names the Methods' version of all three as its main reading, and under it 13 of the 14
would be different:

| Claim | Recorded | Claims file's main reading |
|---|---|---|
| Similar number of subnetworks (Figure 2E) | reproduced | partially |
| tCC rises in L2/3 (2F) | partially | not reproduced |
| Neuron number (S3D), window length (S3E) | reproduced | not reproduced |
| Single-cluster neurons fall (3A) | partially | reproduced |
| Non-cluster neurons rise (3B) | reproduced | not reproduced |
| Subnetwork size unchanged (3E, 3F) | reproduced | not reproduced |
| More subnetworks at P15 (4C), tCC lower in L4 at P15 (4E) | not reproduced | reproduced |
| Distance trajectories (S4C to S4E) | not reproduced | partially |
| CNO, number of subnetworks (S6B) | reproduced | not reproduced |
| CNO, neuron configuration (5F to 5H) | not reproduced | partially |
| CNO, topography (S6D to S6F) | reproduced | not reproduced |

Four claims are also met by event rasters with no structure, so meeting their criteria does not show structure
beyond the event rates: subnetworks at P11 (2E), tCC higher within than between subnetworks (S3C), and a silhouette
value that rises with age (2D) and after CNO (5E). The attempt record, with
the reasons and the differences from the paper's method, is
[`attempts/huang-2025-01.yaml`](../../attempts/huang-2025-01.yaml).

- `reproduce_huang_2025.ipynb`: the imaging analysis, about 25 to 35 minutes on four processes.
- `clustering_methods.ipynb`: the six clustering methods of Figures S7 and S8, about 40 to 55 minutes.
- `kmeans_seeds.ipynb`, `kmeans_seeds_dreadd.ipynb`: the claims whose outcome changes, or nearly changes, with the
  k-means seed, for 10 and 20 seeds (about 45 to 60 and 12 to 15 minutes).
- `histology_figs9.ipynb`: the Figure S9 histology, from the repository's spreadsheet (seconds).
- `subnet.py`: loading, the link to the repository's tables and the paper's measures (events, synchrony,
  correlation, MI, subnetworks, tCC, distances). Other notebooks on this dandiset can import it.
- `clusters.py`: similarity matrices and event clustering (k-means, Louvain consensus, DBSCAN).
- `lmm.py`: the paper's mixed-model tests (Kenward-Roger model selection, case bootstrap).
