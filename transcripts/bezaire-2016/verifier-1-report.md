**A. Outcomes** (31 claims in the claims file)

| Claim | Outcome | Reason |
|---|---|---|
| network-size | reproduced | Cell 20: every cell count matches exactly. The synapse total is 5.14e9, within 10% of 5.19e9 and equal to the Table 1 sum. |
| table1-synapse-counts | reproduced | Cell 22: 99 of 99 entries match; CA3 to pyramidal is 3.728e9. |
| table2-benchmarks | reproduced | Cell 24: all nine times are within 0.01 s of the table; exchange time and load balance also match. |
| resources-4s | partially_reproduced | Cell 26: memory is about 3.09 TB, an estimate (host 0 × processors), inside 2.7–4.4 TB. The run with the high-accuracy LFP took 12.5 h, under 13.2 h. No 4 s run without the LFP exists, so the "4 h" part cannot be tested. |
| fig4-pyr-theta-peak | reproduced | Cell 31: all five values match for ctrl_03 under reading (ii). That rests on the code and on the assumed electrode point 2000;500. Under reading (i) the three frequencies match but the powers are about 500× too small (about 900 against 5e5). |
| fig4b-celltype-theta | reproduced | Cell 33: reading (a) holds, with every type at 7.81 Hz, under (ii) for ctrl_02 and ctrl_03, and under (i) 3d on the 4 s control over 50–2000 ms. |
| fig4d-gamma-71hz | not_reproduced | Cell 35: none of readings (a) to (d) holds in any combination. The pooled and LFP gamma peaks are about 25.4–25.6 Hz, and at most 4 of 8 interneuron types peak near 71 Hz. |
| fig4a-theta-onset | reproduced | Cell 37: the first trough is at 28 ms, the intervals are 101, 107 and 117 ms, and pyramidal firing peaks within 90° of the trough from the first cycle, under all four readings. |
| fig4a-theta-stable | reproduced | Cell 39: theta power stays within 0.66–1.24 of the median (CV 0.07–0.11), and the criterion's in-band test passes as written. The notebook's stricter 2–20 Hz version fails (3 of 30 and 22 of 70 windows peak at 10.0–11.0 Hz); see problem 6. |
| fig4c-gamma-at-trough | reproduced | Cell 41: the largest gamma envelope is in the bin centred on 6°, and Kruskal-Wallis gives p = 1.9e-80. |
| table5-phases | reproduced | Cell 43: under (i) xy all nine phases are within 36° (largest difference 16°); the same holds under (ii) xy. |
| table5-modulation | partially_reproduced | Cell 45: only the all-cells reading (open detail 2b) gets close: 8 of 9 levels match (axo-axonic 0.062 against 0.07 ± 0.007) and every p < 0.05. Under the local readings 1–7 levels match and the neurogliaform and SC-A p values are above 0.05 or missing. The non-claims "500 µm" variant matches 9 of 9. |
| table5-firing-rates | not_reproduced | Cell 47: 2 of 9 rates match under every reading. Cell 48 shows each Table 5 value equals the measured rate of a *different* type, to within 0.05 Hz (problem 5). |
| fig5a-two-phase-groups | reproduced | Cell 50: holds under (i) xy, and also for all cells. |
| fig5c-phase-modulation | reproduced | Cell 52: under every reading the near-trough types are all more strongly modulated than the others, and Spearman rho is between −0.68 and −0.80. |
| fig5d-similar-to-anesthetized | reproduced | Cell 54: PV+ basket and ivy cells have the two largest differences under every reading. |
| discussion-axo-pv-state | reproduced | Cell 56: holds under every reading. |
| scaled-inhibition-sparse-firing | blocked (data_missing) | I listed the bucket myself (live/, old/, and tmp/, which is 778 files of bench_09) and read the descriptor: there is no scaled-inhibition run. |
| fig6a-excitation-levels | reproduced | Cell 63: the pattern holds and 12 of 12 values match under (ii) xy, which assumes the point 2000;500. Under (i) the pattern holds with 4 of 12 values. Under (ii) with the 200;100 or 200;500 point the pattern fails. |
| fig6b-muting-cell-types | reproduced | Cell 65: the pattern holds and 9 of 9 values match under (ii), with the same point assumption. Under (i) the pattern fails: muting PV+ basket cells leaves 35% of control theta power, not under 10%. |
| fig6-supp1b-muting-frequency | reproduced | Cell 67: the pattern holds under all readings and 9 of 9 values match under (ii). |
| fig6c-pyr-pyr-connections | not_reproduced | Cell 69: under the claims-file readings, halving leaves 0.26 (ii) or 0.57–0.61 (i) of control theta power, against the reader's limit of under 0.25; 3 of 5 values match. The "removed" run is missing from both the bucket and OSF. The 500 µm variant passes 5 of 5. |
| fig6d-pv-vs-som-disinhibition | partially_reproduced | Cell 71: the PV+ run has less theta power than the SOM+ run under every reading, but only 2 of 4 values match under the claims-file readings (4 of 4 only under the variant). |
| fig6e-single-ephys-profile | reproduced | Cell 73: the pattern holds under all readings and 6 of 6 values match under (ii). |
| fig6f-converge-to-pv | reproduced | Cell 75: the pattern holds under all readings and 6 of 6 values match under (ii). The steps were assigned to runs by connection counts (cell 60). |
| fig6f-variable-rmp | reproduced | Cell 77: the SD 8 mV run has 0 pyramidal spikes. No 5 mV or 2 mV run exists, and the criterion requires those only where present. |
| fig6g-all-pv-excitation | reproduced | Cell 79: the pattern holds and 9 of 9 values match under (ii). |
| fig6h-gabab-theta | reproduced | Cell 81: holds under every reading, with p between 9e-6 and 2e-3. The GABA-A only runs reach about 0.23 of control and the GABA-A strong runs about 1.45. |
| fig6-supp1h-gabab-frequency | reproduced | Cell 83: the theta peak rises from 7.81 to 9.77 Hz, exactly one bin, which meets the ≥ 1.95 Hz threshold with no margin. |
| gabaa-weight-300x | reproduced | Cell 85: the ratio of conndata_431 to conndata_430 is 270 for all nine neurogliaform targets, within 300 ± 30. |
| afferent-spikes-per-cycle | reproduced | Cell 29: the afferent rate is 0.651 Hz and there are 37,888 spikes per cycle. |

Totals: 24 reproduced, 3 partially reproduced, 3 not reproduced, 1 blocked. No paper chance level applies to any selection.

**B. Problems**

1. [affects a conclusion] Cells 18, 45, 69 and 71: the radius used for local cells. The paper's absolute numbers match only with 500 µm around (2000, 500). Table 5 modulation and p values match to the order of magnitude (for example, neurogliaform 2e-31 against 1.46e-32), and the Figure 6C and 6D powers match. This holds even for the runs whose receipts record MaxEDist = 100, which contradicts the legends' "100 µm". The OSF control is not the descriptor's run: its name differs and its RunTime is 45107 s against the descriptor's 55377 s. So its MaxEDist of 100 says nothing about the run the paper analysed. This is a gap in the claims file's open detail 4, not a coding error. It is what makes table5-modulation, fig6c and fig6d fall short of reproduced.
2. [affects a conclusion] `K`/`own_key` in cell 18: the electrode point for runs whose receipts record none. The notebook adopts 2000;500;120, but its own docstring says the SimTracker/SimRun default is 200;100;120. Under that default, fig6a and fig6b fail their patterns and the fig4-pyr-theta-peak and Figure 6 values miss. The adopted point is chosen partly because it reproduces the paper. All three points are shown, which is good, but the "reproduced" outcomes for fig4-pyr-theta-peak, fig6a, fig6b and the Figure 6 values rest on this assumption as well as on the code.
3. [affects a conclusion] Reading (i), cells 63–79: the point. It uses the Methods' point (200, 500), which is 200 µm from the longitudinal edge of the 4000 µm arena; the runs record 2000;500. The edge appears to drive the reading (i) failures (fig6b: PV+ basket muting leaves 0.35 of control at x = 200 against 0.017 at x = 2000). `summarize` already computes 100 µm around (2000, 500) for every run (`("run",100,"xy")`), but the Figure 6 tables never show it for the 500 µm runs or for ctrl_02 and ctrl_03. That combination matches both the legends' radius and the recorded point.
4. [affects a conclusion] Cell 47/48, table5-firing-rates: the nine measured rates reproduce the nine Table 5 values only under a permutation of type labels. The same gid ranges give per-type phases that match the paper, so the ranges are right. The paper's rate column is most likely misassigned. The claims file reads the table correctly, so the outcome stays not_reproduced, but this should be reported to the authors as a probable error in the paper.
5. [affects a conclusion] Cell 26, resources-4s: the criterion asks for the sum of the last memory reading over processors. memory.dat holds host 0 only, so the 3.09 TB is host 0 × 3584, an extrapolation. Load balance measures compute time, not memory, so it does not support the assumption that every process uses the same memory.
6. [affects a conclusion] Cell 39, fig4a-theta-stable: the "2–20 Hz peak lies in 5–10 Hz" test is the author's own; the criterion's in-band test is trivially true as written. Under the author's version the claim fails narrowly (peaks up to 11.0 Hz, within the multitaper bandwidth of ±3 Hz). The reading should be stated as the author's.
7. [does not affect a conclusion] Cell 69: comparisons between runs and controls of different radius are skipped. This is reasonable, but it is the author's choice and is not stated in the claims file.
8. [does not affect a conclusion] Cell 83: the fig6-supp1h result rests on a difference of exactly one bin; the 1e-9 slack in the comparison decides it.
9. [does not affect a conclusion] Cell 37 and `mikkofilter`: in my synthetic test, filtfilt edge effects moved the first trough by about 7 ms. That does not threaten the 28 ms against 128 ms test.
10. [does not affect a conclusion] Cell 16 and cell 69: halfPC ends at 1900 ms but is analysed to 2000 ms, so its SDF has a 100 ms empty tail. This is consistent with plot_spectral.m, and the variant still matches Table 7.
11. [does not affect a conclusion] Cell 0: the notebook header says "fig6a to fig6-supp1h (13 claims)"; there are 11.

The helper functions passed my synthetic tests: the SDF is 1951 samples on a 1.953 Hz grid, the `welch` sine power is 2.00, `spike_phases` gives 90° exactly, the `circ_stats` Rayleigh p is sane, `troughs` falls within ±7 ms of truth, and `phase_amp` puts the trough-locked gamma burst in the 6° bin.

**C. What I could not check**

- Which radius and point the paper's own 4 s control used. The descriptor's `ca1_nlfp_long_exc_065_01_02` is not in the bucket or on OSF.
  - Would help: printing the OSF control's receipt next to the descriptor's Table 1 entry for that run.
- The Figure 6 and Table 5 results at 100 µm around (2000, 500) for the 500 µm runs and for ctrl_02/ctrl_03.
  - Would help: adding `("run",100,"xy")` as a displayed reading in cells 18, 63, 65, 69 and 81.
- The SimTracker default electrode point at the time of the analysis. The repository was not available to me.
- Whether `mikkofilter` matches the MATLAB output exactly.
  - Would help: a comparison on a reference trace.
- Per-host memory, which is not in the archive.
- The frequency of each fig4a-theta-stable window.
  - Would help: printing the list of windows' peak frequencies.
- The ModelDB 187604 copies of conndata_430 and conndata_431. Only the GitHub commit was read.
