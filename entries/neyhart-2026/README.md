# Neyhart et al. (2026) from dandiset 001865

Tests the findings of [Neyhart et al. (2026)](https://doi.org/10.64898/2026.03.29.715097) on
[DANDI:001865](https://dandiarchive.org/dandiset/001865/0.260610.2136), which holds two-photon
recordings of GRAB-NE, rNE, NE-mut, mApple, GFP and LC axon GCaMP in mouse cortex, with treadmill
speed, pupil radius and the paper's LSTM predictions. The acetylcholine panel the paper takes from
its reference 23 is tested on [DANDI:001176](https://dandiarchive.org/dandiset/001176/0.260610.2204).

| Claim | Outcome |
|---|---|
| Uncorrected GRAB-NE dips at run onset and rises at offset | Reproduced |
| Uncorrected GRAB-NE rises then falls at dilation | Reproduced (assumed pupil scale) |
| The run artifact grows with imaging depth | Reproduced |
| GFP, mApple and NE-mut show the same artifact | Reproduced (assumed pupil scale) |
| The artifact is larger in GFP and NE-mut than in mApple | Reproduced |
| ACh rises at run onset without correction (DANDI:001176) | Partially reproduced (no ACh-mut scans) |
| mApple undercorrects GRAB-NE | Not reproduced |
| Corrected NE rises at run onset and returns to baseline after offset | Reproduced (assumed offset selection) |
| Corrected NE rises with dilation | Reproduced (assumed pupil scale) |
| The same in VIS, SS and MO each | Reproduced (assumed offset selection) |
| Peak NE grows with run duration | Partially reproduced (assumed) |
| The scaling is in uncorrected rNE and not in NE-mut | Not reproduced |
| Peak NE grows with dilation size | Partially reproduced (assumed pupil scale) |
| NE-mut does not scale with dilation size | Not reproduced (assumed pupil scale) |
| Longer runs give more sustained NE after offset | Reproduced (assumed) |
| LSTM hemodynamic model performance | Blocked: retraining too large; held-out recordings not marked |
| Model-corrected legacy GRAB-NE at runs | Partially reproduced (assumed model 3) |
| Model-corrected legacy GRAB-NE at dilations | Reproduced (assumed model 3) |
| Axon and NE rise at onset and return after offset | Partially reproduced (assumed model 3) |
| NE lags axons at run onset | Reproduced (assumed model 3) |
| NE decays more slowly than axons after offset (3.8 against 0.4 s) | Partially reproduced (assumed model 3) |
| Axons peak early and NE late in runs (1.1% against 45.4%) | Partially reproduced (assumed model 3) |
| NE peaks later in longer runs, axons do not | Reproduced (assumed model 3) |
| Axon dilation responses are phasic, NE sustained | Reproduced (assumed model 3 and pupil scale) |
| Deconvolved peak timing, dilation and clearance (three claims) | Reproduced, reproduced and partially reproduced (assumed deconvolution); reproduced was proposed for the clearance claim and not agreed in round 3, as it fails at lambda x10 |
| Behaviour model performance and triggered averages (two claims) | Blocked: retraining too large |
| Behaviour model on the aged cohort | Partially reproduced (12-month cohort only) |
| Behaviour model for corrected NE | Blocked: retraining too large |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The run rule, the pupil filter and the Wiener regularization are taken from the Methods of the
paper's reference 23, which the Methods cite for the details. Several outcomes rest on assumptions
the paper does not settle: which runs enter the offset traces, the pupil scale in pixels per mm,
which deposited NE-mut prediction is the full model, and the axon deconvolution model. The LSTM
retraining is timed in the notebook (about half an hour per split for the four hemodynamic models). The attempt record,
[`attempts/neyhart-2026-01.yaml`](../../attempts/neyhart-2026-01.yaml), gives the reasons and the
differences from the paper's method.

Checks made on the data (in the notebook): counts of files, subjects and frame rates by cohort;
units and ranges of dF/F, speed and pupil radius; the Methods' scan exclusions; a clock check by the
run-onset response against onsets shifted by 60 s, and per session by the lag of the
speed-fluorescence correlation; unit attributes; and a duplicate check across files, over the first 3,000 raw samples and then over whole series. Problems found:
three legacy files are planes of multi-depth scans with a wrong fluorescence clock, six GRAB-NE fields
are deposited twice, the pupil radius has no scale, the predictions are not labelled by model or
split, the 20-month aged cohort is missing, and the axon scans' rNE labels differ from the paper.

- `reproduce_neyhart_2026.ipynb`: the analysis. It takes about four minutes, most of it streaming the
  files of both dandisets and timing LSTM training steps (PyTorch, CPU).
- `ne.py`: loading and preprocessing, run and dilation detection, peri-event traces, the two-channel
  correction, and the deconvolutions. Other notebooks on these dandisets can import it.
