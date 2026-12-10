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
| Windowed performance falls with NE in MOs | Not reproduced |
| Strongest in anterior cortex, weaker in barrel cortex | Not reproduced |
| Optical signals and behaviour, NE and pupil 0.56 | Partially reproduced |
| ACh more collinear with Ca2+ than NE | Partially reproduced |
| ACh coherence with Ca2+ higher than NE | Reproduced |
| NE predicted from Ca2+, 0.61 | Reproduced |
| NE uniform across the FOV | Reproduced |
| Linear regression weights, A positive and B negative | Partially reproduced |
| Linear regression lags | Reproduced |
| Linear regression performance 0.60 | Partially reproduced |
| Double IRF performance 0.59 | Partially reproduced |
| Double IRF, Ca2+ positive and NE negative | Partially reproduced |
| Weights match the Ca2+-only model failures | Reproduced |
| HbO and HbR in place of HbT | Partially reproduced |
| Unfiltered HbT | Partially reproduced |
| Shifted NE reverts performance | Partially reproduced |
| Blocker experiment, Variant IRF | Not reproduced |
| NE negative with HbT (mesoscopic part only) | Partially reproduced |
| FC diverges with NE | Partially reproduced |
| Ca2+ FC rises with NE in all pairs | Reproduced |
| HbT FC change is region-specific | Not reproduced |
| Low frequencies drive the HbT FC change | Not reproduced |
| NE regression removes the divergence | Reproduced |
| ACh adds nothing for predicting HbT | Partially reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

The files are uncompressed movies of 12 to 100 GB each, so the attempt analyses one run per mouse (16 of
164 runs), binned 2 x 2 as it streams; the paper averages all runs at full resolution. The standard field
of view of the paper is read as the Allen masks of the right hemisphere. The attempt record, with the
reasons and the differences from the paper's method, is
[`attempts/rauscher-2026-01.yaml`](../../attempts/rauscher-2026-01.yaml).

Checks made on the data: the counts of mice, runs and conditions against Supplementary Tables 1 and 2; the
rate and start time of every series and the length of every behaviour series; the units and ranges of every
signal used (HbO and HbR anticorrelated, r -0.85 to -0.98); the cohort genotypes; the region masks against
the Methods' order; recordings deposited twice (accelerometer traces and imaging frames); and a shared clock,
from the lag of the peak cross-correlation of global Ca2+ with whisking, movement and pupil.

- `reproduce_rauscher_2026.ipynb`: every claim but the blocker experiment, on one run per mouse. About 45
  minutes, most of it streaming.
- `blocker_rauscher_2026.ipynb`: the blocker experiment, all 23 runs. About 27 minutes.
- `nvc.py`: streaming and binning the NWB files, the paper's models (Global, SSp and Variant IRF, Linear
  regression, Double IRF), windowed performance, connectivity, spectra and the statistics as MATLAB computes
  them. Other notebooks on this dandiset can import it.
