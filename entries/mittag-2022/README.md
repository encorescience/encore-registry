# Mittag, Larson, Taulu, Clarke & Kuhl (2022) from OPENNEURO:ds004229

Tests the findings of [Mittag et al. (2022)](https://doi.org/10.3390/ijerph19031180) that can be tested on
[OPENNEURO:ds004229](https://openneuro.org/datasets/ds004229/versions/1.0.3), snapshot 1.0.3. The dataset holds the MEG
recording of one infant hearing the paper's stimulus, white noise modulated at a rate rising from 2 to 80 Hz.

| Claim | Outcome |
|---|---|
| The noise evokes a reliable steady-state response in every infant | Reproduced in the one infant there is, on an assumption about the level |
| The other 20 claims (group difference at theta, cortical maps, language correlations, parents' scores, matching) | Blocked: data missing |

The paper gives no measure of a reliable response. Here the response has to exceed the 95th percentile of averages in which the
sign of half the epochs is changed at random.

Checks made on the data: sampling rate and duration against the sidecar, events against the trigger channel, flat channels
against the paper's limits, the response to the start and end of the sound against the triggers, and the time-frequency code
against signals of known content.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/mittag-2022-01.yaml`](../../attempts/mittag-2022-01.yaml).

- `reproduce_mittag_2022.ipynb`: the analysis. It takes about eight minutes and streams the 1.7 GB recording into memory (about
  8 GB at its peak).
- `amnoise.py`: loading the recording, tSSS with movement compensation in parallel pieces, the wavelet transform and the
  locking measures.
