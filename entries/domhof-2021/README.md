# Domhof, Jung, Eickhoff & Popovych (2021) from EBRAINS:3PMM-FPW and EBRAINS:F9DP-WCQ

Tests the findings of [Domhof et al. (2021)](https://doi.org/10.1162/netn_a_00202) on
[EBRAINS:3PMM-FPW v1.2](https://doi.org/10.25493/3PMM-FPW), the structural and functional
connectomes of 200 HCP subjects for 19 cortical parcellations (plus Julich-Brain, not used), and
[EBRAINS:F9DP-WCQ v1.0](https://doi.org/10.25493/F9DP-WCQ), their parcel BOLD time series. The 19
parcellation files of 3PMM-FPW v1.2 are the same files as in v1.0 (doi:10.25493/81EV-ZVT), the
version the paper cites.

| Claim | Outcome |
|---|---|
| Both datasets hold the 19 parcellations with the parcel counts of Table 1 | Reproduced |
| The gamma distribution fits degree and closeness distributions better than the normal | Reproduced |
| SC degree shape ranges from 1.1 (atlas 16) to 8.1 (atlas 6) | Reproduced (1.065 and 8.070) |
| Shape and scale move in opposite directions, SC degree and PL closeness | Reproduced |
| SC modularity rises and SC clustering falls with the number of parcels | Reproduced |
| PL efficiency and path length are opposed; no simple granularity dependence | Reproduced |
| FC degree scale, modularity and clustering depend on granularity, path length does not | Reproduced |
| FC degree shape is largest for Craddock 38 and Schaefer 100 | Reproduced |
| A linear granularity model never explains more than the inverse one | Not reproduced |
| Granularity residuals vary less for modularity and clustering | Not reproduced |
| Between-parcellation correlations are highest for PL integration and FC measures | Reproduced |
| Craddock 38 stands out with lower FC correlations | Reproduced |
| 1/N correlates with modularity, clustering, FC degree scale and rho SC,FC | Reproduced |
| PC1 and PC2 explain 48% and 35% of the group-level variance | Reproduced (47.98% and 35.64%) |
| The 15 claims on the two models' fits and simulated FC | Blocked: too large |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

No simulated output is deposited, and rerunning the paper's grid searches is estimated at well over
100,000 CPU hours (the exact figure follows the timing of a numpy loop and varies between runs), so every claim on the models is blocked. The attempt record, with the reasons and
the differences from the paper's method, is
[`attempts/domhof-2021-01.yaml`](../../attempts/domhof-2021-01.yaml).

Checks made: the file listings and the identity of the cited and pinned versions; matrix sizes,
symmetry, integer streamline counts, PL nonzero exactly where SC is, FC range and diagonal, and
duplicate matrices or BOLD files, for every parcellation and subject; that subject folders mark the
same subject across parcellations (per-subject totals correlate) and across the two datasets (FC
recomputed from BOLD equals the deposited FC to 5e-9); four BOLD sessions of 1200 volumes for every
subject; the helper's graph measures against the NetworkX calls of the paper's code, and its
modularity against the paper's own `modified_louvain`, run unchanged. Two readings of the code's
methods that a verifier raised (FC modularity on the original FC, NetworkX closeness) are run as
sensitivity analyses and change no outcome.

- `reproduce_domhof_2021.ipynb`: the graph measures of every subject and parcellation and the
  claims on them. It takes about 13 minutes, most of it the modularity of 19,000 matrices.
- `bold_check_domhof_2021.ipynb`: the BOLD dataset, the link claim and the FC recomputed from BOLD.
  It takes about 17 minutes, most of it streaming 11 GB of BOLD series.
- `connectomes.py`: loading from the EBRAINS data proxy and the paper's graph measures (gamma fits,
  closeness, efficiency, path length, weighted clustering and the code's deterministic signed
  Louvain modularity). Other notebooks on these datasets can import it.
