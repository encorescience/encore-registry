# Chang, Finkel, Xu & O'Connor (2024) from dandiset 000232

Tests the findings of [Chang et al. (2024)](https://doi.org/10.7554/eLife.92620) on
[DANDI:000232](https://dandiarchive.org/dandiset/000232/0.240510.2038). It holds 49 silicon probe
recordings from S1, S2, MM, ALM and AMM of mice that switch between responding to touch and to
light, and 130 behavior sessions with optogenetic inhibition, in that task and in a simple tactile
detection task. All 49 claims could be tested. 40 are reproduced, 8 partially, and 1 is not.

| Claim | Source | Outcome |
|---|---|---|
| `fig1d-trial-outcomes` | Figure 1d and its legend | Reproduced |
| `fig1d-performance-equal` | Results, first section, paragraph 2 | Reproduced |
| `fig1-lick-onsets-after-stimulus` | Results, first section, paragraph 4 | Reproduced |
| `fig1g-alm-gating` | Discussion, paragraph 3 | Partially reproduced |
| `fig1s1k-amm-visual` | Results, inhibition section, paragraph 1 | Reproduced |
| `fig1s2b-rates-span-orders` | Results, first section, paragraph 3 | Reproduced |
| `fig1h-thit-tcr-discriminability` | Results, first section, paragraph 4 | Partially reproduced (depends on the seed) |
| `fig1h-enhanced-when-relevant` | Results, first section, paragraph 4 | Reproduced |
| `disc-thit-tfa-similar` | Discussion, paragraph 2 | Reproduced (depends on the seed) |
| `disc-no-lick-mostly-cr` | Discussion, paragraph on no-lick trials | Reproduced |
| `disc-wrong-port-rare` | Discussion, paragraph on no-lick trials | Reproduced |
| `fig2b-both-preferences` | Results, first section, paragraph 5 | Reproduced |
| `fig2c-rule-discriminability` | Results, first section, paragraph 5 | Reproduced (depends on the seed) |
| `fig2d-no-stimulus-discriminability-before` | Results, first section, paragraph 6 | Reproduced (depends on the seed) |
| `fig2e-stimulus-discriminability-after` | Results, first section, paragraph 6 | Partially reproduced (depends on the seed) |
| `fig2f-prestim-predicts-touch-response` | Results, first section, paragraph 7 | Reproduced |
| `fig3b-lda-rule-decoding` | Results, population section, paragraph 2 | Reproduced |
| `fig3s1a-svm-rule-decoding` | Results, population section, paragraph 2 | Reproduced |
| `fig3s1b-random-forest-rule-decoding` | Results, population section, paragraph 2 | Partially reproduced (depends on the seed) |
| `fig3c-motor-rule-decoding-robust` | Results, population section, paragraph 3 | Reproduced |
| `fig3c-sensory-rule-decoding-limited` | Results, population section, paragraph 3 | Reproduced |
| `fig3e-stimulus-decoding-after` | Results, population section, paragraph 3 | Reproduced |
| `fig3d-no-stimulus-decoding-before` | Results, population section, paragraph 3 | Reproduced |
| `fig4c-prestim-distance-predicts-poststim` | Results, trajectory section, paragraph 1 | Partially reproduced |
| `fig4e-subspace-overlap-lower` | Results, subspace section, paragraph 1 | Partially reproduced |
| `fig4f-overlap-pre-post-correlated` | Results, subspace section, paragraph 2 | Reproduced |
| `fig4s1e-stimulus-cd-aligned` | Results, coding dimension section, paragraph 2 | Partially reproduced |
| `fig4s1e-stimulus-cd-alm-not-aligned` | Results, coding dimension section, paragraph 2 | Reproduced |
| `fig4s1f-choice-cd-not-aligned` | Results, coding dimension section, paragraph 2 | Reproduced |
| `fig4s1h-choice-cd-lick-direction` | Results, coding dimension section, paragraph 3 | Reproduced |
| `fig5a-lick-switch` | Results, transition section, paragraph 1 | Reproduced |
| `fig5b-first-hit-near-cue` | Results, transition section, paragraph 1 | Reproduced |
| `fig5d-motor-touch-to-light` | Results, transition section, paragraph 3 | Reproduced (depends on the seed) |
| `fig5e-motor-light-to-touch` | Results, transition section, paragraph 3 | Partially reproduced |
| `fig5s1-sensory-no-trend` | Results, transition section, paragraph 3 | Reproduced |
| `fig6c-motor-prestim-tactile` | Results, inhibition section, paragraph 2 | Reproduced |
| `fig6c-sensory-sham-amm-prestim-tactile` | Results, inhibition section, paragraph 2 | Reproduced |
| `fig6s1b-prestim-hit-rate` | Results, inhibition section, paragraph 2 | Not reproduced (depends on the seed) |
| `fig6d-poststim-tactile` | Results, inhibition section, paragraph 2 | Reproduced |
| `fig6s2g-prestim-visual` | Results, inhibition section, paragraph 3 | Reproduced |
| `fig6s2h-poststim-visual` | Results, inhibition section, paragraph 3 | Reproduced |
| `fig6s2gh-sensory-visual-unaffected` | Results, inhibition section, paragraph 3 | Reproduced |
| `fig6-ppc-sensitivity` | Results, inhibition section, paragraph 4 | Reproduced (depends on the seed) |
| `fig6s12-ppc-hit-and-fa` | Results, inhibition section, paragraph 4 | Reproduced (depends on the seed) |
| `fig6f-simple-task-prestim-unaffected` | Results, inhibition section, paragraph 5 | Reproduced |
| `fig6g-simple-task-poststim` | Results, inhibition section, paragraph 5 | Reproduced |
| `fig6fg-simple-task-amm-ppc-unaffected` | Results, inhibition section, paragraph 5 | Reproduced |
| `fig6i-lick-production-cross-modal` | Results, inhibition section, paragraph 6 | Reproduced |
| `fig6j-lick-production-simple-task` | Results, inhibition section, paragraph 6 | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

"Depends on the seed" means that the five seeds tried do not all give the outcome shown, which is
that of the claim's own seed. For `fig6s1b-prestim-hit-rate`, the claim not reproduced, the other
four seeds do reproduce it, and so does the same bootstrap with 10000 samples. Two interval
bounds lie close to 0. At the claim's seed the ALM interval includes 0 (upper bound 0.005) and the S1/S2
interval excludes it (-0.006), and both parts of the criterion fail. This outcome is sampling noise and
no evidence against the paper.

Checks made on the data are the counts of mice, sessions and neurons, the response codes against the
licks, the trial outcomes, the clock shared by spikes and trials (shown in 48 of 49 recordings; it could not be
shown for YT085_200322, which has 2 units), the behavioral filter of the
Methods, and the laser times. The authors' processed data at Zenodo hold the same number of trials of
every type in all 49 recordings and the same lick outcome for every trial compared in all 130
inhibition sessions, so the files hold the trials the paper analysed. Leaving out the units above the
paper's limit of interval violations changes no outcome of part 2. The reasons, the differences from the paper's method, and the problems
found in the files are in the attempt record,
[`attempts/chang-2023-02.yaml`](../../attempts/chang-2023-02.yaml).

- `1_behavior_and_single_neurons.ipynb`: Figures 1 and 2 and the numbers of the Discussion.
- `2_populations.ipynb`: Figures 3 to 5, decoding, trajectories, subspaces, coding dimensions and
  block transitions. For the first hit after a switch it also reads the authors' processed data at
  [Zenodo](https://doi.org/10.5281/zenodo.11176244), which hold trial numbers the dandiset lacks. The
  other two notebooks read them only to check the trials.
- `3_inhibition.ipynb`: Figure 6.
- `earlier_findings.ipynb`: written by the reconcile step, not by the author. It checks four findings of
  the earlier attempt `chang-2023-01` that this one, made blind, did not report or reported in part. It tests no claim.
- `cross_modal.py`: loading, binning, trial types, and the measures. Other notebooks on this
  dandiset can import it.
