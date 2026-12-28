# Forger, Paydarfar & Clay (2011) from PhysioNet sgamp

Tests the findings of [Forger et al. (2011)](https://doi.org/10.1371/journal.pcbi.1002089) that can be tested on
[PHYSIONET:sgamp](https://physionet.org/content/sgamp/1.0.0/), version 1.0.0, which holds the membrane potential and stimulus
current of 8 squid giant axons in 170 trials. The paper's claims on the Hodgkin and Huxley model are computed from its equations.

| Claim | Outcome |
|---|---|
| Optimized stimulus has about 40% less RMS current than a 4 msec pulse | Not reproduced (11 or 60%) |
| It has an oscillatory component before the final depolarization | Reproduced |
| Optimized stimulus has about 22% less RMS current than a 10 msec hyperpolarizing pulse | Not reproduced (5 or 33%) |
| Stimuli made of synaptic conductances are similar | Reproduced |
| The similarity index is near Gaussian | Reproduced |
| Every spike follows a segment above 2 SD | Reproduced, on an assumption (six spikes, two axons) |
| Two phases, hyperpolarizing then depolarizing | Not reproduced, on two assumptions (one of two axons) |
| The maximum comes within a few msec of the spike | Reproduced, on an assumption (two axons) |
| Early depolarization in some axons only | Not reproduced, on an assumption (both axons have it) |
| The results of Figure 3 hold in all seven axons | Partially reproduced (two axons, two of four parts) |
| Two local minima, the depolarizing one with 38% less RMS current | Partially reproduced (51 to 55%) |
| The model's optimum matches the recorded average | Not reproduced, on an assumption (one of two axons) |
| The two phases have about the same amplitude, unlike with inhibitory currents only | Partially reproduced, on an assumption (only the first half can be tested) |
| The revised model lacks the early phase and matches an axon | Partially reproduced |
| The 100 sec example trial, the replayed average, equal-RMS pulses, model waveforms (four claims) | Blocked: data missing |
| Inhibitory currents only (two claims) | Blocked: data missing |
| 20 msec currents and raised internal pH (four claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the
paper's method.

All eight axons in the dataset fire on their own, and only nine noise trials have the paper's rate of 0.05 to 1 Hz. The averages rest on
the six spikes in them that followed a silence in axons with at least two. The claims on spikes above 2 SD and
the time of the maximum hold under this rule and fail, or hold in half of the axons, when every spike of the same trials counts. The
notebook also shows a wider selection of 143 spikes in all eight axons.

The noise starts again after 10.004 sec in nearly every long trial, and two of the four spikes of axon 2 follow the same stretch of it. The
claim on the two phases counts that stretch once, because an SEM supposes independent samples. The trough of axon 2 is then 1.8 SEM deep,
short of the 2 required, and one of two axons has the two phases. Counted twice, the trough is 2.8 SEM deep and the claim would be reproduced,
as it was recorded until the third verification round. The margin is small, and with the wider selection 7 of 8 axons have the two
phases, so this is weak evidence against the paper. The repeat changes no other outcome.

Checks made: the SHA-256 of every file; sampling rates, units and ranges; the decay constants against the autocorrelation of the
current; the balance of the current; the listed RMS currents against the traces; repeated stimuli, between and within trials; the spike detector's settings, the
limits of the noise and the voltage around the six spikes.

The attempt record is [`attempts/forger-2011-01.yaml`](../../attempts/forger-2011-01.yaml).

- `reproduce_forger_2011.ipynb`: the analysis, about three minutes.
- `squid.py`: loads the trials in mV and uA/cm2, finds spikes and takes spike-triggered averages. Other notebooks on this dataset can
  import it.
- `hhopt.py`: the Hodgkin and Huxley model and its minimum-RMS stimuli.
