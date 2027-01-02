# Moerel et al. (2025) from OPENNEURO:ds006761

Tests the findings of [Moerel et al. (2025)](https://doi.org/10.1093/scan/nsaf101) on
[OPENNEURO:ds006761](https://openneuro.org/datasets/ds006761/versions/1.0.0), snapshot 1.0.0: the EEG and the
responses of 31 pairs who played 480 games of Rock-Paper-Scissors.

| Claim | Outcome |
|---|---|
| fig1c-winner-loser-close | reproduced |
| fig1d-rock-most-played | reproduced |
| fig1d-response-bias-spread | reproduced |
| fig1d-scissors-under-selected | reproduced |
| fig1e-bias-to-change | reproduced |
| fig1f-markov-above-chance | reproduced |
| fig2a-own-response-decision | reproduced |
| fig2a-own-response-response | reproduced |
| fig2a-own-response-feedback | reproduced |
| fig2b-opponent-response-absent-before-feedback | reproduced |
| fig2b-opponent-response-feedback | reproduced |
| fig2c-own-previous-decision | reproduced (assumption: low cut) |
| fig2c-own-previous-response-anecdotal | partially reproduced (stronger than in the paper) |
| fig2d-opponent-previous-decision | reproduced |
| fig2-topographies | reproduced (assumption: measure) |
| fig3a-own-response-both-groups | reproduced, seed sensitive |
| fig3b-opponent-response-feedback-only | reproduced |
| fig3c-own-previous-losers-only | reproduced, seed sensitive |
| fig3d-opponent-previous-losers-only | partially reproduced (assumption: low cut) |
| fig3-no-group-difference | not reproduced, seed sensitive |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

With the order of steps and the random seed of the paper's code, the dataset gives ten of the eleven Bayes
factors printed in the paper after rounding, and the decoding accuracies the authors stored for pair 1 exactly. The main result
follows the order of the Methods, which differs from the code's. Some statements about winners or losers
only change with the random draw of pseudo-trials, so each is shown over 100 seeds.

Anyone using the EEG should know that the channels labelled "1-" belong to player 2 of the events file, and "2-" to
player 1.

Checks that passed: event onsets against the trigger channel, outcomes against responses, block structure,
sampling rate, units, demographics against the paper, the timing of the three screens, and a search for recordings stored twice.

- `reproduce_moerel_2025.ipynb`: the analysis. It streams 84 GB and takes about 15 minutes on 4 CPUs.
- `rps.py`: reading the recordings, the preprocessing, the decoding, the Bayes factors and the criteria. Other notebooks on this
  dataset can import it.

The attempt record is [`attempts/moerel-2025-01.yaml`](../../attempts/moerel-2025-01.yaml).
