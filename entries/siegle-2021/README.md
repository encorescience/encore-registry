# Siegle, Jia et al. (2021) from dandisets 000021 and 000022

Tests the findings of [Siegle, Jia et al. (2021)](https://doi.org/10.1038/s41586-020-03171-x) on the 58 passive viewing
sessions in [DANDI:000021](https://dandiarchive.org/dandiset/000021/0.251116.2246) and
[DANDI:000022](https://dandiarchive.org/dandiset/000022/0.251116.2247).
[DANDI:000253](https://dandiarchive.org/dandiset/000253/0.240923.1441) names the paper as a related resource but holds a later
experiment, and no claim rests on it.

| Claim | Outcome |
|---|---|
| methods-sessions-passing-qc | reproduced |
| survey-total-units | reproduced |
| methods-probes-ccf | reproduced |
| methods-area-targeting | partially reproduced |
| ed1jk-units-per-experiment | reproduced |
| fig1g-receptive-fields | partially reproduced |
| fig2-sharp-peak-pairs | reproduced |
| fig2d-v1-leads-lm-example | reproduced |
| fig2-neighbour-offsets-across-mice | partially reproduced |
| ed7a-offset-spread | partially reproduced |
| ed7c-v1-leads-am-follows | partially reproduced |
| ed7d-median-offset-vs-hierarchy | reproduced |
| fig2f-directionality-vs-anatomy | reproduced |
| ed7e-distance-does-not-explain | blocked (metadata insufficient) |
| ed7fg-absent-in-spontaneous | reproduced |
| ed8-total-hierarchy-score | partially reproduced |
| fig3c-latency-hierarchy | reproduced |
| ed9a-latency-pairs | partially reproduced |
| fig3f-rf-size-hierarchy | reproduced |
| ed9d-rf-size-pairs | partially reproduced |
| fig3i-modulation-index-hierarchy | reproduced |
| ed9e-modulation-index-pairs | not reproduced |
| ed9fg-intrinsic-timescale-not-correlated | reproduced |
| fig3l-response-decay-timescale-hierarchy | reproduced |
| ed9h-response-decay-pairs | not reproduced |
| fig3-unit-counts | not reproduced |
| ed9bc-spontaneous-latency | reproduced |
| ed9ij-firing-rate-not-correlated | reproduced |
| ed10b-layerwise-hierarchy | reproduced |
| ed10b-layers | not reproduced |
| ed10ce-superficial-lead-deep | reproduced |
| anatomical-hierarchy-order | reproduced |
| fig4b-behaviour-performance | blocked (data missing) |
| fig4e-behaviour-latency-hierarchy | reproduced |
| fig4f-change-modulation-hierarchy | reproduced |
| ed9k-cmi-hit-not-miss | reproduced |
| ed9lmn-other-responses-not-correlated | reproduced |
| fig4h-decoder-behaviour-hierarchy | reproduced |
| ed9p-decoders-above-chance | reproduced |
| link-unit-tables | reproduced |
| methods-gaze-stability | partially reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Where the Methods and the published code disagree, the Methods decide the outcome and the code is shown as a variant. The unit counts and
layer differences of the paper, and its pairs of areas but for one, follow its code with the authors' latency table. The pair left (LM-AL in receptive
field size) agrees only with the code's definitions and a latency over all flashes, and no single set of definitions brings every claim to the paper's values. Seven outcomes depend on this choice (fig1g, fig3-unit-counts, ed9a, ed9d,
ed9e, ed9h and ed10b-layers); they show a discrepancy between the paper's text and its code and are not evidence against its findings.

The paper used 25 of the 26 mice with the Functional Connectivity set, and the files do not say which. The results of Figure 2 and of
Extended Data Figures 7a, 7c, 7d and 8 that combine mice are shown with every mouse left out in turn: fig2-neighbour-offsets-across-mice,
ed7c-v1-leads-am-follows and ed8-total-hierarchy-score change outcome with some of them.

The absence of the hierarchy during the grey screen (ed7fg-absent-in-spontaneous) is a result of not detected: with as few peaks, the gratings
give correlations as low as the one seen in 4.1 to 5.3% of draws.

Checks made on the data: counts of sessions, mice, genotypes, probes and units; repeated sessions, unit ids and spike counts;
sorted spike times; ranges of every unit metric used; and the response to flashes and to gabor position in each session, which shows
that spikes and stimuli share a clock.

- `survey_and_hierarchy.ipynb`: the survey, Figures 1 and 3, Extended Data Figures 1, 9 and 10, and the problems found in the files.
- `cross_correlograms.ipynb`: Figure 2 and Extended Data Figures 7, 8 and 10.
- `behaviour_tables.ipynb`: Figure 4 and Extended Data Figure 9, from the tables in the authors' repository, and a check of
  [DANDI:000713](https://dandiarchive.org/dandiset/000713/0.240702.1725), which does not hold the paper's behaviour sessions as far as its dates and trial tables show.
- `earlier_findings.ipynb`: the findings of the earlier attempt siegle-2021-01 that this one did not report, checked again by the reconcile run.
- `siegle.py`: loading, the unit metrics and the jitter-corrected cross-correlogram.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/siegle-2021-02.yaml`](../../attempts/siegle-2021-02.yaml).
