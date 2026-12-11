# Inagaki, Chen et al. (2022) on dandiset 000221

Tests the findings of "A midbrain-thalamus-cortex circuit reorganizes cortical dynamics to
initiate movement" (Cell 185:1065, doi:10.1016/j.cell.2022.02.006) on DANDI:000221, version
0.220307.1320, streamed from the archive. The claims are in `claims/inagaki-2022.yaml`; the record
of this attempt is `attempts/inagaki-2022-02.yaml`.

- `reproduce_inagaki_2022.ipynb`: data check, one section per tested claim, and a summary.
- `inagaki.py`: loading (spike times aligned to each trial's Go cue, or to the normal Go cue time
  in stimulation trials), lick measures, hierarchical bootstrap, single-neuron latency and the
  cell-pooled and session-based mode analyses, with the source of every parameter.

The notebook runs in about 13 minutes and uses about 3 GB of memory.

Of 57 claims, 30 are tested: 17 reproduced, 2 partially reproduced and 11 not reproduced. The
other 27 are blocked, most because the dandiset holds no thalamus, M1, auditory-task,
videography, slice or anatomy data. A failure to reproduce here may be a failure of this
attempt, not of the paper: see the reasoning and the differences from the paper's method.

Checks made on the data (notebook, data check): counts of sessions, mice, trials and units by
experiment; trial ids; epoch durations; cell-type labels against spike width; the clock of spikes
and trial events (both from each trial's start); the timing of stimulation and perturbation
trials against the description of the codes. Problems found are in the cells tagged
`finding-*`: one session deposited twice, midbrain units missing against the paper's code, unit
coordinates stated in mm that hold micrometres, no midbrain area labels, only the first lick and
no trial type for early-lick trials, trial times all 0, spikes outside the trial table in one
session, 1-based electrode indices in the waveform series, an undocumented stimulation code 9,
and a description of the perturbation codes that places the laser after the Go cue.
