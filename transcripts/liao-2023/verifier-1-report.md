**A. Outcomes** (31 claims in the claims file; my count is 23 reproduced, 1 partially reproduced, 7 not reproduced, 0 blocked)

| Claim | Outcome | Reason |
|---|---|---|
| methods-cohort | reproduced | Cell 10: 33 rats with breathing and head data, 17 with torso data. The EMG counts per muscle match exactly (7/8/11/10/7/5/3/7), and LabChart rates split 27/6 as in the paper. |
| fig1f-pitch-three-gaussians | reproduced | Cell 12, criterion row: thresholds −17.60° and 44.09°, r² 0.9830, all within tolerance. |
| fig1g-yaw-single-gaussian | reproduced | Cell 14: SD 19.68°, r² 0.9915 for 17 rats, per-file centring, 3° bins, cross-entropy fit. |
| fig1h-sniff-frequency-by-state | reproduced | Cell 16: foraging 10.70 Hz (SD 1.54), rearing 8.09 Hz (SD 1.44). KS test with p < 0.001 and foraging higher in 32 of 33 rats. The minor component (5.45 Hz, SD 1.75) and amplitude 0.90 also match. |
| fig1i-foraging-near-food | reproduced | Cell 18: 1,167 trials from 10 rats, exactly as in the paper. In the final 7 s, P(forage) is 0.60–0.85 against P(rear) ≤ 0.03; Spearman ρ = −0.32, p = 1.3e-4. |
| fig1j-rearing-near-wall | reproduced | Cell 20, 5 cm bins, per-rat regression: rearing slope +0.106 (p = 5e-11), foraging slope −0.384 (p = 2e-5). Across-rat means also give p < 0.001 for both. With 10 cm bins the foraging slope fails. |
| fig2abc-yaw-breathing-coherence | reproduced | Cell 29: the rule holds in 15 of 17 rats and pooled (8–12 Hz all significant; mean 0.077 against 0.021 at 1–5 Hz). SLR087 has 582 windows, the paper's count, so it is likely the paper's example rat. |
| fig2d-yaw-locked-both-states | not_reproduced | CW and CCW pass the 2 SE rule everywhere. The sum control fails: it exceeds 2 SE in foraging (egocentric 8.8 against 4.4; allocentric −10.9 against 3.1) and in allocentric rearing. This holds under every reading run, including the cross-correlation reading (b). |
| fig2d-yaw-lag-difference | not_reproduced | Cell 25: foraging minus rearing lag is −1.6 ms (CW), +0.8 (CCW), −0.4 (mean), against 11 ± 1.1. The slow-component reading in cell 23 gives 0 and −2 ms. Foraging does not lag rearing, so the partial clause also fails. |
| fig2d-cw-ccw-balance | reproduced | Cell 27, peak reading: egocentric index +0.0012 (target −0.004 ± 0.018), allocentric −0.0064 (target −0.017 ± 0.028). The epoch reading misses (−0.06). |
| fig2e-pitch-phase-shift | not_reproduced | Cell 31: the shift is 0.74–0.83 π for every reading of P and for 4 s and 5 s segments, so it matches neither π ± 0.1 nor π/2 ± 0.05. The onset-triggered check runs opposite to the paper: the peak is at −22 ms in foraging and +16 ms in rearing. |
| fig2d-roll-state-dependent | reproduced | Cell 33: foraging modulation 19.5 deg/s, above 2 SE; rearing 10.5 deg/s, not above 2 SE. It passes on the criterion, but weakly (problem 9). |
| figs1-neck-locked-to-head | reproduced | Cell 37: all five muscles are significant at 11 Hz and in 8–14 Hz, and also with head-torso yaw velocity. Segment counts are 1808/2043/3014/2574/1451 against 1803/2039/3013/2557/1435. |
| fig3e-neck-onset-modulation | reproduced | Cell 44: all five muscles are modulated in foraging. SM is larger in rearing (pooled; 6 of 7 rats). CM, CT, SP and BC are larger in foraging (pooled; per rat 7/8, 11/11, 10/10, 7/7). |
| fig4d-orofacial-timing | reproduced | Cell 46: NL lags later in rearing by 22–34 ms (3 of 3 rats), DN by 24–54 ms (7 of 7). The VI change has median 0 and absolute value ≤ 12 ms, smaller than both. |
| fig5a-neck-subgroups | not_reproduced | Cell 48, pooled: 1 of 4 conditions hold with π/8 bins and 2 of 4 with π/16; partial needs 3. Condition 2 (CT/SP/BC) fails per rat too (3/11, 5/10, 2/7). |
| fig5b-neck-coherence-significant | reproduced | Cell 39: at least 0.905 of each band is significant for all five muscles in both states. Rearing segments are 67/74/158/111/116 against 67/74/158/110/115. |
| fig5b-neck-phase-shifts | not_reproduced | Cell 41: SM (0.98 π) and CM (0.94 π) are within tolerance. SP (0.84–0.88), BC (0.70–0.76) and CT (0.40–0.45, against 0.5 ± 0.05) are not. Two of five is below the partial threshold of three. |
| fig5c-orofacial-activation-phase | not_reproduced | Cell 50: the VI mode is not in the first third of inspiration, and DN has a single local maximum within inspiration, so the DN finding that partial requires fails. The per-rat DN foraging modes lie in expiration in 6 of 7 rats. |
| fig5d-orofacial-phase-shifts | partially_reproduced | Cell 41/52: DN shift 0.648 π is within 0.65 ± 0.065. VI (0.14–0.19) and NL (0.34–0.37) miss π/4 but are below 0.5 π. Window counts match the legend (648/72, 288/55, 1669/122). |
| figs2ab-dn-unilateral | reproduced | Cell 56: unilateral fraction 0.449 in foraging against 0.374 in rearing under reading (a), and 0.343 against 0.253 under (b). Both are below 0.5 and higher in foraging. Coherence is lower in foraging (0.62 against 0.81), the expected direction. |
| figs2c-dn-ct-order | reproduced | Cell 58: both states are significant across the band. The phase is +0.50 π in foraging (DN lags) and −0.51 π in rearing (DN leads), with the sign confirmed on a delayed copy. Segments are 842/87, exactly as in the paper. |
| figs2d-ipsilateral-whisk-nose | reproduced | Cell 60: ipsilateral exceeds contralateral for both turn directions in VI 4 of 4 rats and DN 2 of 3. |
| fig6bc-two-yaw-clusters | reproduced | Cell 66, π/8 bins: CW modes 0.98 and 4.12 rad, CCW 1.37 and 4.12, all within π/4. With π/16 bins both top modes fall in expiration, so the result is fragile. |
| fig6de-inward-on-inspiration | reproduced | Cell 68: 16 rats significant for both directions under every window, and the median direction holds (CCW INS +12.1° against EXP −5.7°; CW INS −12.8° against EXP +2.9°). |
| figs3ab-rearing-less-evident | reproduced | Cell 70, window (b): CCW p ≈ 0; CW p = 0.080. The KS statistic is smaller in rearing (0.17 against 0.39; 0.086 against 0.34). Counts 283/486/418/439 are within 10% of 269/458/400/424. |
| figs3cdef-other-features | reproduced | Cell 72, window (b), directions pooled: 5, 11 and 16 rats significant, matching exactly. Windows (a) and (c) give 5/12/16. |
| figs3f-expiratory-turns-faster | reproduced | Cell 74: EXP median speed is above INS in 17 of 17 rats; pooled 207 against 125 deg/s. |
| figs3g-bilateral-coactivation | not_reproduced | Cell 62, per rat: the zero-lag peak holds in CT for only 1 of 6 rats (Pearson) or 3 of 6 (covariance), and the CM side peaks for 1 of 2. Only the per-rat reading was run. |
| model-neck-three-oscillators | reproduced | Cell 77: Γ_B = 19.19 rad/s. Γ_N = −13.33 rad/s, taking the rearing ω_B with the sign from mutual inhibition. |
| model-nose-two-oscillators | reproduced | Cell 79: Γ_B = 11.79 rad/s. |

No claim is treated as blocked. I queried the archive: version 0.230515.0530 has 990 assets (495 NWB, 495 AVI) from 33 subjects, which matches cell 1.

**B. Problems**

1. [does not affect a conclusion] Cell 23 (`TA`, `res2d`): CW and CCW snippets are assigned by the sign of the velocity at the onset sample itself. That selection forces a peak at lag 0 whatever the timing relative to breathing. I checked this on synthetic data: `L.triggered` at random events on band-limited noise, split by sign at the event, gives a lag-0 peak of 0.114 against a 2 SE of 0.0018. So the main fig2d table cannot show locking, and it pins the cell 25 lags near 0. The slow-component reading (also in cell 23) avoids this bias and gives the same outcomes: locking holds, and the lag difference is 0 or −2 ms. That reading should be the evidence.
2. [affects a conclusion] Coherence reading C(b), with inspiration onsets as a point process, is never run (cells 29, 31, 39, 41, 52). The claims file says "the outcome is the one both give". This leaves fig2abc, fig2e, fig5b-neck-coherence-significant, fig5b-neck-phase-shifts and fig5d incomplete. The near misses (CT at 0.448 π against 0.45–0.55; VI and NL in fig5d) could change under it.
3. [affects a conclusion] Cell 62 (figs3g) runs only the per-rat reading; the pooled reading (opening comment R) is missing. The Pearson and covariance peaks also disagree sharply with no explanation (CT SLR096: 206 against 2 ms; SLR102: 164 against −2 ms). That points to a flat Pearson curve or an error. The session type rule here (`r != "SLR119"`) also differs from `CODE_RT` and cites no script.
4. [affects a conclusion] `interval_peaks` (cells 64 to 72) also requires the interval to the next yaw peak to be 8 to 14 Hz. That rule is from the code; the claims criterion does not give it, and no variant drops it. fig6bc already fails with π/16 bins, so this extra selection could decide it.
5. [does not affect a conclusion] Cell 48 (fig5a): the per-rat reading checks conditions 1 and 2 but not 3 and 4. I recomputed from the printed per-rat modes. Foraging group difference −0.76 π (condition 3 holds), rearing −0.40 π (condition 4 fails), so 2 of 4 hold and the outcome is unchanged.
6. [does not affect a conclusion] Cell 50 (fig5c) runs the pooled reading only. The per-rat DN modes printed in cell 48 fail anyway.
7. [does not affect a conclusion] Cell 27 does not report the trial counts in `expected` (254 and 471). Counts are taken over all foraging samples, not over trials.
8. [does not affect a conclusion] Egocentric analyses (cells 23, 25, 27) use 16 rats in foraging against the legend's 17, because `CODE_RT` gives SLR115 h sessions. Allocentric rearing uses 32 rats against the legend's 31.
9. [does not affect a conclusion] Cell 33 judges the rearing roll "absence" against a wide 2 SE (up to 16.8 deg/s), and its mean excursion (10.25) is as large as in foraging (10.15). The coherence variant gives significant roll–breathing coherence in rearing (0.041 against confC 0.018, over 90% of the band). The outcome follows the criterion but is weakly supported.
10. [does not affect a conclusion] Cell 23: the sum test `(np.abs(m) > se).any()` checks 201 lags with no correction. The foraging excursions are about twice 2 SE, so the result stands.
11. [does not affect a conclusion] Cell 31: the onset-triggered pitch timing (foraging −22 ms, rearing +16 ms) is the reverse of the paper's description, and the notebook does not discuss it.
12. [does not affect a conclusion] Cell 12: in most fits the middle Gaussian mean stays at its start value of 0. Both Nelder-Mead and fminsearch take a 0.00025 first step for zero entries, so this matches the authors' code. The fit still moves between local minima across variants (rows 8 and 10).
13. [does not affect a conclusion] Some quantities the criteria ask for are not reported: the VI rise and fall times (cell 46), the fig3e onset counts against the legend's example rats (cell 44), and how many rats and files enter fig1j after files without tracking are skipped (cell 20).

The claims file reads the cited passages correctly. I compared it with the paper on the Figure 2E π/2 against π, the 11 ms lag sentence, the Figure 2D legend and the model equations (23), (24), (30) and (31), and found no misreading.

**C. What I could not check**

- The authors' MATLAB scripts and README are not in my materials. That covers the column map, `EMG_MAP`, `FIG5_CHANNELS`, the `CODE_RT` session choices, the S2C channel list, window (c), and the inter-peak-interval rule. Quoting the relevant script lines in the notebook, or a hash of the README table, would have let me check them.
- Thermocouple polarity: every phase claim assumes the signal rises during inhalation (Figure 1D legend). No output tests this against the data. Per-rat inspiration and expiration durations would help; the printed inspiration end at about 0.71 π is plausible but not decisive.
- Whether the paper's "sum" means the equal-weight sum of the CW and CCW mean curves. That curve, with its SE, is not printed. Because CW epochs outnumber CCW (143,884 against 128,637), a weighted mean could keep a residual peak.
- C(b) coherence results for the five coherence-with-breathing claims.
- The fig6bc phase densities themselves, and the modes without the inter-peak-interval rule.
- The figs3g averaged curves (Pearson and covariance) per rat and pooled, which would explain the lag disagreement.
