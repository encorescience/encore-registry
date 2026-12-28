Outcomes follow the reading the claims file makes the main one: "methods" for V1, M-a for M1, and step added for the model. Where another reading changes the outcome, I say so. Cell numbers are 0-based; NB1, NB2 and NB3 are the three notebooks.

Of the 78 claims in the claims file, I find 51 reproduced, 10 partially reproduced, 8 not reproduced and 9 blocked.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| v1-nemo-link | partially_reproduced | All 4,435 files match, all 4,221 cells have counts, and there are 888 PV and 1,824 SST cells. Cell 13 shows only 9 of the 13 T-types that Table S1 gives with at least 20 cells. All 9 are within 10%, but the 90% rule needs 12 of 13 (B1). |
| m1-mini-atlas-link | reproduced | 1,328 of 1,328 cells match, with counts and labels. This needs PT renamed to ET for 49 cells; compared literally, family agreement is 96.3%. |
| fig1a-sst-adapt-more-than-pv | reproduced | PV 0.259, SST 0.657, p 4e-111. It holds under both readings and with mouse means. |
| fig1a-sst-wider-spikes-than-pv | reproduced | PV 0.332 ms, SST 0.560 ms, p 9e-111. |
| fig1a-dadap-stable-above-1p5-rheobase | reproduced | Median SD is 0.084 below the limit and 0.031 above it, p 5e-9, 115 cells. |
| discussion-pv-higher-rheobase | reproduced | Medians 240 and 80 pA, ratio 3.0. |
| fig1b-hw-dadap-classifier | reproduced | 96.10 to 96.38% in training and about 96.2% in test, against 95.3 ± 2.8. Calling every cell SST gives 83.1%. |
| figs1a-marker-gene-agreement | partially_reproduced | Counts are 1025, 1602 and 188, against 1025, 1604 and 189. Agreement is 79.87% (a) or 86.80% (b), and (b) misses the lower limit of 86.82 by 0.02. The criterion defines no partial outcome; I give one because three of the four quantities match. |
| fig1b-classifier-better-than-markers | reproduced | 96.10% against 79.87 or 86.80% at the printed thresholds. It reverses under the recomputed percentile with scoring (b), 97.46%. |
| figs1b-no-laminar-difference | partially_reproduced | Unscaled (MATLAB default), 90.24 and 96.97% are within tolerance but differ, p 1.3e-4. With standardized features p is 1.0, which would be reproduced. |
| figs1c-classifier-transfers-to-s1 | blocked (data_missing) | See the archive checks below. |
| fig2ab-quality-control-yield | not_reproduced | 28.7% (a, b) and 54.3% (c), against 35 ± 3.5. |
| fig2b-dissociated-cells-uncontaminated | not_reproduced | 14 cells score 0.08 or more, with a maximum of 0.421. |
| fig2c-kcnc1-hw-single-cell | reproduced | Negative slope, -log10 p 52.3 (paper 50.28). |
| fig2d-kcnc1-hw-ttype | reproduced | R2 0.767, p 2.3e-10. |
| figs2e-qc-threshold-robust | reproduced | R2 0.793, 0.767 and 0.791, all with negative slopes. |
| fig2e-kcnn2-dadap-none | reproduced | p 0.148, R2 0.073. |
| fig2g-kv3-manipulation | blocked (methods_underspecified) | The paper does not say which published values it took or how it derived dAdap. |
| fig2h-hw-dadap-ttype | partially_reproduced | Positive, p 2.5e-3, but R2 0.283 is just below 0.288. The scripts' rules give 0.329, within tolerance. |
| fig2i-kcnc1-dadap | reproduced | R2 0.389, p 2.3e-4, negative. |
| fig2i-cacna1b-dadap | reproduced | R2 0.343, p 6.8e-4. The scripts' 0.376 is outside tolerance. |
| fig2l-onset-bursting-abundance | partially_reproduced | PV 1.2% is within tolerance. SST 16.3% is not (10 ± 1). SST is higher, p 1e-9. |
| figs3e-onset-bursting-ttypes | reproduced | The three named types rank highest (0.625, 0.583, 0.520) and are the only ones above one third. This fails under "code". |
| fig2m-cacna1g-dadap | reproduced | R2 0.522, log2 fold change 1.99, adjusted p 2e-60. |
| fig2-chandelier-v1 | partially_reproduced | Over all cells that pass the electrophysiology, Pvalb Vipr2 has the highest dAdap (0.337 against 0.335) and the highest Cacna1g, but no bursting cell. No cell of the type passes full quality control. |
| figs4a-f-four-subtypes | not_reproduced | dAdap on Cacna1c has p 0.083, so not all five fits are significant. HW on Kcnc1 has R2 0.320 against 0.64. Depends on B2. |
| figs4c-kcnn2-four-subtypes-none | reproduced | p 0.076. Depends on B2. |
| figs4i-cge-higher-kcnn2 | reproduced | +2.22 and +2.91, adjusted p below 1e-100. |
| figs4g-cge-stronger-dadap | reproduced | 0.765 against 0.257 and 0.646, p at most 5e-10 in reading (a). Reading (b) also holds. |
| figs4-lamp5-exception | partially_reproduced | HW and dAdap parts hold. Four of the five genes differ from VIP and SNCG at adjusted p < 0.05. |
| fig3a-nav-kv3-hw | reproduced | The top five are Kcnc1, Kcnc3, Scn1a, Scn2a1 and Scn1b. |
| fig3b-dadap-genes | reproduced | 12 of 12 genes with the right sign. |
| fig3-hva-genes-higher-in-sst | reproduced | 0.607, 0.874 and 3.20, all significant. |
| fig3b-no-sk-gene | reproduced | p 0.21, 0.15 and 0.44. |
| fig3b-cacna1a-expressed-not-correlated | reproduced | p 0.59. Its expression ranks 3rd of 21 genes in both classes. |
| figs5b-two-gene-groups | reproduced | 55 of 55 pairs. Kcnn2 with Kcnn3 is only r -0.13. |
| figs6-robust-to-onset-bursting | reproduced | 7 of 7 genes in all three repeats. The 20% variant loses Cacna1c. |
| fig3c-multigene-models-four-subtypes | reproduced | 0.733, 0.676, 0.756 and 0.732 are all within tolerance and the ordering holds. Under "code", HW (all genes) is 0.702, out of tolerance. Depends on B2. |
| figs7a-multigene-models-pv-sst | reproduced | 0.937, 0.825, 0.947 and 0.890. The class variable is dropped from both models. |
| tables2-over-90-percent | reproduced | 0.961 and 0.946. For dAdap, shuffled expression already reaches 0.89 at the 95th percentile, so this is weak evidence. |
| fig3d-all-families-contribute | not_reproduced | SK is dropped, and LVA (0.302) is not the lowest (Nav 0.288). Under "code" the ordering holds, which would be partial. |
| figs7-cacna1h-only-lva-gene | not_reproduced | The four-subtype model keeps Cacna1g, Cacna1h and Cacna1i. The PV and SST model keeps only Cacna1h. |
| figs7-sk-coefficient-negative | not_reproduced | SK is dropped from both selected models. Under "code" it is kept and negative in both (-0.029, -0.038). |
| fig4a-gene-counts | not_reproduced | 276, 215 and 61, against 322, 269 and 53. The scripts give 367, 306 and 61. |
| fig4b-hypothesized-genes-recovered | reproduced | All four genes are selected. |
| fig4c-ryr3 | reproduced | R2 0.573, fold change 3.68, HW FDR 0.125. |
| figs8a-grm1-syt17 | reproduced | R2 0.435 and 0.545 with the right signs. |
| fig4d-potassium-genes | partially_reproduced | All three genes meet the rule, but R2 of HW on Kcnip2 is 0.313, below 0.324. |
| figs8de-bk-genes | reproduced | Kcnma1 p 0.024 and 0.047, R2 at most 0.17. Kcnmb4 correlates with HW; Kcnmb2 and Kcnmb3 do not. |
| results-hcn1-differs | reproduced | -1.18, adjusted p 4e-71. |
| results-sk-accessory-genes-not-degs | reproduced | None of the ten is a DEG. The largest change is Ppp2r1b, 0.611. |
| fig4e-go-ion-channels | reproduced | 14 of the top 15 terms. "Ion channel activity" is matched to "monoatomic ion channel activity". |
| fig5a-m1-hw-dadap | reproduced | R2 0.366, p 2.6e-6. |
| fig5c-m1-no-sk-gene | reproduced | p 0.24, 0.12 and 0.28. |
| fig5d-m1-cacna1g-dadap | reproduced | R2 0.333, p 9e-6. M-b gives 0.194. |
| fig5g-m1-dadap-genes | reproduced | All four at p < 0.01 with the right signs. |
| figs9b-m1-hw-genes | partially_reproduced | Signs and p hold for all four. Kcnc1 R2 0.395 is outside 0.432 to 0.528. M-b meets both R2 values. |
| fig5e-m1-onset-bursting | partially_reproduced | PV is higher than in V1, but 51.4, 42.2 and 30.0% are far from 18.7, 12.4 and 13.0. The script reading is wrongly coded (B3). |
| fig5f-m1-pv-ob-rate-small | reproduced | 56 Hz against 75 and 163 Hz in M1, and 112 Hz in V1 SST. Both readings fail under "code", which B3 also affects. |
| results-m1-higher-currents | reproduced | 98.4 against 9.8%; PV alone, 100 against 0.9%. |
| fig5-m1-chandelier | reproduced | 0.750 against 0.514 for all PV cells, with the highest Cacna1g. Two other PV types burst more often. |
| figs9e-kcnc1-class-effect | reproduced | Interaction p 6e-7. Slope negative in I, positive in E. |
| figs9f-scn1a-class-effect | reproduced | Interaction p 4e-4, I p 3e-7, E p 0.40. |
| figs9gh-dadap-class-effects | reproduced | Interaction p 0.025 and 0.032. Neither survives Benjamini-Hochberg, and M-b fails. |
| figs10a-kv3-not-within-pyramidal | not_reproduced | Kcnc1 p 0.012 and Kcnc2 p 0.032, both with positive slopes. Neither is significant in M-b or over mouse means. |
| figs10bc-bk-genes-not-negative | reproduced | No significant negative slope over pyramidal types. |
| fig6a-macaque-hw-dadap | blocked (data_missing) | See the archive checks below. |
| fig6b-macaque-interneurons-lower | blocked (data_missing) | Same. |
| fig6b-macaque-pfc-against-v1 | blocked (data_missing) | Same. |
| figs11c-macaque-onset-bursting | blocked (data_missing) | Same. |
| fig6cd-macaque-expression-pattern | blocked (data_missing) | Needs the same recordings. |
| fig6e-macaque-pyramidal-pfc | blocked (data_missing) | The transcriptome could not be reached. |
| fig6e-macaque-pv-pfc | blocked (data_missing) | Same. |
| fig7bcf-fast-adaptation-holding | reproduced | Low holding: 364 Hz, p 7e-14. High holding: p 1, and the two fits differ by 0.000%. |
| fig7d-gt-raises-dadap | reproduced | 0.525 to 0.807, Spearman 0.94. Flat at the high voltage. dAdap dips slightly below g_T 0.03. |
| fig7g-nav-block | reproduced | 6 of 6 values. A total of 2 gives 3 of 6. |
| fig7h-kv3-block | reproduced | 6 of 6 values. A total of 2 gives 3 of 6. |
| figs12-gca-moves-dadap-only | reproduced | HW range ratio 0.8%. dAdap moves as claimed at 11 of 11 in both directions. |

**Archive checks for the blocked claims**
- **S1 and macaque recordings:** DANDI searches by author, species, region and method found no S1 or macaque V1, LIP or PFC dataset matching the paper's. The paper gives "N/A" as the identifier. No part can be tested.
- **Macaque transcriptome:** in the one CNGB run folder I opened, only `.md5` files are listed for the reads. The portal's download function appears to require a login. The notebook's statement is consistent with this.
- **fig2g:** no archive is named. A partial test would mean choosing values from the two cited papers.

## B. Problems

1. **[affects a conclusion] NB1 cell 13.** The table is titled "T-types of 20 cells or more in Table S1" but lists 9 of 13. Sst Calb2 Necab1 (25 cells), Sst Chodl (23), Sst Crhr2 Efemp1 (40) and Sst Myh8 Etv1 (23) are missing, with no note. The criterion for v1-nemo-link cannot be evaluated.
2. **[affects a conclusion] NB1 cells 59, 61, 65, 83, 89, 91 and 93.** The VIP and SNCG cells are not the paper's, and the notebook does not say so.
   - After quality control and without bursting cells it has 177 VIP and 56 SNCG cells. The paper has 38 and 11.
   - Before transcriptomic quality control it has 441 and 175. Table S1 sums to 248 and 70. PV and SST agree closely (242 and 1,193, against 258 and 1,145).
   - T-types are weighted by cell count, so this changes every four-subtype fit. The failures in figs4a-f, fig3d and figs7-cacna1h may come from the cell set.
3. **[affects a conclusion] `meng_ephys.cell_table`, rule "code", region M1.** The paper's M1 script takes the onset-bursting p only from sweeps above 1.5 and below 4 times rheobase (line 656). The port omits the upper limit.
   - In a synthetic cell with a fast component only at 10 times rheobase, the port calls it bursting.
   - The median M1 cell reaches 17 times rheobase, so many such sweeps enter.
   - The "code" values for fig5e, fig5f and fig5-m1-chandelier are therefore not the script's. The script reading of fig5e is untested and could move the fractions toward Table S5.
4. **[affects a conclusion] `meng_rna.prevalent` and `assemble`.** The Methods describe one prevalence distribution; the code filters within each class. Only the per-class filter is run (`per_class=False` is never used), although the Methods should be the main reading. It sets which genes are tested, and so the FDR and counts in fig4a. It also decides which genes enter the multi-gene models: in the main reading Scn5a is removed from the PV and SST models, while Table S2 includes it.
5. **[does not affect a conclusion] `fit_bounded`.** When lmfit returns no standard error, both scripts raise an error and skip that start. The port keeps the fit with p = 1 and attributes this to the M1 script, which sets p = 1 only for a NaN. The scripts also stop at the sweep with the highest rate; the port does not. Both touch only the "code" variant.
6. **[does not affect a conclusion] NB1 cells 6 and 7.** The text says the port and lmfit agree where the fast component is determined, but none of the four sweeps shown has a determined one. I tested this on synthetic data: amplitudes of 20, 60 and 150 Hz agree with lmfit to about four digits, and 150 single-exponential sweeps gave no false positives.
7. **[does not affect a conclusion] NB1 cell 49.** The port of the V1 script gives 8.6% PV and 30.2% SST bursting cells, against the paper's 1.1 and 10%. The notebook does not comment on this gap, so the "code" bursting reading is not validated.
8. **[does not affect a conclusion] NB2 cell 2.** Microglia medians for M1 come from VISp, and one glutamatergic median serves all pyramidal families. Neither is stated as an assumption. The microglia median is 406 against 1 to 5 for the types, so the effect is small.
9. **[does not affect a conclusion] NB1 cell 11 and NB2 cell 9.** The searches for duplicate recordings were "done while preparing" and are not shown. The V1 search did not cover all files.
10. **[does not affect a conclusion] NB1 cell 0.** The blocked claims have only a line in a table, with no output showing what was tried.
11. **Claims file, points to report [does not affect a conclusion].**
    - Entry O gives the script's sweep rule as "above 1.5 times rheobase" and omits the M1 limit of 4 times, which may be the source of B3.
    - fig2l corrects within a cell type, following the pie chart script. The Methods correct within a T-type. Both were run, and the outcome is the same.

I found no invented data, no leakage between training and test cells, and no unit error. Synthetic tests of spike detection, half-width, the dAdap fit and the weighted regression gave the expected values.

## C. What I could not check

- **The link criterion:** HW and dAdap for the four missing T-types. Printing all 13 rows in NB1 cell 13 would settle it.
- **Why the VIP and SNCG cells differ:** a per-T-type table of cells at each step next to Table S1, and the four-subtype fits weighted by, or limited to, the paper's cell numbers.
- **The script reading of M1 onset bursting:** cells 25, 27 and 31 of NB2 rerun with the limit of 4 times rheobase.
- **The prevalence filter:** gene counts and models with `per_class=False`.
- **Spike detection on real recordings:** the notebooks show no voltage trace with detected spikes, thresholds and half-widths. One V1 and one M1 example would let a reader check them.
- **Onset-bursting fits:** a few fitted 1/ISI curves from V1 and M1 cells called bursting, including some of the 28 SST fits that stopped at the 2,000 Hz bound.
- **Completeness of the duplicate search:** the search itself, run in the notebook.
