# Speed, Del Rosario, Mikail & Haider (2020) from FIGSHARE:12568577

Tests the findings of [Speed et al. (2020)](https://doi.org/10.1038/s41467-020-14355-4) that can be tested
on [FIGSHARE:12568577](https://doi.org/10.35092/yhjc.12568577.v1), version 1: processed arrays and the authors'
plotting scripts for parts of the main figures.

| Claim | Outcome |
|---|---|
| fig1b-dprime-increases-with-contrast | Blocked, data missing |
| fig1c-v1-inactivation-abolishes-monocular | Blocked, data missing |
| figs1d-binocular-detection-spared | Blocked, data missing |
| fig1d-example-session-reaction-times | Blocked, data missing |
| fig1e-reaction-time-improves | Blocked, data missing |
| fig1f-hit-miss-false-alarm-rates | Not reproduced |
| fig1f-dprime-improves | Not reproduced |
| text-criterion-decreases | Partially reproduced, on an assumption |
| fig1gj-l4-lfp-response-increases | Not reproduced |
| figs2-lfp-increase-most-prominent-l4 | Blocked, data missing |
| fig2ab-pupil-area-stable | Reproduced |
| fig2c-pupil-position-stable | Reproduced |
| figs3-licking-does-not-increase | Blocked, data missing |
| fig3b-lfp-probe-response-inside-rf | Not reproduced, on an assumption |
| fig3b-lfp-probe-response-outside-rf | Reproduced |
| text-lfp-same-time-constant | Blocked, data missing |
| figs4c-lfp-rf-larger-inside | Blocked, data missing |
| text-modulation-stronger-near-rf-center | Blocked, data missing |
| figs5-probes-do-not-affect-behavior | Blocked, data missing |
| fig4-arousal-does-not-explain-enhancement | Partially reproduced |
| fig3c-fs-probe-response-inside-rf | Reproduced, on an assumption |
| fig3d-rs-probe-response-inside-rf | Reproduced, on an assumption |
| fig3cd-no-change-outside-rf | Not reproduced, on an assumption |
| fig3e-fs-early-and-late | Reproduced, on an assumption |
| fig3f-rs-early-and-late | Reproduced, on an assumption |
| fig3ef-late-greater-than-early | Reproduced, on an assumption |
| text-fs-enhanced-more-than-rs | Partially reproduced |
| figs10-contrast-gain-over-response-gain | Blocked, data missing |
| figs10-lfp-contrast-gain | Blocked, data missing |
| figs7-no-firing-increase-on-blanks | Blocked, data missing |
| figs8-blank-rates-inside-vs-outside | Blocked, data missing |
| text-noise-correlations-reduced | Reproduced, on an assumption |
| fig5a-noise-correlation-rs-rs | Reproduced, on an assumption |
| fig5b-noise-correlation-fs-fs | Reproduced, on an assumption |
| fig5c-noise-correlation-fs-rs | Reproduced, on an assumption |
| fig6b-l4-low-frequency-power | Not reproduced |
| fig6b-l56-low-frequency-power | Reproduced |
| text-l23-low-frequency-power | Reproduced |
| text-gamma-not-modulated-across-trials | Blocked, methods underspecified |
| text-gamma-larger-inside-rf | Blocked, methods underspecified |
| fig7a-vm-predicted-from-lfp | Blocked, data missing |
| fig7c-vm-depolarization | Partially reproduced, on an assumption |
| fig7d-vm-transient-percent | Reproduced, on an assumption |
| fig7d-vm-sd-increases | Partially reproduced, on an assumption |
| fig7d-lfp-inside-vs-outside | Not reproduced, on an assumption |
| fig7d-lfp-modulated-more-than-spiking | Partially reproduced, on an assumption |
| figs6-spike-widths-bimodal | Blocked, data missing |
| figs11a-vm-and-lfp-tuning-overlap-stimulus | Blocked, data missing |
| figs11b-vm-rate-power-law | Blocked, data missing |
| text-fano-factor-not-reduced | Blocked, data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Outcomes marked "on an assumption" rest on a choice the paper does not make, mostly the window of the LFP
response or the sample of a test. The attempt record gives each choice, the results under the
others, and the problems found: [`attempts/speed-2020-01.yaml`](../../attempts/speed-2020-01.yaml).

The printed numbers of Fig. 1f and of the decision criterion are what the authors' script `Fig1f.m` gives on the
deposited counts, to rounding (except the rise in hits, 26.1% where the paper has 27%), but the script sums over trial positions, so its "trials 1 to 3" and "4 to 6" are two groups of
mice. The behaviour claims are tested here over trial positions (cell `finding-behaviour` of the notebook).

Checks made on the data: the MD5 of the file, every variable's shape and range, the pre-stimulus baseline of
the LFP, gaps in the trial positions, sessions that share trials, artefact-sized traces, and the rows of each
array against the counts in the paper, and which dimension of the behavioural counts is the mice.

- `reproduce_speed_2020.ipynb`: the analysis. It takes about a minute.
- `speed2020.py`: loading the files, and the LFP, spike, behaviour and membrane potential measures. Other
  notebooks on this dataset can import it.
