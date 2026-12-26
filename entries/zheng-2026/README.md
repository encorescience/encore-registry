# Zheng et al. (2026) from OpenNeuro ds008610

Tests the findings of [Zheng et al. (2026)](https://doi.org/10.1038/s41467-026-75826-8) on
[OPENNEURO:ds008610](https://openneuro.org/datasets/ds008610/versions/1.0.0), which holds local field
potentials (LFP) recorded in the thalamic nucleus VPL of two macaques during focused ultrasound (FUS)
and tactile stimulation. The dataset has no spikes, no control without ultrasound and no fMRI. Claims
on those use the paper's source data on
[Figshare](https://doi.org/10.6084/m9.figshare.32329938.v1) where it holds them, and are blocked
where it does not.

| Claim | Outcome |
|---|---|
| The deposited traces are averages of recordings in this dataset (link, added by this attempt) | Partially reproduced |
| Tactile stimulation changes LFP power at its onset and offset | Reproduced |
| FUS evokes a negative deflection and a rebound, absent without FUS | Reproduced |
| The LFP amplitude is larger for tactile stimulation than for FUS | Not reproduced |
| The LFP valley and peak come sooner for tactile stimulation | Partially reproduced |
| FUS raises broadband, delta, theta and alpha power, mainly below 10 Hz | Reproduced |
| FUS does not raise gamma power, and raises beta only at 100 ms | Not reproduced |
| The power increase is stronger in the first half of FUS | Reproduced |
| Band powers in four windows (Figure S4) | Partially reproduced |
| Tactile and FUS power differ in time course in all bands | Reproduced |
| FUS on the insula raises delta and theta power in the VPL | Reproduced |
| Time to valley differs between FUS on the insula and on the thalamus | Not reproduced |
| FUS on the insula evokes responses similar to FUS on the VPL | Partially reproduced |
| Response latencies are typically 100 ms or more | Partially reproduced |
| FUS raises the firing rate at nearly all 32 channels (source data) | Reproduced |
| Spiking is sustained for FUS and brief for tactile stimulation (source data) | Reproduced |
| FUS-responsive units have a lower baseline rate (source data) | Reproduced |
| FUS-responsive units have a higher maximum rate (source data) | Partially reproduced |
| Rates after stimulation equal those before (source data) | Reproduced |
| FUS on the insula raises spiking in the VPL (source data) | Partially reproduced |
| BOLD in the VPL is larger and earlier than in the insula (source data) | Partially reproduced |
| Fractions of responsive units, and no locking to the pulses | Blocked: data missing |
| fMRI maps and tests, targeting, simulations, correspondence (eight claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and
the differences from the paper's method.

Many outcomes rest on an assumption about a method the paper leaves open, such as the runs,
trials and channels used, the window searched for the tactile peak, whether the peak must follow the valley, and power computed on the run average. The notebook
shows the other readings. The attempt record, with the reasons and the differences from the paper's
method, is [`attempts/zheng-2026-01.yaml`](../../attempts/zheng-2026-01.yaml).

Checks made on the data: recordings deposited twice, sampling rate and duration against the sidecars,
trial counts and windows, empty channels, the clock of the event tables against the LFP (a response
stands out at the true onsets in 35 of 42 recordings, and five of the other seven are runs that the
paper averaged around the same onsets), and the match between the dataset and the paper's deposited traces, which shows that the
paper left some trials out of its averages.

- `reproduce_zheng_2026.ipynb`: the analysis. It takes about three minutes, most of it streaming.
- `vpl_fus.py`: loading the recordings and the source data, filtering, spectra, and the measures of
  the LFP and of the deposited firing rates. Other notebooks on this dataset can import it.
