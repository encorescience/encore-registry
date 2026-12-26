# Huszar, Kirsanov et al. (2026) from dandiset 001880

Tests the findings of [Huszar, Kirsanov et al. (2026)](https://doi.org/10.1016/j.neuron.2026.07.023) on
[DANDI:001880](https://dandiarchive.org/dandiset/001880/0.261007.1849): recordings of CA1 and CA3 in 8 mice
over 42 sessions, with some pyramidal cells labelled by their birthdate. Two claims on a spatial
alternation task are tested on [DANDI:000552](https://dandiarchive.org/dandiset/000552/0.261113.1035).

Of 57 claims, 27 are reproduced, 7 partially reproduced, 13 not reproduced and 10 blocked.

| Claim | Outcome |
|---|---|
| cell-counts | reproduced |
| light-responsive-counts | partially reproduced |
| latency-classes | blocked: data missing |
| fig1d-sbd-correlation-behavior | reproduced |
| figs1gh-sbd-correlation-spwr | reproduced |
| figs1gh-spwr-correlation-unchanged | reproduced |
| figs1ij-robust-sample-firing | partially reproduced |
| figs1efk-short-latency-correlation | blocked: data missing |
| trials-per-session | reproduced |
| fig2c-learning-curve | partially reproduced |
| fig2d-memory-retrieval | reproduced |
| figs2abc-previous-day-memory | not reproduced |
| fig3a-new-old-subspaces | partially reproduced |
| figs3e-no-arousal-information | reproduced |
| fig4b-new-subspace-grows | reproduced |
| fig4c-probe-expression | reproduced |
| fig4e-near-reward-learning | reproduced |
| fig4d-backward-shift | reproduced |
| fig4d-no-interaction | reproduced |
| fig4f-retrieval-correlation | not reproduced |
| figs4b-no-correlation-other-subsessions | reproduced |
| fig4f-near-reward-probe2 | reproduced |
| figs4d-alternation-grows | reproduced |
| figs4e-alternation-no-distance | reproduced |
| figs4ij-reward-component-probe2 | not reproduced |
| figs4l-reward-component-rest2 | not reproduced |
| figs4k-reward-component-overlap | reproduced |
| figs5b-components-not-place-tuned | not reproduced |
| figs3fh-remapping | reproduced |
| figs3i-learning-map-like-probe2 | reproduced |
| figs3j-remapping-unrelated-to-retrieval | reproduced |
| figs2d-old-subspace-previous-day | not reproduced |
| figs5a-pca-decodes-better | reproduced |
| fig5c-new-decoder-near-reward | reproduced |
| fig5d-no-interaction | reproduced |
| fig6a-sbd-coordinated-new | not reproduced |
| figs6b-no-difference-old | reproduced |
| figs6cd-similar-loadings | reproduced |
| fig6b-coordination-expands | not reproduced |
| fig6c-ca1-not-ca3 | not reproduced |
| figs1l-short-latency-coordination | blocked: data missing |
| fig6d-region-order | not reproduced |
| figs6e-shuffle-error | reproduced |
| figs6fg-error-growth | reproduced |
| fig7b-interneuron-modulation | not reproduced |
| fig7d-convergence-by-modulation | partially reproduced |
| interneurons-with-sbd-input | partially reproduced |
| fig7e-ca1-indegree | not reproduced |
| fig7e-ca3-indegree | not reproduced |
| figs7d-convergence-coordination | partially reproduced |
| fig8a-pv-sst-fractions | blocked: data missing |
| fig8b-pv-convergence | blocked: data missing |
| fig8b-sst-convergence | blocked: data missing |
| pv-sst-with-sbd-input | blocked: data missing |
| fig8c-pv-ca1-indegree | blocked: data missing |
| fig8c-pv-ca3-indegree | blocked: data missing |
| fig8d-sst-indegree | blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The growth of the new subspace over learning, its expression near rewards and in Probe 2, and the
position errors of the decoders come out as in the paper. The coordination of same-birthdate cells in
the decoders (Figure 6), the relation to memory retrieval (Figure 4F) and the relation of interneuron
gain to same-birthdate input (Figure 7E) do not. The first of these depends on the baseline of the
importance weights, and the last on a connection test that finds more connections than the paper
implies. Six outcomes change with the random seed (fig7b, fig6a, figs6b, fig6b, fig6c and fig6d); the
table gives those under the seed fixed in advance.

The share of interneurons modulated by the new subspace (fig7b) misses the paper's values by little, and with the
half-second lag of the stored speed corrected it matches them under all five seeds. figs7d is also reproduced with
that correction. The table gives the outcomes with the speed as stored.

With a baseline of numerical zero, the wording of the paper's Methods, in place of the cell's minimum its
code uses, same-birthdate cells are more coordinated in the new decoder (fig6a) but also in the old one
(figs6b), where the paper finds no difference. Effects on pairs of cells are pooled over sessions, as in the
paper, and several are no longer seen with one value per session.

What to know before using the dandiset:

- In session 2_221102 the ripple times are 3.34 s late against the spikes and positions.
- The stored speed lags the positions by half a second in every session.
- 14 of the 35 sessions with light-response labels have no light pulses, so the labels and the latency classes cannot be checked there.
- The labels mark 379 CA1 pyramidal cells where the paper counts 330, and also 798 interneurons. The flag for long latency is in 8 sessions.
- There are no PV or SST labels, and no waveforms.
- In 17 of the 21 sessions with light pulses, the names of the light sources leave out some or all of the shanks of the CA3 units.
- The genotype is "Wild type" for every mouse, and session 6_230307 gives another strain (Long Evans) and
  sex than the other sessions of its mouse.
- The 23 further sessions the paper used for consecutive days are not in the dandiset.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/huszar-2026-01.yaml`](../../attempts/huszar-2026-01.yaml).

- `subspaces_and_interneurons.ipynb`: Figures 1 to 4 and 7, 37 to 50 minutes depending on the machine.
- `decoders.ipynb`: Figures 5 and 6, 44 to 57 minutes.
- `speed.ipynb`: the decoders, rate maps and demixed PCA again, with running measured by speed from the
  positions, 15 to 21 minutes.
- `alternation.ipynb`: the alternation task, 8 to 12 minutes.
- `cheeseboard.py`: loading the files, contrastive PCA, subspace expression, decoders with integrated
  gradients, monosynaptic connections, demixed PCA and rate maps. Other notebooks on this dandiset can
  import it.
