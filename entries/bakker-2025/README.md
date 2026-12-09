# Bakker, Lesage, Vanni et al. (2025) from dandiset 001210

Tests the findings of [Bakker et al. (2025)](https://doi.org/10.1117/1.nph.12.s1.s14606) that can
be tested on [DANDI:001210](https://dandiarchive.org/dandiset/001210/0.241111.1757). The dandiset
holds the raw GCaMP, green and red widefield frames and the treadmill movement mask of two mice, M32
(Sham) and M34 (CaCl), at the first acquisition. The paper used 34 mice, three acquisitions, an
Allen atlas fit per mouse and carotid ultrasound. Nothing processed is deposited, so the notebook
computes the hemodynamically corrected GCaMP, HbO and HbR from the raw frames with the paper's
pipeline and tests the whole-brain claims of Figures 2, 4, 8 and 10.

| Claim | Outcome |
|---|---|
| HbO rises and HbR falls after spontaneous GCaMP activations (Figure 2) | Reproduced (one Sham mouse) |
| HbO and HbT follow GCaMP by about 1 s, HbR inverse (Figure 2B) | Reproduced (one Sham mouse) |
| Signals back near baseline within 5 s (Figure 2B) | Reproduced (one Sham mouse) |
| GCaMP dip before and undershoot after the peak (Figure 2A) | Reproduced (one Sham mouse) |
| Unfiltered data give very similar curves (Figure 10) | Reproduced (one Sham mouse) |
| Curves locked to HbO activations (Figure 4B) | Reproduced (one Sham mouse) |
| 50.5% of HbO activations preceded by GCaMP, 10.8% of GCaMP followed by HbO (Figure 8C, D) | Not reproduced |
| Matches for random activation times (Figure 8E, F) | Not reproduced |
| GCaMP crosses the threshold about 10 times as often as HbO (Figure 8A, B) | Not reproduced |
| Brain-area differences of NVC (Table 1, Figure 3; eight claims) | Blocked: data missing |
| Ultrasound, CaCl against Sham, over time (five claims) | Blocked: data missing |
| Resting state network patterns of Figure 6A (three claims) | Blocked: metadata insufficient |
| Group and time comparisons of the networks, with and without GSR (three claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The Figure 8 values depend on the normalisation cutoffs. The Methods give 0.08 Hz for GCaMP and
for the hemodynamics, the paper's code uses 0.3 Hz and 1/120 Hz, and with the code's values the
counts and matches move toward the paper's without reaching them for each group. The red camera's
frames are offset from the green camera's by about 42 pixels in the deposited files, and are
registered here before HbO and HbR are computed. The attempt record, with the reasons and the
differences from the paper's method, is
[`attempts/bakker-2025-01.yaml`](../../attempts/bakker-2025-01.yaml).

Checks made on the data: file contents and storage, frame counts and rates, groups, the movement
mask's values, the camera offset, brain masks, outlier frames and pixels, the units and ranges of
the computed signals, and a shared clock for the cameras and the treadmill (movement responses and
the GCaMP to HbO lag).

- `reproduce_bakker_2025.ipynb`: the analysis. It streams the six files (9.4 GB each) three times
  and takes about 33 minutes, with a peak memory of 8.5 GB.
- `nvc.py`: streaming, the hemodynamic correction, HbO and HbR, outlier masks, activation
  detection, event-locked curves, matches and the NVC parameters, each with the passage of the
  paper or the line of the paper's code (and of the umIT package it calls) it follows. Other
  notebooks on this dandiset can import it.
