# Rauscher et al. (2026) from dandiset 001543

Tests the findings of [Rauscher, Doran, Herrema, Chai, Bloniasz et al. (2026)](https://doi.org/10.1038/s41593-026-02239-7)
on [DANDI:001543](https://dandiarchive.org/dandiset/001543/0.260130.1715), which holds the mesoscopic imaging
of Ca2+ (jRGECO1a), GRAB-NE or GRAB-ACh, HbO and HbR in 16 Thy1-jRGECO1a mice (164 resting-state runs), the
GRAB-NE-mutant controls and the noradrenergic receptor blocker experiment. The 2-photon data of Extended Data
Fig. 4 are not in it.

| Claim | Outcome |
|---|---|
| 16 mice, 164 runs, 114 NE and 50 ACh | Reproduced |
| Global IRF performance 0.32 | Not reproduced |
| SSp IRF trade-off, 0.29 | Not reproduced |
| Variant IRF modest improvement, 0.39 | Partially reproduced |
| Windowed performance falls with NE in MOs | Reproduced (on 27 runs) |
| Strongest in anterior cortex, weaker in barrel cortex | Reproduced (on 27 runs) |
| Optical signals and behaviour, NE and pupil 0.56 | Partially reproduced |
| ACh more collinear with Ca2+ than NE | Partially reproduced |
| ACh coherence with Ca2+ higher than NE | Reproduced |
| NE predicted from Ca2+, 0.61 | Reproduced |
| NE uniform across the FOV | Reproduced |
| Linear regression weights, A positive and B negative | Reproduced (on 27 runs) |
| Linear regression lags | Reproduced |
| Linear regression performance 0.60 | Partially reproduced |
| Double IRF performance 0.59 | Partially reproduced |
| Double IRF, Ca2+ positive and NE negative | Reproduced (on 27 runs) |
| Weights match the Ca2+-only model failures | Reproduced |
| HbO and HbR in place of HbT | Partially reproduced |
| Unfiltered HbT | Partially reproduced |
| Shifted NE reverts performance | Partially reproduced |
| Blocker experiment, Variant IRF | Not reproduced |
| NE negative with HbT (mesoscopic part only) | Partially reproduced (on 27 runs) |
| FC diverges with NE | Partially reproduced (on 27 runs) |
| Ca2+ FC rises with NE in all pairs | Reproduced (on 27 runs) |
| HbT FC change is region-specific | Not reproduced (on 27 runs) |
| Low frequencies drive the HbT FC change | Not reproduced |
| NE regression removes the divergence | Reproduced |
| ACh adds nothing for predicting HbT | Partially reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

The files are uncompressed movies of 12 to 100 GB each, so the main notebook analyses one run per mouse (16 of
164 runs), binned 2 x 2 as it streams; the paper averages all runs at full resolution. A second notebook reads 27
runs of the 8 NE mice (2 to 8 per mouse) and decides the eight NE-only claims marked "on 27 runs", as the claims
average over each mouse's runs; it also shows that full resolution changes performance by 0.002 to 0.008. The standard field
of view of the paper is read as the Allen masks of the right hemisphere. The attempt record, with the
reasons and the differences from the paper's method, is
[`attempts/rauscher-2026-01.yaml`](../../attempts/rauscher-2026-01.yaml).

Checks made on the data: the counts of mice, runs and conditions against Supplementary Tables 1 and 2; the
rate and start time of every series and the length of every behaviour series; the units and ranges of every
signal used (HbO and HbR anticorrelated, r -0.85 to -0.98); the cohort genotypes; the region masks against
the Methods' order; the image orientation from the masks against Supplementary Table 1's hemispheres; recordings deposited twice (accelerometer traces and imaging frames); and a shared clock,
from the lag of the peak cross-correlation of global Ca2+ with whisking, movement and pupil (in most mice whisking leads
Ca2+ by 0 to 0.3 s and pupil follows it by 0.5 to 1.1 s; the accelerometer is uninformative in 3 mice).

- `reproduce_rauscher_2026.ipynb`: every claim but the blocker experiment, on one run per mouse. About 50
  minutes, most of it streaming.
- `blocker_rauscher_2026.ipynb`: the blocker experiment, all 23 runs. About 20 minutes.
- `runs_rauscher_2026.ipynb`: 27 runs of the NE mice (every run of Thy1_280, two per imaging day of Thy1_332, two
  of each other NE mouse) and the binning check at full resolution. About 55 minutes.
- `nvc.py`: streaming and binning the NWB files, the paper's models (Global, SSp and Variant IRF, Linear
  regression, Double IRF), windowed performance, connectivity, spectra and the statistics as MATLAB computes
  them. Other notebooks on this dandiset can import it.
