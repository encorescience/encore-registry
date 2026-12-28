# Cano-Astorga et al. (2023) from EBRAINS B3V0-4D8

Tests the findings of [Cano-Astorga, Plaza-Alonso, DeFelipe and Alonso-Nanclares
(2023)](https://doi.org/10.1093/cercor/bhad232) on
[EBRAINS:B3V0-4D8](https://doi.org/10.25493/B3V0-4D8), version v1, which holds the synapses segmented in
27 FIB/SEM stacks of layer III of the human anterior cingulate cortex (BA24) and the ventral and dorsal
temporopolar cortex (vBA38, dBA38), from three autopsy cases.

| Claim | Outcome | Values here (paper) |
|---|---|---|
| `synapse-counts` | Reproduced | 1,519, 1,631 and 2,425 synapses (paper 1,430, 1,629 and 2,424) |
| `fig2c-neuropil-main-component` | Blocked (data missing) | no semithin sections or point counts |
| `fig2c-ba24-more-cell-bodies` | Blocked (data missing) | no semithin sections or point counts |
| `table1-density-values` | Reproduced | 0.522, 0.569 and 0.801 per um3 (0.54, 0.58 and 0.84) |
| `fig6-dba38-highest-density` | Partially reproduced | dBA38 highest; p = 0.042, 0.070 and 0.047 |
| `ba24-ba21-vba38-similar-density` | Reproduced | adjusted p = 0.91 for each pair |
| `as-ss-proportion` | Partially reproduced | p = 0.34; SS in BA24 6.06% (6.79) |
| `suppfig2-random-distribution` | Reproduced (assumption, seed-sensitive) | 19 of 27 stacks fit (21) with all synapses, 17 with those of the frame; 14 to 19 over seeds, 8 to 27 over all choices |
| `table1-nearest-neighbour-distance` | Reproduced | 785.8, 763.2 and 686.4 nm (785, 763 and 686) |
| `suppfig3-as-larger-than-ss` | Partially reproduced | AS larger; BA24 mean 107,595 nm2 (111,133) |
| `sas-lognormal` | Partially reproduced (assumption) | parameters in range; log-normal best in 3 of 6 sets |
| `table1-dba38-smallest-as` | Partially reproduced (no BA21) | p = 3e-63 and 3e-48 |
| `table1-vba38-as-smaller-than-ba24` | Not reproduced | 103,547 against 107,595 nm2, p = 0.12 |
| `ks-smaller-as-in-dba38` | Partially reproduced (no BA21) | p = 7e-36 and 2e-50 |
| `ks-smaller-as-in-vba38-than-ba24` | Reproduced | p = 0.0027 (0.0004) |
| `supptable3-as-mostly-macular` | Reproduced | 81.1, 82.1 and 84.2% (81.2, 82.2 and 84.1) |
| `supptable3-ss-mostly-macular` | Reproduced | 84.6, 90.6 and 91.7% (85.3, 90.6 and 91.7) |
| `fig5d-ba21-more-complex-shapes` | Reproduced | 18.9, 17.9 and 15.8% against 23.0% printed, p = 6e-6 |
| `supptable4-macular-as-smaller` | Partially reproduced | smallest everywhere; BA24 mean 83,461 nm2 (86,071) |
| `suppfig4-small-as-more-often-macular` | Reproduced | p below 1e-6 |
| `fig8-target-distribution` | Reproduced | AS on heads 69.3, 73.4 and 71.4% (68.5, 73.4 and 71.3) |
| `fig8-as-targets-similar` | Reproduced | p = 0.23 |
| `fig9-spines-single-as` | Reproduced | 94.2, 96.0 and 95.7% (93 to 96) |
| `fig9-ba24-more-multi-as-spines` | Partially reproduced | 2.77% against 1.84 and 2.29%, p of 0.16 or more |
| `suppfig5-large-as-on-spines` | Reproduced | p of 0.0016 or less |
| `supptable6-as-on-spines-larger` | Partially reproduced | named pairs hold; BA24 mean 120,963 nm2 (126,632) |
| `density-varies-most-in-dba38` | Reproduced | range 0.274 against 0.146, 0.099 and 0.070 per um3 |
| `macular-share-by-case` | Reproduced | 84.4% against 82.4 and 80.9% |
| `spine-head-share-by-case` | Partially reproduced (no BA21) | BA24 range 3.6 points |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper's fourth region, BA21, is not in the dataset. Four of its seven stacks are in
[EBRAINS:5F04-N97](https://doi.org/10.25493/5F04-N97), with positions, types and segmented volumes but no
SAS area, counting frame, shape or target. They are used for distances and spatial distribution. Where a claim's criterion allows it, the values printed in the
paper stand in for BA21.

Five outcomes depend on one stack, BA24 AB2 S2, where the dataset has more synapses in the counting frame than
the paper counts. They are `as-ss-proportion`, `suppfig3-as-larger-than-ss`, `supptable4-macular-as-smaller`,
`supptable6-as-on-spines-larger` and `table1-vba38-as-smaller-than-ba24`. Each would meet its criterion with that
stack counted in its box-shaped frame, which is not shown to be what the paper did.

Checks that passed:

- Centroids computed from the voxels of the segmentation archives equal the deposited ones (3,943
  synapses).
- SAS areas in the archives equal those in the tables for 5,937 of 5,938 synapses.
- Synaptic density in the box-shaped counting frame agrees with that in the adaptive frame, stack by stack
  (r = 0.98).
- No stack is deposited twice.
- Over the frame volumes the paper prints, the counts give its density within 0.01 per um3 in all nine cases.
- Nearest-neighbour distances per case are within 2 nm of the printed ones in the nine cases.
- The counts of vBA38 and dBA38 differ from the paper's by two and one synapses.

The attempt record, with the reasons, the differences from the paper's method and the problems found in the
dataset, is [`attempts/cano-astorga-2023-01.yaml`](../../attempts/cano-astorga-2023-01.yaml).

- `reproduce_cano_astorga_2023.ipynb`: the analysis. It takes about 20 minutes, most of it the envelopes of the
  spatial functions.
- `synapses.py`: streams the spreadsheets and EspINA archives into tables, and holds the tests and spatial
  functions. Other notebooks on this dataset can import it.
