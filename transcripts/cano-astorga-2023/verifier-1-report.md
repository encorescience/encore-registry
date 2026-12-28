## A. Outcomes

29 claims in the claims file: 16 reproduced, 10 partially reproduced, 1 not reproduced, 2 blocked.

| Claim | My outcome | Reason |
|---|---|---|
| synapse-counts | reproduced | Totals 1,519 / 1,631 / 2,425 against 1,430 / 1,629 / 2,424, all within tolerance (cell 16). The BA24 excess is all in case AB2 (520 against 432). |
| fig2c-neuropil-main-component | blocked (data_missing) | The file list has no semithin sections or point counts. |
| fig2c-ba24-more-cell-bodies | blocked (data_missing) | Same. Supplementary Table 1 prints counts, but the criterion excludes a test on those alone. |
| table1-density-values | reproduced | Uncorrected 0.522 / 0.569 / 0.801 against 0.54 / 0.58 / 0.84, within the SDs under both readings (cell 18). |
| fig6-dba38-highest-density | partially_reproduced | Reading (a), six pairs: dBA38 against BA24 p = 0.042, BA21 0.047, vBA38 0.0695 (cell 20). Reading (b) is significant for both pairs it has, but has no BA21. |
| ba24-ba21-vba38-similar-density | reproduced | All three pairs have adjusted p = 0.91 (cell 22). BA21 values are the printed ones. |
| as-ss-proportion | partially_reproduced | p = 0.34, but the BA24 SS share is 6.06%, outside 6.79 ± 0.68 (cell 26). |
| suppfig2-random-distribution | reproduced, weakly | A sustained range of 200 nm gives 20 to 24 of 27 at the claim's seed, target 21 ± 2.1 (cell 29). "At any distance" gives only 8 to 12 of 27. See B3. |
| table1-nearest-neighbour-distance | reproduced | Reading (b), stack means, four regions: dBA38 is smallest, BA24 against dBA38 p = 0.00083, other pairs p ≥ 0.25 (cell 31). Means of 785.8 / 763.2 / 686.4 nm match the paper. BA21 (730 nm) is outside 797 ± 50, which the rule does not use. |
| suppfig3-as-larger-than-ss | partially_reproduced | Direction and KS p < 0.001 hold in all three regions. The BA24 AS mean of 107,595 is outside 111,133 ± 2,255 (cell 34). |
| sas-lognormal | partially_reproduced | All mu and sigma are in range. The log-normal is not best for BA24 AS, vBA38 SS or dBA38 SS under either measure (cell 36). |
| table1-dba38-smallest-as | partially_reproduced | Both available pairs have p < 1e-47 (cell 38). The criterion caps the outcome without BA21. |
| table1-vba38-as-smaller-than-ba24 | not_reproduced | The mean is lower, but adjusted p = 0.120 for six pairs and 0.060 for three (cell 40). |
| ks-smaller-as-in-dba38 | partially_reproduced | Both available pairs have p < 1e-35 in the right direction (cell 42). Capped without BA21. |
| ks-smaller-as-in-vba38-than-ba24 | reproduced | p = 0.0027, right direction (cell 44). |
| supptable3-as-mostly-macular | reproduced | 81.1 / 82.1 / 84.2%, order correct (cell 47). |
| supptable3-ss-mostly-macular | reproduced | 84.6 / 90.6 / 91.7%, fragmented 0 / 3 / 1 (cell 49). |
| fig5d-ba21-more-complex-shapes | reproduced | p = 5.7e-6, all shares within tolerance (cell 51). BA21 counts are the printed ones. |
| supptable4-macular-as-smaller | partially_reproduced | All pairs hold. The BA24 macular mean of 83,461 is outside 86,071 ± 1,703 (cell 53). |
| suppfig4-small-as-more-often-macular | reproduced | All p ≤ 1e-7 under both readings (cell 55). |
| fig8-target-distribution | reproduced | All shares within 10%, order correct (cell 60). |
| fig8-as-targets-similar | reproduced | p = 0.229 for three classes and four regions (cell 62). BA21 counts are the printed ones. |
| fig9-spines-single-as | reproduced | 94.2 / 96.0 / 95.7% of spines (cell 66). |
| fig9-ba24-more-multi-as-spines | partially_reproduced | BA24 is highest (2.77%), but no reading is significant (p = 0.16 to 0.45, cell 68). |
| suppfig5-large-as-on-spines | reproduced | All shafts pooled: p = 0.0016, 9e-9, 4e-6. The legend's pairs also pass (cell 70). |
| supptable6-as-on-spines-larger | partially_reproduced | The named pairs have p = 0.0035, 0.00032, 0.0067. The BA24 mean fails both uncorrected and corrected (cell 72). |
| density-varies-most-in-dba38 | reproduced | Range 0.274 against at most 0.149 elsewhere; extremes 0.597 and 0.871 are within tolerance (cell 24). |
| macular-share-by-case | reproduced | dBA38 has the highest mean share and its extremes are within tolerance (cell 57). |
| spine-head-share-by-case | partially_reproduced | BA24 is 71.9 to 75.5%, range 3.6 against the printed 15 in BA21 (cell 64). Capped without BA21. |

## B. Problems

1. **[affects a conclusion] The BA21 archives were not examined (cell 0, `load_ba21`).**
   - The notebook says 5F04-N97 has "no counting frame, no SAS area, no shape, no target". Its loader matches only `.xls` files.
   - The file list also has four `.seg` archives for AB2 and AB3 (20.6 to 34.4 MB). That dataset's descriptor says synapse sizes were obtained.
   - No output lists the `.xls` columns or the contents of these archives. I did not open them, so I cannot say SAS areas or a frame are there.
   - The statement is unsupported. It caps table1-dba38-smallest-as and ks-smaller-as-in-dba38, and bears on every claim where printed BA21 values stand in.

2. **[affects a conclusion] BA24 stack AB2 S2 decides five outcomes (cells 10, 26, 34, 40, 53, 72).**
   - Taking this stack from its box frame gives 1,337 AS, against 1,335 in the paper. It brings these within the criteria:

   | Quantity | Variant value | Criterion |
   |---|---|---|
   | SS share | 6.18% | 6.79 ± 0.68 |
   | AS mean | 109,381 | 111,133 ± 2,255 |
   | Macular mean | 84,498 | 86,071 ± 1,703 |
   | Complete-head mean, corrected (my arithmetic) | about 131,429 | 134,358 ± 4,109 |
   | vBA38 against BA24 | p = 0.035 | p < 0.05 |

   - The variant is post hoc, so I kept the deposited frame for my outcomes. The conclusions should state this dependence.
   - Cell 72 does not give the corrected mean or the Dunn p-values for the variant.
   - Cell 10 compares only with the paper's 432. Supplementary Table 2 also prints an uncorrected AS density of 0.57 and a total of 0.61 in 860 um3. These match the deposited 490 AS and 520 synapses (490/860 = 0.57, 520/860 = 0.60). The paper may have used both sets, though its printed SD of 0.04 does not fit the deposited stack densities.

3. **[affects a conclusion] The 200 nm rule for "leaving the envelope" is the author's own and insensitive (cells 28 and 29, `csr_run`).**
   - It is stated as an assumption chosen after exploratory runs, and other ranges are shown.
   - In my synthetic test, 12 patterns of 130 points with a 400 nm exclusion distance all left the envelope at some distance, but only 3 of 12 did so for 200 nm or more.
   - The notebook's own random patterns fit in 22 of 27 cases at "any distance", against 7 to 13 of 27 for the data. The stacks are more regular than chance.
   - The conclusion should say the match depends on the threshold.

4. **[does not affect a conclusion] Reading (a) of the spatial claims is not the claim's literal reading (cells 28 to 31).**
   - The criterion says synapses "analysed inside the counting frame". The notebook uses the box frame (3,943 synapses), not the adaptive frame (5,575); 3,763 are in both.
   - The choice is reasonable, since the descriptor says the `_3D` files serve to obtain centroids and the distances match the paper. The adaptive-frame set was available from `segs` and was not run.

5. **[does not affect a conclusion] BA21 distances mix two kinds of set (cell 31).** Reading (b) compares box-frame centroids with all segmented BA21 synapses. The like-for-like "all" reading gives the same pattern under stack means (BA24 against dBA38 p = 0.0015; BA24, vBA38 and BA21 pairs p ≥ 0.84).

6. **[does not affect a conclusion] The fig6 shortfall is not put in context (cell 20).** The paper's printed case densities (vBA38 AB7 taken as 0.47) pass the same six-pair test in my run: p = 0.021, 0.033 and 0.021. The notebook's 0.0695 therefore reflects density differences, possibly the missing artifact correction. Setting AB2 S2 to 156 synapses still leaves vBA38 at 0.059.

7. **[does not affect a conclusion] The supplement was not read (cell 0).** The notebook says its files were git-lfs pointers. They are readable here. The per-case counts that synapse-counts asks for are shown without the paper's values, except AB2. Every other case is within two synapses.

8. **[does not affect a conclusion] Small unexplained data points (cells 3, 5 and 12).** One SAS area differs by 77% between archive and table, two synapse types differ, and one BA24 AS has an area of 160 nm2. Four synapses tagged "duplicated" stay in the frame, and two near-coincident centroid pairs stay in the distance analysis.

9. **[does not affect a conclusion] Yates correction is inconsistent.** It is off in cell 68 and on by default for the 2 x 2 tests in cell 51.

10. **[does not affect a conclusion] BA21 is missing from reading (b) of macular-share-by-case (cell 57).** From Supplementary Table 3 its mean over AS and SS values is about 83.9%, below 88.2% for dBA38.

**Helper checks.** On synthetic input, `dunn` with two groups equals Kruskal-Wallis and `holm_sidak` with two groups equals a t test. `ks_less` gives the right direction. G, F and K average within 2% of theory for random points at the four distances checked. `shape_of`, `target_of` and `spine_heads` behaved as documented.

**Claims file.** I found no misreading of the paper that changes a test, checking it against Supplementary Tables 1 to 6 and the relevant passages.

## C. What I could not check

- **BA21 `.seg` contents.** Needed: the `.xls` column names, and for each AB2 and AB3 archive whether SAS areas, a counting frame, shape or target tags exist.
- **AB2 S2 frame.** Needed: the inclusion flags and frame margins from its non-3D `.seg`, compared with the raw table.
- **Other EBRAINS datasets by these authors.** The search endpoint I tried returned 404, so I could not confirm that no semithin or AB7 BA21 data exist. The notebook states this without output. Needed: the query and its results.
- **Envelope departures by eye.** Needed: plots of G, F and K with envelopes for the stacks near the threshold. No such plot is in the notebook.
- **Agreement with Spatstat.** The Python port was not compared with R. Needed: one stack run through `G3est`, `F3est` and `K3est`.
- **Figure 9 counts.** The figure image is not available, so the spine counts and the denominator cannot be compared.
- **Parsing of the real files** (`read_tables`, `read_seg`). I did not download data, so I relied on the agreement checks in cell 5.
