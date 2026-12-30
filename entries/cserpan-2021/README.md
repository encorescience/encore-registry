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
| 10-min reliability, median 100%, 15 of 26 patients at 100% | Reproduced (assumption) |
| 10-min reliability does not differ with age | Reproduced (assumption) |
| Reliability increases with the rate | Reproduced (assumption) |
| 5-min reliability is higher in younger children | Reproduced (assumption, at the threshold, depends on the seed) |
| 5-min reliability is lower than 10-min reliability | Partially reproduced (assumption, depends on the seed) |
| Median frequency, duration and amplitude | Reproduced (assumption) |
| Frequency decreases with age | Reproduced (assumption) |
| Duration and amplitude do not change with age | Reproduced |
| Median signal-to-noise ratio and ripple band activity | Reproduced (assumption) |
| Signal-to-noise ratio improves with age | Reproduced (assumption) |
| Ripple band activity decreases with age | Reproduced (assumption) |
| Signal-to-noise ratio decreases with ripple band activity | Reproduced (assumption) |

Most of the assumptions are about which intervals to use. The dataset has 227, the paper 211, and nothing
marks the difference. The rates and HFO measures use the intervals of Table 1, and the reliability all of
them. The notebook shows both everywhere, with the busiest channel and with the one Table 1 names. Which of
the sets of runs that fit Table 1 equally well is used changes no outcome.

The 5-min age difference lies at the threshold (P = 0.045 under the claim's seed). One pair of intervals of one
patient decides the pooled reading, and in the limit of many permutations P is 0.080 pooled and 0.0499 per pair.
In round 1 the verifier would have called it not reproduced; in round 2, with the limit shown, it agrees with reproduced,
at the threshold. The attempt record gives both views.

The two claims on the 10-min reliability rest on another choice, that an odd last 5-min interval is dropped
when 10-min intervals are formed. A reader amended the claims file to let this decide
([`questions/cserpan-2021.yaml`](../../questions/cserpan-2021.yaml)). With the interval kept, all
deposited runs and pooled products, they would be partially reproduced and not reproduced. With it kept and Table 1's intervals,
the first meets all three values and the second shows no significant difference, so both would be reproduced.

The 5-min reliability is lower than the 10-min one (P = 0.0062), and 8 patients reach 100% with 5-min intervals where 9
to 11 are within tolerance, so that claim is partially reproduced. Its criterion asks for the readings of the two claims
before it, which are the percentile per pair for 5 min and the pooled one for 10 min. Of the five seeds
run, only the claim's own gives a short count. The four others and the limit of many permutations give 9, which would be reproduced, and so would Table 1's
intervals (11) and pooled products for both lengths (9). The outcome was changed from reproduced after a third verification round.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made, which found no problem: ages and sexes against Table 1, the units, index base and filter
(the stored RMS of the events is recovered from the EEG), the first 10 s of the first run against the raw recording
on one derivation (Fz-Cz) in each of the 30 subjects, and copies or overlaps among the runs.

The attempt record is [`attempts/cserpan-2021-01.yaml`](../../attempts/cserpan-2021-01.yaml).

- `reproduce_cserpan_2021.ipynb`: the analysis. It takes about five minutes, one of them streaming 14 GB.
- `hfo.py`: loading the events, the intervals and the EEG, the per-patient measures, MATLAB's rank tests, and
  the test-retest reliability. Other notebooks on this dataset can import it.
