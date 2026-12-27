**Independence caveat.** The author's conclusions were not fully removed. Cell [44] still holds the full outcome table and a "What was found" section, and cells [0], [42] and [44] state the blocked decisions. I saw them before finishing this review, so this is not a blind second opinion. I took each outcome below from the claims file's criterion and the printed outputs. All 20 match the table in cell [44].

I did not re-run the notebook. I queried the archive's API, manifest and readme, and tested the helpers on synthetic inputs. I also recomputed the statistics from the per-trial values printed in cells [21], [23], [25] and [29]. `docs/protocol.md` and `docs/archives/` were not among my materials.

## A. Outcomes

The claims file has 20 claims: 14 tested and 6 blocked. "iii" means the 0% and 100% levels saved in the `.s2rx` files.

| Claim | My outcome | Reason |
|---|---|---|
| fig4-stimulation-sensitivity | blocked (data_missing) | The manifest's 100 files include no calibration recording, slope or heart rate per step. |
| fig4-block-starting-amplitude | partially_reproduced | Cell [35], reading (a), 8 of 9 sets: mean 1.863 (limit 1.98) and range 0.50 to 3.10 pass. The SD of 0.994 misses the 0.99 limit by 0.004. This depends on the unit assumption in B1. |
| fig4-block-sensitivity | blocked (data_missing) | Same gap as fig4-stimulation-sensitivity. |
| calibration-linear-fits | blocked (data_missing) | The fits cannot be repeated. The deposited R2 table gives the paper's means and ranges exactly (cell [39]), which confirms only the averaging. |
| fig3-bidirectional-single-electrode | partially_reproduced | Cell [37]: part (1) holds in 25 of 27 trials and part (2) in 27 of 27. Part (3) holds in only 5 of 27, where more than half is needed. The no-control comparison is impossible. |
| fig5a-no-control-trajectory | blocked (data_missing) | All 27 `.smrx` files are controlled trials. |
| fig5b-gain2-too-slow | reproduced | Cell [15], deposited: 298.5 s, 50.75%, 16.98%. Raw spike2 iii also passes: 295.5 s, 50.97%, 16.96%. |
| fig5c-gain5-near-setpoint | reproduced | Cell [17], deposited: 51.05% and 9.53%, with a peak of 73.7% at 722.5 s. Raw spike2 iii passes. |
| fig5d-gain10-near-setpoint-ringing | reproduced | Cell [27], deposited: 50.60% and 8.02%. Three trials oscillate under reading (a) and the average line does not. |
| fig6-gain2-slow | partially_reproduced | Cell [21]: 0 of 90 readings give 8 slow and 1 stable. At most 6 of 9 deposited trials are slow, which is still most of them. |
| fig6-gain5-stable | partially_reproduced | Cell [23]: 0 of 90 readings give 9 stable. The deposited traces give 5 to 7 stable. |
| fig6-gain10-oscillations | partially_reproduced | Cell [25]: 0 of 90 readings give 6 stable and 3 oscillating. Reading (a), oscillation first, gives 5 stable, 3 oscillating and 1 slow. |
| fig7-time-to-setpoint | reproduced | Cell [29], deposited: 54.4 (50.7), 13.4 (3.9) and 10.0 (6.3) s. Raw spike2 iii passes on all six values. |
| fig7-two-gain2-trials-after-perturbation | reproduced | Cell [30]: 2 of 9, at 138.5 and 129.0 s, against a sweep start of 125.5 s. |
| fig7-gain2-slower-than-5-and-10 | reproduced | Cell [31]: p = 0.0040 and 0.0011, gain 2 slower. I got the same values from the printed times. |
| fig7-gain5-gain10-similar | reproduced | Cell [32]: p = 0.0631, difference in means 3.4 s. |
| fig8-time-in-zone | reproduced | Cell [33], deposited: 355.2 (183.2), 544.3 (120.5) and 555.7 (155.0) s. The ordering and SD conditions hold. Raw spike2 iii passes. |
| fig8-no-significant-differences | reproduced | Cell [34]: p = 0.0273, 0.0521 and 0.7239, all at or above 0.005. |
| discussion-slow-block-to-stimulation | blocked (methods_underspecified) | Cell [41]: the count runs from 24 down to 5 trials depending on the cut, and the paper gives neither a cut nor a meaning for "many". |
| discussion-onset-no-impact | blocked (methods_underspecified) | The paper defines neither an onset response nor the efficacy comparison. |

The paper states no chance level for a selection, so there was none to compare.

**Blocked claims checked against the archive.** Version 1 is the only version.
- **Files present:** the manifest lists 27 `.smrx` files, all controlled trials, and one calibration file, `Regression_R2.xlsx`.
- **Readme:** it calls the dataset "complete" and says the Calibration folder holds "calibration parameters for each subject". The notebook found only R2 values there and does not report this mismatch.
- **What could be tested:** the R2 averaging, which was shown. The two sensitivities might be inferred from the controller's step sizes, but that needs assumptions about its output and would not meet the criterion.

## B. Problems

1. **[affects a conclusion] Cell [35], unstated unit assumption.** The control amplitude channel is labelled "mAp", but the claim is in mA peak-to-peak. The notebook treats them as equal without saying so, although the first rat's channel is labelled "Vpp".
   - If "mAp" means peak, reading (b) doubles to a mean of about 3.5 and a range of 0.8 to 6.0 mA, and the claim fails.
   - Agreement with the paper's range favors peak-to-peak, but that argument is circular.

2. **[affects a conclusion] Cell [35], the partial outcome rests on the missing ninth set.** Bimodal01 is left out because its amplitude is in volts.
   - The notebook shows that a ninth value of 0.9 to 2.8 mA under reading (a) would bring both mean and SD within tolerance.
   - The SD miss is 0.004, so the conclusion should call this undetermined on the SD, not a disagreement.
   - The archive lists 11 calibrations, so the paper's sample may be neither nine sets nor six rats.

3. **[affects a conclusion] Cells [13] to [33], the matches depend on the authors' own normalization.** The deposited traces are the authors' processed output, and reading iii uses their saved levels.
   - With 0% as the lowest rate in the test stimulation, as the Methods say (readings i and ii), the Figure 5, 7 and 8 values do not reproduce. For example, gain 2 spends 0 s under 40%.
   - The criteria accept any one reading, so the outcomes stand. The conclusions for fig5b, fig5c, fig5d, fig7-time-to-setpoint and fig8-time-in-zone should state this.

4. **[does not affect a conclusion] Cell [37], an available check of "block raises heart rate" was not run.** The 0% level is the heart rate under 30 Hz perturbation without control. Heart rate at the 30 Hz step against 0% would be a within-trial substitute for the missing trials. Part (3) fails anyway.

5. **[does not affect a conclusion] Cells [3], [8] and [10], one gain 5 trial is unexplained.** For Bimodal02-set01-trial01 the authors' sheet gives 463.0 s in the zone and the trace gives 411.0 s.
   - This trial also has an rms difference of 0.039. Cell [4] explains only two of its four outliers.
   - At 463 s the trial would be inside the zone 55% of the time and would not be slow. Bimodal05-set01-trial03 (44%) would still prevent nine stable.
   - The paper's mean of 544.3 s matches 411.0 s, not 463.0 s.

6. **[does not affect a conclusion] Cell [9], long test stimulations are not discussed.** The detected 30 Hz periods last 44 to 313.5 s (median 107 s), while the paper says under 30 s. Some may include amplitude searches or block tests. That could explain lowest rates up to 73 bpm below the saved 0% level, and it bears on the statement that no calibration recording exists.

7. **[does not affect a conclusion] `load_recording`, `reference`: the setpoint is assumed, not checked.** The saved "50%" cursor is read but never compared with the midpoint of "VS" and "BL". In two trials the saved 100% level is not the one the authors used (cell [10]).

8. **[does not affect a conclusion] Cells [31], [32] and [34], incomplete readings.** The rank-sum tests are shown for the deposited traces and reading iii only, not for readings i and ii. The notebook does not say so.

9. **[does not affect a conclusion] Cell [27], one reading fails fig5d.** Under reading (b) with the start counted, the average line itself is classed as oscillating. The output shows this, and the conclusion should mention it.

10. **[does not affect a conclusion] Cell [6], text not supported by its output.** It says the sheet gives ages of 3 to 6 months for all rats, but the printed table has no age for four of six. The 3 to 6 months figure is in the dataset readme.

**Checks that passed**
- Helpers: `heart_rate`, `excursions`, `category`, `time_to_zone`, `time_in_zone` and `_matlab_smooth` behaved as documented.
- Statistics: all six printed deposited p-values, and the means and SDs of Figures 7 and 8, recompute.
- Data flow: I found no hard-coded results, and there is no train/test split, so leakage does not arise.

**Claims file.** I found no misreading of the paper that changes an outcome. The fig4 sample readings (nine sets or six rats) do not anticipate the 11 deposited calibrations.

## C. What I could not check

| Not checked | Output that would allow it |
|---|---|
| Whether "mAp" is peak or peak-to-peak | The channel's scale, offset and comment, or a passage from the linked protocol |
| Bimodal01's conversion from volts to mA | The current source's gain setting |
| Whether the long 30 Hz periods contain calibration-like steps | Plots of both electrodes' amplitude and heart rate before controller on, for each recording |
| `code_category` against `trialClassify.m`. I tested only the behavior its docstring describes, because I did not download dataset files. | The script's source printed in the notebook |
| Whether `Regression_R2.xlsx` has other sheets or rows. The notebook reads the first sheet and keeps rows starting with "Vagus". | All sheet names and the unfiltered contents |
| Controller-on and test-stimulation detection in `timing()` on real files. The close trace match supports controller on. | An overlay of the detected times on the envelopes for all 27 trials |
| The setpoint used in each trial | The "50%" cursor beside the midpoint of "VS" and "BL" |
| Whether the claims match Figures 3 to 8 | The paper's figures; only the text was supplied |
