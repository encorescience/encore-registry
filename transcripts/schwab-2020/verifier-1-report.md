## A. Outcomes

I tallied these from my own table against the 47 ids in the claims file: 28 reproduced, 9 partially_reproduced, 9 not_reproduced, 1 blocked. R means computed from 000947; D means the values stored in the Dryad deposit. "u[n]" is a cell in `units_and_responses.ipynb` and "p[n]" a cell in `pairs.ipynb`.

| Claim | Outcome | Reason |
|---|---|---|
| unit-link | reproduced | 391 of 394 units found (99.2%). SDF r > 0.9 for 98.6% of unit-directions (u[10]). |
| table1-unit-counts | reproduced | 207 GPi and 184 VLa units, both within tolerance (u[22]). |
| recording-trials-per-unit | reproduced | Mean 135.9 trials, minimum 16 per direction. Minimum duration is 191.9 s by spike span, just inside the 192.17 s limit; the 192.2 s recording length sits on the limit (u[24]). |
| table1-rest-rate | reproduced | 69.8 and 13.3 spikes/s, p = 9e-117 (u[26]). |
| table1-ap-width | reproduced (sensitive) | Only pairing (a)(ii) has both means in tolerance (0.250 and 0.467 ms). The other three give only the difference (u[28]). |
| hold-period-ramps | reproduced | 99.0% and 98.4% with a slope, 49.7% positive, p = 0.149. Fitting to the cue agrees (u[30]). |
| behavior-rt-mt | reproduced | Mean values, sessions of the deposit's table: reaction time p = 0.14 and 0.22, both movement-duration effects present. The reaction-time interaction is absent (p = 0.096). Medians (animal p = 0.047) or all sessions break the reaction-time part (u[33]). |
| behavior-error-rates | partially_reproduced | G 3.46% is below 3.6%; I 3.64% is within tolerance. Per-direction outliers (3.64%, 3.60%) would put both inside (u[35]). |
| figs3-emg-onset | reproduced | Every version of rule (a) is in tolerance: G -119 to -128 ms, I -125.5 to -138 ms. Rule (b) is later and out of tolerance (u[37]). |
| mvt-responsive-fraction | partially_reproduced | 100% and 98.9% are in tolerance, but p = 0.133 (u[41]). |
| monophasic-more-in-vla | reproduced | 65.2% and 80.7%, p = 2e-6. The VLa value is just above its 80.0% limit (u[43]). |
| increases-most-common | partially_reproduced | The order holds and pooled p = 5e-12. VLa 53.4% and 61.0% are below tolerance (u[45]). |
| increases-nominally-more-in-vla | not_reproduced | GPi 61.3%, VLa 61.0%, p = 0.91. D gives p = 0.027 (u[47]). |
| fig2c-population-increase | reproduced | Mean minus SEM is above zero for most of the epoch in both areas (u[49]). |
| integrated-change-positive | reproduced | 3.80 and 1.86 spikes, both p < 1e-11 (u[51]). |
| directional-units | partially_reproduced | GPi 50.7% is in tolerance. VLa 28.0% is just below 28.17% (u[53]). |
| figs6a-population-no-direction-effect | reproduced | Smallest p is 0.087 in GPi and 0.340 in VLa (u[55]). |
| figs6b-form-consistent-across-directions | partially_reproduced | GPi 64.6% is in tolerance. VLa 66.3% is below 70.2% (u[57]). |
| figs6c-integrated-change-correlated | reproduced | r = 0.640 and 0.794 (u[59]). |
| figs6d-polarity-similar | reproduced | p = 0.448 (u[61]). |
| fig3a-vla-leads-gpi | reproduced (fragile) | -51.5 and -83.0 ms, p = 0.021. The limits are -51.7 and -81. Significance is lost with the deposit's trend period (0.072), with 000947's own units (0.38) and in animal I alone (0.45) (u[65]). |
| fig3b-gpi-decr-lag-vla-incr | reproduced | -34.0 ms fits the Table 1 reading, and VLa is -88.0 ms, p = 5e-4. Animal I alone gives p = 0.2 (u[67]). |
| fig3c-vla-decr-lead-gpi-incr | not_reproduced | -81 and -80 ms, p = 0.67. D reproduces it (u[69]). |
| gating-conflict-fraction | reproduced | 95.69% and 4.31%. Weak evidence: the reverse order gives 4.95% (u[71]). |
| latency-no-direction-difference | reproduced | Four tests, smallest p = 0.097 (u[73]). |
| figs8ac-preferred-direction-latencies | not_reproduced | The leads are 29, 38 and 35 ms, and the first test gives p = 0.151. D also fails (u[75]). |
| figs8df-ten-percent-latencies | not_reproduced | The first test gives p = 0.052, and the third lead is reversed (-20.5 ms, p = 0.01) (u[77]). |
| figs9-latency-magnitude | not_reproduced | VLa rho = -0.111 (p = 0.078) and -0.060 (p = 0.45). D reproduces it (u[80]). |
| figs5-detection-bias | reproduced | VLa gap is 0.321 below 100% and 0.035 above. GPi curves stay within the wider SD band at every size, but not the narrower (30 sizes) (u[83]). |
| figs7-no-latency-bias | not_reproduced | GPi increases against VLa decreases: p = 6e-5. The script's vectors give 0.003 (u[85]). |
| fig6-simulation | reproduced | Both trends hold at every step, R2 = 0.938 (u[87]). |
| fig4-ccf-rare | reproduced | p = 0.993, 0.915 and 0.985 (p[11]). |
| table2-ccf-fraction | partially_reproduced | 1.8%, 5.7% and 0.0%. None is above 5%, and none is in tolerance (p[13]). |
| ccf-direction-specific | reproduced | p = 0.996 between directions, 0.155 for the pooled fraction (p[15]). |
| fig4df-population-ccf | reproduced | No lag is outside the band in any period (p[17]). |
| ccf-sign-balance | reproduced | 3 positive and 3 negative, p = 1.00; only 6 pairs (p[19]). |
| ccf-peak-tracks-noise | reproduced | r = 0.824, 0.580 and 0.560. Movement falls below 0.549 in 2 of 5 seeds (p[21]). |
| ccf-sensitivity | reproduced (low confidence) | At the author's 5-lag width all three percentiles miss (17.0, 9.3, 5.3%). Widths of 3 and 4 lags put all three in tolerance, as does D (19.8, 10.3, 6.1%) (p[8]; B1). |
| fig4-noise-corr-rare | not_reproduced | Rest p = 0.000, movement p = 0.035. The absolute-value and score variants also fail (p[28]; B4). |
| table2-noise-corr-fraction | partially_reproduced | Movement 7.4% is in tolerance. Rest 7.8% is not (p[30]). |
| noise-corr-sign-balance | reproduced | 31/27 and 27/28, p = 0.60 and 0.89 (p[32]). |
| figs12-gpi-gpi-synchrony-low | not_reproduced (borderline) | 16 of 143 = 11.2% against a limit of 11.1%, and the mean stays outside the band at 3 lags without the outliers. One seed (10.5%), or removing a duplicated unit (10.6%), makes it partial. D reproduces it (p[23]). |
| fig5-vla-decrease-after-gpi-bursts | partially_reproduced (weak) | Only pause onset falls below the band (66 ms, not 50). Burst averages rise. The pause effect is lost with VLa rates at rest only (p[38]). |
| fig5-pairs-mostly-decreases | not_reproduced | Decreases against increases: 7/9, 8/9 and 10/4. Decreases do not outnumber increases after bursts (p[40]). |
| fig5d-pauses-follow-bursts | partially_reproduced | Positive for 0 to 500 ms. The negative run before is 160 ms, not more than 200. The mean over the full 500 ms before is positive, so "partial" rests on the last 200 ms (p[42]). |
| gpi-burst-pause-durations | reproduced (circular choice) | 23.3 ms and 178.9 ms (p[35]; B2). |
| fig1-vla-localization | blocked, data_missing | See the check below. |

**Blocked claim, checked at the archives.**
- All 378 assets of 000947 are reaching-task sessions (254 pre-MPTP, 124 post-MPTP). No asset's metadata mentions stimulation, SCP or mapping.
- The 36 Dryad files are the scripts and the figure inputs, and none is named for mapping data.
- No part of the claim can be tested.

## B. Problems

1. **[affects a conclusion] c0 width is tuned to the deposit (p[8], `c0`).**
   - The width of the imposed correlation is picked to match the deposit's own c0 ratio, so R is not independent of D.
   - The choice is nearly a tie: mean log distance 0.057 for 5 lags, 0.063 for 4.
   - The claim concerns whole recordings only. There, 4 lags fits best (ratio 1.29 against 1.35; 5 lags gives 1.19), and that reverses the outcome.
   - The width also sets which pairs are kept at rest and during movement (46 to 167 and 68 to 219). The conclusions of the `fig4-ccf-rare` and `table2-ccf-fraction` variants do not change.

2. **[affects a conclusion] Burst surprise chosen by its result (`schwab.py` docstring, `bursts_pauses`, p[35]).**
   - Natural log and spike counting are justified "as these give the paper's mean durations". That is the quantity `gpi-burst-pause-durations` tests.
   - The other readings give bursts of 42, 81 and 101 ms.
   - Counting n or more spikes is defensible from Legendy and Salcman's definition, but that should be the stated reason.

3. **[affects a conclusion] Trend period and ISI function (`detect`, `activity`, u[19]).**
   - The notebook shows that the deposit's stored fits run from -1500 ms to the cue. Its stored ISI functions also fall towards the window edges. R uses the 700 ms trend and whole-train intervals.
   - The 700 ms trend follows the Methods and the claims file. Whole-train ISIs are the author's own "standard choice".
   - With the longer trend, `fig3a-vla-leads-gpi` loses significance (p = 0.072) and `figs6b-form-consistent-across-directions` becomes reproduced.
   - With both changes, `increases-nominally-more-in-vla` is reproduced (p = 0.00045), and `figs9-latency-magnitude` and `fig3b-gpi-decr-lag-vla-incr` become partial.
   - These non-reproductions reflect method details more than the recordings.

4. **[affects a conclusion] Noise-correlation exclusion (p[26], p[28]).**
   - The printed rule removes nothing in R (742 of 742 kept), while the deposit keeps 332 and 372 of 866. The authors evidently applied a stricter rule.
   - With at least 10 spikes per trial, R gives p = 0.163 and 0.482, which would be reproduced.
   - On D, the signed test gives 0.685 and 0.263, not the printed 0.07 and 0.388. The claims file's signed reading is therefore probably not the paper's test.

5. **[affects a conclusion] Duplicated neuron (u[13], p[5], p[23]).** G_140728_1 channels 1 and 2 share 99% of their spikes, yet count as a GPi-GPi pair with a peak of 4.76. Removing it moves `figs12-gpi-gpi-synchrony-low` from 11.2% to 10.6%, inside tolerance.

6. **[affects a conclusion] Action potential window (`_width`, u[28]).**
   - The comment says the spike lies within 0.6 ms of its time, but the search runs from -0.74 to +0.82 ms.
   - Cutting the window at 0.8 ms collapses the after-minimum widths to about 0.08 ms. Troughs therefore sit near the edge of the search.
   - VLa means range from 0.35 to 0.53 ms over the wider windows, so the outcome depends on window and pairing.

7. **[does not affect a conclusion] Jitter test is conservative (`_ccf_pair`, p[13]).**
   - In my synthetic null, Poisson trains gave 6.0% significant pairs. Regular GPi-like trains gave 2.4 to 3.2%.
   - The paper's 5% chance level is therefore too high for such trains. R's 6 of 338 and 0 of 183 lie below it.
   - "Not above 5%" is weak evidence. The method is the paper's own.

8. **[does not affect a conclusion] Trial-shuffle surrogates are biased (`triggered`).**
   - Events moved to a rest segment of another length can land in movement periods.
   - In my simulation with movement-modulated VLa rates and no burst effect, the average rose above the band at 64 ms. R shows the same after burst onsets (about 88 ms).
   - Start alignment and rest-only rates still show no decrease after bursts.
   - The pause result is less secure, because it disappears with rest-only rates.

9. **[does not affect a conclusion, as far as shown] Fewer pairs than the paper (p[1], p[4]).** R has 371 GPi-VLa pairs. The deposit has 432 CCF columns and 866 noise pair-targets (433 pairs). Three missing units are unlikely to explain this. The 218 VLa units of the Results might. The notebook neither explains the gap nor runs the header's variant (000947's own units) on pairs.

10. **[does not affect a conclusion] Outlier band (`gpi`, p[23]).** The mean without outliers is compared with the band computed with them. D passes under the same procedure.

11. **[does not affect a conclusion] Outlier rule (`_outlier`, u[4]).** Valid trials include a reaction time of -2.48 s and a movement duration of 2.85 s. The rule follows the paper but lets clear errors through.

12. **[does not affect a conclusion] EMG control period (`emg_onsets`).** It uses the whole trace up to the cue, not 700 ms. The docstring says so.

13. **Claims file, places to correct:**
    - The header does not list the detection trend period as open. The Results describe the baseline as the trend "prior to go-cue presentation", and the deposit fits -1500 ms to the cue. [affects a conclusion]
    - `fig6-simulation` equates samples 100 to 110 with 0 to 10 ms, but the stored axis there runs from -1 to 9 (u[87]). [does not affect a conclusion]
    - `fig5d-pauses-follow-bursts` does not say over what period "negative on average before" is taken. [affects a conclusion]

**Checks that passed.**
- On synthetic data, the CCF sign convention was correct: a planted +5 ms lag was recovered at +5.
- Step onsets were found with a median error of 1 ms, and all 60 planted bursts were found.
- A planted VLa dip after bursts was detected.
- I found no hard-coded results and no train/test leakage.

## C. What I could not check

- **Fidelity to the MATLAB scripts** (`detect`, `ten_percent`, `directional`, `first_below`). The scripts were not among my materials. Printing D's onsets recomputed from its stored SDF and ISI functions against its stored onsets would settle `detect`.
- **Source of the missing pairs.** Print the pair count from the paper's 394 units and from 000947's own units, and run the pair claims on the latter.
- **The authors' noise-correlation exclusion.** Print which thresholds reproduce 332 and 372 of 866.
- **Trough position at the search edge.** Print the distribution of trough times relative to spike times, per area.
- **`figs12-gpi-gpi-synchrony-low` without outliers.** Print the result with the band recomputed on the remaining pairs.
- **Pause effect.** Print the pause-triggered average with surrogates restricted to events that stay inside rest segments.
- **Stimulation data inside the NWB files.** I checked asset metadata only and opened no file. A listing of one file's groups and electrode columns would confirm their absence.
- **Protocol wording.** `docs/protocol.md` and `docs/archives/` were not in the directory. I applied the claims file's own rules where readings differ.
