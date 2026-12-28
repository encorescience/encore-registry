**A. Outcomes** (17 claims in the claims file, all run by the notebook)

| Claim | Outcome | Reason |
|---|---|---|
| behavior-accuracy-by-set-size | reproduced | Cell 17, reading (a): 97.8 / 97.9 / 84.3 / 72.6 %, overall 88.2 %. The order holds, F(3,45) = 89.78 (paper 89.79) and p = .0002 at all 5 seeds. |
| behavior-capacity | reproduced | Cell 19, reading (a): median KP 3.23, range 2.25–5.00. Median KC (max) 3.00, range 2.11–4.50. Both ranges fall inside the reported ranges widened by 10 %. |
| table1-capacity-and-neurons | reproduced | Cell 21: all 13 neuron counts and all 13 Kmax values equal Table 1 exactly, including the per-session values. |
| behavior-rt-set-size | partially_reproduced | Cell 23: 2678 correct trials (exact). Median-RT ANOVA gives F = 48.47 (exact), p = .0002, and RT rises with set size. But the slope under readings (i)–(iii) is 68.8–76.2 ms/item, outside 106–130, so the full criterion fails. (Problem 1 explains the 118.) |
| neurons-recorded | partially_reproduced | Cell 25: 809 neurons, 50.6 ± 25.4 per session, range 11–96, all within tolerance. Region counts are out under both readings: (a) Hipp 362 and Ent 168; (b) Hipp 364 and Amg 226. |
| spike-sorting-quality | not_reproduced | Cell 27: ISI 0.79 ± 1.77 %; the SD is outside 1.39–1.69. 62.5 % of neurons are below 0.5 %. SNR is 5.93 ± 2.31 against 3.81 ± 0.82. The "ISI values only" partial condition also fails because of the SD. |
| firing-rates-by-period | reproduced | Cell 29: under both trial readings all five medians are within tolerance (for example correct trials: 1.08, 1.11, 1.09, 1.09, 1.03), and every quartile is within 10 %. |
| fig2c-maintenance-neurons | partially_reproduced | Cell 31: total 94 (paired) against the paper's 92, and every region's count has p = .002. Per-region counts are outside tolerance under every reading (by name 47/27/20; by atlas 46/20/15; unpaired by atlas 45/18/14). |
| fig2d-workload-modulated-maintenance-neurons | not_reproduced | Cell 33: Hipp+ 2, Ent+ 1, Hipp− 2 (paper 10/5/6). None is significant (p ≥ .26) under either reading or any seed. |
| maintenance-neurons-correct-vs-incorrect | not_reproduced | Cell 35: 48 against 12; the difference has p = .21–.50 (the null median difference is 32). Subsampled reading: 12.5 against 12. Both counts are out of tolerance. |
| fig3b-test-neurons | partially_reproduced | Cell 37: reading (b), paired, gives total 44 (within 41.4–50.6), significant in every region. Region counts are never all within tolerance (by name 20/20/4; by atlas 17/12/10). Reading (a), the Methods reading, gives 88. |
| fig4a-dpca-separates-set-sizes | not_reproduced | Cells 39–40: 33.1 % and 82.1 % are within tolerance, but set-size variance is at chance (dPCs 2–4 p = .28; set-size components 20.1 % against a null median of 20.0 %, p = .41). In this fit dPCs 2–4 are time components (margins "TTTTS…"). |
| fig4b-speed-lowest-in-maintenance | reproduced | Cell 42, readings (a) and (b) with edge correction: maintenance speed is below encoding and below test (p = .001). Encoding is highest by median (18.2 against 15.7). This depends on the edge correction (problem 5). |
| fig4c-distance-largest-in-maintenance | partially_reproduced | Cell 45: maintenance is larger than encoding (p ≤ .003 at all seeds). It is not the largest period: fixation is 5.78 against 5.39 (maintenance largest in 21 % of runs). Only the uncorrected-edge variant meets the full criterion. |
| fig4d-decode-workload-all | not_reproduced | Cells 47–48: median 44.2 %, p = .85. Every reading combination gives 44–49 %. Leave-one-participant-out IQR is 44.2–45.0 %. Chance (null median 50 %) matches the paper's chance level. |
| fig4d-decode-workload-regions | not_reproduced | Cell 50: Hipp 48.3 %, Ent 45.4 %, Amg 46.7 % (by name), all p > .64; the atlas reading gives the same. Only the amygdala non-significance matches, so the partial condition (two of three regions) fails. |
| decode-performance-not-significant | reproduced | Cell 52: no group reaches p < .0125 (p = .56–.71). Accuracies are 46–50 %. Caveat: this decoder detects nothing anywhere (problem 7). |

**B. Problems**

1. [affects a conclusion] `behavior-rt-set-size`, claims file and cell 23. The paper's "118 ms/item" fits a line of the mean-over-sessions median RTs on the set-size *step* (1, 2, 3, 4), not on the number of items. From the printed means (−116, −25, 105, 234 ms), the slope is 590 / 5 = 118.0. The claims file lists no such reading, so the claim lands partial instead of reproduced. This is a claims-file misreading; I have reported it, not corrected it.
2. [affects a conclusion] Region assignment (`region_by_name`, `region_by_atlas`, cell 15). Neither reading gives 454 / 209 / 146, and every per-region count (fig2c, fig3b, fig4d) inherits the mismatch. An untested mixed reading looks promising: by name, but with participant 8's A-named units (the atlas places none of them in amygdala) counted as hippocampus. That gives 439 / 217 / 151, all within tolerance (computed from the cell 25 crosstab).
3. [affects a conclusion] Cell 3 (Data check) and cell 13. Set size leaves almost no trace in the neural data: per-unit workload effects sit at or below the 5 % chance rate in every period, including encoding (3.3 %). The dPCA set-size variance equals its shuffled null, and decoding is at chance. At the same time, 45.6 % of response timestamps fall before test onset (cell 7). These suggest a possible trial or timing problem in the DANDI conversion, which the notebook does not rule out. Its clock check only shows that spikes are roughly aligned with events, and its label-shift check covers only ±2 trials. The behavioural columns are internally consistent: accuracy, RT F and Kmax all match exactly.
4. [affects a conclusion] `spike-sorting-quality`, cell 27. SNR reading (a) divides by the spread of spikes around their mean (`waveform_sd`), not by the noise SD the paper describes, so 5.93 is not the paper's quantity. Reading (b) is not available in the files. The SNR half of the claim is effectively blocked (metadata_insufficient), not refuted.
5. [affects a conclusion] `smoothed_rates(edge_correct=True)`, cells 39, 42 and 45. Dividing by the kernel mass inside the trial is an assumption of the notebook's author, and the fig4b/fig4c period rankings flip with it. Under truncation, fixation becomes the fastest period; under correction, fixation becomes the most distant. Neither treatment is neutral at the 0 s and 4.6 s edges. Also, the 167 ms kernel reading was never run for fig4b/fig4c.
6. [does not affect a conclusion] `make_splits(mode="own")`, cell 48. Reading (d) still resamples to 60 trials per label (3 per split), so it is not "the session's own trial count". The paper's 145–169 training trials equal 95 % of each session's 153–178 correct trials (cell 3), so the paper probably used all correct trials, unbalanced. Every variant here, including per-session decoding, stays at 44–55 %, so this cannot reach 87.5 %.
7. [does not affect a conclusion] `main_decode`, cells 47 and 50. The median over 500 real-label runs is compared with a null of single shuffled runs, which makes the null too wide (conservative). The observed values are below 50 %, so the outcome does not change. The same lack of power makes the absence result in decode-performance-not-significant weak evidence.
8. [does not affect a conclusion] Cell 40. The fig4a permutation test on "dPCs 2–4" tests time components, because the main fit orders T components first. The set-size-components test in the same cell is the meaningful one, and it is also non-significant.
9. [does not affect a conclusion] Cell 52. Only 13 splits are used instead of 20 (stated as a deviation). Cell 47 uses 60 trials per label rather than the 65 available.
10. [does not affect a conclusion] Helpers tested on synthetic data:
    - `perm_ttest_paired` and `perm_ttest_unpaired` agree with scipy's t and p.
    - `rm_anova_F` equals statsmodels' AnovaRM.
    - `decode_run` gives 100 % on signal and about 50 % on noise.
    - With fixed labels on noise data, the median accuracy over runs wanders between 48 % and 54 %, so a below-50 % median alone is not a bug.

**C. Not checked**

- **Trial alignment of the DANDI files.** I could not check whether trial-table rows match the spike data and the GIN originals. These outputs would settle it:
  - a population PSTH at 10 ms resolution around memory-array onset (expected latency about 300 ms in the MTL);
  - per-unit set-size effects on encoding-period counts with labels circularly shifted by many offsets;
  - a per-trial comparison of set size and spike counts against the GIN NIX files.
- **Origin of the RT offset.** I could not tell whether the response-timestamp offset is constant per session. The exact F = 48.47 suggests it is. A histogram of (response timestamp − probe start) per session, compared with the GIN behavioural data, would settle it.
- **Region mapping.** I could not check the per-shaft microwire locations behind the region mapping. A per-session table of shaft label × atlas label × unit count, with the MNI tip coordinates, would let the mixed reading in problem 2 be tested.
- **ISI over the whole recording (reading i) and the sorter noise level (SNR reading b).** Neither is in the files: spikes are stored only inside trials. The API metadata (variableMeasured: Units, LFP, ElectricalSeries) does not change this. The large files hold LFP, so the raw-signal noise might be estimable from the ElectricalSeries, but that would need data the round does not allow downloading.
- **fig4b/fig4c with edge-free time ranges or the 167 ms kernel.** Speed and distance computed only on bins at least 3 SD from the trial edges would remove the dependence in problem 5.
