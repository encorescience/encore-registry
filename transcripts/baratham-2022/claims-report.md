I wrote `claims/baratham-2022.yaml` from the paper's full text. The checker reports 38 claims, 38 quotes, 7 statistical values and 0 problems.

**Text read**
- I read the version of record (PMC web page as text), including the Methods, legends and Table 1. The paper cites no supplement.
- No PDF was supplied, so I did not see the figures. Every value used is printed in the text or a legend.
- I read the linked code at commit `199ab7c` (https://github.com/BouchardLab/OriginsOfECoG). It covers the column model, the spectral transform and the simulation spectra.
- The code has nothing for frequency response areas (FRAs), tuning, bandwidth, UoI Lasso, the statistical tests, the regressions or multiunit thresholding.
- From the dataset I read only its published description.

**Claims**
- There are 38: 21 on the recordings or their weights, and 17 that use the simulation. Three of those 17 also use the recordings, and one is about a feature missing from the simulation.
- All 38 have a quote and a criterion, 5 have statistics and 13 have expected values.

**Details the paper leaves open, with the readings named**

| Detail | Readings |
|---|---|
| Multiunit (tMuA) threshold, never given | No threshold (500 to 1100 Hz component), or threshold crossings with an assumed value |
| Tuning shuffle | All entries together, or along each axis in turn |
| FRA boundary scaling | To the loudest amplitude, or over the full amplitude range. How to find the inflection point is also open |
| Best frequency | Weighting by the responsive region or by the boundary itself; averaging in Hz or octaves. The Results' "maximally drives" definition is used where that figure's code uses it |
| Lasso model | Regressors are tuned or all electrodes; response is ±5 ms around the peak or the 10 to 20 ms maximum. UoI settings are not given |
| 70% weight share | From the median map, the two axes, or each electrode |
| Weights in the direction and component tests | Neighbours averaged, all distances, or each neighbour separately |
| Spectrum correlation | 10 to 1100 Hz, or all 54 bins |
| Layer and slice window | Centred on the full signal's peak, or on each contribution's own peak (as in the code) |
| Regressions | With or without an intercept; for slices, synchrony of somas or segments |

Several claims are worded without a measure ("highly overlapping", "often", "notable", tonotopy, "stark contrast"). Their criteria say so, and mark any cut-off as an assumption or standard choice.

**Missing from the paper**
- **Simulation internals:** neuron and segment counts, layer spike times and membrane potentials are not printed or in the repository. Four claims need them: `fig4c-layer-time-to-peak`, `fig6f-layer-regression`, `fig7ab-segments-by-depth` and `fig7h-slice-regression`.
- **Grid orientation and auditory field borders:** the paper gives no rule for drawing the borders.
- **Sample size at −40 dB (Figure 5c):** it is not legible in the text.
- **Recordings:** the paper uses five placements in four rats, but the dataset description lists four recordings from three. The tuned-electrode totals may therefore not be testable.

**Inconsistencies in the paper**, noted in the opening comment:
- The Methods give six simulated input rates; the Figure 5 legend and the code give eight.
- The last 14% of high gamma is attributed to "layers I and IV", which I read as I to IV.
- The code spaces simulated stimuli 0.3 s apart, while the Methods say 1 s.
