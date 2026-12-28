**Verifier report, round 1: Masoli et al. 2020 (doi:10.1038/s42003-020-0953-x) on EBRAINS CHJG-7QC v1**

The claims file has 25 claims. The notebook tests 10 and treats 15 as blocked. My outcomes: 3 reproduced, 1 partially reproduced, 6 not reproduced, 15 blocked.

I checked the EBRAINS data-proxy listing myself. It has 93 objects: 64 ABF files (only "CC step", "IV -70" and "EPSP" protocols), 27 empty folder entries, the data descriptor and the licence. So the notebook's inventory is correct. I ran the helper functions on synthetic inputs. `spike_times`, `f_initial`, `f_final`, `ifc`, `delta_f_isi`, `delta_f_window`, `fit_biexp` with `passive_from_fit`, `kmeans_silhouette` and `name_by_ifc` all return the expected values on clean data.

### A. Outcomes

| claim | outcome | reason |
|---|---|---|
| passive-properties | not_reproduced | Cell 29, 20 cells. Under reading (a) only Cm is in tolerance (3.17 pF). Rm is 1.55 against 1.1±0.1 GΩ, Rs 43.5 against 22.8±1.1 MΩ, f VC 1.87 against 2.6 kHz. Reading (b) has no quantity in tolerance. One of four does not meet "partially" (two or three). Rm depends only on the steady-state current, so its miss does not come from the fitting method. |
| fig1-subtype-proportions | not_reproduced | Cell 38. No reading puts all three fractions in tolerance. The ordering adapting > non-adapting > accelerating fails in every reading. Under (a) non-adapting and accelerating tie (17.9/17.9% at −20 mV, 15.4/15.4% at 0 mV). |
| fig1-early-stable-late-diverse | not_reproduced | Cell 40. No cell fires before the step, and 10 or more cells have \|Δf 0–2000\| > 80%. But only 8–10 of 21–26 cells (reading x) and 0 of 3 examples (reading y) meet \|Δf 0–500\| ≤ 22%. That is 55–100% failing, far above the 10% that "partially" allows. |
| fig1c-finitial-linear | reproduced | Cell 42, at the −20 mV threshold. Pooled examples (reading b): R² 0.836, p < 1e-4. Class means (reading c): R² 0.84–0.97, all p ≤ 0.0024, under all four class readings. At the claims file's 0 mV threshold no reading passes. The outcome therefore rests on the threshold assumption, which I judge reasonable (problem 1). |
| fig1d-accelerating-ifc-peak | reproduced | Cell 45. The accelerating example 111018 has IFC 87.5% at 10 pA, its maximum. The other examples are negative at 7/8, 7/8 and 9/9 firing currents, under both thresholds. |
| fig2-mf-sfc-sign | blocked (data_missing) | Cells 16 and 18, confirmed by the archive listing. The EPSP files are 5 pulses at 50 Hz. The paper's trains (1 s background, then 100 Hz) are not deposited. |
| fig2-mf-sn-adapting | blocked (data_missing) | Same as above. No 20 Hz background and no 100 Hz burst. |
| epsc-amplitude | blocked (data_missing) | No voltage-clamp EPSC trains are listed. The EPSP protocols are named "CC5impulsi50Hz…", which reads as current clamp. Their recording units were never printed (section C). |
| ppr-adapting-vs-accelerating | blocked (data_missing) | Same as epsc-amplitude. |
| fig3a-kmeans-three-clusters | partially_reproduced | Cell 32. ANOVA p < 0.05 in every reading, and three IFC-ordered clusters exist. But no reading both selects k = 3 by silhouette and puts the fractions in tolerance. At 0 mV (b, raw) k = 3 is selected but fractions are 56/31/12%. At −20 mV (b, z) fractions are 44/31/25%, all in tolerance, but k = 5 is selected. Results are the same over five seeds (cell 33). |
| fig3a-accelerating-own-cluster | not_reproduced | Cell 36. Silhouette selects k = 2 or 3, never 4. The imposed fourth cluster holds only 191018. 5–15 of 16–23 other cells change subtype. The accelerating count is 4, 5, 10 or 12, against 8±1. |
| fig3b-ifc-by-subtype | reproduced | Cell 47. Parts (i) and (ii) hold under all 8 readings. Part (i) is guaranteed by how the classes are built (problem 4), so only part (ii), convergence at 20 pA, is informative. |
| fig3c-sfc-by-subtype | blocked (data_missing) | No MF trains. |
| fig3d-ifc-sfc-correlation | blocked (data_missing) | IFC at 10 pA is available, but SFC at 20 Hz is not. |
| fig3e-sn-progressive | blocked (data_missing) | No MF trains. |
| fig4-trpm4-currents-accelerating | blocked (data_missing) | No TRPM4 voltage-clamp files. The archive has only CC step, IV and EPSP. |
| fig4-trpm4-blocked | blocked (data_missing) | Same as above. |
| fig4-trpm4-ifc-accelerating | blocked (data_missing) | The 10 pA steps of the TRPM4 set cannot be identified among the CC step files. Nothing marks which cells belonged to that set. |
| fig4-trpm4-absent-nonaccelerating | blocked (data_missing) | Same as above. |
| fig5-trpm4-protein | blocked (data_missing) | No images in the archive. |
| fig6b-models-late-adaptation | not_reproduced | Cells 50–51. IFC at 10 pA: regular −27%, mild −94%, strong −92%, so the order regular > mild > strong fails. \|Δf 0–500\| is 26% (mild) and 75% (strong), above 22% under both readings. Only "accelerating > 0" holds (18%). |
| fig7a-cav22-ifc-correlation | blocked (data_missing) | The 150 analysed models are not deposited. Only four are public. |
| fig7b-potassium-current-adaptation | not_reproduced | Cell 53. The K⁺ difference (strong minus regular) is 0.6–2.0 pA at the soma and −37 to −71 pA summed over all sections. None is within 8±0.8 pA in any of the 8 readings. The upstroke difference of 7.1 mV is within 4.5–11 mV. |
| fig8b-ppr-release-probability | blocked (data_missing) | It depends on the PPR measures, which are missing. |
| fig8cd-model-sfc-sn | blocked (data_missing) | The notebook says the catalog models contain no synapse mechanism. No output shows the model's mechanism file list, so I could not confirm this. |

No claim states a chance level, so there was nothing to compare.

### B. Problems

1. [affects a conclusion] Cells 22–26, `SPIKE_THRESHOLD_MV`. The notebook uses −20 mV where the claims file says 0 mV. It states this as an assumption and shows both thresholds throughout. The evidence supports the change:
   - The extra events have upstrokes of 50–110 V/s and an AHP (cell 24).
   - At 0 mV, f initial collapses at high currents (200918: 56 then 2 Hz at 20 and 22 pA, against 88 and 82 Hz at −20 mV).

   The fig1c outcome depends on this choice. This also shows the claims file is wrong to say 0 mV "should not change the outcome". That is a defect in the claims file to report, not something to correct here.

2. [does not affect a conclusion] Cell 24. Cell 22118's events peak between −20 and −7 mV, with upstrokes around 24 V/s and an AHP near −35 mV. At −20 mV they are counted as spikes, and the cell then enters the k-means and the subtype means. The notebook itself flags these events as possibly not spikes. Dropping one cell does not flip any outcome above.

3. [does not affect a conclusion] `fit_biexp`. Starting the fit at the transient peak and extrapolating back to the onset is the author's own choice, not given by the criterion. On a synthetic transient (Cm 3.1 pF, Rs 22.8 MΩ, Rm 1.1 GΩ) passed through the amplifier's 10 kHz filter (Methods), this method overestimates Cm by about 55% and underestimates Rs by about 20–35%. So the in-tolerance Cm may be partly coincidental. The 20 kHz and 50 kHz files also give different τ_fast (164 against 76 µs, cell 29). The outcome stands because Rm, which does not depend on the fit, is out of tolerance.

4. [does not affect a conclusion] Cell 47, fig3b part (i). The clusters are named by their IFC centroid at 10 pA, and accelerating reading (a) is defined as IFC at 10 pA > 0. So the ordering strong < mild < non < accelerating at 10 pA holds by construction. The notebook notes this only for the accelerating group. The claims file's criterion builds this circularity in, so "reproduced" here rests on part (ii) alone.

5. [does not affect a conclusion] fig3a-accelerating-own-cluster. Its expected value is 8±1 cells, not scaled to a 28-cell deposit. The parent claim fig3a has a fraction fallback for fewer cells; this claim does not. This is a gap in the claims file.

6. [would affect fig6b and fig7b if wrong] `grc.MODELS`, cell 49. The claims file's catalog IDs return 404, and the notebook substitutes other IDs, saying they are "the same models". No output demonstrates that mapping. The md5 check compares the zips against hashes the author copied from the same bucket listing on the same day, so it does not establish provenance. The regular model's zip is "non_adapting_low_ahp", which may be a variant.

7. [does not affect a conclusion] `isi_measures`, cell 53. The strong-adapting model fires no spike after 1793.8 ms, so its "ISI" falls back to running until 2100 ms. Reading (b) then averages about 300 ms of silence against a 30 ms ISI in the regular model. The K⁺ test fails under the AHP-minimum readings too, so the outcome holds.

8. [does not affect a conclusion] Cell 42, reading (c). The fit is limited to currents at which every cell of the class was stepped, for example 2–16 pA for adapting cells. That restriction is the author's choice. Reading (b) passes without it.

9. [does not affect a conclusion] `iv_transient`. The step timing and size are read from sweep 0's command only, then every sweep is averaged. That all sweeps share the same −10 mV first epoch is assumed but never checked.

10. [does not affect a conclusion] Claims file, fig1-early reading (b). The 0–100 ms against 400–500 ms windows hold 0–6 spikes, so Δf moves in steps of 50–100%. That reading cannot test a 20% bound. Reading (a) fails as well.

### C. What I could not check, and the output that would settle it

- **Units of the 15 EPSP files.** They are collected in `epsp[c]["units"]` but never printed. If any "CC5impulsi50HzX" file were in voltage clamp, epsc-amplitude reading (a) and a 50 Hz PPR could be partly tested. Printing the units and clamp mode per file would settle it.
- **Model provenance (problem 6).** Needed: the catalog record name or alias for each ID in `grc.MODELS`, and a link from the live paper (commit ef2fd6a) to the bucket zips.
- **fig8cd blocking.** Needed: the list of .mod files in each model zip, showing there is no synapse mechanism. The same list would confirm that GRC_CA is the only Ca²⁺ channel used in fig7b.
- **IV averaging (problem 9).** Needed: the first epoch's level for every sweep of each IV file.
- **Raw traces.** Needed: example sweeps around the events counted only at −20 mV (especially 22118), and an IV fit overlaid on the raw transient for one 20 kHz and one 50 kHz cell.
- **ABF parsing.** I did not re-run the notebook or download data. The custom `_abf_from` scaling is supported only indirectly, by plausible values (rest about −68 mV, spike peaks around +20 mV, IV holding currents of a few pA).
