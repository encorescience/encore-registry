# Dent et al. (2021) from PhysioNet body-sway-music-vr

Tests the findings of [Dent et al. (2021)](https://doi.org/10.1371/journal.pone.0258000) on
[PhysioNet body-sway-music-vr 1.0.0](https://physionet.org/content/body-sway-music-vr/1.0.0/)
(DOI 10.13026/x32c-cz47): the force plate centre of pressure (COP) of 28 subjects standing for
60 s in 12 trials, three visual conditions (eyes closed, a static virtual street, the street
translating at 0.1 Hz) by four music conditions (none, unmodified, volume shifting at 0.1 Hz and
at 0.25 Hz).

| Claim | Outcome |
|---|---|
| Scene translation raises AP COP RMS, F(2,54) = 42.55 | Partially reproduced (F 21.1) |
| Scene translation raises AP average velocity, F = 89.26 | Partially reproduced (F 37.5) |
| Scene translation raises ML average velocity, F = 3.91 | Partially reproduced (F 3.20) |
| Scene translation raises AP coherence at 0.1 Hz, F = 59.35 | Partially reproduced (F 143.5 with the adopted estimator, 72.1 to 143.5 over readings) |
| 0.1 Hz music raises AP COP RMS, F(3,81) = 5.08 | Partially reproduced (F 7.55) |
| 0.1 Hz music raises AP average velocity, F = 5.64 | Partially reproduced (F 8.10) |
| 0.1 Hz music raises ML average velocity, F = 2.79 | Partially reproduced (F 4.23), resting on the subject set: not significant in the three variants that keep S19, the closest to the paper's 28 subjects |
| No other effect on ML measures or sway area | Not reproduced (ML coherence at 0.1 Hz rises with translation) |
| Matching music to the scene motion does not add sway | Not reproduced, resting on reading the direction from the cell means (AP velocity interaction p = 0.0499; the within-translation post hoc tests do not show it) |
| 0.25 Hz music sways as much as unmodified and no music | Reproduced |
| Music does not change AP coherence | Reproduced, resting on the adopted coherence estimator (20 s segments, mean removed); Matlab's default estimator, the reading whose visual F is nearest the paper's, gives not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The directions of every effect match the paper; the F values do not, and the main analysis uses
the 26 subjects with all 12 trials (S19 has no ECR trial and S7's WL1 file holds 1.5 s), with a
variant that fills the two cells. The paper leaves the coherence estimator open, and the readings
disagree on whether music changes AP coherence; estimator (ii) of the claims file with the mean
removed is adopted, as Matlab's default estimator reads bins away from the stimulus frequencies
and, without mean removal, follows the COP offset. The notebook also gives the coherence's chance
level and the main effects under other subject sets, a single-pass filter and unfiltered velocity. The attempt record, with the reasons and the
differences from the paper's method, is
[`attempts/dent-2021-01.yaml`](../../attempts/dent-2021-01.yaml).

Checks of the data against its description, in the notebook's data check: file counts per subject
and condition, samples, time step and duration of every file, the SHA-256 of every file, the units
of the COP (metres, from Mx/Fz), the AP and ML axes and the condition labels (from the 0.1 Hz
coherence of translation trials against the others, and a label rotation that removes it), the
phase of the 0.1 Hz sway across subjects (consistent with files that start at a fixed time relative
to the scene motion), and a search for trials deposited twice (none).

- `reproduce_dent_2021.ipynb`: the analysis. It takes about two minutes, most of it streaming the
  335 files from PhysioNet's public bucket.
- `sway.py`: loading with checksums, the filter, average velocity, RMS, sway area, coherence, the
  repeated-measures ANOVA and the Bonferroni post hoc tests. Other notebooks on this dataset can
  import it.
