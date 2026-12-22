# Kepecs, Uchida, Zariwala & Mainen (2008) from CRCNS ofc-2

Tests the findings of [Kepecs et al. (2008)](https://doi.org/10.1038/nature07200) on
[CRCNS ofc-2](http://dx.doi.org/10.6080/K0FT8HZ2), 561 single units of the orbitofrontal cortex of three rats that
categorized odour mixtures. 23 claims are reproduced, 9 partially, 1 not, and 3 are blocked. Four of the reproduced
claims are simulations of the paper's models and use no data.

| Claim | Outcome |
|---|---|
| `fig1c-psychometric` | reproduced |
| `fig1d-accuracy-by-difficulty` | reproduced |
| `fig2bcd-example-neuron` | blocked (metadata insufficient) |
| `fig2ef-difficulty-counts` | partially reproduced |
| `fig2ef-tuning-curves` | reproduced |
| `fig3ab-example-neuron` | reproduced |
| `fig3e-selectivity-5644` | partially reproduced |
| `fig3f-selectivity-6832` | partially reproduced |
| `fig3cd-larger-difference-easier` | reproduced |
| `fig4bcd-confidence-model` | reproduced |
| `suppfig7-model-robust` | reproduced |
| `suppfig2c-model-beyond-stimulus` | reproduced |
| `suppfig6-race-model` | reproduced |
| `fig4e-example-pattern` | reproduced |
| `fig4f-example-accuracy` | reproduced |
| `suppfig2a-example-beyond-stimulus` | reproduced |
| `suppfig2b-population-beyond-stimulus` | reproduced |
| `fig4g-negative-count` | partially reproduced |
| `fig4g-population-pattern` | reproduced |
| `fig4h-accuracy-by-rate` | reproduced |
| `methods-top-rates-chance` | reproduced |
| `positive-count` | partially reproduced |
| `suppfig4a-example-positive-neuron` | reproduced |
| `suppfig4c-positive-pattern` | reproduced |
| `suppfig4d-positive-accuracy` | reproduced |
| `suppfig3c-concordant-sides` | partially reproduced |
| `suppfig3d-easier-stronger` | reproduced |
| `suppfig8-difficulty-outcome-correlation` | reproduced |
| `suppfig8-selectivity-counts` | not reproduced |
| `suppfig5a-example-history` | partially reproduced |
| `example-history-model-comparison` | reproduced |
| `suppfig5b-history-counts` | partially reproduced |
| `suppfig5b-history-weights` | reproduced |
| `history-model-comparison` | partially reproduced |
| `fig5c-reinitiation-pattern` | blocked (data missing) |
| `reinitiation-task-accuracy` | blocked (data missing) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

Checks that were made: the archive's MD5; counts of sessions, units and trials against the description and the paper;
units and ranges of every time used; the clock shared by spikes and events in each session, to within a few seconds
(selectivity for the side chosen is largest near the choice; an offset near half a second would not show); the rewarded side of each mixture; and spike trains shared between units. The
problems found, with the reasons for each outcome and the differences from the paper's method, are in
[`attempts/kepecs-2008-01.yaml`](../../attempts/kepecs-2008-01.yaml).

- `reproduce_kepecs_2008.ipynb`: the analysis, about 7 minutes.
- `ofc2.py`: loading the archive as a stream, firing rates before the outcome, the ROC indices with their permutation
  tests, the regression on past outcomes, and the two decision models. Other notebooks on this dataset can import it.
