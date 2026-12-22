# Day, Kerrigan, Aoki & Nick (2011) from CRCNS am-1

Tests the findings of [Day et al. (2011)](https://doi.org/10.1152/jn.00468.2011) on
[CRCNS am-1](http://crcns.org/data-sets/aa/am-1) (doi:10.6080/K0SF2T3M), tetrode recordings of HVC in
anesthetized zebra finches with antidromically identified projection neurons. The paper's sample is taken to
be the twelve adult sessions recorded before it was accepted.

| Claim | Outcome |
|---|---|
| results-antidromic-yield | blocked: data missing |
| results-final-sample | partially reproduced (assumption) |
| results-units-and-sessions | partially reproduced (assumption) |
| fig2-hvcx-ensemble | partially reproduced |
| fig3-hvcra-ensemble | partially reproduced |
| fig4-hvcra-burst-captured | reproduced (assumption) |
| results-hvcra-burst-rate | blocked: methods underspecified |
| fig5a-example-latency | reproduced |
| fig5b-collision | reproduced |
| results-latency-hvcx | reproduced (assumption) |
| results-latency-hvcra | reproduced (assumption) |
| results-latency-variability | reproduced (assumption) |
| fig6ab-hvcra-cluster-isolated | partially reproduced |
| fig6c-waveforms-similar | reproduced |
| fig6d-coclustering | partially reproduced |
| fig7-three-hvcx-simultaneous | reproduced |
| fig8-unit-prefers-bos | blocked: data missing |
| fig8-hvcx-precise-to-bos | blocked: data missing |
| fig9ab-active-in-population-bursts | reproduced (assumption) |
| fig9c-hvcx-conditional-probability | reproduced |
| fig9d-hvcra-conditional-probability | reproduced |
| fig9cd-probability-values | not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Checks made on the data: every raw recording used holds the number of samples its metadata states; the stored waveforms
equal the raw trace at the stored event times; each stimulus time falls on an artefact in the raw trace; no recording is
deposited twice; the authors' cluster quality is measured again. The problems found are in the attempt record,
[`attempts/day-2011-01.yaml`](../../attempts/day-2011-01.yaml), with the reasons and the differences from the paper's method.

- `reproduce_day_2011.ipynb`: the analysis. It takes four to nine minutes, most of which can go to streaming 13 raw recordings, depending on the network.
- `hvc.py`: loading of the sessions, a reader for the raw MATLAB acquisition files, cluster quality, antidromic latencies and
  conditional probabilities. Other notebooks on this data set can import it.
