# Tovar et al. (2018) from CRCNS hc-15

Tests the findings of [Tovar et al. (2018)](https://doi.org/10.1152/jn.00659.2017) on
[CRCNS:hc-15](https://doi.org/10.6080/K0VT1Q8N), 23 recordings of cultured mouse hippocampal neurons on
120-electrode arrays. They are the paper's example recordings; most recordings behind its population
numbers are not deposited.

| Claim | Outcome |
|---|---|
| `propagation-signals-in-every-recording` | Reproduced |
| `fig1b-cooccurrence-count` | Not reproduced |
| `fig1c-invariant-order` | Partially reproduced |
| `fig1c-first-electrode-waveform` | Partially reproduced |
| `fig1c-f9-f10-offset` | Reproduced |
| `fig1d-latency-range` | Reproduced |
| `fig1d-latency-cv` | Not reproduced |
| `fig1d-next-occurrence-longer` | Reproduced |
| `consecutive-electrode-interval` | Reproduced |
| `fig1-example-velocity` | Reproduced |
| `fig1e-first-electrode-largest` | Partially reproduced |
| `fig1f-first-electrode-peak-scaled` | Partially reproduced |
| `fig1f-shallow-amplitude-decline` | Not reproduced |
| `fig2a-signals-per-recording` | Reproduced |
| `fig2b-electrodes-per-signal` | Reproduced |
| `electrodes-affected-share` | Not reproduced |
| `fig2c-share-per-electrode` | Blocked: data missing |
| `spike-count-reduction` | Reproduced |
| `doubled-spacing` | Partially reproduced |
| `ipsc-neurons` | Blocked: data missing |
| `fig2d-firing-frequency` | Reproduced |
| `fig2e-sorting-efficiency` | Partially reproduced |
| `fig3a-cooccurrence-count` | Reproduced |
| `fig3a-averaging-reveals-electrodes` | Partially reproduced |
| `averaging-expands-signals` | Partially reproduced |
| `fig3c-latency-grows-with-distance` | Reproduced |
| `fig3c-mean-velocity` | Reproduced |
| `fig4b-control-slope-flat` | Blocked: data missing |
| `fig4b-temperature-example` | Reproduced |
| `fig4b-linear-fits` | Reproduced |
| `fig4c-temperature-resolved` | Blocked: data missing |
| `fig4c-five-percent-per-degree` | Not reproduced |
| `fig5-axon-morphology` | Blocked: data missing |
| `fig6c-ttx-amplitude-unchanged` | Reproduced |
| `ttx-array-isi` | Reproduced |
| `ttx-burstiness-index` | Blocked: methods underspecified |
| `ttx-single-neuron-isi` | Partially reproduced |
| `ttx-20nm-silences` | Blocked: data missing |
| `fig6de-ttx-example` | Reproduced |
| `fig6f-ttx-slows-propagation` | Not reproduced |
| `ttx-temperature-sensitivity-unchanged` | Blocked: data missing |
| `detection-falls-with-amplitude` | Reproduced |
| `fig7b-stable-electrodes` | Not reproduced |
| `fig7b-emergence-and-elimination` | Reproduced |
| `fig7b-components-differ` | Reproduced |
| `fig7e-expansion-contraction` | Not reproduced |
| `fig7f-signal-lifetimes` | Not reproduced |
| `lost-signals-do-not-return` | Not reproduced |
| `fig7c-d6-always-first` | Reproduced |
| `fig7d-d6-amplitude-increase` | Reproduced |
| `fig7g-d6-spike-narrows` | Reproduced |
| `fig7h-latency-falls-then-rises` | Reproduced |
| `fig7h-f11-stable` | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper found its signals, and the electrodes that carry an averaged spike, by eye. This entry uses rules
adapted from the paper's code, so most outcomes over many signals rest on an assumption. The examples judged on
the electrodes of a printed map (Figures 4B, 6D, 6E and 7B, and the order of the electrodes in Figure 7C) do not. Four claims
on Figures 3A and 7C to 7H do, because the electrodes are found by rule there although the paper prints maps: the electrodes that
averaging reveals, the growth and shrinkage of the arbor, the waveform at D6 and the stable latency to F11. One reading of the signal-finding rule favours signals whose first electrode has the
largest spikes, so for Figures 1E and 1F the notebook also forms signals without using spike counts.

Checks made on the files: the decoder against a plain h5py read, electrode labels, sampling interval, duration, conversion factor and noise level,
flat or saturated electrodes, recordings deposited twice, start times against the described hours and days,
the array type, and the pairs the archive's description lists. All electrodes of a file share one clock.
The temperatures and TTX concentrations are only in the archive's description.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/tovar-2018-01.yaml`](../../attempts/tovar-2018-01.yaml).

- `reproduce_tovar_2018.ipynb`: the analysis. It takes 9 to 13 minutes, most of it streaming and
  filtering the recordings (15 GB) and sorting spikes. One cell fetches two files of the paper's code at a pinned
  commit and runs them beside the port of its spike sorting.
- `mea.py`: streaming a recording, spike detection, the pair tagger and spike sorting of the paper's code,
  and averaging. Other notebooks on this data set can import it.
