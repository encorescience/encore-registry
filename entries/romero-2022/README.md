# Romero, Merken, Janssen & Davare (2022) from Dryad ns1rn8pvr

Tests findings of [Romero et al. (2022)](https://doi.org/10.7554/elife.65536) on
[Dryad ns1rn8pvr](https://doi.org/10.5061/dryad.ns1rn8pvr), version 203399: spike and trial times of
single units in parietal area PFG of two monkeys, before and after continuous theta-burst stimulation.

This run could read only 100 of the version's 226 files: all of monkey A's and 4 of monkey Y's. The
others are on Dryad but had not been staged. Most claims are about both monkeys and are blocked for
that reason. Testing them needs every file staged and code this notebook does not have: a verdict for each
criterion, the neuron of Figure 3A, and the normalized response of Figure 8.

| Claim | Outcome |
|---|---|
| stms-responsive-neurons | Not reproduced |
| fig2a-immediate-reduction-recovery | Not reproduced, on an assumption |
| fig2b-delayed-reduction-hyperexcitability | Not reproduced, on an assumption |
| fig3a-growing-reduction-no-recovery | Blocked (files not staged) |
| fig3b-waveform-stable | Blocked (data missing) |
| table1-stms-effect-grows | Blocked (files not staged) |
| table1-stms-effect-bonferroni | Blocked (files not staged) |
| table1-baseline-effect-grows | Blocked (files not staged) |
| combined-stms-baseline-effect | Blocked (files not staged) |
| table1-hyperexcitability-stms | Blocked (files not staged) |
| table1-hyperexcitability-baseline | Blocked (files not staged) |
| hyperexcitable-at-least-once | Blocked (files not staged) |
| hyperexcitability-follows-hypoexcitability | Blocked (files not staged) |
| baseline-hyperexcitable-at-least-once | Blocked (files not staged) |
| fig4-stms-reduction-first-10-min | Blocked (files not staged) |
| fig4-stms-reduction-peak | Blocked (files not staged) |
| fig4-baseline-reduction | Blocked (files not staged) |
| figs4-effect-similar-in-both-monkeys | Not reproduced |
| fig5-stms-baseline-correlation | Blocked (files not staged) |
| fig5-correlation-rises-then-falls | Blocked (files not staged) |
| no-effect-on-spike-timing | Blocked (files not staged) |
| fig6-low-frequency-power-reduced | Blocked (files not staged) |
| task-related-neurons | Blocked (files not staged) |
| fig7a-late-task-activity-reduced | Blocked (files not staged) |
| fig7a-early-task-activity-unchanged | Blocked (files not staged) |
| fig7b-task-neurons-stms-reduced | Blocked (files not staged) |
| fig8-most-neurons-reduced-at-90-min | Blocked (files not staged) |
| fig8-average-response-reduced-at-90-min | Blocked (files not staged) |
| fig8-late-activity-reduced-at-90-min | Blocked (files not staged) |
| no-recovery-at-2-hr | Blocked (files not staged) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Checks made: the staged files' SHA-256 against Dryad's list; units and ranges of trial, light and
spike times; that spikes, light and condition codes share a clock (the gap left by the removed pulse
artifact); spikes inside their trials and sorted; no recording deposited twice among the files read;
file clocks against the times in the file names (within 3.8 min, except at two clock restarts).

The outcomes of the two example neurons depend on choices the paper leaves open. With trials aligned 12 ms
after light onset, Figure 2A's is reproduced if the baseline is not subtracted from the response in 0 to 40 ms.
The other five readings without subtraction give partially or not reproduced. With the same alignment, Figure
2B's is partially reproduced if the epochs are counted from the start of each file and the baseline is not
subtracted from the response in 0 to 40 ms, or if 10 min epochs are counted that way and the window is 12 to 40 ms. The combination nearest to
Figure 2B's printed values is one of these. The notebook shows every combination.

Figure 2A's pre-cTBS file is also listed as a post-cTBS file of another neuron, so its level before cTBS may
follow an earlier cTBS.

- `reproduce_romero_2022.ipynb`: the analysis, under a minute.
- `ctbs.py`: loading, grouping files into neurons, epochs, rates and tests, with the source of each
  parameter.

The record, with the reasons and the differences from the paper's method, is
[`attempts/romero-2022-01.yaml`](../../attempts/romero-2022-01.yaml).
