I wrote `claims/rossi-2020.yaml`. `tools/claims_check.py` passes it with 22 claims, 16 quotes and 0 problems. There are no em dashes, no "rather" and no colon-space in plain scalars. Nothing is committed.

**Text read:** the version of record (Sensors 2020, open access), as JATS full text from Europe PMC (PMC7764161). It has the Methods, Results, Tables 1 to 4, the Figure 1 legend, the Discussion and the Conclusions. There is no supplement and no PDF. Two pieces are missing from the text:
- **Equations 1 and 2** (band-power integration and Cohen's d). The Methods describe both in words, so they don't block any claim, but the criteria name readings for them.
- **Figure 1** itself. I didn't see it; its claim rests on the Results text and Table 4.

The paper links no code. It names the `hrv-analysis` library, without version or settings.

**Claims:** 22 in all.
- 16 have quotes. The other 6 are marked `inferred`, because their numbers appear only in Tables 1 and 2.
- 0 have statistics: the paper reports no p-value, test statistic or confidence interval, only r, RMSE, bias, ES and Spearman coefficients.
- All 22 have criteria, and 16 have expected values.
- They cover:
  - the 6130 five-minute windows
  - the 2.18 ± 1.29% artifact rate
  - Tables 1 and 2: means, and agreement with the 5 min values at 0% and 70% missing values
  - the Results bounds (SDNN needs at least 2 min, rMSSD is fine down to 30 s)
  - the absence of systematic error
  - the Discussion's ES changes (0.12 ± 0.04 against 0.04 ± 0.03; 0.05 ± 0.02 and 0.15 ± 0.03)
  - the Table 3 Spearman values
  - the Table 4 spectrum and band shares (49.92 / 31.88 / 18.20%)
  - the effect of missing values on each frequency band, and that LF/HF is valid only at 4 min with no missing values

**Details the paper leaves open, and the readings named:**
- **Artifact detection:** (a) `hrv-analysis` defaults (300 to 2000 ms outlier bounds, malik method); (b) the library's other ectopic-beat methods.
- **Window placement:** how 5 min windows are placed and which are dropped, three readings (dropping incomplete windows, also dropping windows with gaps, aligning to clock time). Ultra-short windows: (a) a uniformly random start inside the 5 min window; (b) the first part of the window.
- **Gilbert burst model parameters:** (a) Morelli et al. (ref 23), an outside source I did not read; (b) a two-state chain whose long-run missing fraction equals the target, run at several burst lengths. The percentage is read as a share of beats, with a share of time as a variant.
- **rMSSD across removed beats:** (a) bridge the gaps; (b) use only beats that were adjacent originally.
- **ES formula:** (a) mean paired difference over pooled SD; (b) difference of group means over pooled SD.
- **Unit of analysis:** windows pooled across subjects, with per-subject means as a variant.
- **Periodogram normalization and frequency grid:** (a) astropy with PSD normalization; (b) the `hrv-analysis` lomb method.
- **Systematic-error test:** the paper gives no alpha or n. I used alpha 0.05 and windows as the unit.
- **"Change in ES with missing values"** in the Discussion: three readings named.

**Inconsistencies inside the paper, recorded in the claims:**
- **Tables 1 and 2:** the gap between the printed means doesn't match the printed bias (72.70 − 69.32 = 3.38 ms against −6.92 ms).
- **rMSSD ES change:** none of the readings gets the printed 0.12 ± 0.04 from Table 2. Reading (a) gives about 0.15 ± 0.03.
- **rMSSD bounds:** the text gives RMSE < 21.47 ms, but Table 2's largest such value is 21.41 ms. Its r > 0.75 also fails in some rows of the table.
- **Table 4 against the text:** the table's ES marks differ from the text for VLF and total power.
- **Table 4, 4 min at 0%:** LF and HF are printed identical to the 5 min values.
