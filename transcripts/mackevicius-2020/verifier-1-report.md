**A. Outcomes** (21 claims in the claims file; the notebook tests 16 and blocks 5)

| Claim | My outcome | Reason |
|---|---|---|
| fig2e-projector-population-peak | partially_reproduced | Under the code's reading (box19, ±500 ms) the latency is exactly −19 ms (cell 25). The peak is not above every control under either of the header's readings: (a) 610 of 5×10⁶ controls exceed it (p 1.2e-4); (b) 3640 of 9.95×10⁸ values exceed it (p 3.7e-6). The header's box20/gauss20 readings give −23 to −24 ms, outside tolerance. Only the code's pooled variant reaches 0 exceeding, and it uses non-Methods shifts. |
| fig2e-projectors-song-locked | reproduced | 19/29 under the code's reading, the same across all 5 seeds. Readings b (box20 and box19) give 21, inside 17–21 (cell 27). See problem 1. |
| fig2e-projector-latencies | reproduced | Code reading: median −15 ms, range −42 to +26 ms. All are inside the tolerances (−17.6 to −14.4; −45.1 to +27.5) (cell 29). |
| figs2-nonidentified-population-peak | reproduced | Code reading: latency 15 ms, with 0 of 5×10⁶ controls and 0 values exceeding the peak. Also holds for box20/200 (cell 31). |
| figs2-nonidentified-song-locked | reproduced | Window reading (b) holds: box20/100/b with Bonferroni 60 gives 35/19/16 exactly, and box19/b gives 36/19/17 (cell 33). Reading (a) with −100 to +25 fails (36/17/16). |
| fig3-subsong-onset-bursts | reproduced | Reading (b), the spreadsheet `song stage`: 6 units, 4 projectors, 5 locked under every smoothing and seed (cell 35). This is provisional on problem 1. |
| fig3c-latencies-before-onset | partially_reproduced | All three percentages fall in tolerance only under gauss20 with set (a): 80/80/90% (cell 37). Under the code's box19, the paper's own smoothing, set (a) gives 75/89/83% (protosyllable out) or 100/90/86%. A majority peak before onset in every stage under sets (a) and (b). |
| fig3cd-nif-earlier-tighter-than-hvc | blocked (other: not attempted) | The block is not justified. am-3 is Okubo et al. 2015: its descriptor cites Nature 528:352. It is split into per-bird tars of 25 MB to 11.6 GB, plus `Analysis_files.tar.gz` (7.5 MB) and `docs/List_of_HVC_neurons.xls`, which lists stage per neuron. |
| figs3-no-latency-position-correlation | partially_reproduced | The positions are in the data, so the notebook rightly does not block this claim. Code selection: R² = 0.144 (in tolerance) with 32 neurons, 11 projectors, 6 birds. "No significant correlation" fails under both readings: (a) Pearson p = 0.032; (b) the model with bird as a factor gives p = 0.006 (cell 39). |
| methods-isolate-vs-raised | partially_reproduced | All 8 counts and latencies are within tolerance (17/21, 37/68, 26/48, 24/55; −21.2, −0.3, 14.3, 10.3 ms). "No significant difference" is not reproduced: Fisher test on song-locked fraction p = 0.040, song latency t-test p = 0.006, Mann–Whitney p = 0.003 (cell 41). The paper's own means and SDs imply this difference. |
| fig4-singing-syllable-selectivity | reproduced | The code's set (locked projectors with stage "diff") gives exactly 8 units from 2 birds, and 6 pass at 0.05/8 (cell 43). The claims file's readings (a) and (b) give 10 and 12 units from 4 birds. |
| fig4e-example-neuron-singing | reproduced | Row 31, named in Figure4_revised.m: F = 83.7, p = 1.8e-65, 6 types, M > H with t-test p = 8.2e-34 < 4.82e-33 (cell 45). |
| fig5g-tutoring-population-peak | partially_reproduced | All 103 neurons (14 ms) and the 74 non-identified (15 ms) have 0 controls exceeding. Projectors peak at 2 ms, but p is 1.1e-2 under (a) and 2.9e-4 under (b), against the bound 1e-4 (cell 47). |
| fig5-tutor-locked-neurons | reproduced | Code reading: 50, 8 projectors, median 13 ms. box20/mean gives 51, 8, 13. All are within tolerance (cell 49). |
| fig5-tutor-dips | partially_reproduced | The counts match (6 dips, 1 projector), and the dip change of −6.4 Hz under baseline (b) is in tolerance. The increase change is +34 Hz against +22 ± 2.2 under every reading (cell 51). This is the criterion's partial outcome. |
| overlap-singing-and-tutoring | partially_reproduced | 24 units (10 projectors). The box20/mean tutoring reading gives counts 12/8/2/2 and a singing mean of 9.8 ms. The tutoring mean is 17.8 ms against 20.3 ± 2.03, and the projector's tutoring latency is 13 ms against +26 (cell 53). |
| figs4-no-offset-response | reproduced | Code reading: the population stays inside the p = 0.01 band. The count is 2 (rows 54 and 93: non-projectors, both onset-locked) in 4 of 5 seeds; the main seed gives 1. Three header readings leave the band marginally on the low side (cell 55). |
| fig6-tutoring-syllable-selectivity | reproduced | 6 of 8 pass, with mean F 13.9 (−50 to +20 ms) or 13.5 (cell 57). |
| fig6d-example-neuron-tutoring | partially_reproduced | Row 60 is the figure code's unit: n = 351 exactly, and P > S with p = 9.48e-5, against the legend's < 9.5e-5. F is 14.4 against 8.5 ± 0.85 (cell 59). |
| model-ensemble-formation-success | blocked (other) | Not run; MATLAB. Octave or a port could run it. No genuine block. |
| fig8a-combined-model-chain-splitting | blocked (other) | Not run; same as above. |
| fig8bc-model-syllable-durations | blocked (other) | Not run. The 250 saved runs per case in Supplementary Code 1 could be read in Python. |
| fig9-model-failure-modes | blocked (other) | Not run. `delOutput.mat` and `impOutput.mat` are saved outputs that could be read in Python. |

**B. Problems**

1. **[affects a conclusion]** `nif._control_hists` stores the control histograms as float32, while the true statistic is float64. A control that ties the true value can round to just below it (29.999998 < 30.0), so ties are dropped from `ctrl >= stat` and the p-value comes out too small.
   - I checked this on synthetic Poisson rasters with no locking (`singing_test`, code reading, 800 rasters per rate). The share of p ≤ 0.01 was 6.6% at 5 Hz and 2.8% at 40 Hz. After casting to float64 it fell to 0.8% and 1.0%.
   - It affects every singing test and the smoothed tutoring tests. The code's tutoring "count" test and the population tests are not affected.
   - Counts that sit at the edge of their criterion may change: 5 of 6 subsong units locked; figs2's 19/16 split; fig3c; the units on the singing significance threshold (rows 175 and 188 differ from `SONGSIG`).
2. **[affects a conclusion]** In cell 37 (fig3c) the notebook declares a match only under gauss20 smoothing. Its sigma of 4 bins is the author's own choice. The paper's code settles the smoothing as a 19-bin boxcar (`smoothwin = 19`, nif.py docstring), and under that the claim fails.
3. **[affects a conclusion]** The fig3cd block, "about 50 GB, not processed", is not a reason the archive supports. The data are per-bird archives that could be streamed one at a time, as was done for the 18 GB am-4. A small analysis archive and a neuron list with stage per neuron also exist.
4. **[affects a conclusion]** The model claims are blocked only because they were not run. Fig. 9 and Fig. 8c have saved `.mat` outputs that Python can read.
5. **[does not affect a conclusion]** Cell 33 lists `code/500/a-50` among the readings where figs2 holds. That window is −50 to +25 ms, which is not a reading of this claim. Valid (b) readings hold anyway.
6. **[does not affect a conclusion]** Cell 37, "claims" locking: in the a-100 configurations, projectors are tested on −100 to +25 ms, and in a-50, non-projectors on −50 to +25. The set (a) rows that decide the outcome use a-50.
7. **[does not affect a conclusion]** In `smooth`, the even-length box20 and gauss20 kernels are offset by half a bin (impulse centroid −0.5 bin).
8. **[does not affect a conclusion]** In fig4e, row 31 is not an identified projector (`Put Proj?` 0, no antidromic latency; cell 11). The claims statement calls it "NIfHVC", but the Fig. 4a legend says "a NIf neuron". This is a slight misreading in the claims file.
9. **[does not affect a conclusion]** The claims file's argument against fig3c set (a), "at most four projectors in subsong", ignores that age-based staging gives 6 projectors at 50 dph or younger (cell 35).
10. **[does not affect a conclusion]** figs4 defines a bout end as a ≥300 ms gap to the next syllable in the code's selection. An unlabelled or unselected segment inside that gap is ignored.

**C. What I could not check**

- **Effect of problem 1 on the real data.** I needed per-unit singing p-values rerun with float64 controls, especially for the subsong 6, the projectors and the figs2 units.
- **Latency disagreements with the spreadsheet.** Cell 21 reports 18 singing units more than 1 ms off `SONGLAT` (max 6 ms) and 15 tutoring units off `TUTONLAT` (max 131 ms). The rows and their lock status were not printed, and no outcome was recomputed with the spreadsheet latencies. Those outputs would show whether fig3c, the overlap means and the projector's +26 ms depend on the latency code.
- **fig6d's F.** I could not tell why F differs: the per-type counts and ANOVA for row 60, run including unlabelled and unselected syllables or with a different window, were not output.
- **Raster windows of fig2e and fig5g.** I could not check what `Figure2_revised.m` and `Figure5_revised.m` take as the raster window. The relevant lines of the code (in `code.zip`), quoted in the notebook, would settle it.
- **am-3 contents.** I did not open `Analysis_files.tar.gz`, so I could not tell whether it holds per-neuron HVC latencies; its member list would.
