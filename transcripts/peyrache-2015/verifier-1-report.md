**Verifier report, round 1: doi:10.1038/nn.3968**

I decided outcomes from the printed outputs. "Lab" means the stored `is_hd_cell` flags. hd-a and hd-b are the criterion's two fit readings.

## A. Outcomes

Tally over the 35 claims: 23 reproduced, 7 partially reproduced, 5 not reproduced, 0 blocked.

| Claim | My outcome | Reason |
|---|---|---|
| recording-sample | reproduced | 7 mice, 42 sessions, 21 with both structures, 3 mice with both (cell 24, reading a). |
| supptable1-per-animal | reproduced | hd-b gets 8 of 10 HD counts within 10%, exactly the threshold; hd-a gets 7. The lab flags' 10 of 10 is not independent (B1, B2). |
| hd-cell-fraction | reproduced | hd-b: 256/721, 117/357, session mean 0.439, PoS 0.328, all within tolerance. The session selection is fitted (B2). |
| hd-fraction-hd-shanks | reproduced | 0.687 (lab), 0.676 (hd-a) and 0.738 (hd-b), against 0.71 ± 0.071. |
| ensemble-sizes | reproduced, lab flags only | 8.34 ± 5.07 and 5.29 ± 2.83. Under hd-a the PoS mean is 4.19 and under hd-b 5.57, both outside 4.5–5.5. |
| sleep-duration | reproduced | 5.005 ± 0.943 h under reading (a). |
| adn-pos-peak-rate | reproduced | Median ratio 3.02, p = 2.2e-14. |
| adn-pos-hd-information | reproduced | Means 1.404 and 1.050 bits/spike, p = 4e-8. |
| supfig2a-unimodality | not_reproduced | The closest reading gives 13.6% and 27.0%, against 10.8–13.2% and 28.8–35.2%. No reading puts either fraction in range. |
| fig2a-rates-preserved | reproduced | Lab r = 0.79–0.93 throughout. The hd-a and hd-b PoS values (0.61–0.70) pass only the 0.5 threshold. |
| fig2b-pair-correlations-preserved | reproduced | All r ≥ 0.82 for every pair type, state and reading. |
| fig2f-sws-tenfold-faster | partially_reproduced | Ratios are 12.5 (ADn) and 5.6 (PoS), outside 9–11. Both exceed 5, with SWS faster in most pairs and p < 0.05. |
| fig2f-rem-similar-to-wake | reproduced | Median ratios 0.98 and 1.18. See B9 on limit-bound fits. |
| fig2e-decoded-speed | partially_reproduced (marginal) | SWS/wake never exceeds 6.4. REM/wake is in band for PoS (0.83) and pooled at step b (0.70), but ADn alone (0.61) fails both parts. |
| decoding-tracks-hd | reproduced | Cross-validated error 11.3° and 16.2°, limit 30°. The chance level of 90° matches the claims file. |
| fig3a-packet-60-degrees | partially_reproduced | All nine Pearson tests pass at p < 1e-6 (lab). The crossing is in 54–66° for only 4–6 of 9 combinations, and no reading passes everything. |
| fig3a-adn-stronger-than-pos | partially_reproduced | Under rate-a, p = 5.9e-5, 5.5e-5 and 1.1e-4: below 0.05 but above the text's 1e-5. Under rate-b all are ≤ 2.5e-10, which would be reproduced (B3). |
| supfig5-rate-independent | not_reproduced | The region effect never reaches p < 1e-7 in 48 readings (best 1.4e-7, where the rate effect is also significant). |
| fig3b-packet-coherence | reproduced | Coherence with the decoded reference is 0.22–0.68 in every structure and state, above 0.05. The test is lenient (B10). |
| fig4b-noise-correlations | reproduced | ADn-ADn and pooled pairs are positive at 0° and negative at 60° in all 24 readings. PoS-PoS alone is not significant under lab, rate-a. |
| fig4c-noise-adn-vs-pos | reproduced | Lab, rate-a, ±50 ms, raw: p = 6.7e-6 and 7.7e-9, with ADn most extreme in both groups. |
| fig4d-ole-near-bayesian | partially_reproduced | Covariance beats signal in 20/20 ADn and 10/10 PoS ensembles. PoS covariance error is 1.37 times Bayes, outside the 25% margin. |
| fig4e-ole-covariance | not_reproduced | ADn ratio 0.397 fits neither 0.5 ± 0.05 nor 0.67 ± 0.067, and ADn against PoS gives p = 0.082. The direction agrees. |
| fig5b-sleep-tuning-similar | reproduced | All median correlations are ≥ 0.83. |
| fig5b-adn-decoded-tuning | reproduced (fragile) | Only lab with window bins passes all three states (REM p = 0.034). The other five combinations fail REM, and hd-b also fails SWS. |
| fig5d-adn-predicts-pos-reliably | reproduced | p = 2.8e-15, 1.5e-14 and 4.9e-14, n = 86. |
| fig5e-readout-windows | partially_reproduced | 178, 67 and 159 ms (wake, SWS, REM), against 123, 79 and 133. SWS is shortest, but no median is within tolerance. |
| fig5e-adn-predicts-pos | partially_reproduced | Without an intercept, wake (p = 5e-3) and SWS (5e-11) hold with the largest gap in SWS. REM does not (p = 0.24). |
| fig6a-fast-oscillation | reproduced (conditional) | Peaks at 154, 162 and 138 Hz lie inside 117–176. SWS moves to 250 Hz if one duplicate-unit pair is kept (B4, B5). |
| fig6b-adn-synchrony | reproduced | Pooled p = 2.6e-32; each state p ≤ 3.1e-7; the mean falls with offset (different shanks). |
| fig7-adn-pos-connections | not_reproduced | 4.17% is in range, but PoS to ADn is 0.447% (limit 0.385%). No reading has both overall fractions in tolerance, which even "partial" needs. The strong asymmetry is present. |
| fig7c-adn-triggered-pos-lfp | reproduced | 5.3 dB above jitter, p = 2.4e-17, 19 of 20 sessions. |
| fig7d-same-preferred-direction | reproduced | n = 14, Rayleigh p = 2.7e-5, Wilcoxon p = 0.67. All four variants agree. |
| fig7e-driven-pos-hd-information | reproduced | 1.111 against 0.574 bits/spike, p = 0.031, n = 10 and 160. With scored states only, p = 0.08 (n = 6). |
| fig7e-interneurons-no-difference | not_reproduced (weak) | p = 0.032 on the Methods' baseline. The difference is 0.009 bits/spike, and the jitter baseline gives p = 0.09. |

**Blocked claims.** The notebook treats none as blocked. The DANDI API lists 42 assets at the pinned version. The Mouse28-140314 file is only 28 MB, consistent with its stated lack of LFP. The th-1 checksum list has no archive for Mouse28-140314 or Mouse32-140820, as the notebook says.

## B. Problems

1. **[affects a conclusion]** Lab flags used as the first reading (`HD_SETS`; cells 26, 32, 78).
   - The criterion names only hd-a and hd-b. The stored flags are the lab's own result, so matching 242 and 111 with them tests nothing.
   - ensemble-sizes and fig5b-adn-decoded-tuning hold only with these flags. The notebook says so.

2. **[affects a conclusion]** Session selection fitted to the paper's numbers (cell 22).
   - The 29 thalamic sessions were chosen to match Supplementary Table 1's cell and HD counts. The ADn total of 242, and the mean of 242/29, are therefore largely built in.
   - Using all sessions, hd-cell-fraction fails under every HD set.
   - The caveat appears for supptable1-per-animal but not for hd-cell-fraction or ensemble-sizes.
   - Mouse24 has two equally good subsets. The first is taken and the other is never run.
   - The three-day rule is cited to "Head direction cells"; it is in the paragraph just before "Recording sessions".

3. **[affects a conclusion]** The case for rate-a is incomplete (cells 64, 70).
   - rate-a matches Fig. 3a's totals, but the paper's Fig. 4c ADn-ADn counts (96 and 200) match rate-b (96 and 201), not rate-a (73 and 153).
   - For pairs under 60° the paper has 345 and 55. rate-a gives 307 and 40, rate-b gives 388 and 116, and neither fits.
   - fig3a-adn-stronger-than-pos turns on this choice, and the notebook does not mention the conflicting evidence.

4. **[affects a conclusion]** The 0.5 Hz rule is not applied in the fine correlograms (cells 88–92, 96).
   - The Methods apply it to "all cross-correlation analyses". `cells(k, "ADn")` is used unfiltered, and this is not stated.
   - That gives 1,249 waking pairs, against 970 in the paper. The count is never compared with the expected 970 ± 97.
   - fig6b has ample margin. fig6a's SWS peak is sensitive to single pairs, so it needs the check.

5. **[affects a conclusion]** fig6a depends on one post-hoc exclusion (cell 90).
   - Dropping units 18 and 20 of Mouse17-130129 is reasonable (91% coincident spikes) and is disclosed. It still moves SWS from 250 to 162 Hz.
   - The peak frequency alone does not show oscillation. In my synthetic test, a single non-oscillatory zero-lag peak gave a band peak of 214 Hz at 0.5 ms s.d. and 110 Hz at 1 ms. Widths in between could therefore land in 117–176 Hz.

6. **[affects a conclusion]** The interneuron class does not match the paper (`waveform_features`, cell 94).
   - It gives 158 interneurons against 92, and 29 undetermined.
   - Undeclared choices are the wavelet's √scale normalisation, the 400–3,000 Hz search range, the padding, and `buzcode_mean_waveform` over `lab_mean_waveform`.
   - On synthetic spikes, removing the √scale factor shortened durations by about 16–23% and changed one of six classes.
   - fig7e-interneurons-no-difference rests on this class. The pyramidal parts of fig7 and fig7e-driven could also move.

7. **[affects a conclusion]** A named reading is skipped for fig5e-adn-predicts-pos (cell 80).
   - Reading g-c (all cells as targets) is run for ADn to PoS but explicitly excluded for PoS to ADn, and this is not stated.
   - The intercept decides the outcome: with it, positively predicted REM gives p = 0.040 and all states hold. This is disclosed. No intercept follows the Methods.
   - Predicted ADn targets number 92, 72 and 91 by state, against 62 in the paper. The notebook does not discuss this.

8. **[does not affect a conclusion]** OLE variants are misdescribed (cells 57, 59; `waking_decoders`).
   - `_c` is the mean-subtracted (covariance) form and the base form is the raw second moment. The text says the reverse.
   - `signal_d` puts the actual smoothed-count second moment on the diagonal, not "independent Poisson variance".
   - `cov` and `signal_d` are indistinguishable (11 of 20, p = 0.43). The gain therefore comes from the diagonal, not from pairwise noise correlations, which undercuts the paper's interpretation.

9. **[does not affect a conclusion]** Speed fits at the grid limit (cells 48, 50). 14% of ADn and 25% of PoS pairs hit the limit in some state. Ratios without them are printed for SWS but not for REM, where two fits at the same limit could give a ratio near 1.

10. **[does not affect a conclusion]** The coherence test is weak (cell 72).
    - Waking coherence with the decoded reference is about 0.5 by construction, because waking packets are ranked against themselves.
    - The added null exceeds 0.05 on the mean in several cases (PoS SWS 0.29–0.32). Only the median separates signal from null, and not for PoS SWS with the correlation distance (0.121).

11. **[does not affect a conclusion]** LFP coverage (cell 104, `triggered_lfp`). "Two chunks spread over the recording" are in fact the first and last chunks, because of `linspace(0, nch-1, 2)`. These are probably mostly pre- and post-sleep, so waking may be nearly absent.

12. **[does not affect a conclusion]** Lab flags only for fig3b, 5d, 5e, 6 and 7. This is disclosed as a time limit. The marginal results (fig5e REM, fig7e) are untested under hd-a and hd-b.

**Checks that passed**
- On synthetic data, the closed-form speed kernel matched Monte Carlo within 0.007, and speeds of 20, 60 and 400 deg/s were recovered.
- The von Mises fit, decoder, connection direction and wavelet frequency were all correct.
- One-step GLM weights matched full convergence (0.26862 bits/spike both ways), and an unrelated target gave negative information.
- Cross-validation folds are contiguous and tuning curves exclude the test fold. I found no leakage that matters.
- I found no place where the claims file misreads the paper.

## C. What I could not check

I did not re-run anything on the real data. These outputs would settle the open points:

1. **fig6a, 6b, 7:** results with the 0.5 Hz rule applied (rate-a and rate-b).
2. **fig6a:** the mean z-scored correlogram per state, to show side peaks rather than one central peak, and a leave-one-pair-out range of the peak frequency.
3. **fig7, 7e:** the duration and trough-to-peak scatter, with class counts under both wavelet normalisations and with `lab_mean_waveform`.
4. **fig2f REM:** median ratios without limit-bound fits.
5. **fig5e:** PoS to ADn with all ADn cells as targets, and the number of ADn cells predicted in at least one state.
6. **Session selection:** key results with Mouse24's other subset (131217, 131218).
7. **fig7c:** spikes per brain state in the LFP chunks read, or a run that includes a waking chunk.
8. **Figure-only values:** the r insets of Fig. 2a,b, the Fig. 4d errors and the Fig. 6c band are not in the supplied text, so I could not compare them.
