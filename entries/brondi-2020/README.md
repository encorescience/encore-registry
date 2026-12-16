# Brondi, Moroni, Vecchia, Molano-Mazón, Panzeri & Fellin (2020) on EBRAINS 74DX-JVC

Tests the findings of [Brondi et al. (2020)](https://doi.org/10.1016/j.celrep.2020.01.105) that can
be tested on the EBRAINS dataset [74DX-JVC](https://doi.org/10.25493/74DX-JVC), version v1, which
holds 289 smart line scan (SLS) acquisition folders (288 readable, one a stub) from 22 anesthetized
and 4 awake mice, the reference
segmentation of each trajectory, the air puff TTL of 44 acquisitions, and one raster example. The
raster series that the paper compares with SLS, the juxtasomal recordings, the slice trajectories,
the galvanometer, pollen and grid tests and the histology are not in it, so 28 of the 37 claims are
blocked.

| Claim | Outcome |
|---|---|
| SLS acquisition rate falls as the surround grows (Figure S6C; S6A and S6B not testable) | Partially reproduced |
| Low-expressing FOVs have fewer cells, more pixels per cell and a higher rate (Figure S6D) | Not reproduced (assumed) |
| AR(2)-PC1 correlation below 0.3 flags 5 of 26 awake and 0 of 22 anesthetized SLS (Figure 3B) | Not reproduced |
| Pixel reassignment, 10 +/- 8 pixels per ROI, improves SNR (Figure 3D and 3E) | Partially reproduced |
| Variance explained by PC1 of SLS pixels, global and local neuropil, and the ROI raster (Methods) | Reproduced |
| PC1 of local neuropil and of ROIs correlate with global neuropil at every surround (Figure 4C and 4D) | Reproduced (assumed) |
| Each neuropil strategy lowers pairwise ROI correlation (Figure 4F) | Reproduced |
| Reassigned pixels track the Y motion of the reference patch (Figure 3F right) | Not reproduced (assumed) |
| X motion: reassigned pixels not significantly better than random (Figure 3F left) | Blocked: not runnable (the registration does not recover X shifts at the data's noise, so a claim of absence cannot be judged) |
| Figures 2, 3A, 5, 6, 7, S1, S2, S4, S5, S7, S8, S9, the Introduction's gains, SVM decoding, photodamage (28 claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper does not say which acquisitions each figure used, and the dataset holds more mice (26)
and acquisitions than the paper reports, so every qualifying acquisition is analysed and the
results are given by mouse and surround. The attempt record, with the reasons and the differences
from the paper's method, is [`attempts/brondi-2020-01.yaml`](../../attempts/brondi-2020-01.yaml).

- `survey_and_rates.ipynb`: the survey of the files (every .xml, segmentation and .abf file), the
  checks of the metadata against the values, and the claims on acquisition rate (Figure S6). About
  ten minutes.
- `sls_pixel_analysis.ipynb`: streams every SLS acquisition once (about 43 GB) and tests the claims
  of Figures 3B, 3D-F and 4 and the PC1 variances. About 58 minutes, most of it streaming.
- `sls.py`: reading the files from the EBRAINS data proxy, the pixel classes of the Methods, PCA,
  the AR(2) artifact scan, the neuropil strategies, pixel reassignment, and the reference patch and
  its rigid registration (a reimplementation of NoRMCorre's rigid step, checked with known shifts
  on each patch).

Checks made: the file list against `data_summary.csv`; every .xml (line period, pixels, files,
dwell, pixel size, bit depth); the files each .xml lists against the dataset; duplicates by
checksum (none); the segmentation fields against each other (ROI pixel counts against the cell
masks) and against the trajectories (ROI pixels on the surround-0 trajectories); the surround of
`data_summary.csv` against the pixels in the surround band; the time stamps of the .xml; the
reference patch against the `reference box` column; the channels of every .abf file (none is
labelled as a juxtasomal recording; I_MTest 2 of one file spans -10 to 7.44 mV at 0.44 events per
second, which does not by itself exclude one); the contents of `movie_doc`; the line rates of
acquisitions that share a folder and a surround label (5 of them run at another label's rate).
