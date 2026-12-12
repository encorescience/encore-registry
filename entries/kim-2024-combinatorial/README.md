# Kim, Daie & Li (2024) from dandiset 001188

Tests the findings of [Kim, Daie & Li (2024)](https://doi.org/10.1038/s41586-024-08193-3) on
[DANDI:001188](https://dandiarchive.org/dandiset/001188/0.240912.1925), at version 0.240912.1925,
the version the paper cites. The dandiset holds Suite2p output of 233 two-photon imaging sessions
of anterior lateral motor cortex from 14 GP4.3 mice. It holds no home-cage behaviour,
photoinhibition or video data.

| Claim | Outcome |
|---|---|
| 14 mice and 78 fields of view in the neuronal analyses | Partially reproduced (14 mice, 76 fields of view) |
| Trained RNNs keep the same CD_Delay across a contingency reversal | Blocked: methods underspecified (the result of a re-implementation turns on the readout scale, which the Methods do not give) |
| Learning speed across reversals, photoinhibition, tongue and jaw movements (4 claims) | Blocked: data missing |
| Performance and every neuronal claim (29 claims), and the relearning claim that needs both | Blocked: data missing |
| The AFF network model | Blocked: methods underspecified |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

In the cited version every trial outcome flag is false in every file, so no trial has a type, and
no file says which task context its session was recorded in. Every analysis of selectivity,
coding directions, decoding and performance is therefore blocked. Later versions fill in the
outcome flags (all files from 0.251010.2006) but still have no task context. The notebook's data
check counts subjects, fields of view, sessions, trials and ROIs, checks rates, units and the
layout of the frames against the trial table, lists everything one file holds, checks the
within-trial clock on the newest version, and compares the mean images of sessions to check that
each FOV label is one field of view; its finding cells show each problem in the data. The attempt record is
[`attempts/kim-2024-combinatorial-02.yaml`](../../attempts/kim-2024-combinatorial-02.yaml).

- `reproduce_kim_2024.ipynb`: the analysis. It takes about 55 minutes, most of it opening the 233
  files of the cited version and of three later versions over the network, and training the RNNs.
- `kim2024.py`: listing and streaming the dandiset's files, and reading their metadata, trial
  tables and mean images. Other notebooks on this dandiset can import it.
- `rnn_model.py`: the re-implemented RNN of the paper's Methods, with the assumptions it makes.
