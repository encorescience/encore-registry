I wrote `claims/bezaire-2016.yaml`. The quote checker passes it: 31 claims, 30 quotes, 5 statistical values, 0 problems.

**Text read:** the version of record, open access, from Europe PMC (PMC5313080). That covers the main text, figure legends, figure supplements and source-data legends, Tables 1–7, Methods, Discussion and Appendix 1. No PDF was supplied, and none was needed: Tables 5 and 7 are readable in the flattened text and hold the numbers behind Figures 5 and 6. No supplement was missing.

**Code read:**
- **SimTracker** (github mbezaire/SimTracker, commit 94fd139): its scripts for spike density functions and Welch spectra, spike phases and Rayleigh tests, the LFP filter, the cells near the electrode, firing rates and theta–gamma coupling.
- **Model code** (github mbezaire/ca1, commit f6fdf4f, the current version): I used its connection parameter files to find the GABA-A weight scaling. I did not read the ModelDB 187604 copy that the paper names as the version it used.

**Claims:** 31, of which 30 have quotes. The one without a quote is the Table 5 firing rates: no sentence states them, and the table's header is garbled in the extracted text. Statistics are recorded for 2 claims:
- **Table 5 modulation:** Rayleigh p-values (4.58e−130, 1.46e−32, 1.13e−07, the rest printed as 0).
- **Figure 6H:** ANOVA, p = 1.8e−05, three runs per condition.

28 claims have expected values. All 31 have criteria. Six of the criteria use thresholds or tests that are my own because the paper gives none, and they are labelled as such:
- the onset of theta
- the stability of theta
- theta–gamma coupling
- the phase–modulation correlation
- the two phase groups
- what "restored" means in Figure 6H

**Details the paper leaves open, with the readings named:**
1. **Analysis window for the 4 s control.** The code stops at 2000 ms; the Figure 4 supplement legend says the full run minus the first 50 ms.
2. **Which cells feed Table 5.** The Figure 5 legend says cells within 100 µm of the electrode; the Methods and source-data legends say all cells. Firing rates are read as divided by all cells or by active cells only.
3. **Which run is the "Ctrl" row of Table 7 and Figure 6.** Either the 4 s control or one of the 2000 ms control repeats run for Figure 6H.
4. **Distance to the electrode.** Measured in the horizontal plane only (as the code does) or in 3D (using the 120 µm height given in the Methods).
5. **Spectrogram settings for Figure 4A.** The paper gives none; two multitaper settings are named.
6. **How "theta lost" is judged.** The overall spectral peak falling outside 5–10 Hz, or no pyramidal spikes. This reading fits every row of Table 7 against the text.
7. **What carries the 71 Hz gamma of Figure 4D.** Table 7 gives 25.4 Hz for the pyramidal cells, so three readings are named.
8. **Figure 6H test.** A one-way ANOVA over all three conditions, or control against GABA-A only.
9. **Figure 6 supplement 1H.** "Frequency" read as the theta peak or the overall peak.

**Inconsistencies and gaps a claim met:**
- **Figure 6D:** the supplement legend says SOM+ partial muting moved the oscillation out of theta, but Table 7 gives a 7.8 Hz peak. The criterion uses Table 7 and reports the conflict.
- **"Almost 300 times":** the model code gives a 270-fold GABA-A weight increase. The tolerance (300 ± 30) includes it.
- **Data not shown in the paper:** scaled-up inhibition (1% of pyramidal cells active at 1.8 Hz) and resting-potential spreads of 5 and 2 mV. Those claims are blocked if the dataset lacks the runs.
- **No claims written:** the Appendix single-cell and paired-recording characterizations. They come from single-cell simulations, not the network results.
