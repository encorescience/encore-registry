# Farrokhi and Erfanian (2020) from CRCNS mc-1

Tests the findings of [Farrokhi and Erfanian (2020)](https://doi.org/10.1088/1741-2552/ab848b) on
[CRCNS mc-1](https://doi.org/10.6080/K0FN14DZ), the ECoG and wrist positions of one macaque in 10
ipsilateral, 10 contralateral and 6 bilateral sessions of reaching for food.

| Claim | Outcome | Rests on an assumption |
|---|---|---|
| fig4-informative-sites-low-bands | Reproduced | yes |
| fig4-high-bands-widespread | Reproduced |  |
| fig4-ipsi-contra-maps-differ | Partially reproduced | yes |
| fig5-lda-patterns-differ | Reproduced | yes |
| fig5-idle-weights-opposite-sign | Reproduced |  |
| fig6-lda-separates-states | Reproduced |  |
| fig7-erd-theta-alpha-beta | Reproduced |  |
| fig7-weak-ers-delta | Partially reproduced |  |
| fig7-ers-gamma-after-movement | Not reproduced |  |
| fig8-contra-better-high-bands | Reproduced | yes |
| fig8-ipsi-better-low-bands | Partially reproduced | yes |
| fig8-ipsi-best-bands | Partially reproduced | yes |
| fig8-contra-best-bands | Partially reproduced | yes |
| fig9a-ipsi-example | Partially reproduced | yes |
| fig9b-contra-example | Not reproduced | yes |
| fig10-contra-reach-example | Blocked, metadata insufficient |  |
| fig11ab-r-all-above-diagonal | Partially reproduced | yes |
| fig11ab-nrms-below-diagonal | Partially reproduced |  |
| fig12-ipsi-performance | Reproduced | yes |
| fig12-ipsi-improvement | Partially reproduced | yes |
| fig12-contra-performance | Partially reproduced | yes |
| fig12-contra-improvement | Partially reproduced |  |
| fig12-unilateral-nrms | Reproduced | yes |
| fig12-unilateral-nrms-improvement | Reproduced | yes |
| ipsi-contra-no-difference | Reproduced | yes |
| fig13-bilateral-example | Partially reproduced | yes |
| fig11c-bilateral-better-than-others | Reproduced | yes |
| fig14-right-hand-performance | Partially reproduced | yes |
| fig14-left-hand-performance | Partially reproduced | yes |
| fig14-average-performance | Reproduced | yes |
| fig14-right-hand-improvement | Partially reproduced |  |
| fig14-left-hand-improvement | Partially reproduced | yes |
| left-right-hand-no-difference | Partially reproduced | yes |
| fig15-right-hand-lda-pls-better | Partially reproduced | yes |
| fig15-left-hand-lda-pls-better | Partially reproduced | yes |
| fig15-lda-pca-no-difference | Reproduced |  |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The paper links no code and leaves open how movement is labelled, how the cross-validation folds are
formed, the state of the Kalman filter, the mutual information estimator and the test behind most
p-values. Every reading was run. An outcome that rests on an assumption is one that changes with the
reading, and is given under the best supported one.

Checks made on the data: channel count, sampling rates, durations, missing values and scaling
against the description; that ECoG and motion share a clock in every session, by decoding movement
with the labels shifted in time; that no recording is deposited twice; that the channel order is
consistent with the electrode numbering of Figure 1(c); and which sessions the paper's example
figures show. The mean of the AR spectrum over a band was checked against 20000 frequencies. The files of four
bilateral sessions name the two hands the other way round from the other two. The names in those four
are the likely wrong ones, and the results per hand are given with them exchanged. This and the
other problems found are in the attempt record,
[`attempts/farrokhi-2020-01.yaml`](../../attempts/farrokhi-2020-01.yaml).

- `reproduce_farrokhi_2020.ipynb`: the analysis, about 25 minutes.
- `mc1.py`: streams the archive's one tar.gz a session at a time and computes the log band power of
  an autoregressive model. Other notebooks on this dataset can import it.
- `decode.py`: the decoders, tests and measures, with every assumption in its docstring.
- `judge.py`: runs the readings of a claim and applies its criterion.
