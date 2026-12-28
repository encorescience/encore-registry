I wrote `claims/sandler-2017.yaml`. The quote checker reports 0 problems, and nothing is committed or pushed.

**Text read**
- I read the published article as served by Europe PMC (PMC5521875): main text, Methods and all figure legends.
- I also read the 7-page Supplementary Methods PDF.
- No PDF of the article was supplied, so I did not see the figures. No claim rests on a value read from a figure.
- The paper links no code.
- From Dryad I read only the title, abstract and version dates. The abstract repeats the paper's.

**Claims**

| | Count |
|---|---|
| Claims | 31 |
| With a quote | 31 |
| With statistics | 19 (23 values) |
| With expected numbers | 16 |
| With a criterion | 31 |

Shared methods are in lettered blocks in the opening comment, and the criteria cite them. Open details are varied one at a time from a stated base reading.

**Details the paper leaves open, and the readings named**
- **Spike window around the sample phase:** -1 to +5 s, -1 to +1 s, or -5 to +5 s.
- **Sample-presentation cells:** where the 2 s window sits, which standard deviation is used, and whether cells are counted per session or per neuron. The histogram bin width is also unstated, so the paper's 4 ms bin is used.
- **CA3 to CA1 models:**
  - Number of Laguerre functions: 4, 3, 5 or 6. The paper only implies at least 3.
  - Train/test split: halves, or alternate trials.
  - Data used for the correlation and for the final fit: training set, testing set or all data, as listed in the file.
  - Shuffling: time bins, or whole trials.
- **Theta power:** normalised or not, 4 to 7 Hz or 4 to 9 Hz for the filters, and unpaired or paired test for the spike trains.
- **Meaning of "Δ %":** percentage points or relative change. For significant models and connected pairs, it is also unclear whether proportions or counts are compared.
- **Correlations with behaviour:** the control reference is the animal's mean or its nearest preceding control session, and the change is a difference or a percentage.
- **gPDMs (global principal dynamic modes):** scaling before the decomposition. The sign of the feedback modes has to be taken from Figure 4B.

**Judgement thresholds that are mine, not the paper's**
- "Some" cells is read as at least two, and "several" as at least three.
- "Almost all" the energy in the first bin is read as more than half.
- The rules for a partial reproduction are also mine.

**Missing or inconsistent in the paper**
- The Figure 3 legend says the supplement explains how reductions "relative to control sessions" were taken. It does not.
- The number of sessions in the correlations is never given. The printed R² and P values fit about 13 to 19 points by my calculation, but the described design implies about 48 to 75 THC sessions.
- No rule is given for why three gPDMs were "sufficient", so `three-gpdms-sufficient` may end up blocked as `methods_underspecified`.
- The example system in Figure 2 and the example cell in Figure 1D are not identified.
- Supplementary equation 2 starts the feedback sum at lag 0, which would regress the output on itself. The file starts it at 1 bin.
- The abstract says feedforward excitation fell, but the Results find no significant change in the feedforward excitatory index (P = .14).
- The Results and the Figure S6 legend describe the same P values as different tests. The file follows the legend, which describes correlations.
