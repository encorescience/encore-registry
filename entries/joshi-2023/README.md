# Joshi et al. (2023) from dandiset 000410

Tests the findings of [Joshi et al. (2023)](https://doi.org/10.1038/s41586-023-05928-6) on
[DANDI:000410](https://dandiarchive.org/dandiset/000410/0.260915.1202), version 0.260915.1202, the
only published version (the draft the paper cites holds the same assets). The dandiset holds, for
five rats, the raw 30 kHz recordings of each day (tetrodes, and for one rat also three 128-channel
cortical probes), the epochs (sleep box, linear track and
W-track), a task table, the well pokes, and per epoch a series of video frame indices. It holds no
position of the rat, no tracking of the nose or limbs, no video, no LFP and no sorted units.

| Claim | Outcome |
|---|---|
| Five rats with 10, 17, 14, 12 and 8 W-track epochs; 24 pass the decode criteria | Not reproduced (68 W-track epochs; decode count not computable) |
| Plant times fall within about one frame of manual annotations (Extended Data Figure 1) | Reproduced, on the Zenodo deposit |
| The other 23 claims (stepping and theta, decoding, MUA, theta sequences, phase precession) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Every finding of the paper except the epoch counts rests on the nose position or the DeepLabCut
tracking of the forelimbs, which are not in the dandiset. The attempt record, with the reasons and the
differences from the paper's method, is
[`attempts/joshi-2023-02.yaml`](../../attempts/joshi-2023-02.yaml).

Checks made in the notebook: the draft and the published version hold the same assets; counts of
subjects, sessions, epochs and electrode groups; the contents of every processing module (none holds
tracking); each subject's W-track epochs with their dates and poke rates; the units, type and sampling rate of the voltage;
the camera frame rates; the clocks of the voltage, the frame series and the well pokes against the
epochs, with the contrast of poke rates between W-track and sleep epochs; the voltage samples inside
each epoch.

- `reproduce_joshi_2023.ipynb`: the analysis. It takes about seven minutes, most of it reading the
  timestamps of the voltage to check each epoch's coverage.
- `joshi_data.py`: listing and streaming the files, a survey of what each file holds, the per-epoch
  voltage coverage, reading the Zenodo deposit, and the plant offsets of the deposit's
  validate_plant_times.m. Other notebooks on this dandiset can import it.
