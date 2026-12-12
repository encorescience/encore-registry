# Mayama, Akita, Shimizu, Takano & Takahashi (2025) from dandiset 001611

Tests the findings of [Mayama et al.](https://doi.org/10.48550/arxiv.2510.04084) (arXiv
2510.04084, version 2) on [DANDI:001611](https://dandiarchive.org/dandiset/001611/0.260611.0634),
which holds the detected spikes of 27 stimulation experiments on 12 dissociated rat cortical
cultures, 100 sessions of 256 trials each.

| Claim | Outcome |
|---|---|
| The dandiset's experiments are the paper's, and its Source Data follow from them | Reproduced |
| Spike counts after stimulation peak at about 100 to 200 ms (Fig. 2b) | Reproduced |
| 352.0, 353.1 and 287.7 s(1)-preferring, s(2)-preferring and other electrodes per experiment | Reproduced |
| Response KLD rises from the first to the final session (Fig. 2c) | Reproduced |
| s(1)-preferring electrodes grow more in s(1) = 1 trials (Fig. 2d) | Reproduced |
| VFE falls, Bayesian surprise and accuracy rise (Fig. 3b to 3d) | Reproduced |
| Bayesian surprise is larger for the source that is on (Fig. 3e) | Reproduced |
| Bayesian surprise tracks the response IQR, rho 0.777 (Fig. 3f, 3g) | Reproduced |
| Fifteen claims on Phi_mc, main complexes and coreness (Figs. 4, 5, S1 to S4, Table S1) | Blocked: too large |
| Shared critical amplification of surprise and Phi (Supplementary Note) | Reproduced (numerical check of the derivation) |
| Hill-shaped dominant eigenvalue (Supplementary Note) | Reproduced (numerical check of the example) |

The files reproduce the paper's deposited values exactly once the preferring electrodes follow the
rule of the paper's code, which adds a condition the Methods do not state. The trial and spike
times are in milliseconds although the files label them as seconds. The pairwise integrated
information and the hierarchical min-cut partition behind Figures 4 and 5 would take far longer
than a run allows (timed in the notebook).

Checks made in the notebook: counts of cultures, experiments, sessions, trials and electrodes;
that every session of an experiment has the same electrodes and the same source sequence; that no
recording is deposited twice; that experiments started together are separate recordings; the
generative process of the observations; the days in vitro against the paper's; that the trial
table and the spikes share a clock (stimulated against unstimulated trials, with shifted windows
and shifted labels).

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/mayama-2025-01.yaml`](../../attempts/mayama-2025-01.yaml).

- `reproduce_mayama_2025.ipynb`: the analysis. It takes about fifteen minutes, most of it
  streaming the 40 GB of spike times.
- `mayama.py`: loading, the evoked responses, preferring electrodes, KLD, the FEP quantities and
  IQR of the paper's code, the meta-analysis, and the pairwise PhiR used for timing. Other
  notebooks on this dandiset can import it.
