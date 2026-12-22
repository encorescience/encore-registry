I wrote `claims/theis-2016.yaml` with 23 claims. The quote checker reports 23 claims, 23 quotes, 12 statistical values and 0 problems. Nothing is committed.

**Text read**
- **Main paper:** the accepted author manuscript from PubMed Central (PMC4888799), with Results, Discussion, Methods, the legends of Figures 1 to 8, and Tables 1 and 2.
- **Supplement:** the publisher's Supplemental Information (mmc1.pdf), read as text: the legends of Figures S1 to S6 and the Supplementary Experimental Procedures.
- **Code:** github.com/lucastheis/c2s at commit 9f12398. It holds only the STM method (the paper's new algorithm): preprocessing, training, leave-one-cell-out and evaluation. It has no code for the other algorithms, the figures, the statistics, the training-set-size analysis or the simulations.

**Counts**
- 23 claims, all with quotes and all with criteria.
- 3 claims have statistics: 6 entries, all 95% confidence intervals (the correlation, information-gain and AUC differences). These give the 12 values the checker counted.
- 8 claims have expected values.
- One claim is `data: elsewhere`: the Svoboda lab data, which by its description is CRCNS cai-1. The paper gives no identifier for it.
- The simulated-data claim (Fig. 8b) does not use the dataset.

**Details left open, and the readings named**
1. **Competitor algorithms.** The parameter grids for VP10 (54 sets), YF06 (66 sets), OD13 and SI08 are not listed, and the paper published no code for PP13, YF06 or SI08. Readings: (a) public implementations of the same methods with grids over the named parameters; (b) compare against VP10, VP09 and OD13 only.
2. **"Next best competitor"** in the Wilcoxon test is read as the one with the highest mean in that dataset.
3. **"Across all recordings"** is read as the 75 traces pooled. For the information-gain improvement the summary is open: (a) median of per-trace differences; (b) pooled relative gain, bootstrapped; (c) mean of the per-dataset differences.
4. **Algorithm subsets in Figs. 6, 7 and S5** are named only in figure legends I could not read. Readings: (a) all seven algorithms; (b) at least SI08, PP13, VP10 and YF06.
5. **Table 1 firing rate:** (a) total spikes over total time; (b) mean of per-trace rates.
6. **Thresholds the paper doesn't give,** each with a 2 SEM reading and a test-based reading:
   - "marginal" gain of the neural network over the STM;
   - "saturated" performance with 5 to 10 training cells and with about 10,000 training spikes;
   - "not particularly sensitive" to the STM settings K and M;
   - "largely independent" of firing rate (90% of the rate range, my reading).
7. **Other open points:**
   - The bin width where correlation reaches 0.4: linear or log interpolation.
   - Correlation during moving periods: concatenated bins or per period, with means over traces or over cells.
   - How "STM+" (an SVM on the STM features) is built.
   - Bootstrap and subset-draw counts.
   - The simulation details: trace length, rate distribution, the noise model, and the "0 to 400 spikes per second" as printed.

**Missing from the paper or the run**
- The main paper's PDF was not supplied, so the significance markers and bar heights of Figures 2 to 8 could not be read. No claim rests on them, and the Wilcoxon outcomes are reported, not matched.
- The supplement PDF could not be rendered here (no poppler), so the algorithm subsets of Figures 6, 7 and S5 stay open (item 4).
- **Inconsistencies in the paper:**
  - The awake claim says the training data were 75 traces from 70 cells, where Table 1 gives 67 cells.
  - The Results cite "Fig. 7" for the artificial data, which is Figure 8.
  - The text reads "VF06" for YF06.
  - The Methods write "Fig. 5b–c" where 5c–d seems meant.
- **Limits of the deposit** (from the archive's description of cai-3):
  - cai-3 holds a subset of the paper's cells: 11, 21, 13, 6 and 9 recordings for datasets 1 to 5, against the paper's 16, 31, 19, 9 and 15.
  - It lists no ball velocity, which the moving-versus-stationary claim (Fig. 7f) needs.

The author still has to confirm both from the data.
