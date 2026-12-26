# Verifier report, round 1: Zhang et al. 2022, Figshare 21647423 v1

The claims file has 41 claims. The notebook tests 33 and blocks 8. My outcomes are 24 reproduced, 9 partially reproduced, 0 not reproduced and 8 blocked. "Cell n" is the zero-based notebook cell index.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1-td-cells-4box | blocked (data_missing) | Only 142 of the 743 4-box cells are deposited, all preselected (cell 85). The firing rate part is testable: 5.02 or 4.65 Hz, both within tolerance (cell 3). |
| fig1-hd-cells-4box | blocked (data_missing) | Same reason. The 75 HD cells are present and all meet the criteria (cell 7). |
| table2-td-after-2box-experience | blocked (data_missing) | The TD half is testable and agrees: 15 cells from three of the four rats (cell 85). The BD count needs the undeposited cells. |
| fig2a-bc-td-share | reproduced | 9/67 = 13.4% under reading (b); reading (a) gives 9.0%, outside tolerance (cell 15). Depends on problem 2. |
| fig2a-bc-td-single-compartments | partially_reproduced | No TD score differs from zero (lowest p = 0.075), the only positive peak is at 0°, and all KS tests have p < 0.05. Three of four medians miss: 0.400, 0.380 and 0.297 against 0.27, 0.25 and 0.22 (cell 17). |
| fig2a-bc-td-rotates-90 | reproduced | V = 8.98, p = 1.1e-5, and KS p < 0.05 under both readings (cell 19). |
| bc-td-not-bidirectional | reproduced | p = 0.79 to 0.92 in all four compartments (cell 21). |
| fig2b-wc-td-share | reproduced | 28/67 = 41.8% under reading (b) with deposited measures. Reading (a) gives 28.4%, and every boxcar variant fails (cell 23). See problem 3. |
| fig2b-wc-td-single-compartments | reproduced | All four means are within 10%, and all t-tests and KS tests pass (cell 25). |
| fig2b-wc-td-rotates-90 | reproduced | V = 16.16, p = 7.8e-6, KS passes, and the largest of four mean peaks is at 90° (cell 27). |
| td-unclassified-share | reproduced | 30/67 = 44.8% under readings (b, b); the other combinations fail (cell 29). |
| no-hierarchy-of-compartments | reproduced, low confidence | In the first box baseline, no directional cell shows it by preferred direction and no cell shows it by cross-correlogram (cell 31). The door-closed reading is invalid as run (problem 1). |
| fig2c-fourfold-in-all-cells | blocked (data_missing) | The claim is about all recorded cells. The 142 selected cells show the pattern, but nearly half were selected for it (cell 85). |
| fig3-td-kept-in-dark | reproduced | 71.4%, 60.0% and 40.0%, all within tolerance, the last by 0.4 points (cell 33). |
| fig3b-dark-weaker-tuning | partially_reproduced | The quadrupled vector length meets all conditions. The TD score differs between dark 1 and dark 2: t(24) = 2.54, p = 0.018, against the printed t = −0.36 (cell 35). |
| fig3c-crosscorrelation-stable | reproduced | Reading (a), which decides, gives p = 0.378 (camera) and 0.665 (box). Pooled reading (b) gives p = 0.025 (cell 37). |
| fig4-bd-cells-2box | blocked (data_missing) | Only 75 of 575 cells are deposited. The firing rate is testable: 5.37 or 5.25 Hz, within tolerance. |
| fig4-hd-cells-2box | blocked (data_missing) | Same reason. The 27 HD cells are present and all meet the criteria. |
| fig4b-bc-bd-share | reproduced | 9/48 = 18.8% under every measure set (cell 39). |
| fig4b-bc-bd-single-compartments | reproduced | p = 0.097 and 0.366, single peaks, KS passes, medians 0.231 and 0.218 (cell 41). The lemon mean is −0.105 against the printed +0.15, which the criterion does not test. |
| fig4b-bc-bd-rotates-180 | reproduced | V = 8.80, p = 1.7e-5, KS passes, circular mean 174.0° (cell 43). |
| fig4c-wc-bd-share | partially_reproduced | Deposited measures give 19/48 = 39.6%, outside 41.4 to 50.6. Boxcar scores with the code's vector length give 21/48 = 43.8%, inside. The full Methods wording gives 27.1% (cell 45). |
| fig4c-wc-bd-single-compartments | partially_reproduced | Both means exceed the shuffle and KS passes. Vanilla (0.710) is within tolerance; lemon (0.896 against 0.80) is not (cell 47). |
| fig4c-wc-bd-rotates-180 | reproduced | Reading (a): mean 180.4°, V = 8.52, p = 0.0028, KS passes. Reading (b) fails its V-test, p = 0.16 (cell 49). |
| bd-unclassified-share | partially_reproduced | 41.7% with deposited measures (outside), 37.5% with boxcar scores (inside), following fig4c-wc-bd-share (cell 51). |
| fig5b-bd-in-open-arena | reproduced | 13/32 = 40.6%; medians of passing cells 0.114 and 0.141; central peak; KS passes (cell 54). |
| fig5c-md-in-cylinder | partially_reproduced | The population result holds. The share is 31/74 = 41.9% (limit 41.8), and no reading puts both medians in tolerance (cell 56). |
| fig5-no-multidirectional-in-1box | reproduced | Counts in both trials are 3, 1 and 3, as printed; the BD cylinder group has 9 cells, not 8 (cell 58). |
| fig5d-cue-rotation | reproduced | Under (a), 21 of 24 cells follow the card in every trial, 2 in some and 1 in none (cell 60). "Inconsistent" rests on three cells. |
| fig6a-preferred-directions-uniform | reproduced | With M1 curves, all p ≥ 0.139 in both frames. The stored unsmoothed direction gives TD p = 0.013 relative to the box, but it is not the M1 measure (cell 62). |
| fig6b-dwell-times-uniform | reproduced | All eight curves have p ≥ 0.36 under (a) in camera coordinates (cell 64). See problem 6. |
| fig7-few-egocentric-cells | reproduced | Four cells pass under reading (c) with two of three distance references (cell 68). |
| fig7-single-trial-eb-md-over-hd | reproduced | Under (a), TD and BD each exceed HD (p < 0.001) and TD against BD has p ≥ 0.79, for all three references (cell 70). |
| fig8b-md-in-dysgranular | blocked (data_missing) | No subregion or depth per cell. A small part is testable from Table 2 (problem 8). |
| fig9-waveforms-md-larger-broader | reproduced | All six means match, F = 7.84 and 159.73, and all four tests against HD pass (cell 73). |
| fig9b-gmm-clusters | reproduced | Every seed gives 76 or 77 of 102 HD and 109 of 115 MD; all tests pass (cell 75). |
| fig10a-isi-latency | partially_reproduced | HD is lowest and the tests hold in every recomputation, but no recomputation matches all three means. Only the deposited `isi_fwhmx` does (cell 77). |
| fig10a-burst-index | partially_reproduced | At the stated 6 ms, reading (b) passes the tests, but the means are 0.037, 0.034 and 0.072. The printed values need 12 ms (cell 79). |
| fig10b-theta-no-difference | reproduced | Welch p = 0.055 on the deposited per-cell strengths, as printed (cell 81). It cannot be recomputed from LFP. |
| fig10c-tuning-width | partially_reproduced | With the code's width in the first baseline, the tests hold and HD (109.38) and BD (140.2) match. TD (128.32) misses the lower limit of 128.55. Both half-height readings fail TD against HD (cell 83). |
| cluster-quality-no-difference | blocked (data_missing) | The full population is not deposited. MD against HD is testable but undecided: isolation distance p = 0.593 by t-test, 0.027 by Mann-Whitney (cell 86). |

**Archive check.** The Figshare API shows one version and one 197 MB zip, with the same id and md5 as `rsc.py`. The item description mentions no unselected cells, positions, LFP or histology. I did not open the zip. Its contents are known to me only from cell 89.

**Chance levels.** The paper's population thresholds (0.18, 0.15, 0.26) come from all recorded cells, so they cannot be rederived here. The mean deposited BD threshold over the WC-BD cells is 0.251, close to 0.26 (cell 47).

## B. Problems

1. **[affects a conclusion]** Cell 31, door-closed reading of no-hierarchy.
   - Every lemon-to-vanilla comparison set crosses trials d and e, and the headings are not corrected for the box's rotation between them. Cell 94 shows one cell with rotations of 270° and 0° in those trials.
   - The result is not credible: 37 or 38 of 71 HD cells appear hierarchical, against 0 of 75 in the baseline. The 3 TD cells found this way are equally uninterpretable.
   - The reading should be rerun relative to the box, as cell 37 does for the dark trials.

2. **[affects a conclusion]** Cell 13, `subgroups`, BC-TD (b).
   - The claims file asks for TD scores within the shuffle in "the three or more compartments that pass the Rayleigh criterion".
   - The code accepts any three compartments that pass both tests. A cell with four passing compartments and one high TD score is therefore admitted.
   - The strict count lies between 6 and 9 and is not shown. The share stays within tolerance only at 8 or 9.

3. **[affects a conclusion]** Cells 8 and 13, choice of measures.
   - The claims file specifies a boxcar (M1) and the vector length of spike headings (M3). The notebook uses the code's Gaussian and dwell-corrected length as its main set.
   - This is stated and well supported: all 217 cells pass selection with the deposited measures, against 34/67, 28/48 and 88/102 with the Methods wording (cell 7).
   - No single measure set puts both the WC-TD and WC-BD shares in tolerance. Deposited measures pass the first only, and boxcar scores with the code's length pass the second only.

4. **[affects a conclusion]** Cells 17, 54 and 56, medians.
   - Cell 8 promises the Methods wording as a variant, but the vector length medians are never computed from spike headings.
   - This could change fig2a-bc-td-single-compartments, whose only failure is the medians, and it bears on fig5b and fig5c.

5. **[affects a conclusion]** Cells 12 and 13, shuffle thresholds.
   - Whole-box 95% thresholds are applied to single compartments, which hold fewer spikes and so should have higher chance levels. The limitation is disclosed.
   - No sensitivity run uses per-compartment thresholds, although `null_curves` could supply approximate ones. The BC-TD and BC-BD counts could change.

6. **[affects a conclusion]** Cell 64, dwell times.
   - Relative to the box, the 2-box lemon compartment is not uniform: resultant length 0.143, p = 0.003 in seconds.
   - The claims file names the reference frame as open for fig6a but not for fig6b. The paper does not state it for either.
   - I kept "reproduced" because the criterion as written is met in camera coordinates.

7. **[affects a conclusion]** Cells 77 and 91, interspike intervals.
   - The stored densities use different grids by group: 101 points for 48 of 102 HD and 58 of 67 TD cells, but 1001 points for all 48 BD cells.
   - The match of `isi_fwhmx` to Table 3 only shows that the table was made from that column. It is not independent support.

8. **[does not affect a conclusion]** Cell 87, fig8b.
   - The notebook says cells cannot be assigned to subregions, but Table 2 lists some rats with a single site.
   - In those rats, 21 of 22 MD cells are dysgranular and all 5 HD cells are granular. This agrees in direction, but it covers 27 of 217 cells and is confounded with rat.

9. **[does not affect a conclusion]** `rsc.surrogate`, cell 11.
   - The segment length was tuned to match the vector length threshold only. The BD and TD thresholds come out about twice the deposited ones (1.93 and 2.16).
   - The KS results pass with both substitutes by wide margins. They are weak evidence, because a nearly flat mean null differs from almost any tuned curve.

10. **[does not affect a conclusion]** Cell 5. The recomputed vector length differs from the stored one by up to 0.039, with no explanation. It feeds only the variants. My synthetic test of `counts` recovered the input in 30 of 30 cases.

11. **[does not affect a conclusion]** Cells 17 and 41. The rule for a "counted" peak (positive, prominence at least 0.1) is the author's own, labelled a standard choice. Three BC-TD autocorrelograms have a secondary bump at 180° with prominence of 0.1 or more, excluded because the correlation is negative.

12. **[does not affect a conclusion]** Subgroup identity. The nine BC-TD cells are probably not exactly the paper's nine: their medians, TD scores and tuning widths differ, while the HD width matches exactly. The BC-BD widths also differ slightly.

13. **[does not affect a conclusion]** Cells 52 and 56. The cylinder group has 74 cells, not 73. Rat 911 contributes one cell assigned by map size alone. Dropping it gives 30/73 = 41.1%, within tolerance, but the medians still fail.

14. **[does not affect a conclusion]** Cell 66. Trials without egocentric results count as failures (14 and 6 cells in the two 1-box trials). The reference for the 50% distance shift is an assumption, and it was run three ways.

15. **[does not affect a conclusion]** Cell 9. The compartment order is attributed to `contest_v2.m` but never printed. The heading sign is weakly supported by the box (65% and 40%) and well supported by the cylinder (90% against 0%).

**Helper functions.** On synthetic inputs, `crosscorr`, `bd_score`, `td_score`, `vector_length`, `half_height_width`, `burst_index` and `welch_anova` behaved as expected. The V-test formula gives the paper's printed p values from its printed V. I found no training and test leakage and no invented data.

**Claims file.** I found no misreading of the paper. The one gap is the missing reference frame in fig6b.

## C. What I could not check

| Not checked | Output that would settle it |
|---|---|
| Door-closed reading of no-hierarchy | Trial d and e rotations per cell, and the counts recomputed relative to the box |
| Strict BC-TD reading (b) | The count with TD scores within the shuffle in every passing compartment |
| Medians under the Methods wording | Spike-heading vector length medians for BC-TD, arena and cylinder cells |
| Effect of whole-box thresholds | Subgroup counts with per-compartment surrogate thresholds |
| Compartment order, names, and the code's trough bins, kernel and 12 ms burst window | The relevant lines of `contest_v2.m`, `mapHD.m` and `tuningscore.m` |
| That no column holds a subregion, tetrode depth or subgroup label | The full list of table columns and the README text; cell 89 prints only name matches |
| The 0.039 vector length difference | The distribution of differences, with spike counts for the worst curves |
| The printed dark 1 against dark 2 TD score test (t = −0.36) | Per-cell TD scores for the three trials |
| Theta strength and egocentric results from raw data | Not possible with this deposit, which has no LFP or positions |
