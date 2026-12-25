**`claims/neyhart-2024.yaml` is ready for an attempt (`ready: true`).** Checker result after my edits: `51 claims, 50 quotes, 45 statistical values, 0 problems`.

I checked every claim against the paper's text. I also checked figure-only values against the figures and supplement (downloaded from the open PMC bucket), and the method against the linked code. I found no wrong statement, quote, statistic or expected value. Each main finding has a claim, and none comes from outside this paper. No claim ids changed.

**Changes**
- **Header, M3:** the linked code has a 1 Hz lowpass filter that the file had missed. The Methods don't give a filter type, so M3 now names this one.
- **Header, M1:** the paper's unclear wording on quiescence ("removing all running periods - 3 s") is now quoted, with the reading used and a variant.
- **Header, disagreements within the paper:** I added two:
  - The Discussion says ACh leads dilation by about half a second, but the printed medians are 0.20 to 0.35 s.
  - The Results say axons peak in the first 4% of the run, but the Figure 4E legend says 4.8%.
- **`fig1c-ach-puffs`:** the 50 µm radius now cites the Figure S5D legend, because the Methods print mm.
- **`fig4d-peaks-by-run-duration`, `fig4e-ach-peak-lags-with-duration`, `fig4g-peaks-by-dilation-size`:** added the pairwise results printed in the figure, for comparison only.
- **`figs4-coherence-around-running`:** the low-frequency test covered only ACh and pupil, but the sentence is ambiguous. It now also covers axons and pupil, and the measure is defined.
- **`fig6g-order-preserved`:** order was judged only by the trace minima, which nearly coincide in the paper's own figure. Order by the maxima is now a second reading.
- **`fig7b-lstm-training-accuracy`:** the paper's wording for the 256-node network is now quoted, with two readings.

**Still open**
- **Undefined measures:** the paper never defines rise time, peak window, decay fit, matching, run selection for quartiles or dilation magnitude. The timing and size claims rest on the readings the file names.
- **`figs2b-dilation-durations`:** the histogram holds about 17,000 dilations by eye, more than either pooling reading gives.
- **`fig5d-example-prediction`:** the example recording isn't identified, and using the best one favors a match.
- **Figure 7 claims:** the LSTM's units, learning rate, batch size and sampling rate are not given.
- **Findings shown without a measure:** some pass/fail bounds are the file's own, and it says so.
