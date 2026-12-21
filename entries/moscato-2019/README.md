# Moscato et al. (2019) from EBRAINS dataset YFQ9-MCP

Tests the findings of [Moscato et al. (2019)](https://doi.org/10.3389/fncel.2019.00084) that can be
tested on [EBRAINS YFQ9-MCP](https://doi.org/10.25493/YFQ9-MCP), version v1. The dataset holds four
fastigial units, one per mouse, each recorded for about 10 min with 300 air puffs at 0.5 Hz, from
the optogenetics experiments. The paper's 51 units, spontaneous periods, TSS, pharmacology,
stability controls and slice recordings are not in it.

| Claim | Outcome |
|---|---|
| Spontaneous rate 8.19 +/- 0.99 Hz | Reproduced (4 units) |
| Latencies and durations of initial bursts | Partially reproduced (2 units) |
| Latency and duration of initial pauses | Blocked: no pause-first unit responds above chance |
| Light changes the pause, not the peak | Blocked: nothing marks when the light was on |
| Light changes the oscillation frequency | Blocked: nothing marks the light, and no low-frequency units in the control period |
| Response categories, burst-pause and pause-burst responses, oscillation clusters and their relations | Blocked: too few units |
| Pharmacology, TSS changes, stability controls, Lorentzian fits, light during TSS, ChR2 in slices | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Nothing in the files marks when the laser was on, so the claims on light are blocked; the
notebook shows what each split of the recordings into control and light would give. Two of the
four units (mice 3 and 4) have no response to the puff above chance, and only mice 1 and 2 are used
for the response claims. The record, with the reasons and the
differences from the paper's method, is
[`attempts/moscato-2019-01.yaml`](../../attempts/moscato-2019-01.yaml).

- `reproduce_moscato_2019.ipynb`: the analysis. It takes about two to four minutes, most of it streaming
  channel 14 and the stimulus store from the four 1.9 GB tank files.
- `dcn.py`: reading the TDT tanks and SpikeTrain files from the EBRAINS data proxy into memory,
  spike sorting across the whole block, PSTH responses, the PSTH autocorrelation, and the
  comparisons with light.

Checks made on the data (in the notebook's `sanity` cells): the files and stores of each tank;
the number and timing of puffs and their pulses; that the SpikeTrain file is the first third of
the tank block, on the same clock and channel; that threshold crossings recover SpikeTrain's
sorted spikes; that spike amplitude stays within 20% over each block; that the four recordings are
distinct; that spikes are locked to the puffs (shown for mice 1 and 2, not for mice 3 and 4); and
that the helper finds known bursts and pauses in synthetic spikes.
