# van Beest, Mukherjee, Kirchberger et al. (2021) from EBRAINS dataset VKV1-X9C

Tests the findings of [van Beest et al. (2021)](https://doi.org/10.1038/s41467-021-24311-5), "Mouse
visual cortex contains a region of enhanced spatial resolution" (preprint: "A Fovea-Like
Representation of Space in Mouse Visual Cortex", doi:10.2139/ssrn.3441090), on EBRAINS dataset
[10.25493/VKV1-X9C](https://doi.org/10.25493/VKV1-X9C), version v1, the only published version.
The dataset holds derived data and figure code for Figures 1 to 6: binned wide-field summaries of
11 mice with one session's raw responses, multi-unit RF fits of 91 laminar penetrations, the RFs
of V1 cells and raw-image RF maps of three two-photon mice, and RFs in five higher areas.

| Claim | Outcome |
|---|---|
| Wide-field pRF model fits well (one session refitted) | Reproduced |
| pRF sizes about 40 to over 100 deg (one session) | Reproduced |
| Smallest pRFs at azimuth 0, elevation 20 (deposited bins) | Reproduced |
| pRF size linear in r-eccentricity, slope 0.78, r2 > 0.9 | Partially reproduced |
| CMF highest near the vertical meridian, not at 20 deg elevation | Reproduced |
| Multi-unit RF size rises weakly with r-eccentricity (slope 0.038) | Reproduced |
| Multi-unit RF size stays below 30 deg | Reproduced |
| Slopes significant in each layer and not different | Reproduced |
| Single-cell RF size flat against position | Reproduced |
| V1 CMF from two-photon cells | Partially reproduced |
| RF scatter grows with r-eccentricity | Reproduced |
| Scatter does not differ between binocular and monocular V1 | Reproduced |
| Cell-based pRF slope about 0.25 at 400 um | Reproduced |
| Cell number per window not related to r-eccentricity | Not reproduced |
| Raw-image pRF slope approaches the wide-field one | Reproduced |
| Raw-image intercept matches wide-field minimum only at large windows | Partially reproduced |
| Neuropil scatter rises more steeply than cell scatter | Reproduced |
| RF size grows with r-eccentricity in LM and AL only | Reproduced |
| Small-pRF region, minimum fit location, higher-area and binocularity models, rotated sessions (five claims) | Blocked: data missing |
| Behavioural acuity and eye tracking, Figures 7 and 8 (seven claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The layer claim was amended after a reader answered this attempt's question: it now uses the
sites of the deposited Fig. 2d code (r2 > 0.3), which give the paper's counts, slopes and ANCOVA
exactly, and it is reproduced; with the Methods' r2 > 0.33 it would not be. The record, with the reasons and the differences from the paper's
method, is [`attempts/beest-2019-01.yaml`](../../attempts/beest-2019-01.yaml).

Checks made against the data: file list and contents; counts of mice, hemispheres, penetrations,
sites, cells and windows against the paper; units and ranges of every variable used; the order of
the per-hemisphere regressions against the pixel counts of the bins; the cell positions in mm
against the pixel positions at 764 pixels per mm; the raw-image and cell files naming the same
mice and dates; the example hemisphere's regression recomputed from its pixels; duplicate
penetrations (none); the dataset's descriptor (PDF) and the deposited code lines the analysis
cites, printed in the notebook; the field-sign patches behind the V1 stand-in of the example
session, and which deposited mouse that unnamed session most resembles. No file holds time
series, so no clock could be checked.

- `reproduce_beest_2019.ipynb`: the analysis, 16 to 27 minutes (27 in the last run); the wide-field
  refit takes 2 to 4 of them and 3.5 GB of memory, and the fig4e variants 5 to 9.
- `focea.py`: streaming the files, r-eccentricity, the electrophysiology site selection, the
  equation 13 fit and scatter measures, the cell and raw-image window pRFs, and the pRF fit of the
  example session. Other notebooks on this dataset can import it.
