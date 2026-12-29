# Heller, Hamersky & David (2024) from DRYAD:z08kprrp4

Tests the findings of [Heller et al. (2024)](https://doi.org/10.7554/elife.89936) on
[DRYAD:z08kprrp4](https://doi.org/10.5061/dryad.z08kprrp4) (version id 307094), which holds the spikes,
pupil size and trial outcomes of 36 recording sites in four ferrets during tone-in-noise detection and
passive listening.

| Claim | Outcome |
|---|---|
| `fig1b-psychometric-dependence` | Reproduced |
| `fig2bc-a1-discriminable-neurons` | Not reproduced |
| `fig2s2-dpeg-discriminable-neurons` | Not reproduced |
| `fig2d-a1-dprime-change` | Not reproduced |
| `fig2e-dpeg-dprime-change` | Not reproduced |
| `fig2de-bidirectional` | Reproduced |
| `fig3bc-a1-general-enhancement` | Reproduced (assumption) |
| `fig3c-a1-not-selective` | Reproduced |
| `fig3c-a1-distractor-smaller-than-target` | Not reproduced (assumption) (seed) |
| `fig3e-dpeg-target-catch-enhanced` | Reproduced |
| `fig3f-dpeg-selective-enhancement` | Partially reproduced (assumption) (seed) |
| `fig3s2-dpeg-selective-without-pupil-correction` | Not reproduced (assumption) (seed) |
| `fig3s2-a1-not-selective-without-pupil-correction` | Reproduced |
| `fig3s2-larger-gain-without-pupil-correction` | Reproduced |
| `fig3s1a-pupil-larger-active` | Reproduced |
| `fig3s1b-baseline-pupil-outcome` | Reproduced |
| `fig3s1c-evoked-pupil-outcome` | Reproduced |
| `fig4-dpeg-behavior-correlation` | Reproduced |
| `fig4-a1-no-behavior-correlation` | Reproduced |
| `fig4s1-choice-above-chance` | Reproduced |
| `fig4s1-choice-early-late-same` | Reproduced (seed) |
| `fig5s1a-loading-similarity` | Partially reproduced |
| `fig5s1bc-dimensionality-shared-variance-unchanged` | Reproduced |
| `fig5b-a1-alignment-increases` | Not reproduced |
| `fig5b-dpeg-alignment-unchanged` | Reproduced |
| `fig5cd-dpeg-gain-sufficient` | Not reproduced (assumption) (seed) |
| `fig5d-only-null-model-worse` | Not reproduced (seed) |
| `fig5s2-a1-covariability-improves-prediction` | Reproduced |
| `fig5s2-dpeg-covariability-no-improvement` | Not reproduced |
| `fig5s2a-a1-mean-gain-without-covariability` | Reproduced |
| `choice-gain-sufficient` | Blocked (methods underspecified) |

"(assumption)" marks an outcome that rests on a choice the paper leaves open, "(seed)" one that is not
the same under all five seeds.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Most of the differences come from places where the published code departs from the Methods. This
attempt follows the Methods and shows the code's choice beside it. The code's choices do not account for
all of them: two of the simulation claims match the paper under every seed only when the code's choices are
combined with z-scoring, which the code does not do.

`fig3c-a1-distractor-smaller-than-target` fails very narrowly (p = 0.0539 with z-scored responses, 0.0342 with
spike counts; the paper has 0.048). It is inconclusive, not evidence against the paper.

Checks made on the data: counts of sites, animals and units against the paper; a shared clock of spikes
and epochs at every site; equal spike counts in the 10 and 50 Hz files; no site deposited twice; units
that share their spikes; the first distractor at the start of every trial that has one; no trial with both
a target and a catch; the pupil trace's length, and its shift, by comparing the
pupil results with and without a further shift; the recomputed d-prime against the
authors' cached values.

The attempt record, with the reasons, the questions for the paper's authors and the problems found, is
[`attempts/heller-2024-01.yaml`](../../attempts/heller-2024-01.yaml).

- `reproduce_heller_2024.ipynb`: the analysis. It takes about seven to nine minutes on four cores.
- `tin.py`: loading the recordings, and the measures (d-prime, dDR plane, pupil correction, factor
  analysis, simulations, choice decoding). Other notebooks on this dataset can import it.
