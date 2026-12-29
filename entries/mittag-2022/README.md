# Mittag, Larson, Taulu, Clarke & Kuhl (2022) from OPENNEURO:ds004229

Tests the findings of [Mittag et al. (2022)](https://doi.org/10.3390/ijerph19031180) that can be tested on
[OPENNEURO:ds004229](https://openneuro.org/datasets/ds004229/versions/1.0.3), snapshot 1.0.3. The dataset holds the MEG
recording of one infant hearing the paper's stimulus, white noise modulated at a rate rising from 2 to 80 Hz.

| Claim | Outcome |
|---|---|
| The noise evokes a reliable steady-state response in every infant | Reproduced for the one deposited infant only, as a weak response, on an assumption about the level |
| The other 20 claims (group difference at theta, cortical maps, language correlations, parents' scores, matching) | Blocked: data missing |

The paper gives no measure of a reliable response. Here the response has to exceed the 95th percentile of averages in which the
sign of half the epochs is changed at random. The response passes that level and lags the sound by 40 ms, but its power along the
modulation rate is only 1.72 times that of noise, so the paper's "high signal-to-noise ratio" is not supported. It is uneven across bands, and at theta, the
paper's main band, right temporal sensors alone do not exceed the noise level. The outcome also
depends on taking the time-frequency response of the average over epochs. Taken of single epochs, it rests on the largest epochs.

Checks made on the data: sampling rate and duration against the sidecar, events against the trigger channel, flat channels
against the paper's limits, the response to the start and end of the sound against the triggers, the time-frequency code
against signals of known content, false triggers and the empty-room recording as negative controls, and the lag of the response
before and after tSSS, and the files against those of the earlier snapshots. The empty-room recording is short and has no triggers, so it
tests the analysis and cannot rule out interference from the equipment. Before tSSS the recording holds a signal locked to the sound with a lag of 10 to 20 ms on all sensors,
consistent with interference from the equipment.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/mittag-2022-01.yaml`](../../attempts/mittag-2022-01.yaml).

- `reproduce_mittag_2022.ipynb`: the analysis. It takes 12 to 20 minutes, depending on the computer, and streams the 1.7 GB recording into memory.
  Its last code cell prints the run time and the largest memory use (about 11 GB in the notebook's process).
- `amnoise.py`: loading the recording, tSSS with movement compensation in parallel pieces, the wavelet transform and the
  locking measures.
