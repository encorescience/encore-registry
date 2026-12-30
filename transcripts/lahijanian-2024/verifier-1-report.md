**Verifier report, round 1: doi:10.1038/s41598-024-63727-z on OpenNeuro ds005048 v1.0.1**

The claims file has 27 claims, and the notebook tests all of them. My outcomes are 18 reproduced, 7 partially reproduced, 2 not reproduced and 0 blocked. "Main" is the notebook's first row: deposited signals, O2a/O3a linear power, filter a.i.w1, O5a, O6a, O7a, O8a. Bracketed numbers are cell indices.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig1a-psd-peak-40hz | reproduced | [18] The rise is 3.94 dB, t = 6.91, p = 8e-8. The 38–42 Hz maximum is at 40 Hz in the stimulus and 39.45 Hz at rest. All readings agree. |
| fig1b-topography | reproduced | [20] Reading (a) holds, 2.80 against 1.67. Reading (b) fails everywhere: P8 ranks 3rd and P3 13th. |
| discussion-temporal-lower | reproduced | [22] T7/T8 0.78 and T7/T8/P7/P8 1.67, against 2.74, 2.55 and 3.28. All readings agree. |
| fig1c-es-fz-stimulus-vs-rest | reproduced | [24] t(32) = 6.39, p = 3.5e-7 (paper 6.95). All readings agree. |
| fig1c-es-variability | reproduced | [26] 7 participants fall within the rest range and 6 exceed twice the mean. 7 of 16 readings give partial (see B7). |
| fig2b-rest-f2p-highest | reproduced | [30] t = 6.44 against P2P and 7.41 against F2F. All readings agree. |
| fig2b-f2p-increase | reproduced | [32] t = 4.35, p = 1.3e-4 (paper 4.90). All readings agree. |
| fig2b-p2p-increase | **not_reproduced** | [34] t = 1.97, p = 0.057 under the main reading. It is significant under three deposited-signal filters (p = 0.028, 0.011, 0.0017) and under none of the `rejected` ones. This rests on the filter assumption (B1). |
| fig2b-f2f-no-increase | reproduced | [36] p = 0.888, difference 0.0006, CI [-0.0078, 0.0090]. |
| fig2c-order-of-enhancement | reproduced | [38] 0.068 > 0.0098 > 0.0006. One of 10 readings gives partial. |
| fig2c-only-40hz | partially_reproduced | [40] 40 Hz is the largest for both sets. The ratio is 4.52 for F2P but 1.36 for P2P, below the required 2. |
| fig2c-rest-f2p-all-bins | reproduced | [42] 89 of 89 bins, in every row run. |
| fig2c-theta-alpha-peaks | reproduced | [44] 6 of 6 peaks in band. F2F in the stimulus sits on the 8 Hz edge. `rejected` gives 4 of 6. |
| fig2d-er-f2p-correlation | reproduced | [48] r = 0.845, within 0.894 ± 0.0894. 24 of 40 linear readings give partial. |
| fig2d-er-p2p-correlation | reproduced | [50] r = 0.544, just inside the lower limit of 0.5355. Only 10 of 40 linear readings agree, so this is fragile. |
| fig2d-er-f2f-no-correlation | reproduced | [52] r = 0.017, p = 0.92. The smallest p in any variant is 0.12. |
| fig3-sources-overlap-dmn | partially_reproduced | [56] Six named regions over the rest of cortex 1.63; DMN over the other networks 0.75. The DMN part fails in all 72 rows. Superior frontal is 0.28 of the cortical mean. |
| fig3-majority-parietal | reproduced | [58] Parietal has 12 of 33 ICs, the largest lobe, so only reading (b) holds. Reading (a) fails everywhere (largest share 0.39). 16 of 48 readings give not reproduced. |
| fig4a-stimulus-above-rest-each-trial | reproduced | [62] 6 of 6 trials and 10 of 10 neighbouring pairs, for both sets. |
| fig4a-f2p-highest-throughout | reproduced | [64] 1701 of 1701 windows, smallest margin 0.014. 4 of 10 readings give partial. |
| fig4a-no-cumulative-effect | reproduced | [66] No positive slope in any reading. The ten-trial variant shows a significant F2P decline (p = 0.0024). |
| fig4b-onset-latency | **not_reproduced** | [70] (a) 2.8 s and 2.6 s; (b) 6.2 s and 15.4 s. None is within 5 ± 1 or 4 ± 1. F2P (b) misses by one 0.2 s sample. The 40 readings split 13 not, 18 partial, 9 reproduced. |
| fig4b-offset-decay | partially_reproduced | [72] Both sets undershoot. Returns are 6.6 s and 14.6 s, against 10 s and 5 s. This partial carries little evidence (B3). |
| fig4b-p2p-faster | partially_reproduced | [74] The P2P rise is faster by a single sample (2.6 s against 2.8 s). Its return is slower (14.6 s against 6.6 s). |
| fig4b-f2f-separates-ad | partially_reproduced | [78] F2F counts are 1/42/21. MCI–AD exceeds Normal–MCI, but Normal–AD does not. Reading (b) is also partial. |
| fig4b-f2p-p2p-separate-mci | partially_reproduced | [80] P2P (5/54/10) meets both comparisons. F2P (35/1/55) meets only one. |
| fig4b-group-order | partially_reproduced | [82] P2P is ordered 0.540 < 0.546 < 0.578. In F2P, AD (0.669) is above Normal (0.638). No rank-sum p is below 0.09. |

No claim is treated as blocked. I checked the archive through its API. It holds 183 files in each version, and only `CHANGES` and `dataset_description.json` differ, as cell 12 says.

## B. Problems

1. **[affects a conclusion] The filter passband decides several outcomes ([34], [40], [70], [74], [82]).**
   - The paper supports both ±0.5 Hz ("on both sides") and 0.5 Hz-wide bins. The claims file makes ±0.5 Hz (w1) the main reading.
   - With the other main settings kept, the narrower a.i.w2 changes these claims:

   | Claim | Main (w1) | a.i.w2 |
   |---|---|---|
   | fig2b-p2p-increase | not | reproduced |
   | fig2c-only-40hz | partial | reproduced |
   | fig4b-p2p-faster | partial | reproduced |
   | fig4b-group-order | partial | reproduced |
   | fig4b-onset-latency | not | partial |
   | fig4a-f2p-highest-throughout | reproduced | partial |

   - a.i.w2 also comes closest to the paper's printed statistics overall:

   | Statistic | a.i.w2 | Paper |
   |---|---|---|
   | F2P increase, t | 4.70 | 4.90 |
   | P2P increase, t | 3.42 | 3.53 |
   | ER–F2P, r | 0.893 | 0.894 |
   | ER–P2P, r | 0.614 | 0.595 |
   | ER–F2F, r | 0.235 | 0.247 |

   - The authors may well have used it. The outcomes above follow the claims file's rule, but the two "not" results should be reported as dependent on this assumption, not as plain failures.

2. **[affects a conclusion] The cleaning choice also decides outcomes ([13], [34], [40], [44], [48], [50], [62], [82]).**
   - O1 favours rejecting bad dipoles, but also says to use already preprocessed recordings as deposited. The notebook follows the second instruction, which is reasonable and is stated.
   - Under `rejected` with the main filter, fig2c-only-40hz and fig4b-group-order become not reproduced. The theta/alpha, ER–F2P, ER–P2P and fig4a-stimulus-above-rest claims become partial.
   - `rejected` leaves only 4 to 17 ICs per participant for 19 channels [15]. F2F rest PLV rises from 0.29 to 0.43. Reduced rank probably inflates PLV here, and the notebook does not discuss it.

3. **[affects a conclusion] The undershoot test in fig4b-offset-decay barely discriminates (`time_to_return`, [72]).**
   - It asks whether the minimum of about 100 noisy samples falls below a baseline.
   - On synthetic smoothed noise with no undershoot, both sets passed in over 99% of 2,000 runs, with or without a stimulus step.
   - "Partial" is therefore close to the floor for this criterion. The observed dips are 0.010 (F2P) and 0.014 (P2P). The flaw is in the claims file's rule, and the notebook applies it faithfully.

4. **[affects a conclusion] Latencies are read from noisy curves without uncertainty (`time_to_maximum`, [70], [74]).**
   - Reading (a) accepts any one-sample local maximum above the plateau mean. On pure smoothed noise its median is 0.8 s.
   - Across readings F2P (a) runs from 1.4 to 6.4 s and P2P (a) from 0.2 to 5.2 s.
   - The "faster rise" in fig4b-p2p-faster is one 0.2 s step.

5. **[does not affect a conclusion] The spectrum was not run under every reading ([14], `analyse`).** Under `rejected`, the 89-bin spectrum uses only the main filter. Four O4 readings are therefore missing for fig2c-only-40hz, fig2c-rest-f2p-all-bins and fig2c-theta-alpha-peaks, although the claims file asks for all. The notebook states this. The adopted outcomes do not depend on them.

6. **[does not affect a conclusion] Reading counts are not comparable between claims (`verdicts`).**
   - dB rows are counted for the Figure 1 and Figure 3 claims and for the F2F correlation [52]. They are left out for the F2P and P2P correlations [48, 50].
   - There, only the range of r is printed for dB (F2P 0.515–0.847, P2P 0.119–0.616).

7. **[does not affect a conclusion] Some "partial" readings of fig1c-es-variability are forced by arithmetic ([26]).** With 81 samples the ES cannot exceed 8.89, and with 161 it cannot exceed 12.61. Twice the mean is 9.58 and 13.58 under the deposited O3b linear readings, so that part cannot be met.

8. **[does not affect a conclusion] O2 (b) compares unequal resolutions (`spectra`).** The stimulus uses 40 s segments and rest uses 20 s. This raises a 40 Hz line's density and ES in the stimulus only. Reading (a) does not have this problem.

9. **[does not affect a conclusion] The "superior frontal" region is a narrow, unstated choice (`NAMED`).** It uses AAL codes 2101/2102 only and omits the medial and orbital superior frontal regions. The parietal regions drive the six-region ratio, so the partial outcome is unlikely to change, because the DMN part fails regardless.

10. **[does not affect a conclusion] The Figure 3 claims lack a baseline ([56], [58]).** No unweighted density or lobe share of all ICs is shown, so parietal concentration cannot be tied to entrainment rather than to where ICA dipoles usually fall.

11. **[does not affect a conclusion] Dataset inconsistencies are reported but not followed up ([4], [7], [9]).**
    - ASR cutoffs range from 3 to 10 and are unevenly spread over groups, although the paper says all data were preprocessed "identically".
    - The one-minute pre-task rest is absent.
    - The event clock is supported for the group but not for 16 of 35 individual recordings.

**Checks that passed**
- **PLV code:** `plv20`, `plv_course` and `site_phase` match brute-force computation to better than 1e-6 on synthetic data.
- **Site pairs:** the counts are 15, 200 and 15, and the sites match Supplementary Table 2.
- **Rank-sum:** the switch between exact and approximate p follows MATLAB's rule.
- **Selection:** the 33 participants and their groups match Supplementary Table 1.
- **Windows:** stimulus and rest PLV both use 20 s windows, so window length does not bias the contrast.
- **Provenance:** I found no hard-coded results. No model is trained, so leakage does not arise. The paper states no chance level.
- **Claims file:** I found no misreading of the paper's text. Its notes on the paper's internal contradictions are correct.

## C. What I could not check

- **Protocol and archive pages:** `docs/protocol.md` and `docs/archives/` were not in my directory, so I worked from the task text.
- **Order of decisions:** cell 13 says the main reading was chosen before outcomes were compared. No output can show this; a dated record would.
- **Placeholder dipoles:** some DIPFIT files store a second dipole at [0 0 0], which `select_sources` would count as a half-weight source at the origin. Printing the number of two-dipole ICs and any all-zero rows would settle it.
- **Whether all ICs are present in every recording:** exact back-projection is shown for 3 of 35 only. The history check covers all 35, but only for `pop_subcomp`. A 35-row table of IC count, rank and reconstruction error would settle it.
- **Uncertainty of the latency claims:** a bootstrap over participants of the rise and return times would show whether 2.8 s against 2.6 s, or 6.6 s against 14.6 s, means anything.
- **Effect of rank on PLV under `rejected`:** a table of rest PLV against ICs kept would show it.
- **Source baseline:** unweighted density ratios and lobe shares of all ICs would show whether the parietal excess is specific to entrained ICs.
- **Published figures:** I did not view them, so I could not check the claims file's "by eye" statements about Figures 1 to 4.
