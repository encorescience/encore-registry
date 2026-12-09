# Inagaki, Chen et al. (2022) from dandiset 000221

Tests the findings of [Inagaki, Chen et al. (2022)](https://doi.org/10.1016/j.cell.2022.02.006)
that can be tested on [DANDI:000221](https://dandiarchive.org/dandiset/000221/0.220307.1320). The
dandiset holds spikes and trial tables of the tactile delayed-response task: ALM recordings during
PT-lower silencing, PPN/MRN-Th axon stimulation and PPN/MRN-Th perturbation, and midbrain
recordings. The paper's thalamus, M1, auditory-task, whole-cell, video, anatomy and slice data are
not in it.

| Claim | Outcome |
|---|---|
| fig1-selective-neurons | Partially reproduced |
| fig1-selectivity-switch | Not reproduced |
| fig1d-population-selectivity-correlation | Reproduced |
| fig1f-selectivity-explained | Not reproduced |
| figs1i-activity-explained | Not reproduced |
| fig1g-mode-latencies | Reproduced |
| fig1g-precede-tongue | Blocked: data missing |
| figs1h-mode-angles | Reproduced (assumption) |
| figs1j-mode-decoding | Reproduced (assumption) |
| figs1l-trial-correlation | Reproduced (assumption) |
| figs1ef-conductance-increase | Blocked: data missing |
| fig2c-ptlower-silencing-licks | Reproduced |
| figs2d-ptlower-lick-recovery | Reproduced |
| fig2e-ptlower-modulated-cells | Not reproduced |
| fig2-silenced-cell-depth | Partially reproduced |
| fig2g-ptlower-cdresponse-not-dgo | Not reproduced |
| figs2g-network-effect | Not reproduced |
| figs2ij-no-response-trials | Partially reproduced |
| fig3b, fig3c, fig3e, fig3f (thalamus) | Blocked: data missing |
| fig3-m1-latency-similar, figs3d-auditory-task-latency-order | Blocked: data missing |
| fig4b, fig4d, figs4h, figs4l (anatomy, slices) | Blocked: data missing |
| fig5a-fast-go-responses, figs5d-ppn-fast-fraction | Blocked: metadata insufficient |
| fig5d, fig5e-dgo-ppn-first, fig5f, fig5e-ppn-before-thalamus | Blocked: data missing |
| fig5g-ppn-cue-specific | Blocked: metadata insufficient |
| figs5g-thalamus-cue-specific | Blocked: data missing |
| fig6b-stimulation-triggers-licks | Partially reproduced |
| fig6c-stimulation-correct-direction, figs6g-unilateral-correct-direction | Blocked: data missing |
| fig6d-orofacial-onsets | Blocked: data missing |
| fig6e-stimulation-mode-switch | Not reproduced |
| fig6e-no-lick-and-omitted | Not reproduced |
| figs6n-dgo-predicts-licks | Partially reproduced |
| figs6k-population-similarity | Reproduced |
| figs6op-dgo-cddelay-shape-cdresponse | Blocked: data missing |
| figs6h-stim-licks-decline | Reproduced |
| figs7b-muscimol-blocks-licks, figs7c-muscimol-alm-go-response, figs7ik-fake-cue | Blocked: data missing |
| fig7b-perturbation-blocks-licks | Reproduced |
| figs8c-licks-reduced-after-perturbation | Not reproduced |
| fig7c-ppn-cells-perturbed | Not reproduced (assumption) |
| fig7c-alm-go-response-lost | Reproduced |
| fig7d-modes-go-response-lost | Not reproduced |
| fig7e-attenuation-predicts-no-lick | Reproduced (assumption) |
| fig7f-onset-not-correlated | Not reproduced |
| figs8f-sinusoidal-modulation | Reproduced (assumption) |

"Assumption" marks an outcome that rests on a method choice the paper leaves open (see the attempt
record).

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks of the data made in the notebook: counts of sessions, mice, units and trials by experiment
and stimulation code; trial timing (delay 1.2 s, delayed Go cue at 2.4 s in omitted and
stimulation trials); spike widths against the files' cell-type labels; unit depth ranges; the
shared clock of spikes and trial table (the ALM population rate rises at the Go cue in 95% of
sessions, and not 0.5 s before or after); the laser timing of the perturbation trials.

What was found about the dataset: one session is deposited twice; early-lick trials, which include
every stimulation-triggered lick, carry no trial type and no lick direction; unit positions are
mislabelled and give no brain area; the description of the perturbation codes puts the laser 1.2 s
later than the data show; code 9 lumps undocumented conditions; one session has spikes with a
trial id beyond its trial table.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/inagaki-2022-01.yaml`](../../attempts/inagaki-2022-01.yaml).

- `reproduce_inagaki_2022.ipynb`: the analysis. It takes about 11 minutes, about 7 of them
  streaming the files.
- `inagaki.py`: loading the files, the trial and unit measures, the session-based and cell-pooled
  mode analyses, and the hierarchical bootstrap. Other notebooks on this dandiset can import it.
