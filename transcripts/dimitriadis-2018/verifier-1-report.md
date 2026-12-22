## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig7a-survey-18-recordings | reproduced | 18 distinct files, 4 AP/ML pairs, 5 regions and both orientations (cells 3, 9). File names and coordinates match Supplementary Table 2, apart from an `_int16` suffix on four. Lengths run from 17.3 to 31.6 min against "30 minutes", which does not decide the outcome. |
| fig7a-13-fold-density | reproduced | The map holds 255 electrodes in 17 x 15, and the ratio is 12.75 (cell 11). |
| fig7b-adjacent-electrodes | reproduced | Under reading (a), every "good" unit in Co2, Co3, Co4, CR1 and St2 covers at least 3 electrodes; averages at random times never do (cell 15). Reading (b) cannot discriminate, because 93–100% of random-time averages pass it. |
| fig7b-example-peaks | partially_reproduced | At most 2 of 4 panels match under one reading and mirror image, and Cerebellum never matches (cell 17). This is weak evidence: randomly moved panels give at least 1 match in about 82% of draws and at least 2 in about 19%. |
| suppfig5-impedance | blocked (data_missing) | The hdr-1 listing holds only the 18 recordings, documents and checksums. The authors' script reads the impedances from a private drive path. |
| ultradense-noise-saline | blocked (data_missing) | No saline file is in hdr-1, spe-2, the Google Drive folder or EBRAINS. |
| noise-active-groups | reproduced | 10.15 and 12.01 uV against 10.2 and 12.0, in the right order (cell 21). This holds only in the authors' scale (B1). |
| noise-reference-type | reproduced | 11.65 and 12.54 uV against 11.7 and 12.5 (cell 23). Same scale caveat. |
| noise-saline-cmos-vs-passive | blocked (data_missing) | The Drive folder lists 13 in-brain recordings and documents, and no saline file. |
| noise-in-vivo-similar | reproduced | 11.65 and 10.40 uV, a difference of 1.24, below 6.7 (cell 25). Same scale caveat for the CMOS value. |
| fig1-spikes-three-regions | reproduced | There are 3, 3 and 9 separate sources in cortex, hippocampus and thalamus. Each has a spike-like mean waveform on 13–28 electrodes, with differing shapes (cell 29). |
| probe-recovery-four-of-five | blocked (data_missing) | No implantation or removal log appears in the EBRAINS listing. |
| table1-units-per-session | reproduced | All six totals are within 4% (cell 33). This checks the authors' deposited manual labels, not a new sort. |
| units-seven-regions | reproduced | Animal 2 has 1172 and 1147 units with all seven regions occupied (cell 38). It is marginal: zona incerta holds 3 units and 1 unit. I checked that these carry valid labels. |
| chronic-stability-10-days | reproduced | Ratios are 0.752 and 0.979 against 0.76 and 0.98 (cell 40). The comparison with other probes cannot be tested. |
| probe-reuse-same-quality | reproduced | Total ratios are 1.01, 1.65 and 1.32. Single-unit ratios are 0.73, 0.68 and 1.30, so not consistently lower (cell 42). |
| spike-rate-per-session | reproduced | 3.26 to 8.37 million per hour, inside 2.97 to 8.8 (cell 44). |
| spike-spread-40-electrodes | not_reproduced | With the code's 0.1 SD rule, 97–99% of spikes are on 40 or more electrodes, but medians are 102–115 and only 8–13% of spikes fall within 9–55. Against noise (Animal 3 only), at most 18% are on 40 or more. No reading satisfies both parts (cell 46). |
| fig4-poke-clusters | reproduced | Both one-sided readings give a significant cluster in all three animals in all five seeds (worst p = 0.044). The two-sided reading fails in Animal 3 for one seed (p = 0.067) (cell 48). |
| fig4-poke-time-and-regions | partially_reproduced | The time window holds in nearly every run. Most regions are never covered in Animal 1 (1–2 of 7), and in Animal 3 only in one two-sided seed (cell 50). |
| fig4-order-across-animals | not_reproduced | Orders by largest change differ in all animals (Kendall tau -0.60, 0.33, -0.73). By first significant point, pairs of animals share only 1–2 regions (cell 52). |
| fig5-density-16-fold-loss | reproduced | Sums give 6.88 and 19.05; mean factors give 7.10 and 20.40 (cell 54). Reading (c) fails in Animals 1 and 2 (5.79, 5.60), as the claims file predicts from Table 2. |
| table2-density-losses | reproduced | 12 of 12 shares are within 10% (cell 56). |
| fig6b-self-similar-regions | reproduced, weakly | At epsilon 0.025, full against sparse is 0.908/0.761, 0.866/0.723 and 0.983/0.977 (cell 62). Animal 3 differs by only 0.6 points, and its sparse map still shows structure. "Lost" is not supported there. |
| fig6c-six-of-72-clusters | reproduced, fragile | There are 73 clusters. Below 0.54, 6 are localised in the claim's own seed and with all points as reference, and all exceed 0.54 at Sparse 4 shanks. Three of five seeds give 5, outside tolerance, and cut-off 0.5 fails (cell 66). |
| suppfig4-cluster-spread | reproduced | Mean and median are lower for the full probe in all three animals at both epsilons (cell 64). |
| pca-variance-explained | partially_reproduced | The main (mean-rate) analysis gives 23.1% and 49.3%, outside tolerance for 13% and 33%. The direction holds in all animals. Only the code's fired-or-not variant matches (12.8% and 33.5%) (cell 58). Read on the two values alone, the criterion gives not_reproduced. |

## B. Problems

1. **[affects a conclusion]** Cells 21–27, `authors_processing`: the three CMOS noise matches depend on the workflow's factor of 1171.87.
   - At a gain of 1000 the values are 8.66, 10.25, 9.94 and 10.70 uV, all outside tolerance.
   - The notebook reports this, and using the workflow is right for reproducing the paper. The conclusions must say the match is to the paper's scale, and that the gain of 1000 is itself unverified for these files.
2. **[affects a conclusion]** Cell 58: the PCA match exists only for the variant. It must not be presented as the main result.
3. **[affects a conclusion]** Cell 66: the "6 clusters" result turns on one ratio printed as 0.540 at a 0.54 cut-off, and on the random reference draw.
4. **[affects a conclusion]** Cell 62: the DBSCAN share is close to saturation at 0.025 and mostly reflects one large cluster. It does not measure the "structure" the paper judged by eye. The t-SNE was not re-run, which the notebook states.
5. **[affects a conclusion]** Cells 13 and 17: only 5 of the 10 Co, CR and St recordings were sorted, for 180 s each. CR2, CR3, Co1, St1 and St3 were not searched, so a missing panel match, especially Cerebellum, is not evidence against the paper.
6. **[does not affect a conclusion]** Cell 50: regions and time share are computed for the "code" and "sum of t" variants but never printed. The code variant finds more clusters in Animals 2 and 3, so region coverage could be wider there.
7. **[does not affect a conclusion]** `spread_analysis`, noise reading.
   - It was run for Animal 3 only, without a stated reason. Animal 1's average-waveform file is served whole, but its header gives 838 units against 871 kept, so matching the units would need work.
   - The 12 uV threshold comes from a different, acute rat and is in the inflated scale of item 1, while the waveforms are scaled at a gain of 1000. The threshold is therefore about 17% too strict.
   - The 5–95% range used in cell 46 is looser than the criterion, and still nothing passes.
8. **[does not affect a conclusion]** `group_sizes`: the 50 um joining distance is the author's choice and appears only in the docstring. On simulated footprints with the real geometry, 25, 33 and 50 um gave nearly equal sizes.
9. **[does not affect a conclusion]** Cell 48: 88 pokes are used for Animal 1 against the paper's 83. The difference is printed but not explained.
10. **[does not affect a conclusion]** Cells 21–25: the RMS variant that convention M1 asks for is missing.
11. **[does not affect a conclusion]** Cell 15: Co4 units 10 and 19, drawn as two neurons, have almost identical images and few spikes (44 and 33), so they may be one split unit. Other Co units still meet the criterion.
12. **[does not affect a conclusion]** Cell 9: "channels 256; rate 20 kHz" is typed text, not read from the files. Cell 11 gives an extent of 89 x 101 um and does not comment on the paper's 100 x 102 um.
13. **[does not affect a conclusion]** Cell 0: the blocked claims rest on a table entry. No archive listing is printed.

**Helper tests.** On synthetic data, these behaved as intended:
- `cluster_test`: false-positive rate 0–3%, and a planted effect was found.
- `around`, `mean_distance`, `variance_explained`, `noise`, `footprint` and the Bonsai kernels.

There is no training or test split, so leakage does not arise.

**Claims file.** I found no misreading of the paper that changes an outcome. Its statement that the chronic data have no known deposit is superseded by EBRAINS 1YN8-1J4.

## C. What I could not check

- **Figure 7B sorting quality.** Spike counts, refractory violations and peak position for every good unit, plus sorts of the five remaining recordings, would allow it.
- **Kilosort4 as a stand-in for Kilosort 1 with manual curation.** A comparison on one recording with the authors' settings would help.
- **The `.nsk` channel order.** The notebook says it is confirmed by the LFP channel list, but no output shows this. A printed per-channel spectrum or LFP-channel comparison would.
- **Electrode lists and region limits in `cmos.py`.** The 212 and 1012 counts match. Printing the lists beside those in `Noise1344chs.py`, and the Figure 1 group limits, would settle the rest.
- **Region coverage under the code's cluster test.** Printing the `regions` and `in_window` columns for the variant rows in cell 50 would show it.
- **The authors' manual unit labels and the t-SNE embeddings.** Both are taken as deposited. A t-SNE re-run for one animal would test the second.
- **Figure panels in the paper.** I had no PDF renderer, so I relied on the claims file for the peak positions in Figure 7B and the medians in Supplementary Figure 4.
