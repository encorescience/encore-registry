# Joshi et al. (2023) from dandiset 000410

Tests the findings of [Joshi et al. (2023)](https://doi.org/10.1038/s41586-023-05928-6) on
[DANDI:000410](https://dandiarchive.org/dandiset/000410/0.260915.1202), version 0.260915.1202. The
dandiset holds the raw tetrode recordings of the paper's five rats, with epoch and task tables
and video frame indices. It holds no position or limb tracking, video, LFP or spikes, so only the
epoch counts can be tested on it, and the plant-time validation on the paper's Zenodo deposit.

| Claim | Outcome |
|---|---|
| Five rats with 10, 17, 14, 12 and 8 W-track epochs; 24 pass the decode criteria | Not reproduced |
| Plant times match manual annotations (median offsets 0.008 s) | Reproduced (Zenodo deposit) |
| The other 23 claims (stepping, theta, decoding, MUA, theta sequences, phase precession) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/joshi-2023-01.yaml`](../../attempts/joshi-2023-01.yaml).

Checks made against the data (in the notebook's data check): subjects, sessions, epochs and their
durations; the task tables against the epoch tags; electrode and tetrode counts against the
Methods; the sampling rate and the sample count against the epoch durations; the video frame
series against their epochs; duplicate recordings; and the clock of the broadband signal against
the epoch table, by the theta peak of run and sleep epochs with true and shifted labels.

- `reproduce_joshi_2023.ipynb`: the analysis. It takes about 36 minutes, most of it reading short
  windows of the raw signal for the clock check.
- `joshi.py`: loading the file metadata, the clock check, and the offsets of the plant-time
  validation. Other notebooks on this dandiset can import it.
