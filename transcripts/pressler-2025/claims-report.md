I wrote `claims/pressler-2025.yaml` with 62 claims. It passes the schema and all 62 quotes match the text word for word. The checker still exits non-zero on one value, a misprint in the paper's text (below).

**Text read**
- I read the version of record from the PubMed Central web page: Methods, all figure legends, Results and Discussion. The text cites no supplement.
- No PDF was supplied, so I did not see the figures.
- The only linked code, Toronado-Laser-Scanning (commit 6f00193), runs the microscope. Going by its file list and part of its ReadMe, it contains no electrophysiology analysis.
- From the archive I read only the dataset's title and description.

**Counts**

| Claims | With a quote | With statistics | With expected values | With a criterion |
|---|---|---|---|---|
| 62 | 62 | 34 | 31 | 62 |

**The checker's one problem:** the Figure 1E p-value is printed "p = 00095". The printed T = 4.62 with df = 10 gives 0.00095, so I recorded that and noted it in the criterion.

**Details the paper leaves open, with the readings named**
- **Sweeps averaged per condition:** all sweeps, or the last half.
- **Response baseline:** the whole pre-stimulus period, or the 10 ms before the stimulus.
- **Paired t tests:** on raw values, or on percent of control.
- **Mean percent of control:** mean of the ratios, or ratio of the means.
- **Synaptic event detection:** deposited event times, or the "up-jerk" algorithm with the cited papers' settings. No detector is named for IPSCs.
- **Success in minimal stimulation:** slope above 750 mV/s, or any evoked EPSP.
- **Measures with no exact definition:** readings are given for the 5–50% slope, the 4–24 ms slope, response onset, the second paired-pulse amplitude and the self-inhibition integration window. The same goes for when resting potential is read in CCPA, and how spikes are pooled for the 86.5% share.
- **Thresholds I had to choose:** the paper gives none for "abolished", "minimal decrease" or "near the start of the step". Mine are marked in the file as readings or choices.

**Inconsistencies in the paper, noted in the claims**
- **Figure 8H window:** 24–200 ms in the Results, 4–24 ms in the legend. Both are readings, and the Results version is preferred.
- **Figures 7C and 7G:** called paired t tests, but they compare different cells. The degrees of freedom fit unpaired tests, which the criteria use.
- **Adenosine on evoked EPSPs:** the printed p = 0.015 is one-sided; the two-sided value is 0.031.
- **Figure 3A:** 98.8% in the Results, ">99%" in the legend.
- **Figures 6D and 7G:** the text does not say which cell types the p-values compare.

**Missing from the paper that claims needed**
- The analysis code, and the detector's filter and threshold. I tried to get two of the cited methods papers from PubMed Central, but no text came back.
- An archive for the 2017 paired recordings behind Figure 3A and part of 3E. Those can be tested only if the dataset includes them.
- The test, sample size or numbers behind several "no change" results: Figures 2D, 2E (CCPA), 4C and 7D.
