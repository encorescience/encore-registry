# Vered et al. (2026) from OpenNeuro ds007526

Tests the findings of [Vered et al. (2026)](https://doi.org/10.1002/mds.70348) on
[OPENNEURO:ds007526](https://doi.org/10.18112/openneuro.ds007526.v1.0.2), version 1.0.2: raw EEG of 116 patients with
Parkinson's disease and 28 controls, at rest and walking. The paper clusters the patients on spectral, aperiodic and
complexity features and compares the clusters.

| Claim | Outcome | Notebook |
|---|---|---|
| PD older than controls (`table1-pd-older`) | Reproduced | main |
| PD worse on MoCA, CTT1 and CTT2 (`table1-pd-lower-cognition`) | Partially reproduced | main |
| PD walk more slowly (`table1-pd-slower-gait`) | Blocked: data missing |  |
| PD have higher MDS-UPDRS scores (`table1-pd-higher-updrs`) | Reproduced | main |
| UMAP scores better than PCA or no reduction, for all three algorithms (`umap-best-reduction`) | Reproduced | main |
| K-Means: three clusters best, sizes 41, 40, 35 (`kmeans-three-clusters`) | Not reproduced | main |
| GMM: three clusters best, sizes 47, 36, 33 (`gmm-three-clusters`) | Partially reproduced, not firm (see below) | main |
| DBSCAN: two clusters of 83 and 26, seven noise (`dbscan-two-clusters`) | Not reproduced | main |
| K-Means has the best validity indices (`table-s5-kmeans-best-validity`) | Partially reproduced | robustness |
| K-Means most stable, then DBSCAN, then GMM (`kmeans-most-stable`) | Not reproduced | robustness |
| K-Means and GMM agree most (`model-agreement`) | Partially reproduced | robustness |
| K-Means clusters alike in age and sex (`clusters-same-age-sex`) | Reproduced | main |
| Clusters alike in duration, onset and LEDD (`clusters-same-disease-characteristics`) | Reproduced | main |
| Clusters alike in motor severity (`clusters-same-motor-severity`) | Reproduced | main |
| Clusters alike in gait speed (`clusters-same-gait-speed`) | Blocked: data missing |  |
| MoCA differs between clusters (`clusters-differ-moca`) | Not reproduced | main |
| CTT1 differs between clusters (`clusters-differ-ctt1`) | Blocked: data missing |  |
| CTT2 differs between clusters (`clusters-differ-ctt2`) | Reproduced | main |
| Serial-7 count differs between clusters (`clusters-differ-serial7`) | Blocked: data missing |  |
| PD-2 best on all four cognitive measures (`pd2-best-cognition`) | Blocked: data missing |  |
| PD-0 and PD-1 alike in cognition, distinct in EEG (`pd0-pd1-same-cognition-distinct-eeg`) | Blocked: data missing |  |
| Genetic composition differs between clusters (`genetic-composition-differs`) | Blocked: data missing |  |
| LRRK2 carriers most frequent in PD-2 (`lrrk2-highest-in-pd2`) | Blocked: data missing |  |
| GBA1 carriers equally frequent (`gba1-comparable`) | Blocked: data missing |  |
| Relative power differs in all bands and conditions (`relative-power-differs`) | Reproduced | main |
| PD-1 at rest: high theta, low alpha and beta (`fig2a-pd1-slowing`) | Partially reproduced | main |
| PD-2 at rest: low theta, high alpha (`fig2a-pd2-alpha`) | Reproduced | main |
| PD-0 at rest: low theta and alpha, high beta and gamma (`fig2a-pd0-beta-gamma`) | Partially reproduced | main |
| Walking: relative beta above controls in PD-0 and PD-2, below in PD-1 (`fig2b-walking-relative-beta`) | Reproduced | main |
| Walking: no difference in absolute power (`fig2b-walking-absolute-same`) | Reproduced, not robust (see below) | main |
| Differences between clusters are global shifts in power (`fig3-power-shifts-global`) | Partially reproduced | main |
| The aperiodic exponent differs between clusters (`exponent-differs`) | Partially reproduced | main |
| Exponent below controls in PD-0 only (`exponent-pd0-below-hc`) | Reproduced | main |
| LZC and PermEn differ between clusters (`complexity-differs`) | Reproduced | main |
| Complexity lowest in PD-1, highest in PD-0 (`complexity-order`) | Reproduced | main |
| Differences in complexity smaller during walking (`complexity-effect-smaller-walking`) | Reproduced | main |
| Differences in exponent and complexity are global (`figs7-aperiodic-complexity-global`) | Reproduced | main |
| Features at rest matter more than walking features (`importance-higher-sitting`) | Partially reproduced | robustness |
| Permuting either condition changes assignments equally (`importance-stability-similar`) | Partially reproduced | robustness |
| At rest theta, alpha and beta matter most, exponent least (`importance-order-sitting`) | Partially reproduced | robustness |
| Walking: beta matters most, then theta and alpha (`importance-order-walking`) | Partially reproduced | robustness |
| Importance even across regions (`importance-same-across-regions`) | Reproduced | robustness |
| GMM clusters repeat the clinical picture (`gmm-clinical-profile`) | Blocked: data missing |  |
| Clinical profile of the DBSCAN clusters (`dbscan-clinical-profile`) | Not reproduced | main |
| GMM clusters: same order of exponent and LZC (`gmm-neurophysiology`) | Reproduced | main |
| DBSCAN: PD-1 steeper and less complex (`dbscan-neurophysiology`) | Not reproduced | main |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The features computed here agree closely with the feature table in the paper's repository. The clusters depend on the random
state and on the UMAP embedding, whose version the paper does not state (0.5.7 is assumed). DBSCAN gives two clusters on the
embedding stored in the authors' model file and one in every fit to all patients with the final settings. While preparing
(not run in the notebooks), UMAP 0.6.1 gave clusters like the paper's, though the authors' model files do not fit that
version, so the DBSCAN failures may belong to the assumed version and not to the paper.

Some outcomes are not firm. The absence of a difference in absolute power during walking rests on three extreme recordings.
The choice of three GMM components rests on one search and changes with the seed. The scores of the GMM and DBSCAN searches
also depend on the processor, even with the same seeds, so a new run can print other values than those in the attempt record.
On one kind of processor three components also win when the two chosen candidates are fitted again; on another, two
components win three times in four. The permutation importance is mostly the cost of projecting changed data through UMAP,
which is there with nothing permuted.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/vered-2026-01.yaml`](../../attempts/vered-2026-01.yaml).

Checks made on the data: counts of participants and recordings, sampling rate against the mains peak, duplicate
recordings, ranges and missing values of the clinical columns, and every recording's features against the paper's table.

- `reproduce_vered_2026.ipynb`: from the raw EEG to the clusters and their clinical and EEG profiles.
- `robustness_vered_2026.ipynb`: validity, stability, agreement and feature importance.
- `pdeeg.py`: loading, preprocessing and features. Other notebooks on this dataset can import it.
- `subtypes.py`: the feature matrix, the models, the tests and the criteria of the claims.

Each notebook streams all recordings and takes about an hour on four cores.
