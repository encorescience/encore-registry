# Yasar, Gombkoto et al. (2024) from Zenodo record 11236154

Tests the findings of [Yasar, Gombkoto et al. (2024)](https://doi.org/10.1038/s41467-024-49226-9) that
can be tested on [Zenodo record 11236154](https://zenodo.org/records/11236154): electrode impedances, the
sorted spikes of one of two rats, ensemble variables of both, unit tables of one mouse, and the histology
images of one slice.

| Claim | Outcome |
|---|---|
| Impedance in vitro (54 ± 16 kOhm, 243 contacts) and broken contacts (1.6%) | Reproduced |
| Impedance medians in vivo, Rat 1 and Rat 2 | Reproduced |
| Impedance rises in the first month and is stable afterwards | Partially reproduced |
| Impedance phase between about -9 and -17 degrees | Reproduced |
| Single units have fewer interval violations than multi-units (Rat 2) | Reproduced |
| Unit yield, hippocampus (Rat 2) | Reproduced |
| Unit yield, cortex (Rat 2) | Partially reproduced |
| Tracking durations of single units (Rat 2) | Partially reproduced |
| Mouse: units tracked 277 and 257 days, durations, stable impedance, stable SNR | Reproduced |
| Neuron density 10.9% higher next to the electrode tract | Not reproduced |
| Microglia and astrocyte fluorescence not different next to the tract | Not reproduced |
| 34 and 45 ensembles (Rat 2) | Partially reproduced |
| 11 ensembles mainly hippocampal, 3 mainly prelimbic | Not reproduced |
| Members of Ensemble 12 fire above non-members | Reproduced |
| Ensembles silent for days with all members detectable | Partially reproduced |
| Inter-areal ensembles silent for weeks | Reproduced |
| Ensembles live 4 days, their neurons 24 | Reproduced |
| Some ensembles significantly activated during ripples (Rat 2) | Not reproduced |
| Activation of short-lived against long-lived ensembles | Reproduced |
| Lifetime of strongly against weakly activated ensembles | Partially reproduced |
| Composition of the two groups | Partially reproduced |
| Signal quality, waveform stability, LFP, head direction, insertion tests (13 claims) | Blocked: data missing |
| Cross-sectional area per contact against other electrodes | Blocked: methods underspecified |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and
the differences from the paper's method.

Outcomes marked Rat 2 describe that rat alone. The paper's values pool two rats, and the other rat's spikes are not in the
record.

Two reproduced numbers depend on choices of the paper's code. The 4-day median ensemble lifetime becomes 2 days without the
60 s bins that straddle two sessions, and the median ripple activation of 26.5 becomes 23.1 when ripples that are probably listed
twice are merged. The direction of the difference is the same in both cases.

The histology outcomes differ because the paper's script reads the image with row and column swapped, so
its rings, and the samples deposited from them, are not around the electrode tract.

Checks made on the data: every file read matches the archive's MD5; the spike counts, activation
strengths, ensemble members and share of detectable members stored for Rat 2 all follow from its spikes;
population activity changes at the assumed session boundaries; hippocampal spikes peak at the ripple
times. Of the ripples, 190 pairs lie within 20 ms of each other and are probably the same events. For Rat 1 only derived variables are stored, and these checks cannot be made.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/yasar-2024-01.yaml`](../../attempts/yasar-2024-01.yaml).

- `reproduce_yasar_2024.ipynb`: the analysis. It takes about five minutes, most of it reading the files.
- `ufte.py`: loading the record, and the paper's measures of impedance, units, ensembles and histology.
