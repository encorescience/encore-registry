# Boran, Hilfiker, Stieglitz, Sarnthein & Klaver (2022) from dandiset 000575

Tests the findings of [Boran et al. (2022)](https://doi.org/10.1016/j.neuroimage.2022.119123) on
[DANDI:000575](https://dandiarchive.org/dandiset/000575/0.231010.1811), version 0.231010.1811,
which holds the behaviour and the sorted units of 13 epilepsy patients (16 sessions, 809 neurons)
in a visual change detection task with set sizes 1, 2, 4 and 6.

| Claim | Outcome |
|---|---|
| Accuracy by set size (98, 99, 88, 73%) | Reproduced |
| Median capacity, Pashler 3.2 and Cowan 3 | Reproduced |
| Table 1: Kmax and neurons per participant | Reproduced |
| Response time rises with set size, 118 ms/item | Partially reproduced |
| 809 neurons, 454 / 209 / 146 by region | Partially reproduced |
| Spike sorting quality (ISI, SNR) | Not reproduced |
| Firing rates by period | Reproduced |
| Maintenance neurons in all regions (Figure 2c) | Partially reproduced |
| Workload-modulated maintenance neurons (Figure 2d) | Not reproduced |
| More maintenance neurons on correct trials | Not reproduced |
| Test neurons, 46 of 809 (Figure 3b) | Partially reproduced |
| dPCA separates set sizes (Figure 4a) | Not reproduced |
| Speed lowest in maintenance (Figure 4b) | Reproduced |
| Distance largest in maintenance (Figure 4c) | Reproduced |
| Workload decoded from all neurons, 87.5% (Figure 4d) | Not reproduced |
| Workload decoded from hippocampus and entorhinal cortex | Not reproduced |
| Performance not decoded | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The neuron counts per participant and the capacities match the paper exactly. The behaviour
matches in part: accuracy and the ANOVA are within tolerance (F 89.78 against 89.79), while the
response time slope is 69 to 76 ms/item against 118. No
neural measure in the files distinguishes the set sizes, so the workload findings are not found.
The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/boran-2022-02.yaml`](../../attempts/boran-2022-02.yaml).

Checks made on the data (in the notebook's data check): counts of participants, sessions, trials
and units; trial and epoch durations; that spikes lie inside the trial rows and are sorted; the
waveform units; the response timestamps; repeated files; the clock of spikes against the trial
events (units responding at the array onsets); and the alignment of the set-size labels with the
spikes (modulation latency at 10 ms resolution, and every circular shift of the set-size labels
and of the other labels of the trial rows); the epochs (the Probe epochs run to the next trial's
start, not for 2 s).

- `reproduce_boran_2022.ipynb`: the analysis. It takes about 35 minutes in a clean run (the notebook itself prints about 34), most of it permutation
  nulls, dPCA refits and decoder runs.
- `mtlwm.py`: loading the files, the periods, regions, permutation t-tests, capacity, dPCA and the
  pseudo-population decoder. Other notebooks on this dandiset can import it.
