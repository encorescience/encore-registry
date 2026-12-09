# Liao and Kleinfeld (2023) from dandiset 000540

Tests the findings of [Liao and Kleinfeld (2023)](https://doi.org/10.1016/j.cub.2023.04.008) on
[DANDI:000540](https://dandiarchive.org/dandiset/000540/0.230515.0530), which holds 495 recordings from 33
rats searching for food in an open arena: breathing, head and torso orientation, EMG envelopes of neck,
vibrissa and nose muscles, and, for 19 rats, DeepLabCut torso tracking.

| Claim | Outcome |
|---|---|
| Cohort: 33 rats, 17 with a torso sensor | Reproduced |
| Head pitch fit by three Gaussians, thresholds -16.5 and 43.5 degrees | Not reproduced |
| Head-torso yaw fit by one Gaussian, SD 19.7 degrees | Reproduced |
| Sniffing near 11 Hz in foraging and 8 Hz in rearing | Partially reproduced |
| Foraging dominates as the rat nears the food | Reproduced |
| Rearing more frequent near the wall | Reproduced |
| Head-torso yaw velocity coherent with breathing at 8 to 12 Hz | Reproduced |
| CW and CCW yaw velocity locked to breathing, their sum not | Not reproduced |
| Yaw peak lag 11 ms greater in foraging | Partially reproduced |
| Equal numbers of CW and CCW turns | Reproduced |
| Pitch velocity phase shifts by pi between states | Not reproduced |
| Roll velocity locked in foraging only | Reproduced |
| Neck muscles locked to head movement | Reproduced |
| Neck muscle modulation at inspiration onset by state | Reproduced |
| Nasolabialis and deflector nasi delayed in rearing, vibrissa not | Reproduced |
| Two neck subgroups -0.75 pi apart | Not reproduced |
| Neck muscles coherent with breathing in both states | Reproduced, resting on an assumption |
| Neck phase shifts of pi (CT pi/2) | Not reproduced |
| Orofacial activation phases by state | Not reproduced |
| Orofacial phase shifts pi/4 and 0.65 pi | Partially reproduced |
| Deflector nasi bilateral, unilateral more in foraging | Reproduced |
| Deflector nasi lags clavotrapezius in foraging, leads in rearing | Reproduced |
| Ipsilateral vibrissa and nose muscles more active in turns | Reproduced |
| Yaw velocity peaks in two clusters of the sniff cycle | Partially reproduced |
| Inward turns on inspiration (16 of 17 rats) | Reproduced |
| Weaker dependence in rearing | Partially reproduced |
| Radial position, locomotion and turn speed differ by phase | Not reproduced |
| Expiratory turns faster | Reproduced |
| Left and right neck muscles coactivated, CM side peaks | Not reproduced |
| Neck oscillator model coupling strengths | Reproduced |
| Nose oscillator model coupling strength | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The analysis uses the processed signals in the files (a 36-column matrix at 2 kHz) and does not
re-filter the raw channels. The matrix has no column names; the notebook identifies the columns from
their values. Checks made: counts of rats, files, muscles, sexes, weights and sampling rates against the
paper; that the velocity columns are the derivatives of the angle columns; that the percentiles in the
files are the same for all files of a rat; a search for recordings deposited twice (none found). The
clock of the tracking could not be established. The attempt record, with the reasons and the
differences from the paper's method, is [`attempts/liao-2023-01.yaml`](../../attempts/liao-2023-01.yaml).

- `reproduce_liao_2023.ipynb`: the analysis. It takes about 14 minutes, most of it streaming 94 GB of
  processed matrices with 8 processes.
- `liao.py`: loading, the per-file reduction (sniff cycles, peaks, onset-triggered sums, multitaper
  spectra) and where each parameter comes from. Other notebooks on this dandiset can import it.
