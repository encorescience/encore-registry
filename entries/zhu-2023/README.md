# Zhu, Hasanbegović, Liu, Gao & Li (2023) from dandiset 000572

Tests the findings of [Zhu et al. (2023)](https://doi.org/10.1038/s41593-023-01453-x) that can be
tested on [DANDI:000572](https://dandiarchive.org/dandiset/000572/0.230826.0140), which holds the
cerebellar silicon probe recordings of 36 mice during the delayed response task (264 sessions,
1,451 units, 250 of them Purkinje cells with simple and complex spikes), with photostimulation of
Purkinje cells in part of the sessions, and 25 sessions of one Sim1-cre mouse during ALM
photostimulation. The anatomy, the ALM recordings, the behaviour-only optogenetic mapping, the
video and the lick times are not in it, and no unit has a position, so every claim that groups
units by region is blocked.

| Claim | Outcome |
|---|---|
| Units, mice, sessions and penetrations of the activity map | Reproduced (penetrations counted per shank) |
| Expert performance, 78.55% ± 6.83% | Reproduced |
| Selective units in the sample, delay and response epochs (42, 134, 402) | Reproduced, resting on an assumption |
| 248 'lick right' and 289 'lick left' preferring units | Not reproduced |
| Sample selectivity fades, delay selectivity ramps up | Partially reproduced |
| Preparatory activity collapses in the response epoch | Partially reproduced |
| Most delay-selective units ramp, most of them up | Reproduced |
| Photostimulation abolishes cerebellar delay selectivity (Fig. 5c) | Not reproduced |
| 244 identified Purkinje cells | Partially reproduced |
| Few Purkinje cells have selective complex spikes | Not reproduced |
| Six complex spike response types | Not reproduced |
| No response type differs between correct and error trials | Reproduced |
| Anatomy, MouseLight, video, behavioural mapping and ALM recordings (22 claims) | Blocked: data missing |
| Claims that group units by region (8 claims) | Blocked: metadata insufficient |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Units are recorded over part of a session only, which the files show only through the trial id
of each spike. The analysis uses each unit's trials from its first to its last trial id; over all
trials of the session, the counts of selective units are well below the paper's. The checks made
in the notebook: counts of subjects, sessions, units, trials and outcomes; the epoch lengths in
the trial table; the epoch of each photostimulation trial, from the laser trace; the match of
each units-table row to its waveform series; duplicate recordings (none found); and the clock
shared by spikes and trials (response-epoch selectivity in 24.9% of unit rows with the true trial
labels, 3.1% with labels shifted by one trial). The problems found are listed in the attempt
record, [`attempts/zhu-2023-01.yaml`](../../attempts/zhu-2023-01.yaml), with the reasons and the
differences from the paper's method.

- `reproduce_zhu_2023.ipynb`: the analysis. It takes about twelve minutes, most of it streaming
  the files.
- `cbmap.py`: loading the sessions, the epoch of each photostimulation trial, the unit tenure,
  and the selectivity measures of the Methods. Other notebooks on this dandiset can import it.
