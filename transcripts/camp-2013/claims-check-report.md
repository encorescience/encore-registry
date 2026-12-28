The claims file is ready for an attempt, with `ready: true` in its new `checks` entry.

**Checker:** `claims/camp-2013.yaml: 27 claims, 25 quotes, 64 statistical values, 0 problems`

A separate script compared every rho, p-value, expected value and tolerance with Table 1, and all of them match. I also viewed Figures 5, 6, 7, 9, 10 and 11.

**Changes, by claim**
- **Stimulus-response claims (Figures 6, 7, 9, 10):** the short response window was 0 to 0.5 s. It is now 0.1 to 0.6 s, because the Introduction places the 500 ms phasic period after a latency of 75 to 128 ms.
- **Opening comment:**
  - The 4 s duration now applies only to odours and light, since sugar was one short touch.
  - I recomputed the inference that short-timescale rho comes from zero-padded spike lists (reading s1). It holds, and the fitted spike counts also rank the units as Figure 5 does.
  - I added the bin counts implied for the two recordings with no printed duration.
- **`table1-long-timescale-rho`:** the printed rho and p for N90127le imply about 110 bins, not the 184 s of Figure 5C. This is now noted.
- **`fig6-no-odour-response`:** the criterion gave no outcome when only one window failed. That case is now partially reproduced.
- **`fig7-units-respond-differently`:** unit 4 spikes in two trials of Figure 7D, not one.
- **`fig9-other-odours`:** Figure 9B shows unit 2 rising in the heptanal trials, against the text. This is now noted.
- **`fig9-10-oscillatory-activity`:** added unit 2 of n90127ri, from the Figure 7 legend.
- **`fig11-single-neuron-one-unit`:** spike uniformity is shown but not judged, because the paper gives no measure.
- **New claims:** `fig7-phasic-tonic` and `fig7d-unit4-when-others-quiet`, both findings in Results paragraph 5 that had no test.

**Still open**
- The paper does not say how unbinned spike lists of different lengths were paired. Reading s1 is an inference from Table 1, so any outcome under it rests on an assumption.
- The paper gives no test, window or threshold for stimulus responses. The decision rules in those claims, including the two new ones, are marked as assumptions.
- The paper contradicts itself on these points, and the criteria name each one:
  - which unit of n90122b rises
  - the octanone responses in n90127b
  - the response of unit 4 in n90127ri
  - whether there are five or seven dye-coupled recordings
- The Figure 10 legend announces 18 traces but names 17 stimuli.
- It is not known why N90127le has too few implied bins.

Nothing was committed, and I did not look at the dataset's data.
