# Bakker, Lesage, Vanni et al. (2025) from dandiset 001210

Tests the findings of [Bakker et al. (2025)](https://doi.org/10.1117/1.nph.12.s1.s14606) that can
be tested on [DANDI:001210](https://dandiarchive.org/dandiset/001210/0.241111.1757), which holds the
raw GCaMP and intrinsic optical imaging of two mice, one Sham (M32) and one CaCl (M34), at the
first of the paper's three acquisitions. The paper describes 34 mice, of which 32 (15 CaCl, 17 Sham)
were analysed.

| Claim | Outcome |
|---|---|
| Neurovascular coupling is present at rest in the whole-brain average | Reproduced (one Sham mouse) |
| HbO and HbT follow GCaMP with a delay of about 1 s, HbR inversely | Reproduced (one Sham mouse) |
| The signals are back around baseline within 5 s | Reproduced (one Sham mouse) |
| GCaMP dips before its peak and undershoots after it | Reproduced (one Sham mouse) |
| Unfiltered data give similar curves | Reproduced (one Sham mouse) |
| Around HbO events the hemodynamic response is larger and the GCaMP response smaller | Reproduced (one Sham mouse) |
| Matches of HbO and GCaMP events within 2 s (50.5% and 10.8%) | Blocked: methods underspecified (analysis run) |
| Matches with randomly timed events (5.1% and 25.8%) | Blocked: methods underspecified (analysis run) |
| GCaMP crosses the threshold about 10 times more often than HbO | Blocked: methods underspecified (analysis run) |
| Differences between brain areas (Table 1 and seven Figure 3C claims) | Blocked: data missing |
| Ultrasound diameter change | Blocked: data missing |
| No group difference in NVC (Table 2, Figure 11) | Blocked: data missing |
| Resting state network patterns (three Figure 6A claims) | Blocked: metadata insufficient |
| No group or time difference in networks, also after GSR | Blocked: data missing |
| No group difference in movement | Blocked: data missing |

Every outcome rests on assumptions. The dandiset holds raw frames, so the coregistration of the two
cameras, the hemodynamic correction, the filters, the conversion to HbO and HbR and the brain mask
are rebuilt from the Methods, with the details the paper does not give (coefficients, pathlengths,
filter order, the form of the correction) assumed and stated in `nvc.py`. The HbO delay depends on
the assumed ratio of pathlengths and on the filters being applied forwards and backwards: applied
forwards only, they delay HbO by 1.27 s, outside the tolerance, and fill the GCaMP dip. Zero-phase
filters are kept because the paper reports that unfiltered data give very similar curves, which
holds with them and not with filters applied forwards only. The Figure 8 event counts give about
2.6 GCaMP events per HbO event where the paper has about 10, and the chance level of the event
matches is about twice the paper's, so the procedures differ. Filters applied forwards only raise
the ratio (4.3 over both mice) and lower the "followed" chance level (3.5%, paper 5.1%), but move
other values away from the paper's, such as the "preceded" chance level (14.0%, paper 25.8%). The
paper does not say how its filters were applied, so the three Figure 8 claims are blocked as
methods underspecified.

Checks made on the data (in the notebook's data check): the files' metadata against the Methods
(rate, image size, groups, wavelengths); units and ranges of the computed signals; one clock for
the movement series and both cameras (GCaMP rises after movement starts, against shifted labels;
HbR lags GCaMP); no recording deposited twice. Problems found: only 2 of 34 mice and one acquisition
are deposited; the red camera is not coregistered with the other (35 to 42 columns apart); there is
no atlas, ROI or brain mask; the movement mask is stored as a position in meters; the GCaMP emission
wavelength is given as 567 nm.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/bakker-2025-02.yaml`](../../attempts/bakker-2025-02.yaml).

- `reproduce_bakker_2025.ipynb`: the analysis. It takes about 22 minutes, most of it streaming the
  six files of about 9.4 GB each and processing them on every second pixel.
- `nvc.py`: reading the image series by rows from the archive, coregistration, the brain mask, the
  corrected GCaMP dF/F, HbO and HbR, the outlier exclusions, event detection, event-locked curves
  and event matching. Other notebooks on this dandiset can import it.
- `earlier_findings.ipynb`: checks, on the same version, the findings of the earlier attempt
  bakker-2025-01 that this attempt did not report (the saturated green pixels of M32 and the
  normalisation cutoffs of the paper's code). It takes about 2 minutes.
