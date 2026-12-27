# Velasquez et al. (2024) from Zenodo record 22553919

Tests the findings of [Velasquez et al. (2024)](https://doi.org/10.3389/fnhum.2024.1384179) on
[Zenodo record 22553919](https://zenodo.org/records/22553919), which holds raw EEG recordings of the
Stroop and Simon tasks, a table of reaction times and Gold-MSI scores, and the training groups.

| Claim | Outcome |
|---|---|
| Across all participants, responses in the Simon task are slower on incongruent than on congruent trials. | Reproduced |
| Across all participants, responses in the Stroop task are slower on incongruent than on congruent trials. | Reproduced |
| The high-training group has a smaller Simon effect (incongruent minus congruent reaction time) than the low-training group, 44.89 against 61.0 ms. | Not reproduced |
| The Stroop effect does not differ between the high- and low-training groups (159 against 163.1 ms). | Reproduced |
| Error rates do not differ between the training groups in congruent or incongruent trials of either task after Bonferroni-Holm correction. | Partially reproduced |
| Reaction times do not differ significantly between the training groups, although the high-training group is numerically faster. | Partially reproduced |
| None of the Gold-MSI scales is significantly related to behavioural performance in the Stroop or Simon task. | Reproduced |
| The congruent and the incongruent ERP waves themselves do not differ between the training groups, on any measure, in either task. | Not reproduced |
| In the Simon task the N100 mean amplitude of the difference wave (incongruent minus congruent) is greater in the high- than the low-training group at Cz and Pz, but not at Fz. | Partially reproduced |
| In the Stroop task the N100 mean amplitude of the difference wave is greater in the high- than the low-training group at Cz and Fz, but not at Pz. | Reproduced |
| The N100 difference wave is positive in the high-training group and negative in the low-training group, so that N100 is smaller on incongruent than congruent trials in the first and larger in the second. | Reproduced |
| In the Simon task the N450 mean amplitude of the difference wave is greater in the high- than the low-training group at Cz and Pz, but not at Fz. | Not reproduced |
| In the Stroop task the N450 mean amplitude of the difference wave does not differ between the training groups. | Reproduced |
| The P200 and P300 mean amplitudes of the difference wave do not differ between the training groups in either task. | Reproduced |
| In the Stroop task the N100 peak amplitude of the difference wave is greater in the high- than the low-training group at Cz and Fz. | Partially reproduced |
| Apart from the Stroop N100 at Cz and Fz, no peak amplitude of the difference wave differs between the training groups. | Not reproduced |
| In the Simon task the N450 peak of the difference wave at Pz comes earlier in the high- than in the low-training group. | Not reproduced |
| Apart from the Simon N450 latency at Pz, no peak latency, area under the curve or slope of the difference wave differs between the training groups. | Not reproduced |
| In the Simon task, over all participants and both conditions, the P300 and N450 peak amplitudes are higher at F8 (right) than at F7 (left). | Reproduced |
| The hemispheric difference in Simon peak amplitude does not depend on training group or congruency; neither interaction with channel is significant. | Reproduced |
| No ERP measure shows a hemispheric difference (F7 against F8) between the training groups after Bonferroni-Holm correction. | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The ERPs are computed from the raw recordings with preprocessing choices the paper does not give, so
every ERP outcome rests on assumptions. Each is shown under fifteen versions of the preprocessing. The
rule for rejecting segments was changed after the first one's results had been seen, for the reason
given in the notebook. Three outcomes depend on that change: the Stroop N100 mean amplitude (reproduced
in four of the fifteen versions, partially in six, not in five), the Stroop N100 peak amplitude
(partially in eight, not in seven) and the P200 and P300 mean amplitudes (reproduced in ten, not in
five). The absence of an interaction between hemisphere and training group (F7 against F8, Simon) is
fragile too: it fails under the rule that removes blinks better. Eight of the fourteen ERP outcomes
change in at least one version, and the notebook lists them before its summary.

The smaller Simon effect of the high-training group comes back, with the paper's means, when error
trials are included, and not on correct trials. The three claims of no difference that are not
reproduced (condition waves, other peak amplitudes, other latencies, areas and slopes) fail on a few of
many tests, and on the slopes or the choice of peak. They are not evidence of particular group
differences. The record of the attempt is
[`attempts/velasquez-2024-01.yaml`](../../attempts/velasquez-2024-01.yaml).

Checks made on the data: channels, sampling rate and trial counts of all 78 recordings; repeated start
times (none); the meaning of the event codes, against the deposited reaction times; the sample, against
Table 1 of the paper; whether rounding decides the ICA of a recording (it did in two, whose fit is
damped for that reason); the scale and latency of the N100, against the supplement; the size of blinks before
and after their correction.

- `reproduce_velasquez_2024.ipynb`: the analysis. It takes about fifteen minutes, most of it reading and
  filtering the recordings.
- `stroop_simon.py`: reading the zip in place, trials from the markers, preprocessing, ERP measures and
  tests. Other notebooks on this record can import it.
- `supplement.py`: the group means of the paper's Supplementary Table 1, shown for comparison only.
