## A. Outcomes

There are 101 claims in the claims file. `recordings.ipynb` tests 23 and lists 43 as blocked. `published_tables.ipynb` tests 35. "R" means `recordings.ipynb` and "T" means `published_tables.ipynb`; numbers are cell indices. "Draws" are the notebook's random samples of deposit size from the paper's own table.

### Tested in `recordings.ipynb`

| Claim | My outcome | Reason |
|---|---|---|
| link-cells-to-labels | reproduced | R5: 163 unique cells. Date, age and sex agree for 100%, and donors map one to one. Rheobase is within 1% for 98.8% of cells against 4.3% when shuffled. All 30 files that name their cell match. |
| figs3-subclass-drives-ephys | partially_reproduced | R16, type II: subclass wins for paradigm (17/22), medical condition (22/22) and lobe (19/22). Laboratory has one level, so 4 of 4 is impossible. |
| fig2e-ephys-top-features | reproduced | R18: rheobase ranks first (eta2 0.38) in every version. Only 8 of 9 subclasses are present, and just 49 of 100 draws pass. |
| fig2f-l6b-ap | not_reproduced | R20: L6b is first only on width. It ranks 6 and 6 on medians, and 5 and 8 on averaged waveforms. n = 3, so this is weak evidence. |
| fig2f-fastest-firing | reproduced | R22: L4 IT 16 Hz and L5/6 NP 15.5 Hz are the top two. All four Dunn q ≤ 0.0034. |
| figs5e-np-accommodation | reproduced | R24: the adaptation index is above 0 in 20/20 cells. The ISI ratio is 1.08, below L2/3 IT and L4 IT (q ≤ 0.00012). |
| fig2f-l6it-slowest | reproduced | R26: L6 IT is lowest in every F-I bin and in the median (4 Hz). L5 ET, which is lower in the paper's table, is absent. |
| fig2e-passive-subclass | reproduced | R28: q = 2e-8 and 3e-9; ETA ranks 4 and 3. |
| figs10c-np-latency | partially_reproduced | R30: highest median (351 ms). It exceeds L2/3 IT and L5 IT, but not L4 IT (q 0.072). See B2. |
| figs5g-l23-widest-range | not_reproduced | R33: at the deciding seed, L5 IT 2.59 exceeds L2/3 IT 2.10. Three of five other seeds and the "more than 3 cells" variant reverse this, so it is effectively undetermined. |
| figs5h-across-l2-l3 | partially_reproduced | R34: across 1.03 (1.15 for between-layer pairs) exceeds within-L2 0.27 but not within-L3 1.45. See B2. |
| fig3g-l2it1-2-excitability | partially_reproduced | R37: all three medians are ordered as stated. KW q is 0.72, with 3, 4 and 4 cells. |
| figs8b-l2-l3-ephys | not_reproduced | R39: the medians go the stated way, but Dunn q is 0.18, 0.37 and 0.11. Underpowered: 94 of 100 draws also fail. |
| fig5h-l5-firing-features | not_reproduced | R45: F-I slope ranks 5th and rheobase 1st. The table's F-I definition gives partial. |
| fig5h-np-excitability | reproduced | R47: L5/6 NP is highest on both features, q 2e-5 and 9e-5. L5 ET is absent. |
| figs10d-np-ap-depth | not_reproduced | R49: r = 0.59, 0.57 and 0.53 are all within tolerance, but AP height has q 0.060. A near miss at n = 18. |
| figs10f-l5it-ephys-heterogeneity | partially_reproduced | R51: narrow APs and sustained rate hold. Initial frequency has the right order but q 0.43. |
| figs10d-l5it-depth-ap | not_reproduced | R55: smallest AP q is 0.43. The paper's own full table (n = 170) also gives none (0.27). |
| fig6f-l6-passive-types | not_reproduced | R59: Car3 against L6b in input resistance has q 0.12 (3 L6b cells), so the Car3 part fails. The other parts hold. |
| figs11f-l6it-adaptation | partially_reproduced | R61: L6 IT has the highest mean and median, but no Dunn pair is significant. |
| fig7e-l5it-rin-sag | reproduced | R65: input resistance 117 against 177 MOhm (q 0.0067). Sag 0.256 against 0.104 (q 8e-6). |
| fig7f-rin-basal-length | partially_reproduced | R67: length p 2.7e-5, interaction p 0.98. Human r is −0.73 (n = 7, p 0.063), outside tolerance. |
| figs12-rin-apical-length | partially_reproduced | R67: r is negative in all species and interaction p is 0.39. Human p is 0.063. |

### Listed as blocked in `recordings.ipynb`

| Claim | My outcome | Reason |
|---|---|---|
| fig1c-supertype-coverage | blocked (data_missing) | The deposit has 163 of 1044 cells and 33 supertypes. On the labels, counts are 726, 50 and 318. Five of the 50 are L5 ET(ME), leaving 45. Coverage is 39 for electrophysiology but 40 for E or M. |
| fig1d-lobes | reproduced (labels only) | R12 reading (a): 71.3% and 16.6%. Reading (b) misses on frontal (15.0%). |
| res-acute-culture | reproduced (labels only) | R12 reading (a): 86.7% and 13.3%. Reading (b) misses on culture (15.4%). |
| fig2c-ephys-classifier | blocked (data_missing) | No L5 ET, and L6b is below 4 cells. The 7-class run gives 0.656. |
| figs5d-depth-removed-ephys | blocked (data_missing) | Same gap. |
| fig5d-l5-subclass-classifier-ephys | blocked (data_missing) | No L5 ET. The two-class run gives 0.933, with a majority share of 0.733. |
| fig2f-l5et-sag | blocked (data_missing) | No L5 ET. |
| fig2e-rheobase-3-4-fold | blocked (data_missing) | No L5 ET. The L4 IT, L5/6 NP and L2/3 IT part was testable and is not shown. |
| fig2e-l5et-signature | blocked (data_missing) | No L5 ET. |
| res-l5et1-et2-no-difference | blocked (data_missing) | No L5 ET. |
| fig7e-tau-conserved | blocked (data_missing) | The L5 IT half is testable and holds (R65, q 0.23). The L5 ET half is not. |
| fig7e-l5et-rin-sag | blocked (data_missing) | No human L5 ET. |
| figs12-l5et-rin-length | blocked (data_missing) | No human L5 ET. |
| figs6c-l2-classifier-ephys | blocked (data_missing) | 11 cells and no L2 IT_7. |
| fig3m-l3-ephys-top-features | blocked (data_missing) | Three of six types have fewer than 3 cells. |
| fig3m-l3-updown-ratio | blocked (data_missing) | L3 IT_8 has 1 cell and L3 IT_12 has 2. |
| figs6d-l3-burst | blocked (data_missing) | L3 IT_12 has 2 cells. |
| fig4e-l4it4-broad-ap | blocked (data_missing) | L4 IT_4 has 2 cells and L4 IT_3 has 1. |
| fig4e-l4-ap-kinetics-top | blocked (data_missing) | Same. |
| figs9d-l4-classifier-ephys | blocked (data_missing) | Two of four types have fewer than 3 cells. |
| figs10b-l5-supertypes-harder-ephys | blocked (data_missing) | An 8-class run is possible but was not done. See B4. |
| figs5g-l4-discriminability-ephys | blocked (data_missing) | Only one L4 pair (d' 0.32, against 1.27 for L5 IT). By the letter it is testable and fails. |
| figs5g-car3-np-ct-discriminability | blocked (data_missing) | Only one eligible Car3 supertype. |
| figs8a-sag-depth | blocked (data_missing) | R41: n = 7 and 14. L2 r is 0.17, q 0.98. All 100 draws fail, so the sample cannot decide. |
| figs8a-rmp-interaction | blocked (data_missing) | R43: interaction q 0.97. All 100 draws fail. |
| fig5h-l5it-fi-slope | reproduced (fragile) | R53: every ordering holds and KW q is 0.015. L5 IT_5 0.103 against L5 IT_3 0.097 (n = 2) is almost a tie. See B1. |
| fig6d-l6-classifier-ephys | blocked (data_missing) | R57: seed 42 passes (0.889, 0.841). Other seeds range from 0.33 to 0.89 on 9 test cells. |
| fig6f-l6-passive-top | reproduced | R63: tau 0.65 and input resistance 0.57 are the two largest eta2 values. 10 of 12 supertypes are present, 6 with at least 3 cells. See B1. |
| fig2c-me-classifier | blocked (data_missing) | 44 cells with both modalities; no L5 ET. |
| figs5b-same-cells-classifier | blocked (data_missing) | Same. |
| figs5d-depth-removed-morpho-me | blocked (data_missing) | The morphology half is testable on tables (T55: 0.864, within tolerance). |
| figs5g-l4-discriminability-m-me | blocked (data_missing) | One L4 cell with both modalities. The morphology half was not run. |
| figs6c-l2-classifier-m-me | blocked (data_missing) | Two cells with both. Morphology alone gives 0.579 against 0.79 (T55), which misses. |
| figs9d-l4-classifier-m-me | blocked (data_missing) | One cell with both. Morphology alone gives 0.857, which matches. |
| fig5d-l5-subclass-classifier-m-me | blocked (data_missing) | No L5 ET with both. Morphology alone gives 0.800, within tolerance. |
| figs10b-l5-supertypes-harder-m-me | blocked (data_missing) | Two of 13 types have at least 3 cells with both. Morphology alone gives 0.462, which misses. |
| fig6d-l6-classifier-m-me | blocked (data_missing) | 17 cells with both. Morphology alone gives 0.556 against 0.444, which misses. |
| figs5f-k-currents-subclass | blocked (data_missing) | Seven nucleated-patch files, and no patch area. |
| fig4g-l4-k-current | blocked (data_missing) | One L4 IT nucleated patch. |
| fig4g-ik-ia-l4it1-2 | blocked (data_missing) | No L4 IT_1 or L4 IT_2 patch. |
| fig4g4-ia-downstroke | blocked (data_missing) | One L4 IT patch. |
| fig4g5-kcnd-downstroke | blocked (data_missing) | The deposit has 19 of 267 L4 IT cells, and expression is held at NEMO. |
| figs10c-np-a-type | blocked (data_missing) | No L5/6 NP patch. |

**Archive check.** I queried the DANDI API. It lists the draft and one published version, each with 163 files and 6,044,957,520 bytes, from 59 subjects, all `_icephys.nwb`. Applying the notebook's link rule to that list gives 163 unique cells. The missing cell types are therefore missing from the archive, not dropped by the notebook.

### Tested in `published_tables.ipynb`

These use the authors' computed tables, not the dandiset.

| Claim | My outcome | Reason |
|---|---|---|
| res-morphology-no-covariate-effect | not_reproduced | T5: the code's own lobe test (temporal against other) gives q 0.023. Axon paradigm gives q 0.0029 and axon lobe 0.048. There are few hits, but the criterion requires none. |
| fig2a-laminar-distribution | reproduced | T7: the peak order holds. It fails only at half bandwidth. |
| fig3a-l23-bimodal | reproduced | T9: two modes at every bandwidth. Types 1, 6 and 7 sit at the superficial one. |
| figs9a-l4-depth-order | reproduced | T11: 1283 and 1311, against 1463 and 1533. |
| fig2c-morpho-classifier | reproduced | T13: 0.818 and 0.811 at seed 42. Four of five other seeds pass. |
| fig2d-apical-reach | reproduced | T15: p 1e-44. L5 ET and L2/3 IT are the most superficial. |
| figs5c-np-axon | reproduced | T17: q 0.00036, 0.011 and 0.00026. The branch median is above L2/3 IT. |
| fig2e-morpho-top-features | reproduced | T19: soma depth is first, and all ten are apical or soma depth. |
| fig3e-l2-top-morphology | reproduced | T19: ranks 1 and 2. |
| fig3k-l3-morphology | reproduced | T19: ranks 1, 3 and 4. |
| fig5f-l5-basal-dendrites | reproduced | T19: ranks 1 and 2. Fails with 14 of 114 donors left out. |
| fig6f-l6-morphology | reproduced | T19: 9 of 10 are apical. |
| fig3e-l2it6-dendrites | reproduced | T21: all q ≤ 5e-6. |
| fig3i-l3-gradient | reproduced | T23: rho −0.94 to −1.00, p ≤ 0.005. Uses the published UMAP coordinates. |
| figs8a-morpho-depth-interactions | reproduced | T25: 22 of 52, including both named features. |
| figs8b-l2-l3-morphology | reproduced | T27: 7 of 7. |
| fig4a-l4it2-abundance | reproduced | T29: 75.5%. |
| fig5b-l5-abundance | reproduced | T29: 84.96, 13.43, 1.61 and 71.2%. |
| fig6a-l6-abundance | reproduced | T29: all four named types are the largest. |
| figs9b-l4it2-axon | reproduced | T31: q 0.00016 and 0.0051. |
| fig4e-l4it4-apical | reproduced | T33: highest medians; 17 of 19 cells reach L1. |
| fig5f-np-sparse-dendrites | reproduced | T35: lowest on both basal features. |
| figs10e-ven | reproduced | T37: path 75.8 um; one dendrite holds 90% of basal length; label L5 ET_2. |
| fig6e-noncanonical-l6 | reproduced | T38: 3 of 13 cells exceed 1 mm. Car3 is lowest on both apical measures. |
| figs10f-l5it-morphology | reproduced | T40: complete separation on all four features, q ≤ 0.0039. |
| figs10d-l5it-depth-morphology | reproduced | T42: q 0.0008, 0.030 and 0.020, with the right signs. |
| res-l6ct-morphology-no-difference | reproduced | T44: smallest q is 0.62. With 9 cells in 4 types, the test could hardly fail. |
| figs11e-l6b-apical | reproduced | T46: highest median. |
| figs11d-l6b2-orexin | reproduced | T48: L6b_2 is 2.63, others at least 5.94, other glutamatergic at most 3.58. This holds within glutamatergic types, which is what the Figure S11D legend shows. |
| fig7b-l5it-basal | reproduced | T50: q 0.0022 and 0.0011. |
| fig7b-l5it-tuft | reproduced | T50: q 1e-7 and 0.012. |
| fig7b-l5et-morphology | reproduced | T50: all parts hold, with 3 mouse cells. |
| fig7c-l5it-l1-reach | not_reproduced | T52: with each species' own layer 1, macaque is 50% and human against macaque has q 0.12. The paper's 60% appears only with the human border. |
| fig7d-l5it-l1-length | reproduced | T52: q 0.00015 and 0.027. |
| fig7cd-l5et-l1 | reproduced | T52: 100% in all species; KW q 0.099. |

## B. Problems

1. **[affects a conclusion]** The line between tested and blocked is inconsistent, and no rule is stated (R0, R53, R63).
   - `fig5h-l5it-fi-slope` is blocked, but `figs10f-l5it-ephys-heterogeneity` is tested on exactly the same supertypes and cells.
   - `fig6f-l6-passive-top` is blocked, but `fig6f-l6-passive-types` is tested on the same layer 6 cells.
   - `fig5h-l5-firing-features` is tested with 8 of 13 supertypes at 3 or more cells.
   - The two blocked claims named here are ones the deposit supports. R53 even prints "result if it were tested: reproduced".

2. **[affects a conclusion]** Some "partially reproduced" rules are the author's own and are not stated as assumptions. The criteria for `figs5h-across-l2-l3` (`j_across`), `figs10c-np-latency` (`j_lat`), `fig7f-rin-basal-length` and `figs12-rin-apical-length` (`j_len`) define no partial outcome. Read strictly, all four would be not_reproduced.

3. **[affects a conclusion]** `fig1d-lobes` and `res-acute-culture` are listed as blocked, although their criteria need only metadata columns. R12 computes values within tolerance under reading (a). The 35 claims in the other notebook are tested on the same repository's tables.

4. **[affects a conclusion]** The layer 5 supertype classifier (`figs10b-l5-supertypes-harder-ephys`) was never run on the deposit. I ran `classify` on the paper's table for the same 163 cells: 72 cells, 8 classes, 15 test cells.
   - Accuracy is 0.467 at seed 42 and 0.400 at seed 7, outside 0.585 ± 0.0585.
   - Both are below the subclass accuracy of 0.933, which by the letter is "partially reproduced".

5. **[affects a conclusion]** d' on this deposit is mostly noise (`dprime`, R32 to R34). On synthetic data with no group difference and 4 cells per group, `dprime` returned a mean of 0.82 and a maximum of 1.86. Every L2/3 IT pair has 6 to 9 cells, and most observed values fall in that range. The outcomes of `figs5g-l23-widest-range` and `figs5h-across-l2-l3` say little about the paper.

6. **[affects a conclusion]** Several not_reproduced outcomes reflect sample size, not disagreement: `figs8b-l2-l3-ephys`, `fig2f-l6b-ap`, `fig6f-l6-passive-types` and `figs10d-np-ap-depth`. The paper's own data, drawn at this size, fail in 94, 30, 70 and 71 of 100 draws. Any conclusion should say so. `figs10d-l5it-depth-ap` is different, because the paper's full table fails too.

7. **[does not affect a conclusion]** The "paper's F-I table" reference in R26 has the wrong current axis. It treats column index i as i × 20 pA above rheobase. The table's own `stimulus_amplitude_i` columns step by 10 pA. This explains why its rates look about half the deposit's. With the real amplitudes, L6 IT is still lowest at 0, 20, 40 and 80 pA.

8. **[does not affect a conclusion]** The claims file misreads the code for `fig2f-l6it-slowest`. `process_fi_curves` in `electrophysiology_utils.py` bins absolute stimulus amplitude (−20 pA upward) and fills zeros below the lowest bin. It does not bin current above rheobase. The notebook follows the claims file and never runs the code's version. Reading (b) carries the outcome.

9. **[does not affect a conclusion]** The type III results in `partial_eta` (R16) are not meaningful where a subclass has no cells at a factor level. In the deposit, 16 of 40 subclass-by-lobe cells are empty. In my synthetic test, a very strong subclass effect dropped to a partial eta2 of 0 with two empty cells. This explains the "0.00 against 0.000" entries. The outcome is partial under both types.

10. **[does not affect a conclusion]** The chirp features are dropped from `FEATS` with only a code comment. The paper's table has chirp values for 8 of these 163 cells. Its multiple-testing family has 24 features, not 22. Re-running L5/6 NP with 24 left the q values unchanged.

11. **[does not affect a conclusion]** Some judging functions skip the omnibus gate that method KW requires before Dunn tests (`j_sp`, `j_l23`). In R65 the "sweep QC" column says reproduced although KW q for input resistance is 0.051. The deciding column has q 0.02.

12. **[does not affect a conclusion]** In `fig7e-l5it-rin-sag`, `fig7f-rin-basal-length` and `figs12-rin-apical-length`, the macaque and mouse values are the authors' own tables. Only the human values come from the dandiset, with 7 cells in the two length claims.

13. **[does not affect a conclusion]** Values are imputed within subclass before the train/test split (`impute`, `classify`), which leaks labels. This is the paper's method. T58 shows the cost on the full table: 0.895 falls to 0.756 when imputation ignores the label. No classifier claim on the recordings is decided here.

14. **[does not affect a conclusion]** T5 prints no outcome for `res-morphology-no-covariate-effect`, and T13 uses 326 cells against the paper's 321 without comment.

**Checks that passed**
- `kw`, `bh` and eta2 match independent calculations.
- `depth_slopes` has a false positive rate of 3.7% at n = 18.
- Units and ranges are plausible, and the features match the paper's table closely.

## C. What I could not check

1. **Feature extraction from the raw files.** IPFX was not available and I did not open recordings. I relied on the agreement in R6. A plot of a few sweeps with detected spikes, sag and tau fits would help, including some of the 41 files sampled at 200 kHz.
2. **Whether unused stimuli exist.** `KINDS` keeps only three stimulus shapes. A count of all stimulus codes per file would show whether chirp or other long-square sweeps were ignored.
3. **The two files whose rheobase differs from the table by more than 1%.** Listing them would show whether the cause is the link or the sweep choice.
4. **The A-type to delayed rectifier ratio in the seven nucleated patches.** It needs no patch area, but the notebook does not compute it. It could not decide `figs10c-np-a-type`, since none is L5/6 NP.
5. **The rheobase fold for the subclasses present.** Printing means and medians for L4 IT, L5/6 NP and L2/3 IT would test part of `fig2e-rheobase-3-4-fold`.
6. **The stricter reading of missing partial clauses.** I did not have `docs/protocol.md`, so I could not check whether it gives a default definition of "partially reproduced" (B2).
7. **Table S2.** It was not supplied, so the test behind `res-morphology-no-covariate-effect` remains the code's, not confirmed from the paper.
