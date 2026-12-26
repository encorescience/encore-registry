## A. Outcomes

The claims file has 50 claims. The notebook tests 28 and blocks 22, and the ids match in both.

"Rows" means the sample is the deposited array rows, whose identity the files do not give.

**Tested claims**

| Claim | My outcome | Reason |
|---|---|---|
| fig1f-hit-miss-false-alarm-rates | not_reproduced | Under the script's rates, hits change +7%, misses -19% and false alarms +25% (paper +27, -50, -16). No reading comes near, and false alarms move the wrong way (cell 18). |
| fig1f-dprime-improves | not_reproduced | d' falls in every row (change -0.64 to -0.03). It rises in 5 of 15 mice (cell 19). |
| text-criterion-decreases | partially_reproduced | The criterion falls in every reading, e.g. trial 1 v 5 over mice, p = 0.012 (code, half trial). No reading puts both means within tolerance (cell 20). |
| fig1gj-l4-lfp-response-increases | not_reproduced | Sign test p = 0.36 (peak) and 0.17 (mean) over sessions, 0.69 and 0.56 over blocks. No peak window of 49 gives p < 0.05. The 61% change of the average trace is also outside 72 ± 7.2 (cell 22). |
| fig2ab-pupil-area-stable | reproduced | Means 0.029 and 0.042, signed-rank p = 0.32. The paper's 0.10 matches the rank-sum p of 0.096 (cell 46). |
| fig2c-pupil-position-stable | reproduced | Means 1.585 and 0.142, change -1.44 degrees, p = 0.021 (cell 47). |
| fig3b-lfp-probe-response-inside-rf | not_reproduced | Rank-sum p = 0.129 (peak, +29%) and 0.255 (mean). This depends on the window: 12 of 49 peak windows satisfy both conditions (cell 25). |
| fig3b-lfp-probe-response-outside-rf | reproduced | p = 0.61 and 0.83, and none of 49 windows is below 0.05 (cell 26). This is weak support, since the same test also misses the inside effect. |
| fig4-arousal-does-not-explain-enhancement | partially_reproduced | The measures conflict. Mean: p = 0.39, with 20 and 52 below 82 uV, so both conditions hold. Peak: p = 0.032, with 224 and 317 above 205 uV, so neither holds (cell 44). |
| fig3c-fs-probe-response-inside-rf | reproduced (rows) | +1.26 (il v ie) and +0.93 (il v ol) from 0 to 0.15 s, both within 1.1 ± 0.4, p < 1e-16 (cell 30). |
| fig3d-rs-probe-response-inside-rf | reproduced (rows) | +0.22 and +0.21, p < 1e-19 (cell 31). |
| fig3cd-no-change-outside-rf | not_reproduced (rows) | FS p = 0.015 early and 1.4e-7 late. RS p = 0.17 early and 4.3e-7 late. Neither cell type is unchanged in both windows. The changes are small falls of 1 to 8% (cell 33). |
| fig3e-fs-early-and-late | reproduced (rows) | All four means are within tolerance, both p < 1e-16 (cell 35). |
| fig3f-rs-early-and-late | reproduced (rows) | All four means are within tolerance. Early outside is 1.858 against a limit of 1.86 (cell 36). |
| fig3ef-late-greater-than-early | reproduced (rows), fragile for RS | FS +0.48, p = 3e-16. RS +0.04, p = 2e-4, and its sign flips under the other bin alignment (B5). |
| text-fs-enhanced-more-than-rs | partially_reproduced | Early, against outside: FS 27.1% and RS 11.1%, both just outside tolerance. The order holds in every window (cell 40). |
| text-noise-correlations-reduced | reproduced (rows, zero lag) | 0.0212 and 0.0173, p = 0.005 (cell 49). |
| fig5a-noise-correlation-rs-rs | reproduced (rows, zero lag) | 0.0143 and 0.0137, p = 0.98 (cell 50). |
| fig5b-noise-correlation-fs-fs | reproduced (rows, zero lag) | 0.0292 and 0.0203, p = 0.23 (cell 51). |
| fig5c-noise-correlation-fs-rs | reproduced (rows, zero lag) | 0.0288 and 0.0219, p = 1.8e-4 (cell 52). |
| fig6b-l4-low-frequency-power | reproduced only if one-sided | MI -0.070 ± 0.056. Signed-rank p is 0.040 one-sided and 0.080 two-sided. Under the claims file's two-sided default it is not_reproduced (cell 57). |
| fig6b-l56-low-frequency-power | reproduced | MI -0.119 ± 0.049, two-sided p = 0.007 (cell 58). |
| text-l23-low-frequency-power | reproduced | MI -0.093, p = 0.52 (paper 0.70) (cell 59). |
| fig7c-vm-depolarization | partially_reproduced | Tonic is 4.94 mV, within tolerance. The transient as the criterion words it (0.1 to 0.2 s after DC subtraction) averages 0.50 mV, not 2.2. Only the script's maximum formula gives 2.33 (cell 65). |
| fig7d-vm-transient-percent | reproduced, by the script's formula only | 108 ± 20%, p = 0.0005, using the peak from 0.1 to 0.15 s. Over 0.1 to 0.2 s the peak rises only 7 to 37% (cell 68). |
| fig7d-vm-sd-increases | partially_reproduced | 2.30 against 1.82 mV, and +26.2%, all outside tolerance. Rank-sum p = 0.005; the paper's paired test cannot be formed from 103 and 150 values (cell 70). |
| fig7d-lfp-inside-vs-outside | not_reproduced | Peak 166 and 205 uV, p = 0.17. Mean 49 and 82 uV, p = 0.10. Only 3 of 49 peak windows meet both conditions (cell 28). |
| fig7d-lfp-modulated-more-than-spiking | partially_reproduced, weakly | With the mean measure, LFP 66%, FS 27% and RS 11%, p = 3.5e-13. The p comes from FS against RS alone (4e-18); LFP against FS gives p = 0.97. With the peak measure over the mean outside, the order fails (cell 42). |

**Claims the notebook blocks**

The archive API shows one version and one file, a zip with the same MD5 as the notebook uses. No other file could supply missing data. I judged the zip's contents from the listing in cells 1 and 3.

| Claim | My outcome | Can any part be tested? |
|---|---|---|
| text-lfp-same-time-constant | not_reproduced, if the criterion is applied | Yes. The criterion compares with the printed 4.5 ± 0.5 trials and needs no reaction times. Cell 63 runs the fits, and none falls in 4 to 5. |
| text-gamma-not-modulated-across-trials | blocked (methods_underspecified) | Exploratory only: all five bands give p ≥ 0.49 (cell 61). |
| text-gamma-larger-inside-rf | blocked (methods_underspecified) | Exploratory only: 28 to 38 dB. Inside is lower in four of five bands, significantly in two. |
| fig1b, fig1c, figs1d, fig1d, fig1e | blocked (data_missing) | No. There are no contrasts, laser trials or reaction times. |
| figs2 | blocked (data_missing) | The L4 half only. No L2/3 or L5/6 traces. |
| figs3, figs5 | blocked (data_missing) | No. There are no lick times or probe overlap labels. |
| figs4c, text-modulation-stronger-near-rf-center | blocked (data_missing) | No. There are no responses by probe position and no RF centers. |
| figs10 (both), figs7, figs8 | blocked (data_missing) | No. There are no contrast responses or blank trials. |
| fig7a, figs11b | blocked (data_missing) | No. The coupling filter and the 2016 recordings are absent. |
| figs6 | blocked (data_missing) | No. There are no spike widths or neuron counts. |
| figs11a | blocked (data_missing) | Probably not. Vm covers 3 positions, but see B12. |
| text-fano-factor-not-reduced | blocked (data_missing) | No. There are no spike counts by neuron and trial. |

## B. Problems

1. **[affects a conclusion]** Cells 18 to 20, `leave_one_out`: these samples share 14 of 15 mice, so their p-values are not valid. On simulated data with no effect, this test gave p < 0.05 in 58% of runs, against 1% for the per-mouse test. The notebook does not warn of this. Only the per-mouse rows should carry the behavioral outcomes.
2. **[affects a conclusion]** Cell 65, `vm_components`:
   - The transient is a maximum minus a mean, so it is positive even without a response. On simulated noise with no effect it was always above 0, and all 12 values were positive in 80% of runs.
   - On the real traces the same formula gives 2.65 mV at 300 to 400 ms.
   - The notebook prints that window check but not the consequence for the claim.
3. **[affects a conclusion]** Cells 65 and 68:
   - The 12 leave-one-row-out values are not independent. When all have one sign, p is fixed at 0.0005.
   - The group difference mixes neurons: slots 4 and 5 have inside data only.
   - The three paired neurons differ by 12.8, 3.4 and 0.5 mV (tonic), and by -0.11, -0.54 and 1.22 mV (transient).
4. **[affects a conclusion]** Cells 29 to 42: the spike rows are not neurons, and their SD equals the printed s.e.m. If they are resampled averages, every spiking p-value is meaningless. That covers the positive claims and the failure of fig3cd. The notebook states this assumption, and `z_rows` is a useful check.
5. **[affects a conclusion]** Cell 36: with bins one step earlier, RS early is 2.108 and late is 2.099, so RS late > early reverses. Cell 38's result does not mention this. The all-zero last bin does support the alignment used.
6. **[affects a conclusion]** `PEAK_WINDOW`, cells 25 and 28: the 0 to 0.15 s window is an assumption borrowed from a sentence on short-latency enhancement. It decides fig3b inside and fig7d LFP. The sweep is shown, but cell 28 does not say which windows pass.
7. **[affects a conclusion]** `peak`: a minimum grows with noise. On simulated noise it was 154 for 3 averaged traces, 89 for 9 and 48 for 30. Comparisons across groups with different trial numbers are therefore biased, including Fig. 4. The notebook notes this only for Fig. 4.
8. **[affects a conclusion]** Cell 57: the L4 result depends on one-sided against two-sided testing. The only test named in the script is a commented-out one-sided sign test, not the paper's signed-rank. Its tail is "right", which does not fit a negative MI unless the script defines MI the other way.
9. **[affects a conclusion]** Cells 48 to 52:
   - Taking the peak at zero lag is not justified from the script. With each row's maximum, the pooled and FS-RS differences reverse, and Fig. 5a and 5b become significant.
   - There are 38 to 66 rows per pair, so the criterion's test over pairs was never run. Cell 55 says so, but only for Fig. 5.
10. **[affects a conclusion]** Cell 62: the time constant claim is blocked only through its dependency, although its criterion can be run. Several fits are degenerate (tau of -2.4, 0.04 and above 1e4), so the data constrain tau poorly.
11. **[affects a conclusion]** Cells 9 and 17: the behavior file has 860 trials per position against the paper's 143 blocks. The notebook reports this but never questions whether these are the monocular trials of the recording sessions. Failure on this file may not be failure of the paper's analysis.
12. **[does not affect a conclusion]** Cell 3: `im1`, `im2`, `om1`, `om2` and `vmBarLocations` (13 values) are listed but never explained or used. The meaning of `ie`, `il`, `oe` and `ol` is stated without showing the script lines.
13. **[does not affect a conclusion]** Cell 18: the "20% blanks" reading uses an assumed blank count, not data. All readings fail anyway.
14. **[does not affect a conclusion]** Cell 22: the percent change of the 0.075 to 0.15 s mean (2170%) has a near-zero denominator and is uninformative. For gratings that window spans the change from trough to positive peak.
15. **[does not affect a conclusion]** Cells 38, 53, 54 and 55 still contain the author's "Result" sentences, so I saw four of the author's outcomes. I judged those claims from the outputs.
16. **[does not affect a conclusion]** Claims file, fig3ef: the quote is about enhancements. The Fig. 3e and 3f legends state the tested claim directly ("Late activity significantly greater than early").
17. **[does not affect a conclusion]** Claims file, fig7c: the criterion does not say whether the transient is a mean or a peak, and that choice decides the outcome.

I found no error in the window masks, signs, spike bin edges or `band_power` scaling when I tested them on synthetic inputs.

## C. What I could not check

- **The deposited scripts.** The notebook cites them for most choices but prints almost none of them. Printing Fig1f.m, plotSpike_Bar_Resps.m, plot_Fig5.m, plot_Figure6.m and Fig7.m would settle the trial-group labels, the peak definition, the MI sign, the test sidedness and the Vm formulas.
- **Row identity** for spikes, noise correlations and pupil quartiles. No output can recover this from the files. A noise correlation test at n = 95, 608 and 797 would at least show how much the p-values depend on row count.
- **Which windows pass in Fig. 7d (LFP).** A p-value grid like the one in cell 25, added to cell 28, would show it.
- **Vm on matched neurons.** The script's tonic and transient values using only slots 2, 3 and 6 would show how much comes from unpaired neurons.
- **Supplement-based criteria.** The supplement is not under `paper/`, so I could not check claims-file values taken from it.
- **Protocol and archive notes.** `docs/protocol.md` and `docs/archives/` are not in the directory. I followed your message, and could not confirm the rule cell 62 cites for blocking the time constant claim.
