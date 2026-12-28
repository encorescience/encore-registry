# Chen, He et al. (2026) from DANDI 001933

Tests the findings of [Chen, He et al. (2026)](https://doi.org/10.1038/s41467-026-75194-3), on how the
Parkinson's disease mutation LRRK2 G2019S affects dopamine release sites. The fiber photometry of
Figure 6 and Supplementary Figures 7 and 8 comes from
[DANDI:001933, version 0.261203.1325](https://dandiarchive.org/dandiset/001933/0.261203.1325). The claims
of Figures 1 to 5 use the paper's other deposits: Zenodo
[10.5281/zenodo.19930567](https://doi.org/10.5281/zenodo.19930567), PRIDE PXD065006 and PXD065125, and
BioImage Archive S-BIAD2070, 2071, 2072 and 2074.

| Claim | Outcome |
|---|---|
| The dandiset holds the recordings behind the figures | Not reproduced: the Anxa1 traces match, the Calb1 ones do not |
| Evoked release reduced in Anxa1 mice, 0.5 mW (Fig 6E) | Reproduced |
| In 7 of 8 mice (Fig 6E) | Reproduced |
| At all four powers (Supp Fig 7C) | Reproduced |
| Spontaneous transients smaller in Anxa1 mice (Fig 6F) | Reproduced |
| In 6 of 8 mice (Fig 6F) | Partially reproduced: 5 of 8, or the paper's 6 with the integral divided by duration |
| Spontaneous transients not reduced in Calb1 mice (Supp Fig 8C) | Reproduced, only just (p = 0.051). The G2019S mean is the lower one, in the published values the higher one. Not with the code's exclusion window as written (p = 1.8e-5) or with the integral divided by duration |
| Evoked release reduced in Calb1 mice (Supp Fig 8E) | Reproduced |
| In only 2 of 7 mice (Supp Fig 8E) | Partially reproduced: 4 of 7 over the light-on period; the code's window gives the paper's 2 under one reading |
| Effect much larger for Anxa1 than Calb1 (Cohen's d) | Not reproduced: 2.05 and 1.40, paper 2.05 and 0.76 |
| LRRK2 enriched in Aldh1a1+ neurons (Fig 1D) | Reproduced |
| MLi-2 changes 289 phosphopeptides, including RAB3 T86 (Fig 2B) | Partially reproduced, assuming median normalisation: 282 altered, RAB3 in the opposite direction |
| Phosphorylated RAB3A and RAB3C raised in G2019S (Fig 2E, 2G) | Reproduced |
| RIM1/2 prefer RAB3A, RILPL1/2 prefer p-RAB3A (Fig 3D) | Partially reproduced: 3 of 4; RILPL2 is found only with p-RAB3A, so the paired test cannot be run |
| Fewer, larger bassoon sites in synaptosomes (Fig 4D, 4E) | Partially reproduced: in the deposited values, not in the images |
| RIM1 reduced in synaptosomes only (Fig 4I to 4L) | Reproduced |
| Bassoon clusters in vulnerable axons (Fig 5D to 5H) | Partially reproduced: 5 of 6 parts |
| No loss of TH+ axons (Fig 5J) | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Points that matter for reuse:

- The published Calb1 traces (Supplementary Figure 8) are not in the dandiset's files and do not follow the raw
  signal of the trains they are matched to, so they probably come from other recordings. The published values give
  the paper's statistics, so the Calb1 differences do not point to the paper's arithmetic. For Cohen's d they come
  mainly from the signals. For the number of mice with a reduction the integration window contributes as well.
- Version 0.260825.1457 had wrong power labels for mice 3742 and 4885. The version used here has them
  corrected, but the paper's figures still show those two mice at other powers than stated.
- The published spontaneous "integrals" are integrals divided by the transient's duration, which neither the
  Methods nor the paper's code describes.
- The published phosphopeptide volcano plot fits the deposited abundances, median normalised, with the
  opposite sign. The paper's Supplementary Data 1 has the same conflict between its column names and its
  volcano sheet. The Methods state no normalisation. Without it about 1700 peptides are altered, not 289.

Checks made on the data (in the notebook's data check): subjects, genotypes and fiber locations; units,
gaps and sampling of the dF/F; its times against the camera triggers; train times and powers against the
raw LED trigger; the shared clock, from the raw 470 nm signal and from the responses to strong and weak
trains; and recordings deposited twice (none).

- `reproduce_chen_2026.ipynb`: the analysis. It downloads 1.1 GB of images for Figure 4.
- `lrrk2.py`: data access, measures and tests, with the source of each parameter.
- `fiji.py`: the synaptosome image analysis of Figure 4, ported from ImageJ's source.

The attempt record is [`attempts/chen-2026-03.yaml`](../../attempts/chen-2026-03.yaml).
