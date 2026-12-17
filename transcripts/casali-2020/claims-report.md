I wrote `claims/casali-2020.yaml`. It has 26 claims, and the quote checker passes it: 26 quotes, 12 statistical values, 0 problems. Nothing is committed.

**Text read.** The version of record (Europe PMC JATS, PMC7599228): main text, legends and Methods, plus the Supplementary Information (Supplementary Note 1, Table s1, Figs s1 to s5), the description of supplementary files, and Supplementary Data 1 (the xlsx source data). The text lacks the two display equations (the E–I balance and the sigmoid gain fit); I read them from the nature.com HTML version of record. I did not read the Supplementary Movies.

**Code read.** github.com/dbbs-lab/Cerebellum-granular-layer-model-NEURON-Python at commit 89feae7. It holds only the network model and its simulation driver. There is no analysis code for the calcium imaging (SLM-2PM) or voltage-sensitive dye imaging (VSDi).

**Claims.**
- **Totals:** 26 claims (1 is a `link` check that the dataset holds the paper's recordings). All 26 have a quote and a criterion; 5 have statistics and 10 have expected values.
- **Calcium imaging, data `dataset` (11 claims):** cell counts, signal-to-noise, peak timing, the gabazine effect, the E–I core/periphery pattern, sagittal against coronal (an absence claim), the CaR-P/CaR-D values and counts in control and in gabazine, the inversion of their ratio, and the radial profiles.
- **Data `elsewhere` (15 claims):** 14 on the simulations point at the model repository. The VSDi recordings are not deposited, so the VSDi half of claim `fig7-vsdi-matches-model` cannot be tested.
- **One detail the source data settles:** the reported CaR-P/CaR-D values (for example 99.8 ± 6.5%) are the mean over the post-HFS time points of each category's average change, ± SEM across time points. I checked this against Supplementary Data 1.

**Details the paper leaves open, with the readings named:**
- **E–I formula:** the printed (E_norm − I_norm)/E_norm, against E_norm − I_norm. The text says E–I ranges from 1 to −1, which only the second one fits.
- **Responding cell:** a response above 3 times the baseline SD, or a peak of at least 0.2.
- **Noise:** the SD of the baseline samples, with the SE over the 3 repetitions as a variant.
- **Peak time:** measured from the first pulse or from the last.
- **"Persistent" ±20% change:** the mean over all post-HFS points, the mean over the last 10 min, or every point beyond the threshold.
- **What the unpaired t-test for CaR-P/CaR-D compares:** cell amplitudes before against after HFS, or time points before against after.
- **Centre for the radial profiles:** the cell of maximum potentiation or of maximum control response.
- **Simulations:**
  - What differs between the 10 independent simulations: seeds or unit positions.
  - Pixel depth for the gain maps: the full 150 µm, or a 10 µm slab.
  - Core radius: the inner half of the unit radius, or 20 µm.
  - Whether the 10 to 100 Hz numbers are before or after plasticity: both are shown.
  - Fig. 8d shell width: 5 µm.
  - Which mechanisms Supp. Fig. s5 switches off: the new connections the Methods list.
- **Standard choices I made, where the paper gives no test** (stated as such in the file):
  - Distance-median comparisons for the core/periphery claims.
  - Spearman correlations for firing pattern against position.
  - A Kolmogorov-Smirnov test for pattern separation.
  - A one-quarter threshold for "not much changed" in Supp. Fig. s5.
  - Half-radius bins for the core in the Fig. 6b gain plot.

**Missing from the paper:**
- **Unpublished data:** the full calcium-imaging set and the VSDi data are available only on request. The EBRAINS dataset holds examples only, and its description also names Gandolfi et al. 2014, so some recordings may come from that study; the link claim checks this.
- **Unstated simulation details:** Fig. 7 (core radius, what n = 50 counts) and Fig. 8 (unit positions, input durations).
- **Inconsistent glomerulus count for the model unit:** 48, 42 or 50 in different places.
