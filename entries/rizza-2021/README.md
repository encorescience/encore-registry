# Rizza et al. (2021) from EBRAINS dataset M1AQ-3AC

Tests the experimental findings of [Rizza et al. (2021)](https://doi.org/10.1038/s41598-021-83209-w)
on [EBRAINS M1AQ-3AC](https://doi.org/10.25493/M1AQ-3AC), version v1, which holds whole-cell
recordings of cerebellar stellate cells: IV, gap-free, current step, EPSC and EPSP protocols from 16
folders. The paper's models, reconstructions and circuit simulations are not in the dataset.

| Claim | Outcome |
|---|---|
| Passive properties (Cm, Rs, Rin, fVC) | Not reproduced |
| Spike half-width and amplitude | Reproduced |
| Spike features of Supplementary Tables 4 and 5 | Partially reproduced |
| Spontaneous firing at 16 to 36 Hz, mean 24.2 Hz | Partially reproduced |
| ISI distribution with a single peak at 45.4 ms | Not reproduced |
| No correlation of spike amplitude and threshold | Reproduced |
| Sag and rebound excitation | Reproduced |
| Sag, rebound delay and first ISI values | Partially reproduced |
| F-I slope of 2.79 Hz/pA | Not reproduced |
| Pause after steps lengthens with current | Reproduced |
| EPSC facilitation then depression, stronger at higher frequency | Partially reproduced |
| Burst delay of about 50 ms at 100 Hz | Not reproduced |
| Burst frequency increase at 100 Hz | Blocked: the other cells' sweeps are not deposited |
| Model comparisons (five claims) | Blocked: the four models are not public |
| Morphology and circuit simulations (seven claims) | Blocked: not public |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The record, with the reasons and the differences from the paper's method, is
[`attempts/rizza-2021-01.yaml`](../../attempts/rizza-2021-01.yaml).

- `reproduce_rizza_2021.ipynb`: the analysis, about three minutes, most of it streaming the 64 MB of
  files from the EBRAINS data proxy.
- `scs.py`: loading the ABF files in memory, spike features (eFEL and the Methods' definitions),
  passive properties from the IV test pulse, stimulus onsets and EPSC amplitudes (tested on a
  synthetic train in the notebook), and spike detection by rate of rise.

Checks made in the notebook: units, sampling rates and ranges of every file; the command epochs
against the responses (IV transient, step onset, stimulus artefacts at the train times); duplicate
recordings (none); the counts of cells per protocol against the paper; the stored holding command
and amplifier telegraphs; spikes missed by the -20 mV rule (1 or 2 of 2256 in the cells used); the stimulus
onsets against the protocol's train epochs. Problems found: Subject13's
voltage recordings labelled pA with values that are not mV, a file whose name gives the wrong train
frequency, single sweeps where the paper averaged 10, fewer cells than the paper for three
protocols, current step files recorded with an unstated holding current, two very leaky cells,
folder dates that differ from recording dates, a data descriptor that disagrees with the paper, and
a cell (Subject04) whose spikes shrink below -20 mV in its later recordings with nothing to mark it.
