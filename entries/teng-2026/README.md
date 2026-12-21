# Teng, Wenliang & Zhang (2026) from OSF nk5z7

Tests the findings of [Teng, Wenliang & Zhang (2026)](https://doi.org/10.1038/s41467-026-76247-3)
on [OSF project nk5z7](https://osf.io/nk5z7/), which holds the trial tables of the paper's eight
behavioural experiments (data/data_for_release_exp1-8.zip) and its code with the fitted models
(code/code_release_2026_June8.zip), both at version 1.

| Claim | Outcome |
|---|---|
| Participant counts of Experiments 1 to 8 | Reproduced |
| Experiment 1: density error below a shuffled baseline; falls with sample size | Reproduced |
| Experiment 1: moments of the report track the samples; slopes fall with moment order | Reproduced |
| Experiment 1: mostly 2 or 3 clusters; more with 70 samples; a Gaussian over-clustered; 4 clusters under-reported | Reproduced |
| Experiment 1: reported clusters barely overlap | Reproduced (on the criterion's 10% threshold) |
| Experiment 2: replicates; twin trials more consistent; 54% the same number | Reproduced (overlap under reading (b) only) |
| Experiment 3: over-clustering, no scale effect, scale-invariant distances, more clusters than visual | Reproduced |
| DEE beats the CRP and the variational GMM (Figure 3D) | Reproduced (deposited fits) |
| No CRP variant beats DEE (Figure S6) | Not reproduced (deposited fits) |
| Decay r above 0, distortion beta below 1 | Reproduced (deposited fits) |
| Relative prior width about one third | Partially reproduced (deposited fits) |
| Simulated DEE behaviour matches the data | Partially reproduced (deposited simulations; a change to not reproduced is proposed) |
| Parameter recovery (Figure S7) | Reproduced (deposited refits) |
| Experiments 4 to 7: bias to 2 or 3 clusters; accuracy rises (log2 readings); lures chosen over a Gaussian | Reproduced |
| DEE recognition model fits best (Figure 4C) | Reproduced (deposited fits) |
| Experiment 8: DEE lure preferred, more than in control trials, from the first trial | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

Every model-based claim rests on the fits, simulations and refits deposited with the code; refitting
the DEE needs a GPU for hours per participant. Where the claims file left a method detail open, it
was taken from the paper's code, which is in the project. The attempt record, with the reasons and
the differences from the paper's method, is
[`attempts/teng-2026-01.yaml`](../../attempts/teng-2026-01.yaml).

Checks made of the data against its description: participant and trial counts per experiment and
condition, the units (screen heights in Experiments 1 and 2, numbers in Experiment 3) and the overall
SD of the true distributions (0.2 and 0.18 screen heights, 5.3 and 4.8 cm), the true and lure cluster
numbers of Experiments 4 to 8, the identity of the data-zip tables with their copies in the code zip,
the trial alignment of the deposited simulations (within Experiment 2 twin pairs too), whether the
trials absent in Experiments 4 and 5 were presented (onset gaps), and the Figure 5B counts per trial
position. The code passages the analysis takes method details from, and the code's printed outputs the
notebook compares with, are printed in the notebook. No alignment across clocks applies: each
experiment is one table of per-trial reports, and the fixation onsets of Experiments 4 and 5 are used
only to time the gaps where trials are absent.

- `reproduce_teng_2026.ipynb`: the analysis. It takes about two minutes, most of it reading the two
  zip files (about 0.9 GB) into memory.
- `teng.py`: reading the two files at their pinned versions with SHA-256 checks, the measures
  (earth mover distance, mixture moments, overlap), a repeated-measures ANOVA and emmeans-style Tukey
  post hoc tests that reproduce the paper's afex output, a printer for passages of the deposited code, the paper's groupBMC.py for protected
  exceedance probabilities, and a reader for the deposited torch checkpoints that needs no torch.
