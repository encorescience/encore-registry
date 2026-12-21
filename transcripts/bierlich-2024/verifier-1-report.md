**A. Outcomes** (18 claims in the claims file; 15 tested by the notebooks, 3 blocked)

| claim id | my outcome | reason |
|---|---|---|
| sample-analysed | reproduced | NB1 cell 11: `sync.mat` has 25 TD and 26 ASD rows, and the group labels in the ratings file agree with every row (cell 3, agree = 1.0). Sex is not deposited, but the criterion only needs the counts. |
| table1-groups-matched-age-iq | blocked (data_missing) | I checked the OSF file tree through the API. Age, CFT-20-R and MWT-B appear in no file whose columns the notebook printed, and no file name suggests demographics. |
| table1-groups-differ-aq-adc | blocked (data_missing) | AQ is missing. The ADC half can be tested and passes: means 58.92 and 18.00, log BF10 25.513 against 25.115 ± 2.51 (NB1 cell 13). |
| roi-ips-modulation | reproduced | All 10 reported clusters are found with exactly the reported sizes, peak t and peaks (NB1 cell 16). In 2 of 5 seeds an 11th cluster appears (81 voxels, −52 −20 42, p ≈ 0.049; cell 17). |
| roi-ips-no-group-difference | reproduced | No cluster in either direction under any of the 5 seeds. Smallest corrected p: 1.0 for TD−ASD, ≥ 0.407 for ASD−TD (cell 19). |
| roi-task-nonautistic-greater | reproduced | Exactly 3 right-hemisphere clusters (174, 164, 105 voxels; t 5.08, 4.53, 4.54) at the reported peaks, in all seeds (cell 21). |
| roi-task-no-autistic-greater | reproduced | No cluster; smallest corrected p ≥ 0.886 (cell 23). |
| wb-ips-modulation | reproduced | 9 of 9 clusters, both SPL clusters among them, with exact sizes and t (NB2 cell 6). One seed adds a 10th cluster (180 voxels, p 0.049). |
| wb-task-nonautistic-greater-mfg | reproduced | The right MFG cluster is the only one (189 voxels, t 5.08) in every seed, with p between 0.043 and 0.049; ASD−TD has no cluster (p ≥ 0.44). The intersection-mask reading gives the same result (NB2 cells 8–9). |
| wb-ips-no-group-difference | reproduced | No cluster in either direction under either mask (smallest p ≥ 0.38; NB2 cell 11). |
| wb-no-association-with-produced-ips | reproduced | No cluster under reading (a), reading (b), or any of the three IPS columns. The closest is the pooled positive slope on `sync_head_m`, with smallest p 0.054–0.064 (NB2 cell 15). |
| task-effect-pooled | reproduced | 5 of 5 clusters with exact sizes (NB2 cell 13). The 5th cluster (394 voxels) contains the left IFG maximum (−42 12 26). Its peak (−56 26 26) is exactly the printed "17 76 49" read as voxel indices. |
| dyad-composition-no-effect | not_reproduced | Under the criterion's main test (cluster mass, −C 3.1), the pooled mixed > non-autistic test gives a significant cluster in all 5 seeds: 535 voxels, t 5.49 at 54 −24 −2, p 0.010–0.012 (NB3 cell 5). The TFCE variant has none (p 0.072), which matches the deposited TFCE map (1 − p = 0.929). |
| tfce-cluster-leakage | reproduced | The largest cluster is 38018 voxels with maximum 6.29 at −40 −74 4 in 4 of 5 seeds, and 35288 in the fifth (within tolerance). It holds ≥ 99% of significant voxels (NB4 cell 5). |
| ratings-ips-effect | reproduced | All 59 participants (reading i): b = 0.250–0.260, P = 0.754–0.767 across seeds, all within tolerance (NB1 cells 25–26). Under reading ii (the 51) b = −0.001, P = 0.50, so the outcome rests on reading i. |
| ratings-group-effect | reproduced | b = 0.140–0.149, P = 0.939–0.952, both below 0.975 (reading i). Reading ii gives 0.112 and 0.912, which would be partial. |
| ratings-interaction | reproduced | b = −0.149 to −0.155, P = 0.306–0.314 (reading i). Reading ii gives −0.296 and 0.176, which would be partial. |
| structural-no-group-difference | blocked (data_missing) | The archive holds only the group summary CSVs (S5 grey and white matter, with t, p and adjusted p per region), not per-participant volumes or T1 scans, so the claim cannot be tested. |

**B. Problems**

1. [affects a conclusion] dyad-composition-no-effect (NB3 cells 5–6). The claims file judges this claim on cluster mass because the Methods say so. But the paper's scripts (5c) and every deposited dyad-type output are TFCE only, so the reported null almost certainly came from TFCE. Under TFCE the claim holds (p 0.072 here, 0.071 deposited). The not_reproduced outcome is therefore a consequence of the claims file preferring the Methods to the code. Since the Methods themselves say cluster mass, I am reporting this rather than changing the outcome. It needs a ruling on the claims file.
2. [does not affect a conclusion] The three ratings claims (NB1 cell 25, `fit_ratings`). Their outcome rests on the 59-participant reading. That choice is well supported: the Methods' missed-response count (12 participants missing one, one missing three) only holds for 59 (cell 8), and `4_brms_analysis.R` reads the whole file. The deposited fitted model `Data/behavioral/mod_full_IDint.rds`, which is not in the MANIFEST, would settle it but was not used.
3. [does not affect a conclusion] `corrected_p` and `_max_cluster_mass`. The notebook checks its t maps against the deposited ones (diff < 1e-6), but never checks its corrected-p maps against the deposited `output_clusterm_corrp_*` maps. Whether randomise's cluster mass is the sum of t or the sum of excess over the threshold is assumed, not shown. This matters only for clusters close to 0.05: wb MFG (p 0.043–0.049), ROI L postcentral and parietal operculum (p ≈ 0.045).
4. [does not affect a conclusion] wb-no-association (NB2 cell 15). The choice of `sync_head_m` as "the value Bierlich, Scheel, et al. report" rests on the notebook's reading of `conv_brms.R`, which I did not see. The alternative columns ran under one seed only. Every reading gives no cluster, so the outcome stands.
5. [does not affect a conclusion] `cluster_table` uses p ≤ 0.05 (matching `fslmaths -thr 0.95`), where the claims say p < 0.05. No printed cluster has p exactly 0.05.
6. [does not affect a conclusion] I tested the helpers on synthetic data and they are correct to about 1e-14 against independent references:
   - `t_one_sample` and `t_two_group` against scipy;
   - the Freedman–Lane `_stat_chunk`, observed and permuted, against an explicit OLS fit;
   - `_max_cluster_mass` against scipy 26-connected labelling;
   - `tfce_scores` against a naive thresholded-labelling TFCE.
7. [does not affect a conclusion] Cosmetic: the notebook headers say "1 of 3" and "3 of 4", but there are four notebooks.

**C. What I could not check**

- Whether `rapport_preprocessed.csv` and `perceived-synchrony_preprocessed.csv` hold age, IQ or AQ columns. They sit in the companion "social reciprocity" folder, and I did not download them. Printing their column names would confirm the two Table 1 blocks.
- The contents of `conv_brms.R` (which head-IPS column is the outcome) and of `mod_full_IDint.rds` (how many participants the paper's ratings model used). Printing `nrow`/`ngrps` from the deposited model would settle the 59-versus-51 question.
- How well the reimplemented corrected p matches randomise. A per-cluster comparison of the notebook's corrected p against the deposited `output_clusterm_corrp` maps, and against the deposited `cluster-summary_corrp1.txt` tables, would have let me check that.
