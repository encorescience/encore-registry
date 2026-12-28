**A. Outcomes (34 claims, from the claims file; the notebook treats none as blocked)**

| claim | outcome | reason |
|---|---|---|
| fig2-ki67-reduced | reproduced | Cell 26: WT 3577.2, KO 165.6, both inside tolerance; p = 1.3e-9. The counts come only from the authors' `All_Data.xlsx`, so this checks their table, not raw histology. |
| mwm-day1-similar | reproduced | Cell 28: route efficiency WT 10.52, KO 12.90 (both inside tolerance), p = 0.193. Strategy WT 0.067 (fits the 0.07 reading), KO 0.133, p = 0.383. |
| mwm-learning-within-group | partially_reproduced | Cell 30: KO route efficiency p = 0.014, strategy WT 0.037, KO 0.019. WT route efficiency fails at p = 0.054 after Greenhouse-Geisser. The criterion has no outcome for this case, so I chose partial. With the table's route efficiency, WT gives 0.043 and all four hold. |
| fig3a-route-efficiency-days2-3 | not_reproduced | Cell 32: differences of 6.25 and 8.40 points are inside tolerance, but per-mouse p = 0.092 and 0.216. Treating trials as units gives 0.044 and 0.031, matching the paper's 0.045 and 0.033. |
| fig3d-strategy-ranking-days2-3 | not_reproduced | Cell 34: WT is higher, but day 3 per-mouse p = 0.205. Trial-level p values are exactly the paper's: 0.333, 0.055, 0.011. |
| fig3c-fewer-hippocampal-strategies | reproduced | Cell 36: focal or direct swimming in WT 10.0% of trials, KO 2.8%; direct swimming WT 3.3%, KO 0%. Points come from the table, and the seven classes cannot be shown. |
| suppfig1a-latency | reproduced | Cell 38: both ANOVAs p < 0.001 with latency falling. Day 1 vs 2 Bonferroni p is 0.012 in WT and 0.110 in KO. |
| suppfig1b-target-quadrant | not_reproduced | Cell 40: day 2 p = 0.086 under reading (a) and 0.058 under (b). Day 3 is significant only unadjusted. |
| suppfig1c-swim-speed | reproduced | Cell 42: WT faster on all three days by 2.2 to 2.9 cm/s, p = 0.0015 to 0.0099. |
| fig4ab-baseline-tst-nrem | reproduced | Cell 44: TST 10.77% shorter (p = 0.019), NREM 12.17% less (p = 0.021). |
| fig4cd-baseline-rem-ratio-similar | reproduced | Cell 46: REM p = 0.434, ratio p = 0.275. |
| fig4e-baseline-arousal-index | not_reproduced | Cell 48: under the claims reading KO is 7.7% higher, p = 0.24. The table's index gives 30.7%, p = 0.0012, but cell 8 shows it cannot be derived from the scoring files. |
| fig4a-learning-tst | reproduced | Cell 50: KO p = 0.034 (increase), WT p = 0.084, learning group test p = 0.055. |
| fig4b-learning-nrem | reproduced | Cell 52: KO p = 0.018, WT p = 0.025, both increases. |
| fig4c-learning-rem | reproduced | Cell 54: WT p = 0.005 (decrease), KO p = 0.34. |
| fig4d-learning-nrem-rem-ratio | reproduced | Cell 56, reading (a): KO p = 0.010, WT p = 0.0004, group test p = 0.0077. |
| arousal-index-learning | not_reproduced | Cell 58: under the claims reading the learning difference is 9.7%, p = 0.22 or 0.60. The table gives 19.4%, p = 0.039. |
| fig5ab-baseline-so-spindle-count | not_reproduced | Cell 60: under every Methods reading SO p ≥ 0.11 and spindle p ≥ 0.18. The code variant reaches p < 0.05 for spindles only (SO p ≥ 0.10). |
| fig5c-baseline-density-similar | reproduced | Cell 62: no density differs under any reading; the smallest p is 0.060. |
| fig5d-baseline-pac-reduced | reproduced | Cell 64: EEG2 length-weighted MI is lower in KO, p = 0.0011. This reading matches the table's MI (cell 22, r = 1.000). EEG1 readings are not significant. |
| fig5a-learning-so | reproduced | Cell 66: holds only with thresholds pooled over the animal's recordings. EEG1, EEG2 and mean: KO count p = 0.049, 0.043, 0.017; KO density p ≥ 0.31; WT count p ≥ 0.56. With per-recording thresholds the WT count also rises (p ≈ 0.02), so the claim fails there. |
| fig5b-learning-spindle-count | partially_reproduced | Cell 68, EEG2 or mean with per-recording thresholds: WT and KO increase (p ≤ 0.014), but the learning group test fails (p ≥ 0.42). The code variant passes all three. |
| fig5c-learning-spindle-density | not_reproduced | Cell 70: the learning group test is p ≥ 0.38 under every Methods reading, so the claim does not reach partial either. The EEG2 code variant passes all three parts. |
| fig5d-learning-pac-unchanged | reproduced | Cell 72: under EEG2 weighted (the reading that reproduces the baseline claim and the table), WT p = 0.092 and KO p = 0.45. EEG1 pooled and EEG1 weighted show a KO change (p = 0.019 and 0.039). |
| fig5e-spindles-arousal-correlation | not_reproduced | Cell 76: with recomputed values r runs from -0.41 to +0.24, all p > 0.07. Spindles and arousal both from the table give r = -0.614, p = 0.004. |
| fig5f-arousal-nrem-correlation | not_reproduced | Cell 78: r = -0.13 to -0.22, p > 0.34. The table's arousal during learning gives r = -0.574. |
| fig5g-arousal-ratio-correlation | not_reproduced | Cell 80: the best r is -0.605, outside -0.722 ± 0.072, although p < 0.05. |
| fig6b-ki67-nrem-rem-ratio | reproduced | Cell 82: reading (b) r = 0.837, p = 0.0025. Reading (a) r = 0.771 is also inside tolerance. |
| fig6a-ki67-nrem-rem-fraction | reproduced | Cell 84: as a fraction of TST, NREM r = +0.818 and REM r = -0.818, p = 0.004. |
| fig7a-nrem-route-efficiency | reproduced | Cell 86: WT r = 0.941, p < 0.001; KO r = -0.043, p = 0.91. |
| nrem-search-strategy-correlation | reproduced | Cell 88: days 2 and 3, WT r = 0.686, p = 0.029. Strategy comes from the table. |
| fig7b-spindles-route-efficiency | not_reproduced | Cell 90: the best Methods reading gives WT r = 0.746, outside 0.876 ± 0.088. The code variant gives 0.89 to 0.92 with KO not significant. |
| no-other-sleep-mwm-correlations | not_reproduced | Cell 92: under every EEG reading, two scoring-only pairs reach p < 0.05: WT TST vs route efficiency (r = 0.90) and KO arousal vs route efficiency (p = 0.011). |
| suppfig2-daily-sleep | reproduced | Cell 94: WT ratio day 1 vs baseline p = 0.0038 (×6). EEG2 spindle density, per-recording thresholds: day 1 p = 0.32 (×6), day 2 p = 0.041 (×6). Spindle-count readings fail. |

Totals: 20 reproduced, 2 partially reproduced, 12 not reproduced, 0 blocked.

**B. Problems**

1. [affects a conclusion] Water maze test unit (claims file and cells 28–40). The criterion follows the paper's stated n = 10 and uses per-mouse day means. The trial-level variant, however, gives the paper's exact p values: 0.333, 0.055, 0.011, 0.044/0.045 and 0.031/0.033. The paper evidently tested trials (n = 60 per group). This decides fig3a, fig3d and suppfig1b, and probably mwm-learning (paper p < 0.001). The claims file did not offer it as a reading. I am reporting this, not correcting it.
2. [affects a conclusion] Spindle detection (claims file, `spindle_envelope`). The criterion follows the Methods (200 ms smoothing, fourth-order filter) and treats the code as a variant. Cell 22 shows the code variant on EEG2 matches the table's spindle counts (r = 0.999, median ratio 1.01) and densities (r = 0.986). The Methods version gives 17–30% of the table's counts. Under the code variant, fig5b, fig5c-learning and fig7b would be reproduced.
3. [affects a conclusion] SO detection matches neither reading (`so_candidates`, `so_select`, cell 22). Methods-reading counts are about 0.33 of the table's and the code variant about 0.75, with r ≤ 0.74. The notebook does not explain the gap or show its thresholds. It also omits the fixed −80 µV / 120 µV threshold variant that the claims file lists for fig5ab. fig5ab and fig5a rest on detections that the authors' numbers do not support.
4. [affects a conclusion] Arousal index (`macro`, cells 8, 48, 58). Under the claims reading the index is about 2× the table's (r = 0.79), and the bout-length variants also fail to reproduce the table. Four claims (fig4e, arousal-index-learning, fig5f, fig5g) fail, and fig5e partly, on a definition the paper never gives. The table reproduces all of them. I would also accept blocked (methods_underspecified) for these; under the criterion they are not_reproduced.
5. [affects a conclusion] Route efficiency (`track_measures`, cell 10). It takes the first tracked point as the drop position, and recomputed values run 0.71 points below the table on average (largest difference 7.95). For mwm-learning, WT p is 0.054 recomputed against 0.043 from the table. The notebook never tries the nominal drop coordinates.
6. [does not affect a conclusion] Strategy points (fig3c, fig3d, mwm-*, nrem-search-strategy) and Ki67 counts are taken from the table, not recomputed, and the notebook says so. The deposited strategy script could have been run with the platform set to N, as the commented line in cell 12 shows. Without that, the seven-class shares the fig3c criterion asks for are missing.
7. [does not affect a conclusion] Readings are chosen differently from claim to claim. fig5a passes only with animal-pooled thresholds, fig5d-baseline and suppfig2 only with EEG2 per-recording thresholds, and those readings fail fig5ab. "Under one reading" permits this, but the reproduced outcomes for fig5a, suppfig2 and fig5d-learning are fragile.
8. [does not affect a conclusion] The helpers pass synthetic tests I ran: `spindle_count` (duration limits and stretch breaks), `so_select` (selects 0.35 × 0.45 of candidates), `so_candidates` (1 Hz sine; invalid samples excluded) and the MI port (coupled 0.071, uncoupled about 0).
9. [does not affect a conclusion] `epoch_samples` turns ambiguous autumn daylight-saving times into NaT, which becomes a large negative integer and is silently dropped. No recording is shown to cross that change, so the effect cannot be confirmed either way.

**C. Could not check**

- Which recording has delta contrast 0.08 (cell 19 minimum), and whether gk-3977's baseline (the 3604 s daylight-saving gap) is aligned with its EEG. A per-recording listing of `delta0`/`emg0`, sorted, would show this.
- Why SO counts differ from the table. Per-recording thresholds (`tn`, `tp`) beside the −80/120 µV values, and counts under the fixed thresholds, would settle it.
- The drop-position effect on route efficiency. The route efficiency ANOVA rerun with the nominal drop coordinates, plus the trials that differ from the table by more than 2 points, would settle it.
- The phac port's padding (`padtype="constant"`). It is supported by r = 1.000 against the table, but I did not compare it with the repository source.
- I did not query the EBRAINS API. No claim is blocked, and cell 2 lists the 630 files, `All_Data.xlsx` (with the Ki67 sheet) and the 80 EDF and scoring files.
