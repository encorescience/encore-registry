**A. Outcomes** (29 claims in the claims file: 25 reproduced, 4 partially reproduced, 0 not reproduced, 0 blocked)

| Claim | Outcome | Reason |
|---|---|---|
| `fig2-peaky-thresholds-same` | reproduced | Means are 1.41 and 1.57 dB, both within tolerance; t(24) = −0.75, p = 0.46 (cell 26). I re-ran this from the raw files and got the same numbers. All four file choices give p ≥ 0.44. |
| `behavior-participant-link` | reproduced | 25 of 25 participants have a usable file, and 24 of 25 have one from the day of their EEG. Shifted numbers give 0 to 4 of 25 (cell 28). |
| `fig3-clear-abr-all-conditions` | reproduced | Grand-average peaks are at 7.3 to 7.5 ms. The lowest waveform SNR is 5.4 dB, so all 25 exceed 0 dB in every condition (cell 33). This rests on the claims file's 0 dB assumption. |
| `fig3-waves-i-and-iii-visible` | reproduced | The clean average has a wave I maximum at 3.1 ms and a wave III shoulder at 5.8 ms, both far below wave V (cell 35). "Present in most participants" is not established (B4). |
| `fig3-wave-iii-amplitude-not-latency` | reproduced | Amplitude falls at each step under both measures. Latency changes by −0.1 ms, against +0.2 ms for wave V (cell 37). That margin is one sample. |
| `fig4a-amplitude-means` | reproduced | B2 gives 0.144, 0.103, 0.079 and 0.049 µV, all within tolerance. B1 fails all four (cell 39), but one reading is enough. |
| `fig4a-amplitude-falls-every-participant` | reproduced | 25 of 25 under both rules, for B1 and B2 (cell 41). |
| `fig4a-amplitude-snr-effect` | reproduced | p < 1e-15 under all readings. B2 gives 0.1576 and −0.0454, within tolerance (cell 43). |
| `fig4a-amplitude-gender-effect` | reproduced | Main effect p ≤ 0.008 and interaction p ≤ 0.0062 under all four readings, with estimates within tolerance (cell 45). |
| `fig4a-oldest-have-small-responses` | reproduced | 3 of 3 are among the four smallest under every reading (cell 47). |
| `fig4a-two-thirds-reduction` | reproduced | 0.659 to 0.680 under all readings (cell 49). |
| `fig4b-slope-proportional-to-clean-amplitude` | reproduced | r = −0.95 to −0.99 under all readings (cell 51). Part of this is built in, but r = −0.88 without the shared point. The choice of test is an assumption. |
| `fig4b-normalized-amplitude-snr-effect` | reproduced | p ≤ 6e-21 for B2 and ≤ 3.5e-20 for B1. B2 gives 0.999 and −0.288, within tolerance (cell 53). |
| `fig4b-normalized-amplitude-no-gender-effect` | reproduced | B1 with C1: gender p = 0.58, interaction p = 0.26 (cell 55). The other readings agree. |
| `fig4c-latency-means` | partially_reproduced | 7.348, 7.416, 7.452 and 7.664 ms rise at each step, but the first three are 0.22 to 0.25 ms too short (cell 57). |
| `fig4c-latency-rises-every-participant` | partially_reproduced | 24 of 25 slopes are positive. Participant 20 is flat at 7.2 ms (cell 59). |
| `fig4c-latency-snr-effect` | partially_reproduced | p = 0.034 (C1) and 0.037 (C2), positive slope. The intercept (7.176) and slope (0.151) are both outside tolerance (cell 61). |
| `fig4c-latency-longer-in-males` | reproduced | p = 0.012 and 0.013; +0.383 ms, within tolerance (cell 63). |
| `fig4c-latency-slope-no-gender-difference` | reproduced | C1 interaction p = 0.54 (cell 65). The SE of 0.105 is over five times the paper's, because of participant 6. With that pick changed, p = 0.56 and the SE is 0.017. |
| `fig5b-waveform-snr` | reproduced | 15.83, 15.48, 14.75 and 11.81 dB, difference 4.01 dB; all within tolerance (cell 67). |
| `fig5a-fast-recording-clean-to-minus3` | reproduced | 90% times are 2.77, 3.10 and 2.99 min, and the longest is 4.64 min (cell 69). |
| `fig5a-recording-time-minus6` | reproduced | 7.78 and 8.66 min, both within tolerance (cell 71). |
| `fig5a-median-under-2-min` | reproduced | 0.82, 0.72, 1.11 and 1.90 min (cell 73). |
| `extreme-snrs-amplitude-slope` | reproduced | 99.6% under B1 and B2 (cell 75). |
| `extreme-snrs-latency-slope` | reproduced | 99.9%, inflated by participant 6; 95.7% with that pick changed, still within tolerance (cell 77). |
| `inner-snrs-predict-poorly` | partially_reproduced | Amplitude is 37.8% (B1) and 35.1% (B2), within tolerance. Latency is 5.3%, outside 7.2 to 8.8. Both are below half and below the extremes (cell 79). |
| `fig6a-amplitude-slope-no-correlation` | reproduced | B1 line: r = +0.02, p = 0.91 (cell 81). |
| `fig6b-normalized-slope-no-correlation` | reproduced | B1 slope: r = −0.06, p = 0.76 (cell 83). |
| `fig6c-latency-slope-no-correlation` | reproduced | r = +0.002, p = 0.99 (cell 85). |

For the three Figure 6 claims, the 95% intervals run from about −0.4 to +0.4. They show no detected correlation, not evidence of none.

No claim is treated as blocked. The archive's file list (2,248 files) has no behavioral files, as the notebook says. Those files are in the authors' repository, and I read them there.

**B. Problems**

1. **[affects a conclusion] One pick dominates the latency results (cells 30, 57 to 61, 77, 79, 85).**
   - Participant 6 at −6 dB is picked at 10.9 ms, against 7.5 to 7.6 ms in that participant's other conditions. The two candidate peaks are 15.6 and 14.9 nV.
   - This pick doubles the latency slope (0.151 against 0.075) and inflates the extreme-condition figure.
   - The notebook discloses it and shows a repick. The 9.5 ms cut-off is the author's own choice, and the notebook does not say so.
   - No outcome in table A changes with the repick, but the reported sizes do.

2. **[affects a conclusion] The latency mismatch comes from the paper's description, not the derivation (cells 57, 59, 61).**
   - With the deposited code's picking, its 0.8 ms delay and participant 6 repicked, the means are 7.604, 7.640, 7.684 and 7.732 ms. The model gives 7.463 and 0.058. These match the paper.
   - The write-up should attribute the three partial latency outcomes to the Methods and the code disagreeing.
   - Under that same best-matching pipeline only 22 of 25 slopes are positive (participants 2, 14 and 20 are not). "All 25" is therefore less well supported than the main count of 24 suggests.

3. **[does not affect a conclusion] The Figure 5A results depend on extrapolation (cells 69 to 73).**
   - The claims file fixes the code's method, 30 min divided by the linear SNR. The Results wording, "the point in the acquisition", also fits growing numbers of trials.
   - That variant gives longest times of 7.5 to 8 min for the three easier conditions and 11.5 min at −6 dB. The medians are 2.0 min at −3 dB and 3.0 min at −6 dB.
   - All three Figure 5A claims would fail or weaken under it, so the conclusion should say so.

4. **[does not affect a conclusion] "Present in most participants" is untested for waves I and III (cell 35).** Local maxima are as common or more common with shuffled pulses: clean gives 24 and 18 participants, shuffled gives 20 and 24. The criterion excludes this count, but the conclusion should not claim that part. The −6 dB wave I "maximum" at 2.7 ms sits on the window edge.

5. **[does not affect a conclusion] Edge picks (cell 30).** Four of 100 picks fall on the 6.8 ms edge (participants 3, 15 twice, and 18), so those latencies are limits, not peaks. The notebook lists them but does not discuss their effect.

6. **[does not affect a conclusion] The amplitude gender effect depends on the ANOVA type (cell 45).** Type I with uncorrelated random effects gives p = 0.10 (B1) and 0.09 (B2). The claims file calls this a variant. It should be mentioned.

7. **[does not affect a conclusion] Behavioral file choice for participant 2 (cells 26, 28, 81).** The two files differ by about 5 dB. The second-file choices give SEMs closer to the paper's, and they flip the sign of r in Figures 6A and 6B toward the printed values. The first file, which the criterion takes, is the one from the EEG day. All p values stay well above 0.05.

8. **[does not affect a conclusion] Claims file.** I found no misreading of the paper that changes an outcome. The extreme-slope tolerances extend above 100%, so only their lower bounds have any effect.

Code checks that passed:
- The helper matches the linked scripts on filters, pulse placement, weighting, deconvolution, the shuffled reference, waveform SNR, picking and slopes.
- `Lmm` matches statsmodels on estimates and standard errors for C1 and C2 on synthetic data. Its C1 F tests equal the ordinary t² tests.
- Synthetic tests of `waveform_snr`, `pick_wave_v` and `Accumulator` recovered the known values.
- I found no typed-in results, no unit error and no train/test leakage; no claim uses a trained model.

**C. What I could not check**

- **Protocol:** `docs/protocol.md` and `docs/archives/` were not in my directory. I used your instructions and the claims file.
- **EEG derivation from raw data:** I did not re-run it. The close match to the paper's waveform SNR and B3 values supports it. Saving the 25 × 4 responses would allow a direct check.
- **lmerTest equivalence:** I had no R, so the Satterthwaite degrees of freedom for C2 and the singular fits are unchecked. A table of lmerTest output on the 100 amplitudes and latencies would settle this.
- **Participant 6 and the edge picks:** the notebook has no individual waveforms. Plots of participants 3, 6, 15, 18 and 20 with picks marked would show whether they are valid.
- **"All 25" from the mixed model:** the notebook does not print how many model-based participant latency slopes are positive. That count would show whether the paper's statement could rest on model coefficients.
