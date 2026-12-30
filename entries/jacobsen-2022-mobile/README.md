# Jacobsen, Blum, Scanlon, Witt & Debener (2022) from ds003039

Tests the findings of [Jacobsen et al. (2022)](https://doi.org/10.3389/fspor.2022.945341) on
[OpenNeuro ds003039](https://openneuro.org/datasets/ds003039/versions/1.0.2), snapshot 1.0.2:
64-channel EEG of people walking outdoors over even and uneven terrain, with and without a second
task (pressing a button).

| Claim | Outcome |
|---|---|
| Uneven terrain is rated harder to walk on (medians 2 and 1) | Reproduced |
| Strides take longer on uneven terrain | Reproduced |
| Strides take longer in the dual task | Partially reproduced |
| No interaction of terrain and task on stride time | Reproduced |
| Stride time varies more on uneven terrain | Partially reproduced |
| No task effect on stride time variability | Reproduced |
| No interaction on stride time variability | Reproduced |
| Gait events agree with motion capture within about 2 ms | Blocked: data missing |
| 209 gait cycles per participant and condition | Reproduced |
| Two channels removed, 58 components and 193 cycles kept | Partially reproduced |
| Theta and alpha rise and beta falls in double support, at Cz, in all conditions | Reproduced |
| Terrain changes the power modulation at Cz | Reproduced |
| The change is a stronger beta decrease after heel strike on uneven terrain (d = 1.22) | Reproduced (differs between seeds) |
| The task does not change the power modulation | Reproduced |
| No interaction in the power modulation | Reproduced |
| Alpha and beta are modulated more on uneven terrain | Reproduced |
| The terrain effect is largest around the vertex | Not reproduced |
| Its sources: lingual gyrus and isthmus, with sensorimotor activity | Partially reproduced (differs between seeds) |
| All five artifact features fall with artifact attenuation | Reproduced |
| The footprint moves by a median distance of 2.94 | Partially reproduced |
| Power at Cz falls below standing in alpha, beta and at 50 Hz | Not reproduced |
| Attenuation reduces the broadband power in double support | Reproduced |
| Lateral and neck beta power vanishes, leaving a parietal decrease | Partially reproduced |
| The same in source space | Partially reproduced |
| Attenuation turns the beta modulation at Cz around | Reproduced |
| Attenuation reduces modulation above 30 Hz and hardly below | Partially reproduced |
| Neck beta modulation is reduced, and a frontocentral one emerges | Partially reproduced |
| Occipital beta modulation is reduced | Reproduced |
| Of five pipelines, spectral PCA reduces the artifact most | Not reproduced (differs between seeds) |
| Clustering dipolar components gives a similar beta increase | Reproduced (narrowly, +0.009 dB in one window; under one of five seeds only, and none of five more) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

Before using the dataset, note that snapshot 1.0.2 holds three recordings twice (sub-005 = sub-007,
sub-006 = sub-008, sub-009 = sub-013), as the paper's own analysis does. The gait events of sub-011
and sub-017 are not on the clock of the EEG, and the EEG file of sub-019 is cut short. With
the gait events of those two corrected, the terrain effect on beta power is no longer significant in
the test on participant means that the Methods describe (p = 0.109), while the released code's test
with 38 pairs still finds it (p = 0.013). The gait events of sub-018 do not give the stride time
variability in the authors' file, as those of all other recordings do. The main results rest on the distinct recordings, 16 for behaviour and 15 for the EEG. Most claims are also
shown with the lost recordings restored from snapshot 1.0.0, on the paper's 19 folders, and with
the settings of the released code.

Checks made on the data: checksums of every EEG file against each other and the earlier snapshots,
file size against the stated duration and channel count, amplitudes during standing in every recording
but sub-019, participant table, block
lengths, stride counts and event order, and the clock of the gait events against the head's
accelerometer in the EEG file. In 17 of the 19 recordings processed the two clocks are consistent. The order of the EEG channels
is the same in all recordings and in the authors' source model.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/jacobsen-2022-mobile-01.yaml`](../../attempts/jacobsen-2022-mobile-01.yaml).

- `reproduce_jacobsen_2022_mobile.ipynb`: the analysis. It takes 30 to 55 minutes, depending on the
  processor, most of it the EEG processing of 19 recordings. It fixes the linear-algebra routines, as
  the EEG results otherwise differ slightly between processors. Two settings do this; set both to
  repeat the numbers: `OPENBLAS_CORETYPE=Haswell`, and `NPY_DISABLE_CPU_FEATURES` to turn off numpy's
  AVX512 code.
- `gaiteeg.py`: reading the recordings and gait events, the check of the gait clock against the
  head's accelerometer, the EEG processing, and the measures. Other notebooks on this dataset can
  import it.
