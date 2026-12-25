# Anderson et al. (2025) on dandisets 000888, 000889, 000485 and 000486

Tests the findings of [Anderson et al. (2025)](https://doi.org/10.1371/journal.pcbi.1013134) on swimming
of larval zebrafish on a virtual thermal plaid. [DANDI:000888](https://dandiarchive.org/dandiset/000888/0.241014.2127)
holds 52 Plaid fish and [DANDI:000889](https://dandiarchive.org/dandiset/000889/0.241014.2127) 52 Replay fish,
which received the laser power of a Plaid fish. [DANDI:000485](https://dandiarchive.org/dandiset/000485/0.241014.2127)
and [DANDI:000486](https://dandiarchive.org/dandiset/000486/0.241014.2127) are the hyperparameter set.

| Claim | Outcome |
|---|---|
| Temperature depends on position in Plaid and not in Replay (Figure 1C) | Reproduced |
| Temperature range of 25 to 28 C (Figure 1C) | Reproduced |
| Plaid: temperature changes more over bouts than over random intervals (Figure 1E) | Reproduced |
| Temperature change over bouts, Plaid above Replay (Figure 1E) | Reproduced |
| Replay: no difference between bouts and random intervals (Figure 1E) | Reproduced |
| Interbout intervals do not differ between Plaid and Replay (Figure 2A) | Reproduced |
| Fewer short intervals in Replay (Figure 2A) | Reproduced |
| Intervals shorter than at baseline (Figure 2A) | Reproduced |
| Displacements do not differ between Plaid and Replay (Figure 2B) | Reproduced |
| Displacements longer than at baseline (Figure 2B) | Reproduced |
| Turn angles do not differ between Plaid and Replay (Figure 2C) | Reproduced |
| Turn angles do not differ from baseline (Figure 2C) | Reproduced, depends on the seed |
| Autocorrelation of temperature (S1A Fig) | Reproduced |
| Networks predict bouts with an AUC of 0.68 (Figure 3B) | Reproduced |
| Bouts are predicted better in Plaid (Figure 3B) | Reproduced |
| Predicted probabilities closer to the true ones in Plaid (S1D Fig) | Partially reproduced |
| Temperature field with positive and negative coefficients (Figure 3C) | Reproduced |
| Larger temperature coefficients in Plaid (Figure 3C) | Partially reproduced |
| More negative coefficients at 600 ms in Plaid (Figure 3C) | Not reproduced under the edge rule of the Methods |
| Sharper transition out of the refractory period in Plaid (Figure 3D) | Partially reproduced |
| Differences in the bout history field (Figure 3D) | Partially reproduced, depends on the run |
| Wider modulation of bout frequency with the Plaid field (Figure 3E) | Reproduced |
| Larger SD for every stimulus with the Plaid field (Figure 3F) | Reproduced |
| Choice of the weight decay (S1B Fig) | Reproduced |
| Choice of the training epochs (S1C Fig) | Partially reproduced, depends on the fits |
| Link between the deposited classifier inputs and the files | Partially reproduced |
| Ten components explain 91% of the variance (Figure 4) | Reproduced |
| Neurons separate Plaid from Replay (Figure 4D) | Reproduced |
| Inputs match the neurons only at 10 s (Figure 4D) | Not reproduced, depends on the seed |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The Methods exclude bouts within 4 mm of the arena's edge, and the published code does not. The main
results follow the Methods. With the settings of the code (no exclusion, 10 training epochs) all ten
network claims are reproduced with 30 fits per condition, as `network_readings.ipynb` shows. The published KS statistics match the
files without the exclusion. The wider modulation with the Plaid field (Figure 3E and 3F) reverses after
100 epochs when the frames of excluded bouts are removed from the data, a detail the paper leaves open. On five of the
ten claims the readings of the edge rule disagree, and the outcome is that of the first (the bout's start position
counts, and the frames of excluded bouts stay in the data), as an assumption.

The network fits after 100 epochs differ slightly between runners, most likely because of approximate instructions of
the processor (`networks.py`). The numbers here are from a run on an AMD EPYC 7763. The run reviewed in the second
verification round gave reproduced for the bout history claim, and the verifier would record that. Partially reproduced
is kept, as the run here gives it. Neither is firm, as draws among the fits give both (`networks.ipynb`, `fit-subsets`).

Checks made on the data: the files are distinct recordings, the five series of a file share one clock,
swimming speed is higher in the recorded bouts than 1 s later in every fish, and each Replay fish
received the laser power of one Plaid fish.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/anderson-2025-01.yaml`](../../attempts/anderson-2025-01.yaml).

- `behavior.ipynb`: Figures 1 and 2 and S1A Fig, 6 minutes.
- `classifier.ipynb`: Figure 4, with the responses the authors deposited on Zenodo, 37 minutes.
- `networks.ipynb`: Figure 3 and S1D Fig, 64 minutes.
- `network_readings.ipynb`: the same claims under the other readings of the method, 59 minutes.
- `hyperparameters.ipynb`: S1B Fig, 15 minutes.
- `epochs.ipynb`: S1C Fig, 50 minutes.
- `plaid.py`: loading the files, selecting bouts, and the bootstrapped KS test by fish.
- `networks.py`: the networks, their training and the measures on their receptive fields.
- `classifier.py`: reading the Zenodo deposit and the Plaid against Replay classifier.
