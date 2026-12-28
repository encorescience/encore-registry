# Goard, Pho, Woodson & Sur (2016) from DRYAD:km140

Tests the findings of [Goard et al. (2016)](https://doi.org/10.7554/eLife.13764) on
[doi:10.5061/dryad.km140](https://doi.org/10.5061/dryad.km140) (version 464), which holds the calcium
imaging of V1, PPC and fMC in 26 sessions of a delayed go/no-go task. The photoinhibition, video,
electrophysiology and histology data are not in it.

An asterisk marks an outcome that rests on an assumption about a method the paper leaves open.

| Claim | Outcome |
|---|---|
| Performance is above chance at every delay and falls with the delay | Reproduced* |
| 9,150 active neurons in 26 sessions | Partially reproduced |
| A third of the neurons respond significantly | Partially reproduced* |
| 32% of responsive neurons are suppressed, mostly in V1 and fMC | Partially reproduced |
| Clustering gives four enhanced and two suppressed response types | Reproduced* |
| 63% of enhanced V1 neurons respond to the stimulus only | Reproduced |
| In PPC 48% respond to stimulus and response, 11% in the delay | Partially reproduced |
| In fMC 47% respond only at the response, 33% through the delay | Reproduced* |
| Response types differ between regions | Reproduced* |
| Sustained delay activity, mostly in PPC and fMC, follows the delay's length | Reproduced |
| Delay activity is steady-state, not sequential | Reproduced* |
| Enhanced neurons are more selective than suppressed ones | Partially reproduced |
| Suppressed neurons have latencies above 400 ms | Partially reproduced* |
| Enhanced and suppressed latencies differ in V1 and PPC | Reproduced* |
| Enhanced and suppressed latencies do not differ in fMC | Reproduced* |
| Delay modulation rises from V1 to PPC to fMC, and is high in suppressed neurons | Partially reproduced |
| PPC and fMC neurons strongly prefer go trials, V1 moderately | Reproduced |
| V1 is active in the stimulus, fMC most in the delay | Reproduced* |
| Latency rises from V1 (89 ms) to PPC (244 ms) to fMC (827 ms) | Partially reproduced* |
| Hit and miss responses correlate in V1, not in PPC and fMC | Partially reproduced* |
| Hit and false alarm responses are more alike in PPC and fMC than in V1 | Partially reproduced* |
| V1 decodes the stimulus perfectly, from 0.2 to 9.2 s | Partially reproduced* |
| V1 encodes choice weakly, peaking at the response | Not reproduced* |
| PPC decodes the stimulus moderately, early in the trial | Not reproduced* |
| PPC decodes choice from 1.4 s to the end of the trial | Not reproduced* |
| fMC decodes the stimulus only in the response epoch | Partially reproduced |
| fMC decodes choice best, from 3 s on | Partially reproduced* |
| The V1 population principally encodes the stimulus | Reproduced |
| The PPC population encodes stimulus and choice | Partially reproduced |
| The fMC population encodes choice through all epochs | Partially reproduced |
| Suppressed neurons encode little, except choice in fMC | Not reproduced* |
| Video, orientation tuning, interneurons, electrophysiology, histology (6 claims) | Blocked: data missing |
| Photoinhibition behavior, Figures 8 and 9 (9 claims) | Blocked: data missing |

The two claims on decoding in V1 are judged on 100 neurons pooled over sessions, the number the claims
file sets, as no V1 session that passes the paper's rule on error trials has 100. The stimulus is
decoded perfectly, but only to 6.0 s at the latest. Choice is weak, as the paper says, but does not
peak at the response. The claim that fMC decodes choice best is not judged that way: with 100 pooled
neurons it would not be reproduced, and a new attempt should settle it.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made on the data: trial and neuron counts against the paper, recordings deposited twice
(none), the stimulus labels against the traces in every session, the timing of the trial epochs,
the authors' lists of neurons against the traces, and each session's performance against the
paper's criterion.

The files do not say when the stimulus starts. The traces fit sample 4 (counting from 0) better than
sample 5, and the notebook runs every claim on neural data under both; four outcomes depend on it.
The decoding of the stimulus in PPC also depends on the random seed.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/goard-2016-01.yaml`](../../attempts/goard-2016-01.yaml).

- `reproduce_goard_2016.ipynb`: the analysis. It takes about seven minutes on 4 CPUs, most of it the
  decoding under every reading and five seeds.
- `goard.py`: loading the files, the trial epochs, and the paper's measures (selection, selectivity,
  latency, clustering, decoding, targeted dimensionality reduction). Other notebooks on this dataset
  can import it.
