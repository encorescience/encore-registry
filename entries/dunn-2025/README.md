# Dunn et al. (2025) from dandiset 001623

Tests the findings of [Dunn et al. (2025)](https://doi.org/10.1016/j.cub.2025.10.018) on
[DANDI:001623](https://dandiarchive.org/dandiset/001623/0.251015.0312), the images of 95
whole-brain recordings of immobilized *C. elegans*. The dandiset has no traces, so the claims
are tested on the authors' processed files of the same recordings, [Zenodo
17353307](https://doi.org/10.5281/zenodo.17353307), which the first claim links to the images.

| Claim | Where | Outcome |
|---|---|---|
| The Zenodo recordings are the sessions of the dandiset | Link | Reproduced |
| 39 AWA worms, 16 to 24 min, 10 to 30 sequences, 45 to 140 neurons | Recordings | Reproduced |
| AWA stimulation timed to head bends biases the turn (freely crawling) | Figure 1B | Blocked: data missing |
| More ventral turns; the turn ratio varies more than binomial | Figure S1B, S1C | Reproduced |
| PC1 encodes the command state | Figure 2C | Reproduced |
| Ten classes above 0.77 with the command projection | Figure 2D | Reproduced |
| Headswing complex: SMDD positive, SMDV negative, six classes above 0.45 | Figure 2E, 2F | Partially reproduced |
| Headswing projection splits the two turn directions | Figure 2H, 2I | Reproduced |
| Command intervals at integer multiples of the headswing period | Figure 2J | Reproduced |
| Nesting in correctly decoded trials only | Figure S1D | Not reproduced |
| AWA responds to its stimulation | Figure 3C | Reproduced |
| AWA stimulation shifts the time to the next reversal | Figure 3E, 3F | Partially reproduced |
| The turn follows the last stimulation by 30 to 90 s | Figure 3G | Reproduced |
| Headswing phase at stimulation predicts the turn | Figure 3H | Not reproduced |
| Turn decoded at stimulation, better with the headswing projection | Figure 3I | Reproduced |
| Decoding improves with REV onset and headswing neurons | Figure 3J | Reproduced |
| 19% of reversals within 5 s, 44% after 20 s | Figure S4A | Not reproduced |
| Sine amplitude and frequency correlate from FWD to REV | Figure 4B, 4C | Partially reproduced |
| Headswing oscillation persists in REV, attenuated, and grows late | Figure 4A, S2 | Reproduced |
| Sine phase does not carry over from FWD to REV | Figure 4D | Not reproduced |
| Early and late REV sines correlate in amplitude, frequency and phase | Figure 4F to 4H | Not reproduced |
| Sine phase stratifies the next turn, more in REV than in FWD | Figure 4J, 4K | Not reproduced |
| SMDV, SMDD, nrV and nrD stimulation ends reversals | Figure 5C to 5F | Reproduced |
| RIV stimulation, D 0.248 at p 0.078 | Figure 5G | Not reproduced |
| Stimulation in REV does not bias the turn | Figure 5L, S6A | Reproduced (on an assumption) |
| Prediction of termination follows the command loading | Figure 5I | Reproduced (on an assumption) |
| OLQV, RMEV and URX predict termination, AVA weakly | Figure 5I, 5J | Partially reproduced |
| Ramp time constant follows reversal duration | Figure 5K | Not reproduced |
| Headswing projection predicts the evoked turn | Figure 5M | Reproduced |
| The coupled model nests its state durations | Figure 6C | Not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made on the data: both deposits hold the same 95 recordings, none twice; frame counts,
durations and neuron counts agree with the paper; stimulation times share the clock of the
traces, as AWA rises after its stimulation onset and not after earlier, shifted times; AVA is
higher in reversal than in forward states in 91 of 92 recordings; and image brightness at a
neuron's position follows the deposited dF/F, above r = 0.9 in 92 of the 95 recordings.

Using the dandiset directly: in the 27 half-brain files the axis labelled z holds 12 consecutive
volumes in time, one image per volume. Their `dimension` field says 4 planes. `dandi_link.py`
shows how to read them.

The record, with the reasons and the differences from the paper's method, is
[`attempts/dunn-2025-02.yaml`](../../attempts/dunn-2025-02.yaml).

- `reproduce_dunn_2025.ipynb`: the analysis. About 26 minutes, a good part of it streaming the Zenodo files.
- `earlier_findings.ipynb`: the one finding of the earlier attempt that this one did not report, checked. About 1 minute.
- `zenodo_recs.py`: reads the authors' pickled recordings by byte ranges with a restricted unpickler.
- `dandi_link.py`: the NWB survey and the comparison of images with traces.
- `dunn.py`: projections, trials, phases, sine fits, decoders and the oscillator model.
