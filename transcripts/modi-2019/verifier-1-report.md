**Verifier report, round 1: Modi et al. 2019 (doi:10.3389/fpsyt.2019.00513) on EBRAINS BY0J-9P9 v1 and 9WBS-PK4 v1**

The claims file has 31 claims. The notebook tests 9; 22 are blocked: 5 on Figure 1, 4 on Figure 5, and 13 with no public data.

### A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig2d-ca2-sta-reduced | partially_reproduced | Cell 20: KO values are less negative (by median) with p = 0.042 under reading (a) with n = files, and p = 0.017 to 0.027 in every reading once the 4 pA files are dropped. On the mV files the control mean is −0.047 to −0.052, outside −0.034 ± 0.001. The KO mean, about −0.011, is within −0.006 ± 0.006. The test holds and the control mean does not. |
| fig2e-ca3-sta-no-difference | reproduced | Cell 23: every reading has p ≥ 0.12. Reading (b) with n = files gives the paper's n of 14 and 8. The KO mean (−0.008 mV) is not near 0.02 ± 0.007, but the criterion only asks for it to be reported. |
| fig3b-ca2-gamma-power-reduced | not_reproduced | Cell 25: no reading has both bands lower at p < 0.05. Under (a) and (b), low gamma is higher in KO (p = 0.16). The smallest p for high gamma is 0.065, under (c) and (d). The plain EMD variant and the seed, 100-realization and EEMD checks agree (cell 26). |
| fig3b-ca2-theta-power-no-difference | reproduced | Cell 29: the smallest p over all readings and both units of n is 0.0995. Under (a), (b) and (d) the KO mean is higher than control, the opposite direction to the paper's printed means. |
| fig3d-ca3-power-reduced | partially_reproduced | Cell 31: high gamma is lower in KO under every reading (p = 0.007 to 0.031, and stable across seeds). Low gamma is also lower only under (c) and (d) per animal. Theta never differs. Every mean is far outside tolerance (reading (a): control theta 0.023 against 0.057). |
| figs3-high-gamma-occurrence-increased | not_reproduced | Cell 33: no reading in either region shows an increase (all p ≥ 0.12). Values are about 7 Hz against the paper's 22 to 25 Hz. |
| figs3-theta-low-gamma-occurrence-unchanged | not_reproduced | Cell 35: low gamma occurrence is higher in KO with p = 0.016 to 0.046 under (a) and (b) in both CA2 and CA3, with n = files. The Figure S3 legend's n (17/14, 15/11) are the file counts. Averaging per animal removes significance (p = 0.053 to 0.058), which is a secondary reading. |
| fig4a-ca2-power-before-spikes-reduced | partially_reproduced | Cell 37: at most 2 of 3 bands are lower in any reading (theta and high gamma under (ii)). Low gamma is higher in KO under every reading. All means are outside tolerance. |
| fig4b-ca3-power-before-spikes-reduced | partially_reproduced | Cell 40: under neg and abs spikes with normalization (i), all three bands are lower at p < 0.05. Under the last-bin reading (b), the medians agree with the means. All means are far outside tolerance (control theta about 0.017 against 0.05 ± 0.005). |
| fig1b-control-sociability, fig1b-ko-no-sociability, fig1b-ko-less-mouse-exploration, fig1d-control-social-novelty, fig1d-ko-no-social-novelty | blocked (data_unreadable) | I listed the archive myself: 9WBS-PK4 holds 54 ANY-maze .szv videos, the descriptor and the licence. It has no scores or tracks. |
| fig5c-ca2-firing-increased, fig5b-ca2-half-width-similar, fig5-ca2-intraburst-frequency-unchanged, fig5f-ca3-firing-unchanged | blocked (data_missing) | The BY0J-9P9 descriptor, which I read, says folders 1 and 2 were published in "{Figure 2,3 and 4}" and describes only LFP files. The CA2 file counts (17/14) equal the paper's LFP n. |
| figs2-open-field-locomotion, figs2-open-field-no-anxiety, fig6b-sepsc-frequency-increased, fig6c-sepsc-amplitude-unchanged, fig6e-sipsc-frequency-decreased, fig6f-sipsc-amplitude-unchanged, eipsc-kinetics-unchanged, fig7b-cck-component-reduced, fig7d-pv-component-unchanged, figs4-short-term-depression-unchanged, fig8c-cck-puncta-trend, fig8f-pv-puncta-unchanged, figs1-no-nlg3-protein | blocked (data_missing) | Neither dataset's file list holds open-field, slice, immunohistochemistry or blot data. The claims file gives these claims no dataset. |

No claim is a decoding result, so there is no chance level to compare.

### B. Problems

1. [affects a conclusion] `nlg3.decimate`, `band_signals` and `BAND_FS`: CEEMDAN runs on the signal decimated to 1 kHz, in 5 s segments, with 20 realizations. The Methods and the descriptor decompose the raw 10 kHz LFP.
   - The helper labels the decimation "[standard] … cannot change a result". That is not shown, and is probably false. The dyadic IMF ladder depends on the sampling rate: cell 27 shows exactly one IMF per band per segment, and two IMFs between 120 and 400 Hz.
   - The checks in cells 26, 29 and 31 cover seed, realization count and EEMD on 10 s. They never cover the 10 kHz rate or whole-file decomposition.
   - Fig3b, fig3d, both figs3 claims and both fig4 claims rest on this choice. The band-occurrence magnitudes (7 Hz against 22 Hz) in particular could depend on which IMF falls in the band.
2. [does not affect a conclusion] `compare` (cell 18): `ko_lower` uses means while the test is a rank test. For pooled spikes the two disagree.
   - Fig4b, neg/abs (i)(a): theta and low gamma have a lower KO mean but a higher KO median, so a significant p there may point the other way.
   - The fig2d all-file rows show `ko_lower=True` only because of the control pA outlier (+17.7).
   - Outcomes stand because the last-bin readings and the mV-only rows are consistent.
3. [does not affect a conclusion] Cells 20, 25 and 29: the 4 files stored in pA enter the unnormalized reading (c) and the all-file STA means. The resulting means (control 626 "mV2", STA 1.56 "mV") are meaningless. A mV-only variant was run for the STA but not for power reading (c). With one pA file per genotype in each region, the rank tests are unlikely to cross 0.05, but no output confirms this.
4. [does not affect a conclusion] `prespike_tests` (cell 37): pre-spike power is computed only under normalization (a) (and (b), which is (a) scaled). The criterion asks for the reading fig3b matches, and none matched, so (c) should also have been run. Means are outside tolerance anyway, so the fig4 outcomes cannot rise above partial.
5. [does not affect a conclusion] Cell 37: spike counts do not match the paper under any polarity.
   - CA2, paper 15,535 / 26,092; detected 10.6k–24.0k / 24.2k–49.1k.
   - CA3, paper 34,804 / 10,875; detected 19.2k–41.6k / 11.9k–32.1k.
   - The paper's spike selection (sorting, clusters kept, trace segments discarded per the descriptor's Technical Validation) is unknown. The notebook prints this but does not discuss it.
6. [does not affect a conclusion] `ephys_files`: the animal key is the date code. Control date 19211 has 4 CA2 and 4 CA3 files with "track 2" notes (cell 7) and is treated as one animal. The per-animal n are therefore approximate, which matters only for the secondary reading.
7. [does not affect a conclusion] `FILTER_ORDER = 3` is tagged [criterion], but the criterion fixes no order, so it is the author's choice. `within()` is defined in cell 18 and never used, so no tolerance verdict is computed. I judged tolerance by hand from the printed means.
8. [does not affect a conclusion] `wave_clus_spikes` omits wave_clus's artifact-rejection ceiling (stdmax). The effect on counts is likely small.

I found no train/test leakage; there is no model fitting. On synthetic inputs, `threshold_events` (pos, neg, abs and dead time), `sta` (window alignment, post and pre means), `relative_power`, `occurrence`, the `prespike_power` bin indexing and `mean_inst_freq` (40 Hz sine gives 40.0 Hz) all behaved correctly. I found no place where the claims file misreads the paper.

### C. What I could not check, and what output would have let me

- **Effect of decimation and segmenting on band results:** CA2/CA3 band power and occurrence from 10 kHz whole-file CEEMDAN (or 10 kHz on 5 s segments) for at least the first 10 s of each file, next to the 1 kHz result.
- **Reading (c) without the pA files:** a reading-(c) power table with the 4 pA files dropped (cells 25 and 31).
- **Direction of the rank tests:** a direction based on ranks (U/(n1·n2) or the median shift) in `compare`, especially for cells 37 and 40.
- **Fig4 under reading (c):** pre-spike power under normalization (c) in mV².
- **Mean IMF frequency per band:** the mean IMF frequency assigned to each band per file, to see whether the high-gamma IMF sits near the bottom of 56–120 Hz.
- **Figure 1 videos:** whether ANY-maze's own software can export .szv to an open format. If it can, compartment time (reading (a)) could be tracked from video. I could not confirm this, and the notebook does not discuss it.
- **Behaviour descriptor quote:** I could not extract the text of the behaviour descriptor PDF here, so the notebook's quote about manual scoring is unverified. I did confirm the ephys descriptor's statements.
