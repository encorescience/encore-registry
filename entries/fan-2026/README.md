# Fan, To & Sciolino (2026) from dandiset 002009

Tests the findings of [Fan, To and Sciolino (2026)](https://doi.org/10.1016/j.celrep.2026.117990)
on [DANDI:002009](https://dandiarchive.org/dandiset/002009/0.260928.1442), which holds the
trial-aligned gustatory cortex calcium activity (CNMFe deltaF/noise) of 13 ChrimsonR and 3 tdTomato
mice in the phasic and tonic LC stimulation experiments with basic tastes, sucrose-NaCl mixtures and
sucrose concentrations. The fiber photometry and brief-access lick data are not in it.

| Claims | Outcome |
|---|---|
| Share of LC-modulated neurons, phasic (Figure S1A) and tonic (Figure S1B) | Partially reproduced (phasic shares match, two counts do not; tonic palatability and control shares and the palatability count do not) |
| Bidirectional, consistent modulation (Figures 2B, S6) | Reproduced |
| Decoding unchanged by phasic stimulation: palatability, sucrose (Figures 2C, 3F) | Reproduced |
| Decoding unchanged by phasic stimulation: mixture (Figure 3A) | Not reproduced (3 sizes significant under the claim's seed, none under four further seeds) |
| Correlation with palatability and mixture rank increases (Figures 2D, 3B); unchanged for sucrose and under tonic stimulation | Reproduced |
| Palatability axis: shift, 1.55-fold dynamic range, no rotation, pairwise changes, common-axis shift, Procrustes, all discriminative neurons (Figures 2E to 2H, S3A, S3B, S4A, S5B, S5C) | Reproduced |
| Palatability dispersion not significantly changed (Figure S5A) | Partially reproduced (holds under one of the two Methods readings of the PCA time points) |
| Mixture and sucrose axes: stretching, rotation, pairwise changes (Figures 3C to 3E, 3H to 3J, S4B, S4C, S3E, S3F) | Reproduced |
| Mixture rotation in all discriminative neurons (Figure S3D) | Partially reproduced |
| Dispersion: mixture trend to reduction, sucrose expansion (Figures S5D, S5G to S5I) | Not reproduced |
| Modulation types across stimulus sets (Figures 4E, 4H, 4K, S7A) | Partially reproduced |
| Multiplicative factors (Figures S7B, S7C); scale-shift and flexible PCA (Figures 4G, 4J, 4M) | Reproduced |
| Axis weight against gain (Figures 4F, 4I, 4L); correlation by modulation type (Figures S7D to S7I) | Not reproduced |
| Tonic decoding (Figure S8) | Partially reproduced |
| Tonic PCA, LC-modulated and all discriminative neurons (Figures 5D to 5I, S9) | Reproduced |
| Photometry (Figures 1H to 1J, 5B, 5C) and lick test (Figure S2) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Every tested outcome rests on an assumption about the selection of neurons: the code's
repeated-measures ANOVAs give time bin as a numeric variable, and only that reading gives the
paper's false-positive share in the controls (2.90% against 2.88%) and the shares of modulated
neurons (20.99% against 20.83%); it is the reading MATLAB documents for a numeric within factor,
but MATLAB was not run. The PCA claims read the Methods' time points as all aligned frames; the
other Methods reading changes only figs5a, and the code's window, a variant, would change five
(figs5a, fig2h, fig3j, figs3ef, fig4gjm-flexible). The same-condition variant of the selection is
run on every claim, and would change four outcomes (figs1a, figs5a, fig3j, figs3ef).
The attempt record, with the reasons, the differences from the paper's method and the questions
for the paper's authors, is [`attempts/fan-2026-01.yaml`](../../attempts/fan-2026-01.yaml).

Checks made on the data (`reproduce_fan_2026.ipynb`, data check): counts of mice, sessions,
neurons, trials and frames against the paper; sampling rate, units and value ranges; the trial
tables' layout; duplicate recordings (no neuron fingerprint repeats across files); and the shared
alignment of traces and labels (tastant information appears only after delivery, the phasic
stimulation contrast only from delivery on, with a shifted-label control).

- `reproduce_fan_2026.ipynb`: the selection, single-neuron, PCA and modulation-type claims. About
  four minutes.
- `decoding_fan_2026.ipynb`: the decoding claims, with 1,000-permutation tests run in four
  processes. About 34 minutes.
- `decoding_variants_fan_2026.ipynb`: the decoding claims on the same-condition selection
  variant; decides no outcome. About 15 minutes.
- `lcgc.py`: loading the files (from the archive's version manifest), the paper's selection tests,
  the Kendall ANOVA, PCA and attribute axes, permutation tests, modulation-type models and a
  Gram-matrix linear discriminant decoder. Other notebooks on this dandiset can import it.
