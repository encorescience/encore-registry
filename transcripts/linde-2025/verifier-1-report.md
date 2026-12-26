**A. Outcomes**

The claims file has 56 claims. The notebooks test 48 and block 8. My outcomes are 37 reproduced, 6 partially reproduced, 5 not reproduced and 8 blocked.

"Ephys", "behaviour" and "nuclei" are the three notebooks, with cell indices counted from 0.

| Claim | My outcome | Reason |
|---|---|---|
| fig1b-pv-spontaneous-rate | reproduced | Ephys 15: the authors' code rule gives 58/37 units, medians 5.8 and 10.3 Hz, p = 0.0072. KO is higher in all eight readings, but the closest Methods rule within cortex gives p = 0.062 (under 1.5 mm) and 0.51 (under 1 mm). |
| fig1c-all-spontaneous-rate | reproduced | Ephys 17: single units at all depths give medians 1.99 and 4.46 Hz, p = 1.2e-14, and the KO count of 448 matches the paper. Single units within cortex are not significant (p = 0.35 and 0.18). |
| fig1d-pv-inhibition-weaker | reproduced | Ephys 19: the code rule gives -2.45 and -1.65 Hz, p = 4.7e-8. "Any decrease, whole laser" agrees (p = 4e-4), but "significant decrease" in Hz reverses (-1.03 and -1.23, p = 0.015). |
| fig1f-visual-peak-weaker | reproduced | Ephys 21: KO is lower in all ten readings, p ≤ 1e-4. |
| edfig1a-visual-peak-delayed | reproduced | Ephys 23: KO is later in all ten readings, p ≤ 3.5e-14. |
| edfig1b-visual-response-broader | not_reproduced | Ephys 25: neither criterion reading gives a broader KO peak. Reading (a) gives 18.0 and 16.4 ms, p = 0.56. Reading (b) gives 1 and 1 ms. Only the code's `fwhm.m` gives a larger KO width, and it does not measure the width of the peak (B1). |
| edfig1c-fewer-responsive | reproduced | Ephys 27: 31.2% and 21.8%, both within tolerance, p = 0.01. This holds for single plus multi units under 1.5 mm only. |
| edfig1c-lower-specificity | reproduced | Ephys 29: responsive units 0.641 and 0.619, p = 0.026. All units p = 0.0005. |
| fig1g-control-laminar | partially_reproduced | Ephys 31: the strongest sink is at 0.443 mm, in range. "No later than deep" holds only for the peak of the strongest row (66.0 and 66.4 ms) and fails in the other three timing readings (for example 57.2 and 54.4 ms). |
| fig1h-lfp-reduced | reproduced | Ephys 33: -345 ± 64 and -139 ± 20 uV. The SEMs do not overlap, and KO is smaller in all three depth ranges. |
| fig1h-rebound-absent | reproduced | Ephys 35: control +66.9 ± 30.8 uV, KO -19.6 ± 43.4 uV, so the rule is met. This is fragile (B4). |
| fig1ij-gamma-reduced | reproduced | Ephys 37: 45.8 ± 12.4% and 24.3 ± 5.5%, no overlap over 0 to 1 mm. |
| fig1ij-low-frequency-shift | partially_reproduced | Ephys 39: the KO maximum is at 5 Hz, so that part holds. The control maximum is at 27 Hz, outside 30 to 90 Hz. Control has a 67 Hz peak, but KO also has an in-band peak at 56 Hz (B5). |
| edfig1de-s1-control-response | blocked (data_missing) | No S1 or air-puff data (see below). |
| edfig1de-s1-response-altered | blocked (data_missing) | Same. |
| edfig1f-s1-pv-suppression | blocked (data_missing) | Same. |
| edfig2bcd-water-maze | reproduced | Behaviour 43: genotype p = 0.39 to 0.95 and interaction p = 0.30 to 0.96. One of the three binomial set-ups gives p = 0.037 (B8). |
| edfig2fg-task-learning | reproduced, low confidence | Behaviour 45: no effect in three of four measures under all 35 labelings. "First 20 sessions" gives p < 0.05 in 3 of 35 (B7). |
| edfig2h-alm-visual-weaker | blocked (data_missing) | No ALM recordings. |
| edfig2i-alm-pv-inhibition-weaker | blocked (data_missing) | No ALM recordings. |
| edfig2j-alm-pv-impairs-decisions | reproduced | Behaviour 47: performance is lower with the laser in all 35 possible groups, largest session p = 1.2e-4 (0.0017 for visual trials). Mouse 2728 shows no effect. |
| ed-tables-depression-models | blocked (data_missing) | No bulk RNA-seq found. The method is also unspecified. |
| fig2b-home-cage-activity | reproduced | Behaviour 9: genotype p = 1.9e-5, KO lower, identical to the paper. |
| fig2c-rotarod | reproduced | Behaviour 11: p = 0.31 over trials, 0.56 over mice. |
| fig2d-wire-hang | reproduced | Behaviour 13: p = 3.07e-6, KO shorter. Mouse means p = 8.6e-5. |
| fig2e-body-weight | reproduced | Behaviour 15: p = 0.0068, the paper's value, but over 97/75 weighings. Mouse means give p = 0.12 (B6). |
| edfig3-food-intake | reproduced | Behaviour 35: all p ≥ 0.32. |
| edfig3c-relative-intake | not_reproduced | Behaviour 37: with 4 and 6 mice, food p = 0.079/0.088 and water p = 0.080/0.088 (t-test/rank-sum). Only repeated measurements treated as independent reach p < 0.05. |
| edfig3d-hormones | reproduced | Behaviour 39: leptin p = 0.006/0.004, all others ≥ 0.07. With pair means, leptin p = 0.094/0.0495. |
| edfig4-pv-hypothalamus-count | reproduced | Behaviour 41: no region differs over animals (p ≥ 0.41). Over slices, hypothalamus p = 0.006 and arcuate rank-sum p = 0.025. |
| edfig5-pv-pomc-agrp | blocked (data_missing) | No image or count. |
| fig2f-nest-building | reproduced | Behaviour 17: KO lower in all four GEE set-ups, p = 0.021 to 0.046. |
| fig2g-coat-state | not_reproduced | Behaviour 19: p = 0.39 (stored score) and 0.18 (sum of regions). |
| fig3a-wheel-running | reproduced | Behaviour 21: control minus KO is 1063 turns/h in the dark and 132 in the light. |
| fig3b-mounting | not_reproduced | Behaviour 23: 55.5 and 30 s, p = 0.17. |
| fig3b-social-sniffing | reproduced | Behaviour 25: p = 0.87. |
| fig3c-urine-sniffing | reproduced | Behaviour 27: interaction p = 0.0485, control p = 0.0026, KO p = 0.66. The interaction is borderline (B9). |
| fig3e-arena-latency | reproduced | Behaviour 29: t-test p = 0.018, rank-sum p = 0.064. The workbook labels its own test as Student's t (behaviour 7), which settles the reading. |
| fig3d-forage-near-walls | blocked (data_missing) | No tracking or distances. |
| fig3f-home-cage-latency | reproduced | Behaviour 31: p = 0.019 and 0.021, KO shorter. |
| edfig6-weight-loss-consumption | reproduced | Behaviour 33: all p ≥ 0.29. |
| fig4ab-cell-types | reproduced | Nuclei 7: every named type is present under all five seeds. |
| edfig7-excitatory-proportions | partially_reproduced | Nuclei 9: L4 p = 0.008 and L5/6 IT p = 1.4e-8 hold, L2/3 p = 0.11 does not. The result depends on the seed (B2). |
| fig4c-deg-layers-4-6 | reproduced | Nuclei 11: all four clusters are above the median under every seed. Gene count tracks nucleus count (rho = 0.89). |
| fig4d-layer4-go | reproduced | Nuclei 13: transmission and synapse organization terms pass under both backgrounds, adjusted p ≤ 0.035. |
| fig4ef-pv-output-shift | partially_reproduced | Nuclei 21: L4 is the largest increase in 4 of 5 seeds. L2/3 is positive in 4 of 5 and deep ET in 4 of 5, against the claim. |
| fig4ef-pv-input-decline | reproduced | Nuclei 23: 4 to 6 inputs decline and 1 to 3 rise in every seed. |
| fig5a-perineuronal-oligodendrocytes | reproduced | Nuclei 15: 1.37% to 0.98%, p = 0.0085. Lineage clusters p ≥ 0.12 in every seed. |
| edfig8-perineuronal-genes | partially_reproduced | Nuclei 17: 4 of 6 genes at Bonferroni p < 0.05 with the main seed, 5 of 6 with the others. All 6 pass with Benjamini-Hochberg. |
| fig5b-pv-opc-decoupling | reproduced | Nuclei 25: both directions are negative in all seeds. |
| fig5de-incoming-more-altered | reproduced | Nuclei 27: 158 in and 130 out. The order holds at every threshold and seed. |
| fig5d-pv-to-opc-pairs | reproduced | Nuclei 29: +0.141 and -0.168. |
| fig5e-nrg1-erbb4 | not_reproduced | Nuclei 31: +0.046 in every seed. This contradicts the Results text and agrees with Figure 5e. |
| fig5e-glia-to-pv-pairs | partially_reproduced | Nuclei 33: parts 1, 3 and 4 hold. Part 2 (PTPRM from perineuronal cells) is 0. |
| fig6e-wfa-density | reproduced | Behaviour 49: section pairs p = 0.0459, matching the paper's 0.046. Animal pairs p = 0.095. |
| fig6f-enwrapped-fraction | reproduced | Behaviour 51: section pairs p = 0.2767, matching the paper. Animal pairs p = 0.72. |

**Blocked claims, checked at the source**
- **Figshare 31245388 v2:** it holds 54 files, all `imec0`. The authors' scripts for them are set to `Location = {'V1'}`. No file or field names S1, air puffs or ALM.
- **Figshare 33752629:** I read the workbook's sheet index and header strings by range request. The electrophysiology sheets only hold a link. There is no sheet for Extended Data Figure 5, and no text naming S1, ALM, bulk RNA-seq or tracking.
- **GEO:** GSE312941 is single-nucleus RNA-seq. The authors' other series, GSE341363, is scATAC-seq. I found no bulk RNA-seq.
- No part of the eight claims can be tested from these sources.

**B. Problems**

1. [affects a conclusion] Ephys 25, `first_crossing_width`. The port of `fwhm.m` is faithful, but the function starts at the first half-maximum crossing in the window. On a synthetic trace with an 18.8 ms peak and a smaller early bump, it returns 72.7 ms, while `half_width` returns 18.8 ms. With the same bins and units, the width around the peak is smaller in KO (9.2 against 11.6 ms, p = 3.6e-6). The notebook shows both, but a "reproduced" outcome would rest on this artefact.
2. [affects a conclusion] Nuclei 5 and 9, `name_cluster`. The naming cutoffs are the author's own, with no passage cited for the values and no sensitivity run. They set the size of "L2/3 IT": 11.8% of control nuclei with the main seed, against about 4% in Extended Data Figure 7. "L5a IT" is 6%, against about 15%. Seeds +2000 and +4000 come closer to the paper's L2/3 share. At +2000 all three differences are significant (reproduced), and at +4000 only one is. The L2/3 sign in fig4ef-pv-output-shift also changes with the seed.
3. [affects a conclusion] Ephys 15, 17 and 19. The code rules include units below cortex, and for fig1d also noise clusters (114 of 231 KO units). In cortex, fig1c single units and the closest Methods reading of fig1b are not significant. The conclusions should say that the result depends on the authors' all-depth selection. The fig1b medians (5.8 and 10.3 Hz) are far from the plotted 1.8 and 3.8 Hz, so the matching count of 37 does not show that these are the paper's cells.
4. [affects a conclusion] Ephys 35. The absent KO rebound rests on two KO recordings with no evoked trough. Without them KO has a rebound of 44.7 ± 11.1 uV, and five of seven KO recordings are positive. The formal outcome stands, but it needs this caveat.
5. [affects a conclusion] Ephys 39. The 2-point peak prominence is called "a standard choice" with no source. It decides whether the KO 56 Hz peak counts. If "a peak that KO lacks" means only the 67 Hz peak, the claim would be reproduced.
6. [does not affect a conclusion] Behaviour 15, 17, 37, 39, 41 and 49. Several tests treat repeated measures as independent, as the paper appears to. The paper's "n = 24 and 25 mice" for nests are tests from 15 and 10 mice, and its body weight p comes from weighings. At mouse or animal level, body weight, WFA density and the leptin t-test lose significance.
7. [does not affect a conclusion] Behaviour 44 and 45. The text says the claim holds if no labeling gives an effect, but three do for the first 20 sessions, the range closest to Extended Data Figure 2f. From the printed means they are controls {2661, 2662, 2729}, {2661, 2662, 2730} and {2688, 2728, 2731}. The third is unlikely, because 2688 has no ALM laser trials while all three controls did. The first two put controls below KO, opposite to the plotted curves. The genotype-by-session interaction was not tested.
8. [does not affect a conclusion] Behaviour 43. Extended Data Figure 2b to 2d plot six sessions, and the notebook analyses five days without saying so. The "Tag 1" trials (64) are left out. The p-values differ from the paper's (distance by session 7.5e-7 against 1.3e-22), so this is not the paper's exact test.
9. [does not affect a conclusion] Behaviour 27. The interaction p = 0.0485 uses a normal approximation. With t degrees of freedom it is 0.058 (28) or 0.069 (14). The paper's 0.048 fits the normal version.
10. [does not affect a conclusion] Ephys 26. The notebook says the AUC windows are unknown. The files do not state them, but the cited code does: `visRange = [0.015 0.035]`, with the comparison coded as 0 to 35 ms after onset (its comment says 100 ms). That is none of the criterion's windows. KO responses peak near 110 ms, so a short window could itself lower the KO share and AUC.
11. [does not affect a conclusion] Ephys 36. The deposited spectra use 1 s before and 1 s after onset (`pC_checkVisualGamma_SM.m`, `winSize`), and the criterion reads the full 5 s. The notebook does not state this departure.
12. [does not affect a conclusion] Ephys 33. LFP amplitudes are about five times those in Figure 1h (-345 against about -70 uV). The code supports the mV unit, so the mismatch is unexplained, and the notebook does not mention it. The code's CSD smoothing is 0.08 mm, not the 0.1 mm in the Methods.
13. [does not affect a conclusion] Helper `linde_ephys.py`. It lists the code's rules but omits that the current code tests with a mixed model by animal, not a rank-sum test. With two mice per genotype, unit-level p-values overstate the evidence.
14. [does not affect a conclusion] Ephys 15. `pulse.delays` is, in the cited code, the median spike time from -5 to +5 ms around the pulse, so "delay < 2 ms" is not a response latency.
15. [does not affect a conclusion] Behaviour 7 and 23. The workbook prints p = 0.0188 under "sniffing" and 0.4415 under "mounting", the reverse of the paper. Neither follows from the deposited values. If the two columns were swapped, both outcomes would stay the same.
16. [does not affect a conclusion] Behaviour 41. The deposit has 3 control and 4 KO animals, and the legend says 4 and 3. The notebook does not note the reversal.
17. [does not affect a conclusion] Behaviour 21. The dark phase is chosen as the window where controls run most, which favours the claim. The 1742 against 301 turns/h contrast makes a wrong phase unlikely.

I found no place where the claims file misreads the paper. The mismatch it leaves open (293 and 74 against 31% and 22%) has a likely answer in ephys 27: the shares are of single plus multi units under 1.5 mm (272/871 and 74/340), a different set from Figure 1c.

On synthetic data, `repeated_anova` matched independent calculations, `half_width` recovered a known width, and the CellChat port agreed with the 1.6.1 source on reading.

**C. What I could not check**

- **Column labels in the workbook.** `Workbook.table` replaces the original headers with typed names. Printing the original header rows would settle this.
- **Water maze sessions.** Results with the "Tag 1" trials as session 1 would allow a comparison with the paper's six sessions.
- **Task genotypes.** They are in none of the deposits I checked. Printing the p-value and direction for each labeling, plus the interaction, would show how far the claim depends on them.
- **CSD sign and maps.** The notebook has no figures. The control CSD and LFP maps, and the mean LFP traces by genotype, would let me confirm the sink sign and judge the two KO recordings without a trough.
- **Spectra.** A plot of the mean spectra with SEM would show whether the KO 56 Hz peak is real.
- **Cluster naming.** Results under shifted cutoffs, or marker values for all five seeds, would show how stable L2/3 IT and L5a IT are.
- **CellChat numbers.** I compared the code with the source but not with R output. One pair table from the R package on the same labels would confirm the port.
- **PTPRM from perineuronal cells.** Its probability and permutation p in each genotype would show whether the zero comes from the significance filter.
