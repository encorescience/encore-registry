# Dunn, Costello, Borchardt, Sprague, Chiu, Miller, L'Etoile & Kato (2025) from DANDI:001623

Tests the findings of [Dunn et al. (2025)](https://doi.org/10.1016/j.cub.2025.10.018) on
[DANDI:001623](https://dandiarchive.org/dandiset/001623/0.251015.0312) and on the processed recordings the
authors deposited for the paper on Zenodo ([record 17353307](https://doi.org/10.5281/zenodo.17353307)). The
dandiset holds only the raw whole-brain images of 95 recordings, so every claim is computed from the processed
recordings, one per DANDI subject.

| Claim | Outcome |
|---|---|
| Recording sample of the AWA experiments (39 worms, 16-24 min, 45-140 neurons) | Reproduced |
| Directed turns in freely crawling worms (Figure 1B) | Blocked: data missing |
| Ventral turn bias and its spread across worms (Figure S1) | Reproduced |
| PC1 encodes the command state sequence (Figure 2C) | Reproduced |
| Command complex: 10 classes above 0.77 (Figure 2D) | Reproduced |
| Headswing complex: 6 classes above 0.45, SMDD and SMDV (Figure 2F) | Partially reproduced |
| Turn directions split in headswing space (Figure 2H) | Reproduced |
| Period nesting of command and headswing cycles (Figure 2J) | Partially reproduced, resting on an assumption |
| AWA response to stimulation (Figure 3C) | Reproduced |
| AWA stimulation shifts the time to reversal (Figure 3E-F) | Partially reproduced, resting on an assumption |
| Turn follows the last stimulation by 30-90 s (Figure 3G) | Reproduced |
| Headswing phase at stimulation biases the turn (Figure 3H) | Not reproduced |
| Turn decoded from activity at stimulation (Figure 3I) | Reproduced, from the paper's trial features |
| Adding REV-onset and neuron features improves decoding (Figure 3J) | Reproduced, from the paper's trial features |
| Period nesting in correctly predicted trials (Figure S1D) | Not reproduced, resting on an assumption |
| Delay from stimulation to reversal (Figure S4A) | Not reproduced |
| FWD and REV sine amplitude and frequency correlate (Figure 4B-C) | Not reproduced, resting on assumptions |
| Headswing oscillation persists, attenuated, during REV | Partially reproduced, resting on assumptions |
| FWD and REV phase uncorrelated (Figure 4D) | Not reproduced, resting on assumptions |
| Early and late REV fits correlate (Figure 4F-H) | Not reproduced, resting on assumptions |
| Phase stratifies the turn (Figure 4J-K) | Partially reproduced, resting on assumptions |
| Headswing complex stimulation terminates reversals (Figure 5C-F) | Reproduced |
| RIV stimulation (Figure 5G) | Not reproduced |
| No turn bias from headswing neuron stimulation (Figure 5L, S6A) | Reproduced |
| Halt predictivity correlates with command loading (Figure 5I) | Partially reproduced, resting on an assumption |
| OLQV, RMEV and URX predict halting (Figure 5I-J) | Not reproduced |
| Ramp time constant correlates with reversal duration (Figure 5K) | Not reproduced |
| Headswing activity predicts the evoked turn (Figure 5M) | Not reproduced |
| Coupled oscillator model produces nesting (Figure 6C) | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

What was found about the data: the dandiset has no processed data and placeholder subject metadata; in 27
half-brain recordings its image series hold a quarter of each recording's planes, shaped as 12-plane volumes;
in the deposited processed recordings the turn states of the FC121 recordings do not record turn direction.
Checks made: the 95 recordings match the dandiset's subjects one to one, with durations, neuron counts and
volume rates as the Methods state; no recording is deposited twice; stimulation frames lie inside each
recording. The record, with the reasons and the differences from the paper's method, is
[`attempts/dunn-2025-01.yaml`](../../attempts/dunn-2025-01.yaml).

- `reproduce_dunn_2025.ipynb`: the analysis. It takes about 38 minutes, ten of them streaming the 4.4 GB of
  processed recordings from Zenodo.
- `dunn.py`: loading the processed recordings without the authors' class, the recording lists and manual labels
  of the paper's code, the command and headswing projections, the computational control, the Figure 4 sine fits and the Figure 6 model.
