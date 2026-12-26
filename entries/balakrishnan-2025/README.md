# Balakrishnan & Haesemeyer (2025), temperature gradient navigation

Tests the findings of [Balakrishnan & Haesemeyer (2025)](https://doi.org/10.1016/j.cub.2025.09.053) on the 14 dandisets of the paper:
swim tracking of larval zebrafish at ten uniform temperatures (000697 to 000706) and in two
gradients (000707, 000708), and calcium imaging of the medulla (001337) and the trigeminal ganglion
(001339).

Of 78 claims, 60 are reproduced, 12 partially reproduced, 5 not reproduced and 1 blocked.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

- `01_behavior.ipynb`: bouts, swim modes, Figures 1 and 2 and Table S1.
- `02_model.ipynb`: the Navigation model and simulated fish, Figures 5 and 6.
- `03_imaging.ipynb`: response types of the medulla, their decoding and the link to the model, Figures 3, 4
  and 7. It takes most of an hour, nearly all of it fitting networks.
- `04_ganglion.ipynb`: response types of the trigeminal ganglion, Figures 3H and 3I.
- `tn_behavior.py`, `tn_simulate.py`, `tn_model.py`, `tn_mine.py`, `tn_imaging.py`: loading and
  measures, which other notebooks on these datasets can import.

Checks of the data against its description, all in the notebooks: counts of files, fish and planes,
sampling rates, the shared clock of position, heading and temperature, the slope and direction of the
gradient, the unit of heading, repeated recordings, missing frames, and the timing and range of the
imaging stimulus. The set of medulla response types is
not stable: redrawing the borderline neurons changes how many clusters pass the paper's rule and which types
they are, so the outcomes that rest on the types are weaker evidence than the others. `03_imaging.ipynb` repeats
the later claims with each redraw and with the cutoff of 0.5 that the Methods print.

The smoothing of the positions uses weights with a correctly rounded exponential. Bouts that start at the
limit of the edge zone count or not by the last digit of these weights, and NumPy's own exponential
differs in that digit between processors (`01_behavior.ipynb`, cell `rounding`). The weights used here
give the bout counts of Table S1 on every machine. The network fits of `03_imaging.ipynb` still
differ slightly between processors. The outcomes are the same on the two types used for this entry, but two of
the four redraws give other clusters, and the notebook lists what changes. The text quotes one of the two
runs. fig2g-reversal-trends lies on its limit, and it and the outcomes marked as depending on the seed are
borderline.

Two outcomes changed in a third verification round. fig4b-tg-novel-clustered is reproduced, with the hot
cluster that is stronger on warming counted as the paper's hot and heating type, which is new in the
medulla. Counted as the plain hot type, one of the two intervals just includes 1.
fig4c-decode-temperature is not reproduced, as its criterion has no rule for a partial outcome. The median
R2 is 0.877 and 0.861 where more than 0.9 is needed. The cutoff of 0.5 passes, and so do one or two of the
four redraws, depending on the processor, so this is weak evidence against the paper.

The problems found are in the attempt record,
[`attempts/balakrishnan-2025-01.yaml`](../../attempts/balakrishnan-2025-01.yaml). The most important
one is a 28 C recording in DANDI:000703 that is deposited twice.

| Claim | Outcome |
|---|---|
| tables1-experiment-counts | Reproduced |
| tables1-bout-counts | Reproduced |
| fig1c-displacement-rises | Partially reproduced |
| fig1d-ibi-falls | Reproduced |
| fig1e-turns-increase | Reproduced |
| fig1fg-occupancy | Partially reproduced |
| figs1a-thigmotaxis | Reproduced |
| figs1b-ibi-shorter-in-gradient | Reproduced |
| figs1c-displacement-longer-in-gradient | Reproduced |
| median-delta-t | Reproduced |
| figs1de-temperature-change-range | Not reproduced |
| fig1h-turns-larger-when-heating-in-hot | Reproduced |
| fig1h-turns-larger-when-cooling-in-cold | Reproduced |
| figs1g-nonparametric-hot | Reproduced |
| figs1h-nonparametric-cold | Reproduced |
| fig2a-displacement-autocorrelation | Reproduced |
| fig2a-uniform-equals-gradient | Reproduced |
| fig2b-turn-autocorrelation | Reproduced |
| fig2e-alignment-by-temperature | Partially reproduced |
| figs2a-uniform-alignment | Reproduced |
| fig2f-persistence-highest-cold-improving | Reproduced |
| fig2f-worsening-shortens-cold | Reproduced |
| fig2f-context-in-hot | Reproduced |
| fig2f-trajectory-counts | Reproduced |
| figs2b-uniform-persistence | Reproduced |
| figs2c-reversal-length | Reproduced |
| figs2d-reversal-handedness | Reproduced |
| reversals-within-ten-bouts | Reproduced |
| fig2g-reversal-trends | Partially reproduced |
| fig2g-context-flips | Reproduced |
| fig2h-reversal-preference-cold | Reproduced |
| fig2i-cold-trajectories | Reproduced |
| fig2i-near-preference | Reproduced |
| fig2i-hot-trajectories | Reproduced |
| figs2e-uniform-reversals | Reproduced |
| figs2f-uniform-trajectories | Reproduced |
| fig3-segmented-neurons | Partially reproduced |
| fig3bc-seven-medulla-types | Reproduced |
| fig3def-types-tile-stimulus | Reproduced |
| fig3-more-cold-neurons | Partially reproduced |
| figs3e-types-in-most-fish | Reproduced |
| figs3c-unclustered-low-correlation | Reproduced |
| figs3dj-decorrelated-in-medulla | Reproduced |
| figs3f-mostly-nonlinear | Not reproduced |
| figs3g-higher-order | Reproduced |
| fig3g-trigeminal-projection | Blocked: data missing |
| fig3hi-three-trigeminal-types | Reproduced |
| fig3h-hot-type-in-one-fish | Not reproduced |
| fig4a-cold-hot-clustered | Reproduced |
| fig4b-tg-novel-clustered | Reproduced |
| figs4b-prediction-of-types | Not reproduced |
| fig4c-decode-temperature | Not reproduced |
| fig4c-decode-temperature-change | Reproduced |
| fig4c-decode-context | Reproduced |
| figs4f-sensitivity-cooling-heating | Partially reproduced |
| fig4d-types-tile-gradient | Partially reproduced |
| figs5a-features-decodable | Reproduced |
| fig5b-interaction-parameter | Reproduced |
| fig5c-parameter-correlation | Reproduced |
| figs5c-emission-models | Reproduced |
| fig5d-transitions-stimulus-controlled | Reproduced |
| fig5e-reversal-contrast | Reproduced |
| fig5f-persistence-contrast | Partially reproduced |
| fig5g-general-mode | Reproduced |
| fig5hi-turn-emissions | Reproduced |
| fig5jk-displacement-emissions | Reproduced |
| fig6bd-hot-avoidance | Reproduced |
| fig6c-constant-fails-cold | Reproduced |
| fig6c-stimulus-gives-cold-avoidance | Partially reproduced |
| figs6a-d-simulated-kinematics | Reproduced |
| figs6e-simulated-turn-correlation | Reproduced |
| figs6f-simulated-preference | Reproduced |
| fig7a-persistence-best-predicted | Reproduced |
| fig7a-general-least-predicted | Reproduced |
| fig7b-types-beat-stimulus | Reproduced |
| fig7c-reversal-weights | Partially reproduced |
| fig7c-persistence-weights | Partially reproduced |
| fig7c-general-weights | Reproduced |
