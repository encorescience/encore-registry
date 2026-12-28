# Inagaki, Chen et al. (2022) on dandiset 000221

Tests the findings of "A midbrain-thalamus-cortex circuit reorganizes cortical dynamics to
initiate movement" (Cell 185:1065, doi:10.1016/j.cell.2022.02.006) on DANDI:000221, version
0.220307.1320, streamed from the archive. The claims are in `claims/inagaki-2022.yaml`; the record
of this attempt is `attempts/inagaki-2022-02.yaml`.

- `reproduce_inagaki_2022.ipynb`: data check, one section per tested claim, and a summary.
- `inagaki.py`: loading (spike times aligned to each trial's Go cue, or to the normal Go cue time
  in stimulation trials), lick measures, hierarchical bootstrap, single-neuron latency, the
  cell-pooled and session-based mode analyses, and the lookup of midbrain units in the Allen CCFv3
  annotation volume, with the source of every parameter.

The notebook took 11 to 21 minutes in five runs (the last cell prints the time) and uses about 4 GB
of memory at peak (3.7 to 3.8 GB).

Of 57 claims, 32 are tested: 18 reproduced, 3 partially reproduced and 11 not reproduced. The
other 25 are blocked, most because the dandiset holds no thalamus, M1, auditory-task,
videography, slice or anatomy data. A link claim added by this attempt, that the midbrain units'
coordinates are Allen CCF coordinates, is partially reproduced: the units fall in the targeted
structures, but the NLL count is 5 against the paper's 23 and 316 units have no coordinates. The
Figure 5 areas rest on it, with the Allen CCFv3 annotation volume as an outside input. A failure
to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

Checks made on the data (notebook, data check): counts of sessions, mice, trials and units by
experiment; trial ids; epoch durations; cell-type labels against spike width; the clock of spikes
and trial events (both from each trial's start); the timing of stimulation and perturbation
trials against the description of the codes; the latency helpers on synthetic data. Problems
found are in the cells tagged `finding-*`: one session deposited twice, midbrain units missing
against the paper's code, unit coordinates stated in mm that hold micrometres (Allen CCF
micrometres for midbrain units), midbrain units without coordinates, no midbrain area labels,
only the first lick and no trial type for early-lick trials, trial times all 0, spikes outside
the trial table in one session, 1-based electrode indices in the waveform series, an
undocumented stimulation code 9, and a description of the perturbation codes that places the
laser after the Go cue.
