**Report: verifier, round 1, Zheng et al. 2026 on OPENNEURO:ds008610 1.0.0**

I read the notebook outputs, `vpl_fus.py`, the claims file and the paper. I queried the archive's file list and README, and ran the helpers on synthetic input. I did not download data, open the Figshare workbooks or re-run the notebook.

## A. Outcomes

"Set A" is all 31 distinct FUS runs. "Set B" is the 22 runs matched to deposited traces. "Set D" is the deposited traces.

| Claim | My outcome | Reason |
|---|---|---|
| source-data-trace-link | partially_reproduced | 22 of 41 FUS, 5 of 5 tactile and 3 of 4 insula rows match (r ≥ 0.925, next-best run ≤ 0.754), all to the right condition. 19 FUS rows do not match (cell 14). |
| fig2c-tactile-lfp-onset-offset | reproduced | Onset and offset maxima exceed the 250–500 ms mean in sets A, B and D, for power and for the trace (cell 27). In set A, 5 of 7 single runs show both. |
| fig2d-fus-lfp-deflection | reproduced | Both rules hold in A, B and D. Set B: valley −20.9 µV, peak +8.9 µV, amplitude p = 5e-6 (cell 29). The no-FUS side is deposited traces only. |
| fig2e-tactile-lfp-larger | not_reproduced, depends on reading | The adopted row gives 13.10 against 9.81, p = 0.09, with the tactile mean out of tolerance. All set B rows give p ≥ 0.165. Set A with the criterion's own 0–500 ms window and one channel does meet the criterion (p = 0.036 and 0.011, both means in tolerance; cell 22). |
| fig2f-tactile-lfp-faster | partially_reproduced | Time to valley is shorter for tactile in every reading. Time to peak is shorter only with the author's 0–50 ms tactile window. With 0–500 ms, p = 0.12–0.88 (cell 24). The adopted row has one mean out of tolerance (14.4 against 17 ± 2 ms). |
| fig3-low-frequency-power-increase | reproduced | Set B, percent change: 10, 9, 9 and 7 significant steps, spectral peak at 5 Hz. Shares of all steps also give at least one step in each of the four signals. Set A peaks at 25 Hz because of one artefact run, and at 5 Hz without it (cell 31). |
| fig3i-beta-gamma-limited | not_reproduced | Set B, percent change: beta is higher at 0, 50, 450 and 500 ms, and gamma at 0 ms (cell 34). Shares of all steps (b) and set D would give partial, because gamma is then never higher. |
| fig3-early-phase-stronger | reproduced | Early exceeds late for delta, theta and alpha in every set and measure (cell 36). |
| figs4-window-comparison | partially_reproduced | Set B, share of all steps: 4 of 5 marked comparisons hold. Alpha early fails (p = 0.12), and 4 of the other 15 are significant (cell 38). |
| fig3-tactile-fus-temporal-patterns | reproduced | All five bands differ under evoked power in A, B and D. Trial power gives 3–4 bands and never beta (cell 40). The criterion is lenient (B8). |
| fig6b-insula-fus-lfp-power | reproduced | Evoked power, share of all steps: all three comparisons p = 0.0286 with power above baseline, in A, B and D (cell 42). Theta fails under share of step, and trial power gives at most one of the three. |
| fig6c-time-to-valley-differs | not_reproduced | p = 0.11 (B) and 0.20 (A). The thalamus is later, but on the insula recording day the two are equal, about 96–99 ms (cell 44). |
| fig6-remote-similar-to-direct | reproduced, weakly | Set B: amplitude p = 0.17, time to peak p = 0.076. Set A gives p = 0.031 for time to peak, which would be partial (cell 46). There are only 4 insula runs. |
| discussion-response-latency | partially_reproduced | LFP median is 137 ms (A) and 149 ms (B). The spike median is the first bin, 0 ms (cell 63). |
| fig4-channels-increase-rate | reproduced | 31 or 32 of 32 channels under every bound (cell 52). One deposited run only, and its pressure is not shown. |
| fig5ab-sustained-vs-phasic-spiking | reproduced | All FUS fifths are raised (p ≤ 4e-27). Tactile bins are raised at onset and offset, and 12 of 20 bins between are not (cell 55). See B1. |
| fig5d-baseline-rate-lower | reproduced, at the edge | p = 1e-8. The median difference of −0.480 sits exactly on the interval limit, against −0.3733 printed (cell 57). |
| fig5e-maximum-rate-higher | partially_reproduced | p = 3e-6, but the median difference is 2.0, outside 12.64–30. Without the 5-trial units, p = 0.86 (cell 59). |
| figs6-no-lasting-effect | reproduced | Mann-Whitney p = 0.77 (FUS) and 0.28 (tactile). The paired variant for tactile gives p = 5.8e-10, lower afterwards (cell 61). |
| fig6j-insula-fus-spiking | partially_reproduced | The printed "3 of 25 bins raised" is not valid evidence (B1). The mean rate is higher in 11 of 12 units, paired p = 0.0034, but unpaired p = 0.125 (cell 65). |
| fig1d-vpl-stronger-faster-than-insula | partially_reproduced | Both peak amplitudes are within tolerance, and the order holds on the mean course (8 against 10 s). Neither time to peak is within tolerance, and the double-gamma fit reverses the order (11.24 against 10.14 s; cell 67). |
| fig5-responsive-unit-fractions | blocked: data_missing | No spikes, and no non-responsive units. |
| figs5-no-pulse-locking | blocked: data_missing | The finest spike data are 2-ms bins, and the pulse cycle is 1 ms. |
| fig1-tactile-bold-vpl-insula, fig1c-arfi-targeting, fig1d-vpl-fus-bold-increase, fig1e-insula-fus-bold-increase, figs1-off-target-activation | blocked: data_missing | No MR images. Only mean BOLD courses are deposited. |
| correspondence-spike-lfp-bold | blocked: data_missing | It depends on the blocked fMRI claims. |
| simulated-pressure-transmission, figs7-limited-heating | blocked: data_missing | No CT, MR or simulation files. |

**Archive check of the blocked claims.**
- 1.0.0 is the only snapshot, with 353 files.
- They are 65 `ieeg.nwb` files with their sidecars and tables, plus top-level metadata. There is no `anat`, `func`, CT or spike file.
- The README announces 30 kHz spikes and "Spikes dataset" sessions. The notebook finds only `acquisition/lfp/data` in all 65 NWB files (cells 3 and 9), so the README and the contents disagree.
- For fig1d-vpl-fus-bold-increase and fig1e-insula-fus-bold-increase, only the direction can be seen. All four regional means rise, by 0.19 to 0.35% (cell 67). The paired tests cannot be run.

## B. Problems

1. **[affects a conclusion] `bin_tests` gives the wrong direction (cells 55 and 65).**
   - It takes significance from a rank test but direction from the mean, and it compares a single 20-ms bin with a 250- or 500-ms average.
   - I simulated constant rates using the 12 insula unit totals. On average it called 0.8 bins "raised" and 8.2 "lower" (1.4 and 9.6 with the 500-ms baseline). Every "raised" bin was lower in rank.
   - The notebook's 3 raised and 6 lower therefore look like the null. More than one "raised" bin occurs in 21–39% of null runs, not 5%.
   - The pooled variant (3 bins) treats bins as independent observations, and exceeded one bin in 8–9% of null runs.
   - In fig5ab the "raised" tactile bins at 100–500 ms are probably the same artefact, which does not hurt the claim. The onset bins are probably genuine: simulated threefold gains were labelled correctly.

2. **[affects a conclusion] The tactile search window is 0–50 ms (cells 16–24, `strongest`, `valley_peak`).**
   - The criterion says 0–500 ms. The narrower window is stated as an assumption and is supported by the deposited latencies (within 1 ms).
   - It forces tactile time to peak below 50 ms, so that half of fig2f is close to built in.
   - For fig2e it turns a pass (p = 0.036) into a failure (p = 0.09) in set A. The deposited amplitudes do not support it: r = −0.33, median ratio 0.48, against 0.68 with 0–500 ms.
   - The conclusion should give both windows equal prominence.

3. **[affects a conclusion] The run-set rule is applied inconsistently.** Cell 0 says set B is adopted where A and B differ. Cells 22 and 24 label a set A row "Adopted". The choice of B decides fig3-low-frequency-power-increase and fig6-remote-similar-to-direct. It also makes fig2e a clear failure.

4. **[affects a conclusion] The normalisation is never declared for each claim.** Evoked power is justified in cell 17, but the choice among percent change, share of all steps and share of step is not stated. fig3i moves between not and partially reproduced on it. Percent change is defensible for Figure 3, since it follows the deposited delta, theta and alpha values (r 0.92–0.97).

5. **[affects a conclusion] Evoked rather than trial power (cell 17).** This is well supported for the low bands but not for beta (0.61) or gamma (0.29). fig6b holds only with evoked power, and fig3-tactile-fus-temporal-patterns drops to 3–4 bands with trial power. The conclusions should say so.

6. **[does not affect a conclusion, as far as I can tell] Window edges overlap (`window_mean`, `WINDOWS`).** Both ends are included, so the 0-ms step counts as baseline and early, and the 250-ms step as early and late. The 0-ms spectral window covers −125 to +125 ms, so response enters the baseline. This works against finding an effect in fig6b. Its effect on alpha early in figs4 (p = 0.12) is untested.

7. **[does not affect a conclusion] 34 of 102 FUS units come from 5-trial runs, where the paper states 20–50.** One spike there equals 100 spikes/s in a 2-ms bin. These units average 52 spikes/s against 0.7–4.2 for the rest, and they carry the fig5e effect. The notebook reports this well, and it should go into the conclusion. The shared timing across units (69 of 102 in one bin) also deserves mention as a possible artefact.

8. **[does not affect a conclusion] Uncorrected tests.** "At least one of 11 steps" per band is easy to meet by chance in fig3-low-frequency-power-increase and fig3-tactile-fus-temporal-patterns. This follows the claims file, but no chance level is given.

9. **[does not affect a conclusion] Confounds.** Set A tactile has 5 runs from sub-01 and 2 from sub-02, and sub-02 alone shows no amplitude difference (p = 0.82). The fig6c difference is confounded with recording day. Both are shown in the notebook.

10. **[does not affect a conclusion] fig2d and the Figure 3 comparisons mix channel selections.** The no-FUS channels were chosen by the authors in an unknown way. "Strongest channel" agrees with the paper's channel in only 11 of 22 runs.

11. **[does not affect a conclusion] The order check in the link claim covers FUS only.** Deposited tactile rows list the sub-02 runs (April 2023) before the sub-01 runs (October 2022), so order holds only within subject. The criterion requires agreement in order, and it was written by the attempt's author.

12. **[does not affect a conclusion] Fig4.** The sheet implies 25 trials and 25-ms bins, against 30 trials and 20 ms in the paper. The pressure is not identified. The median baseline is 0, so one spike exceeds the bound for many units.

13. **Claims file.** I found no misreading that changes a test.
    - Its recomputed inconsistencies that I checked are right: U = 0 fits 5 against 41 runs, and the printed U values for 5d and 5e do not fit the superiority probabilities.
    - It omits that the Results call Figure 1b group-level while the legend says one subject.
    - It says the Figshare sheets were not opened, yet the link criterion and the `data:` fields rely on them, so those parts were added later.

**Checks that passed.** Duplicates were removed (65 files, 42 recordings). Onset alignment was tested against shifted onsets. On synthetic input, `valley_peak` recovered planted latencies exactly, `evoked_power` put a 20-Hz sine at 20 Hz, and `filter_lfp` removed 60 Hz and kept 20 Hz. I found no hard-coded results.

## C. What I could not check

- **True direction of the "raised" bins in fig5ab and fig6j.** Print the superiority probability or U per bin. For fig6j, add a paired test per bin and a label-shuffled null count.
- **Effect of the window edges on figs4 and fig6b.** Print both with half-open windows, and with a baseline that ends before the spectral window reaches onset.
- **Whether the double-gamma fit in fig1d is a poor local solution.** Print the fitted parameters, their bounds and several starting points, and plot the fit over the data. The VPL residual SD of 0.033 is large against a peak of 0.34.
- **Whether the 19 unmatched FUS rows are other recordings or other filtering or channels.** Print the best match per row against single-trial subsets and the unfiltered data.
- **Full identity of the duplicate files.** Only 2 s were compared. Print a hash of the whole LFP array.
- **Pressure per run, and so the 0.70 MPa run of Figure 4.** The notebook reports no pressure in the sidecars or events tables, so no added output could settle this.
