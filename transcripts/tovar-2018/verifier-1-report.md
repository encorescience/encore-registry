**Basis.** I worked from the notebook outputs, `mea.py`, the claims file, the paper, the archive's file list, and the linked mea-tools commit. I also ran `mea.py` on synthetic data. `docs/protocol.md`, `docs/archives/` and the attempt record were not supplied. The claims file has 53 claims: 45 tested and 8 blocked.

## A. Outcomes

Where FIND readings disagree and the criterion does not accept either one, I used the notebook's stated choice, FIND (b), except where noted. "By the letter" means the criterion is met but I consider the evidence weak.

| Claim | Outcome | Reason |
|---|---|---|
| propagation-signals-in-every-recording | reproduced | FIND (b) finds at least 5 signals in all 23 recordings. FIND (a) finds only 1 in three of them. |
| fig1b-cooccurrence-count | not_reproduced | Best count is 1526 (demo4, PAIR), 4 below the 1530 bound; all-six is 1044. The code's default two-polarity detection gives 1898, so this is a near miss that depends on detection. |
| fig1c-invariant-order | partially_reproduced | The paper's order is the most frequent (92.2, 47.6, 80.8%), but exceptions occur under both readings. |
| fig1c-first-electrode-waveform | partially_reproduced | F9 has the smallest relative initial positive peak, but E7 has a larger negative peak than F9 in all three recordings (stored-voltage demo2 by only 0.1 uV). |
| fig1c-f9-f10-offset | reproduced | 0.264 to 0.325 ms. |
| fig1d-latency-range | reproduced | demo4 mean is 1.098 ms, in the paper's order. This is marginal: demo2 is 1.123, and all medians and averages are 1.125 to 1.186, outside 0.9 to 1.1. |
| fig1d-latency-cv | not_reproduced | At most 2 of 5 CVs are in range, and 3 are needed for partial. Only a robust variant outside the criterion fits (demo4, 5 of 5). |
| fig1d-next-occurrence-longer | reproduced | Reading (a) ratios are all at least 15.6. Reading (b) fails. |
| consecutive-electrode-interval | reproduced | 0.067 ms (a) and 0.134 ms (b), both inside 0.03 to 0.33. |
| fig1-example-velocity | reproduced | 0.454 to 0.535 m/s. |
| fig1e-first-electrode-largest | partially_reproduced | FIND (b) gives 100% of 14 groups and FIND (a) 37.5% of 8; the target is 70.4 ± 7.04. The 100% is biased by construction (B1). |
| fig1f-first-electrode-peak-scaled | partially_reproduced | FIND (b) meets the letter (1.0, all p < 0.0005) but is biased by construction (B1). Under FIND (a) the first position is not highest (0.56 against 0.64, p 0.94). |
| fig1f-shallow-amplitude-decline | not_reproduced | The fall is 63 to 68% (b) or 0 to 11% (a), against 36 to 44%. |
| fig2a-signals-per-recording | reproduced | By the letter: FIND (a) is 4.105 against a bound of 4.1. FIND (b) is 13.2, and both detection variants of (a) fail (4.05, 4.00). |
| fig2b-electrodes-per-signal | reproduced | FIND (b) gives 3.30. FIND (a) gives 12.6. |
| electrodes-affected-share | not_reproduced | 43.1% and 36.2%, against 22.5 to 27.5%. |
| fig2c-share-per-electrode | blocked (data_missing) | The recording is not identified, and no deposited file matches at H1 and J1. |
| spike-count-reduction | reproduced | 58.4% (a), 30.6% (b), 46.6% (code), allowed 22.0 to 60.4. |
| doubled-spacing | partially_reproduced | FIND (b) gives 23.2% on average and offsets of 7.1 to 42.9%, none in 27.7 to 33.9. The only value in range is 2 of 6 signals at one offset under FIND (a). |
| ipsc-neurons | blocked (data_missing) | No human recording is in the archive. |
| fig2d-firing-frequency | reproduced | Means are 0.53 to 4.84 Hz. The bound (0.01 to 10.05) is almost uninformative. |
| fig2e-sorting-efficiency | partially_reproduced | FIND (b) gives 61.6%, below 63 but over half. FIND (a) gives 66.0%, in range. |
| fig3a-cooccurrence-count | reproduced | avg1 has 2014 in 180 s. |
| fig3a-averaging-reveals-electrodes | partially_reproduced | E7 and E9 are also above threshold, and 48 to 54 further electrodes pass instead of 14. All 16 map electrodes pass. |
| averaging-expands-signals | partially_reproduced | FIND (b) gives 3.30 and 32.3, the second above 27.6. FIND (a) gives 2.51 and 26.7, both in range. |
| fig3c-latency-grows-with-distance | reproduced | Slopes are positive in 63.0% (a) and 66.3% (b), and pooled slopes are positive. The relation is very weak (pooled r 0.17 and 0.07). |
| fig3c-mean-velocity | reproduced | By the letter only: FIND (b), all signals, gives 0.80 m/s with SD 4.42. See B4. |
| fig4b-control-slope-flat | blocked (data_missing) | The archive has one 30 C recording. The within-recording proxy (0.0086, 0.0024) is flat but not decisive. |
| fig4b-temperature-example | reproduced | Map electrodes, parabola: 0.145 (17.0%) and 0.246 (32.6%). |
| fig4b-linear-fits | reproduced | r2 is 0.985 and 0.977 with map electrodes. |
| fig4c-temperature-resolved | blocked (data_missing) | No recordings 2 C apart. |
| fig4c-five-percent-per-degree | not_reproduced | The criterion's readings give -66.3 and 1.70% per C. Only a non-criterion variant (listed pairs, Theil-Sen) fits, at 5.59. |
| fig5-axon-morphology | blocked (data_missing) | No image is deposited. |
| fig6c-ttx-amplitude-unchanged | reproduced | ANOVA p is at least 0.84 in both classes and both readings. The 10 nM ratios (0.965 and 1.071 for FIND b) are in tolerance. |
| ttx-array-isi | reproduced | Pooled intervals: 79.5 ms (second control), 21.7 ms (5 nM), 19.0 ms (10 nM). The first control (104.9 ms) matches neither culture. |
| ttx-burstiness-index | blocked (methods_underspecified) | Control and 10 nM files for one culture exist, but I also could not find the formula or weights. |
| ttx-single-neuron-isi | partially_reproduced | The average falls in both doses, but FIND (b) gives 94.7 and 80.7 ms, outside tolerance, and control (1643 or 1365 ms) is also outside. |
| ttx-20nm-silences | blocked (data_missing) | No 20 nM file. |
| fig6de-ttx-example | reproduced | Map slopes are -0.141, -0.230 and -0.403. G5 to F8 goes from 0.643 to 0.899 ms. |
| fig6f-ttx-slows-propagation | not_reproduced | Mean TTX slopes are positive under both criterion readings (b: 0.525, 0.391, 0.590). |
| ttx-temperature-sensitivity-unchanged | blocked (data_missing) | No 6 nM or TTX temperature series. |
| detection-falls-with-amplitude | reproduced | Spearman rho is 0.45 and 0.46. Median probability is 0.05 below threshold and 0.92 above (b). |
| fig7b-stable-electrodes | not_reproduced | Only 2 of 15 electrodes are within the K5/F3 bound (0.5%), and those two are K5 and F3. The bound is degenerate: 12 of 15 are within 35%. |
| fig7b-emergence-and-elimination | reproduced | H4 goes 3.76, 0.18, -5.45 uV. E2 goes 8.29, 6.03, 3.62 uV. |
| fig7b-components-differ | reproduced | By the letter: E2 components fall 55.5% and 56.3%. H4's positive peak falls 42.8%, which is hardly "unchanged" (B7). |
| fig7e-expansion-contraction | not_reproduced | Counts are 27, 31, 39, 41, 43, 44, 44, so there is no fall by 26 DIV. Expansion, gains and losses hold, and variants (100 averaged, at least 5 uV) do show a fall. |
| fig7f-signal-lifetimes | not_reproduced | No signal lasts all seven days, and 75 to 80% last one day. |
| lost-signals-do-not-return | not_reproduced | 3 to 5 signals return after a gap in every combination. |
| fig7c-d6-always-first | reproduced | D6 is earliest among map electrodes on all three mapped days, by only 0.013 to 0.032 ms over E6. Reading (b) fails at 17, 20 and 21 DIV. |
| fig7d-d6-amplitude-increase | reproduced | 57.1 uV at 11 DIV, 97.1 at 26, and higher on every later day. The relative positive peak is at most 0.065. |
| fig7g-d6-spike-narrows | reproduced | 0.60, 0.30 and 0.20 ms at 11, 17 and 26 DIV. |
| fig7h-latency-falls-then-rises | reproduced | All three electrodes do so, but C8 rises only 0.005 ms from 17 to 26 DIV (0.040 ms at its highest). |
| fig7h-f11-stable | reproduced | After 17 DIV, F11's relative range (0.082) is the smallest. Over all days with a spike, C8's is smaller (0.289 against 0.304). |

## B. Problems

1. **[affects a conclusion]** `mea.signals`, reading (b); cells 42, 44, 46. The index is the electrode with most co-occurring spikes, and only electrodes it leads are attached. Large spikes are detected more often, so this favours a largest-first electrode. In my simulation, with amplitude independent of position, the first electrode was truly largest in 23% of cases, but in 66% of FIND (b) signals with three or more electrodes. The 100% in cell 42 and the p values in cell 44 are therefore not independent evidence. The notebook does not say so.

2. **[affects a conclusion]** Cell 0, choice of FIND (b). It is justified by its closeness to the paper's 4.1 electrodes, which is itself a tested result (fig2b). The same reading overshoots signals per recording (13.2 against 7.5). fig2a passes only under (a) and fig2b only under (b), so no single reading reproduces both.

3. **[affects a conclusion]** CONSTITUENTS (b), `mea.read_average`; cells 59, 61, 63, 70, 74, 77, 79, 94.
   - The rule admits many tiny deflections: in avg1, 42 electrodes outside the map pass, with a median of 1.22 uV.
   - `read_average` takes the minimum anywhere in the 5-ms window, so peaks can jump between recordings.
   - Pure noise gave no false positives in my test, so these are probably real but unrelated or correlated activity.
   - In the worked examples, map electrodes match the paper closely while this rule gives r2 of 0.29 to 0.48 for temperature and positive slopes in TTX.
   - The failures of fig4c-five-percent and fig6f therefore reflect this assumed rule at least as much as the paper's claim. The conclusions should say so.

4. **[affects a conclusion]** Cell 65. Averaging inverse slopes that include near-zero and negative values is unstable. FIND (b) gives 0.80 with one index choice and -0.02 with the other. The positive-slope means (2.31 and 2.02 for the main readings) are far out of range. The in-range value looks accidental.

5. **[affects a conclusion]** Cell 15. PAIR was run only with F9 as reference. The archive's description lists the pair as F10 and F9. With a miss of 4 events, the reverse direction could change the outcome.

6. **[affects a conclusion]** Cells 106 and 108. Lifetimes rest on one of the paper's four arrays and on automatic re-detection. The D6/D5 pair has 687 to 3863 co-occurrences on every day, yet no signal is found on all seven days. The failures partly measure instability of FIND, not loss of signals.

7. **[does not affect a conclusion]** Cell 92. H4's "positive before" peak is measured before a negative peak that moves from 0.70 to 0.35 ms, so the first and last values cover different windows.

8. **[does not affect a conclusion]** Cells 7 and 8. The "hour 25" file starts 15.0 h after hour 0. The notebook discloses this. The fig7b outcomes should be worded as covering about 15 h by file time; the paper itself mentions both 25 h and 14 h.

9. **[does not affect a conclusion]** Cells 5 and 6. All files name a 200-um array. The notebook discloses this and reasonably uses 100 um, which matches the paper's 539 um. At 200 um, velocities would double.

10. **[does not affect a conclusion]** `UNIQUE`, cells 34 to 67. The 19 "recordings" come from six arrays, including repeated days, temperatures and TTX doses. Population SDs and p values are pseudoreplicated. The mean of array means is 3.61 (a) or 15.29 (b), and both fail fig2a.

11. **[does not affect a conclusion]** Cell 63. Signals with fewer than three non-index electrodes are dropped without being stated as an assumption.

12. **[does not affect a conclusion]** Claims file, fig3a-averaging-reveals-electrodes. The paper says D9 and F9 alone were superthreshold *before* averaging. The criterion tests the *averaged* peak against the threshold. The count of extra electrodes would still give partial.

13. **[does not affect a conclusion]** Claims file, fig7b-stable-electrodes. The K5/F3 bound can collapse to almost zero, as it did here, so failure says little about stability. The criterion was applied correctly.

**Checks that passed**
- Numbers derive from the loaded data; the sets hard-coded from the paper or description (maps, pairs) are labelled as such.
- On synthetic data, detection, latencies, PAIR, GROUP, AVERAGE and SLOPE recovered the known values.
- By reading, the ported peak finder, tagger rule and OPTICS parameters match the linked commit.
- I found no unit errors and no training/test split that could leak.

**Blocked claims.** The archive's file list and checksums contain exactly the 23 recordings used, plus documentation. All seven data_missing blocks are correct. For burstiness, the [abstract](https://pubmed.ncbi.nlm.nih.gov/25256642/) names three weighted components but gives no equation, and mea-tools has none. No part can be tested without guessing.

## C. What I could not check

- **fig1b:** the count with F10 as reference and F9 as test, for all three recordings.
- **fig1e, fig1f:** the same tests with groups formed without using spike count, for example with the index chosen as the earliest electrode.
- **fig4c, fig6f:** per-signal slopes with electrode lists and fit plots, to separate mislocated peaks from real changes. Restricting peaks to a window around the control latency would help.
- **fig7f, lost-signals:** for each signal and day, the co-occurrence count and the FIND rule that failed. This would separate lost signals from missed detections.
- **fig7c-d6:** map-based latencies at 13, 15, 20 and 21 DIV, using the union of the three maps.
- **PAIR variant from the paper alone:** `process` computes it for five experiments, but the chosen partner is printed only for temperature (cell 70).
- **fig2e:** agreement of the OPTICS port with the original code. I compared it by reading only; a side-by-side run on one electrode would settle it.
- **Raw loading:** I did not download data, so the custom chunk decoder in `mea.load` is unverified. Comparing one block with a plain `h5py` read would settle it.
