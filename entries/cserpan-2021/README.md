# Cserpan et al. (2021) from OpenNeuro ds003555

Tests the findings of [Cserpan et al. (2021)](https://doi.org/10.1093/braincomms/fcab052) on
[OpenNeuro ds003555](https://openneuro.org/datasets/ds003555/versions/1.0.1), snapshot 1.0.1: scalp EEG of
30 children with epilepsy, cut into 5-min intervals of N3 sleep, with the detected high-frequency
oscillations (HFOs).

| Claim | Outcome |
|---|---|
| The dataset's subjects are the patients of Table 1 | Reproduced |
| Median HFO rate 0.77 per min | Reproduced (assumption) |
| Rates are higher under 7 years | Reproduced |
| No difference between focal and generalized epilepsy | Reproduced |
| No difference between structural and genetic aetiology | Reproduced |
| Patients with CSWS have the highest rates | Reproduced |
| No correlation with seizure frequency | Reproduced |
| Linear model: CSWS and age | Reproduced (assumption) |
| Linear model: not seizure frequency or ripple band activity | Reproduced |
| 10-min reliability, median 100%, 15 of 26 patients at 100% | Partially reproduced (assumption) |
| 10-min reliability does not differ with age | Not reproduced (assumption, depends on the seed) |
| Reliability increases with the rate | Reproduced |
| 5-min reliability is higher in younger children | Reproduced (assumption, depends on the seed) |
| 5-min reliability is lower than 10-min reliability | Reproduced |
| Median frequency, duration and amplitude | Reproduced (assumption) |
| Frequency decreases with age | Reproduced (assumption) |
| Duration and amplitude do not change with age | Reproduced |
| Median signal-to-noise ratio and ripple band activity | Reproduced (assumption) |
| Signal-to-noise ratio improves with age | Reproduced (assumption) |
| Ripple band activity decreases with age | Reproduced |
| Signal-to-noise ratio decreases with ripple band activity | Reproduced (assumption) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and
the differences from the paper's method. The two claims on the 10-min reliability that are not fully
reproduced give the paper's own numbers when an odd last 5-min interval is dropped. The claims file
does not let that variant decide, and a reader has been asked about it.

The assumption is about which intervals to use. The dataset has 227, the paper 211, and nothing marks the
difference. The rates and HFO measures use the intervals of Table 1, and the reliability all of them. The
notebook shows both everywhere.

Checks made, which found no problem: ages and sexes against Table 1, the units, index base and filter
(the stored event amplitudes are recovered from the EEG), the runs against the raw recordings in all 30
subjects, and copies or overlaps among the runs.

The attempt record is [`attempts/cserpan-2021-01.yaml`](../../attempts/cserpan-2021-01.yaml).

- `reproduce_cserpan_2021.ipynb`: the analysis. It takes about three minutes, one of them streaming 14 GB.
- `hfo.py`: loading the events, the intervals and the EEG, the per-patient measures, MATLAB's rank tests, and
  the test-retest reliability. Other notebooks on this dataset can import it.
