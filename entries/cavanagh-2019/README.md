# Cavanagh, Bismark, Frank & Allen (2019) from OpenNeuro ds003474

Tests the findings of [Cavanagh et al. (2019)](https://doi.org/10.1162/cpsy_a_00024) on
[OPENNEURO:ds003474](https://openneuro.org/datasets/ds003474/versions/1.1.0), snapshot 1.1.0: EEG of a
probabilistic selection task in 75 controls and 46 students with high depression scores.

| Claim | Outcome |
|---|---|
| table1-symptom-scores | Reproduced |
| table1-sex-differs-age-does-not | Reproduced |
| table1-performance-no-group-difference | Reproduced |
| anxiety-depression-correlated | Blocked (data missing) |
| fig2a-anxiety-learning-bias | Reproduced |
| fig2a-anxiety-nogo-learning | Reproduced |
| fig2a-anxiety-go-learning-null | Reproduced |
| depression-learning-null | Blocked (data missing) |
| learning-bias-specific-to-anxiety | Blocked (data missing) |
| fig2b-anxiety-rt-bias | Reproduced |
| fig2b-anxiety-nogo-rt | Reproduced |
| fig2b-anxiety-go-rt-null | Reproduced |
| depression-rt-null | Blocked (data missing) |
| rt-specific-to-anxiety | Blocked (data missing) |
| ctl-behaviour-null | Blocked (data missing) |
| model-comparison | Reproduced |
| table1-gain-learning-rate | Not reproduced |
| table1-other-parameters-null | Reproduced |
| model-parameters-symptoms-null | Blocked (data missing) |
| erp-amplitudes-no-group-difference | Reproduced |
| fig3a-frn-anxiety-null | Reproduced |
| fig3b-rewp-depression | Blocked (data missing) |
| fig3-other-erp-symptom-null | Blocked (data missing) |
| fig3b-rewp-depression-specific | Blocked (data missing) |
| eeg-pe-coupling-no-group-difference | Reproduced |
| fig3cd-pe-coupling-robust | Reproduced |
| fig3c-frn-pe-anxiety | Partially reproduced |
| fig3cd-other-coupling-symptom-null | Blocked (data missing) |
| fig3c-frn-pe-anxiety-specific | Blocked (data missing) |
| frn-pe-learning-bias | Reproduced |
| frn-pe-go-not-nogo | Partially reproduced |
| fig4ab-theta-and-delta | Reproduced |
| fig4c-theta-anxiety | Reproduced |
| fig4d-delta-depression | Blocked (data missing) |
| fig4-cross-correlations-null | Blocked (data missing) |
| fig4e-theta-learning-bias | Reproduced |
| fig4e-theta-nogo-not-go | Not reproduced |
| delta-learning-null | Reproduced |
| ctl-power-learning-null | Reproduced |
| sobel-mediation-null | Reproduced |
| fig5a-ctl-punishment-pe-source | Blocked (not runnable) |
| fig5ab-ctl-pe-split-erps | Reproduced |
| fig5a-dep-anxiety-source | Blocked (not runnable) |
| fig5b-ctl-reward-pe-source | Blocked (not runnable) |
| fig5be-dep-depression-source | Blocked (data missing) |
| fig5cd-quartile-erps | Blocked (data missing) |
| fig5e-topography-over-time | Blocked (data missing) |
| unique-variance-unchanged | Blocked (data missing) |
| unique-variance-exceptions | Blocked (data missing) |
| power-pe-coupling-weaker | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The dataset has the BDI total but not the two subscales that make up the paper's depression score, so the
19 claims that use the score are blocked. In the event files the labels of the left and right response
keys are swapped; use `keypad2` as left.

Checks made: group sizes and score ranges, distinct checksums of all recordings, trial counts and response
times, the reward probabilities implied by the response keys, the delay of the feedback after the
response, the files of the two snapshots, and a feedback-locked response in every recording. At least 56 of the
122 recordings are short of full rank as deposited, as channels interpolated beforehand would leave them; the
files do not say which channels.

The preprocessing was checked by repeating it with three changes: the distance in FASTER's bad channel rule, no more ICA
components than the rank of the data, and EEGLAB's runica in place of Picard. In the tests repeated,
only the outcome of fig3a-frn-anxiety-null changes: it would fail with runica.

The attempt record is [`attempts/cavanagh-2019-01.yaml`](../../attempts/cavanagh-2019-01.yaml).

- `reproduce_cavanagh_2019.ipynb`: the analysis, between 40 and 75 minutes on 4 CPUs depending on the machine, most of it
  the ICA of 122 recordings, streamed from the archive. OpenBLAS and NumPy are held to AVX2 instructions, because
  the ICA amplifies rounding that otherwise differs between processors.
- `pst.py`: loading, trial tables, the learning model, the EEG preprocessing with its variants, and the
  statistics. Other notebooks on this dataset can import it.
