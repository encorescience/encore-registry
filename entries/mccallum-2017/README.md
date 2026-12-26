# McCallum et al. (2017) from SPARC dataset 48

Tests the findings of [McCallum et al. (2017)](https://doi.org/10.1038/s41598-017-10639-w) that can be tested on
[SPARC:48](https://sparc.science/datasets/48), version 1 ([doi:10.26275/t4ng-2zm6](https://doi.org/10.26275/t4ng-2zm6)). It
holds seven raw recordings of the glossopharyngeal nerve of one rat, with 11 hypoxia events on days 7, 10 and 16 after
implant. The paper's other experiments (vagus and sciatic nerves, impedance, bench tests, histology) are not in it.

| Claim | Outcome | Leading reading |
|---|---|---|
| fig3c-two-groups | Not reproduced (assumption) | 0 of 3 days within the overlap limits |
| fig3d-group1-falls | Reproduced (assumption) | -6.00 spikes/s, p = 3.3e-05 |
| fig3d-group1-recovers | Reproduced (assumption) | +4.40 spikes/s, p = 9.7e-05 |
| fig3d-group1-returns-to-baseline | Not reproduced (assumption) | -0.93 spikes/s, p = 0.030 |
| fig3d-group2-rises | Reproduced | +5.65 spikes/s, p = 0.0005 |
| fig3d-group2-recovers | Reproduced | -3.99 spikes/s, p = 0.00049 |
| fig3d-group2-above-baseline | Partially reproduced (assumption) | +0.71 spikes/s, p = 0.063 |
| fig3-hypoxia-repeatable-days | Reproduced (assumption) | 3 of 3 days, 11 of 11 events |
| table1-refractory-below-017 | Not reproduced (assumption) | 2 of 6 fractions below 0.17 |
| table2-group1-more-undetected | Reproduced (assumption) | 3 of 3 days |
| table2-few-censored-overlapping | Partially reproduced (assumption) | 8 of 12 fractions within limits |
| fig4a-pc-stable | Partially reproduced (assumption) | 4 of 6 group and day pairs (3 of 6 in common components) |
| fig4b-crosscorrelation-trend | Reproduced (assumption) | slope 19.1 Hz per s, p = 0.0066 |
| fig4cd-refractory-day10 | Not reproduced (assumption) | 96 violations in Group 1, 13 in Group 2 |
| methods-five-components | Not reproduced | 96.5% to 98.2% with T1 |
| snr-above-10db | Partially reproduced | one nerve only, all above 10 dB |
| 14 claims on other experiments | Blocked, data missing | |

"Assumption" marks an outcome that rests on a choice the paper leaves open, and the attempt record names it for each claim. For 8
claims it is the spike threshold, which the paper calls "user-specified" and does not give. For 7 (fig3c-two-groups and the claims on Figure 4 and Tables 1 and 2) it is the use of
the fuzzy c-means clusters, while the paper may have used clusters separated by hand. Three comparisons (fig3d-group1-recovers, fig3d-group1-returns-to-baseline and fig3d-group2-above-baseline) also rest on where the 5 s recovery interval lies, the second of
them on how the rate is measured, and the third on whether the recordings of a day are clustered together and on the place of the 2 s window. A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Checks made on the data: the number of events per day (11 in all, as in the paper), the recovery time after each event (only
recordings 1 and 2 are too short, as the paper says of its experiments 1 and 2), the sampling rate, bandwidth and timestamps, which
channel holds the nerve, whether the response follows the trigger, whether spikes are detected twice, and the ported quality measures on made-up spikes.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/mccallum-2017-01.yaml`](../../attempts/mccallum-2017-01.yaml).

- `reproduce_mccallum_2017.ipynb`: the analysis. It takes two to three minutes, and prints its time at the end.
- `cnt_rhd.py`: reads the Intan files from the archive, as a stream.
- `cnt_sort.py`: filtering, spike detection, fuzzy c-means, firing rates, and the UltraMegaSort2000 quality measures.
