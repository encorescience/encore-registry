I wrote `claims/schoppik-2017.yaml` with 32 claims. The quote checker passes with no problems.

**Text read**
- I read the full text from Europe PMC (PMC5700419, JATS), with the Methods and all figure legends.
- The supplement is six movies. I read their legends but did not see the movies.
- No PDF was supplied, so I did not see the figures.
- The paper links no code. It mentions custom MATLAB and LabView software without an address.
- From the archive I read only the title and description, which repeats the abstract and does not say what the files hold.

**Counts**

| | Claims |
|---|---|
| Total | 32 |
| With a quote | 32 |
| With statistics | 7 |
| With a criterion | 27 |
| With expected values | 14 |

The five claims without a criterion are exact counts, settled by their expected values.

**Details the paper leaves open, with the readings named**
- **Reflex gain:**
  - divided by the nominal or the measured platform velocity
  - only steps away from horizontal, or every step within ±30°
  - median or mean over steps
  - percent decrease taken per fish or from group medians
  - trials excluded by hand: all trials, or a stated threshold, where the data do not mark the exclusions
- **Light responses:**
  - sign of the "peak"
  - the test within each fish (signed rank or rank sum)
  - flash duration for the sparsely labeled fish
  - whether 0.23° is the median of 10 or 12 fish
- **"45°/s" (Fig 7A):** a velocity as printed, or an angle as the Methods measure it.
- **Facial nucleus control lesions:** the sign of the 38.5% and 31% changes is not given.
- **KillerRed controls:** their own siblings, or one group shared with nitroreductase.
- **Model:**
  - Time constant: 1.5 s as printed, or 1.5 ms, which is what the paper's own four-spike example fits.
  - Threshold: the minimum as printed, or the maximum, which fits its stated purpose.
  - Also open: the velocity profile, the binning of the fit, and where the 15% basal activity is added.
- **Labeled neurons:** whether "about 200" counts both sides or each side.

**Inconsistencies in the paper**
- The facial nucleus gain result (p = 0.41, n = 5) cannot come from an exact signed rank test on 5 fish. That test also cannot reach p < 0.05 with 5 fish, so these two "no change" claims have no power.
- The text cites Figure 5C for the nitroreductase and KillerRed results, but the legend puts them in 5D.

**Missing from the paper**
- There is no measure or test for "no systematic vertical component".
- There are no tests for the model comparisons, so those criteria use rules I stated, each marked as such in the file.
- "Scaled with duration", "abolished" and the smaller pan-neuronal response also have no reported test. Their criteria use the paper's general statistics section or its correlation test, plus an ordering rule I stated for "scaled".
