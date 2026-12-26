**Basis for this report**
- The claims file has 22 claims. The notebook marks all 22 as tested and none as blocked.
- My outcomes are 20 reproduced, 1 partially reproduced and 1 not reproduced.
- Cell numbers are 0-based positions in the .ipynb, counting markdown cells.
- D1 is the open delay detail. Reading (a) means the archived markers are already corrected; reading (b) applies the 54 and 70 ms shift.

## A. Outcomes

| Claim id | Outcome | Reason |
|---|---|---|
| fig2a-decoding-above-chance | reproduced | Cell 17: 72.41% (paper 72.13). This is above the code's level of 64.1% and the exact binomial level of 66.7%. Reading (b) gives 71.94%. 27 of 36 participants are above chance. |
| fig2a-asr-no-effect | reproduced | Cell 19: 71.20% without and 72.41% with ASR, Z = 0.79, p = 0.43 (paper Z = 0.84, p = 0.4). It is also non-significant under D1 (b) (p = 0.61) and with the paper's fixed pair (p = 0.28). |
| fig2b-group-hyperparameters | partially_reproduced | Cell 21: the best window is 95 to 140 ms as reported, but lambda is 10^-3 instead of 10^-2. The reported pair is second, one segment of 1080 behind. D1 (b) gives 20 to 65 ms and would not reproduce. |
| figs1-asr-power-change | reproduced | Cell 23, 2 to 8 Hz: 73.03% below 0.1 dB (paper 73.41) and 5.67% above 3 dB (paper 6.12, tolerance 0.612). In the 8 to 12 Hz variant the second value, 5.14%, is outside tolerance. |
| fig2c-individual-hyperparameters-better | reproduced | Cell 25: 82.87% against 72.41%, Z = 5.12, p = 3.1e-07 (paper 82.59%, Z = 5.04). The individual value is a maximum over a grid containing the group pair, so it cannot be lower. |
| fig2d-nested-cv-group-better | reproduced | Cell 27: group accuracy is 68.1 to 69.2% and individual 65.1 to 66.1% over five seeds, with Z from -2.80 to -3.52 and all p ≤ 0.0051. Both are below their standard values. The effect is weaker than the paper's Z = -3.88, and p < 0.001 holds in only 3 of 5 seeds. |
| fig3a-isc-same-higher | reproduced | Cell 31: t = 7.70, p = 4.9e-09 (paper 8.24). All six variants give t from 7.6 to 8.7. |
| fig3a-isc-same-higher-33-of-36 | reproduced | Cell 33: 32 of 36, within the tolerance of 3.3. The variants give 33 or 34. |
| fig3c-components-1-2-higher | reproduced | Cell 35: t = 7.78 and 5.22, both p < 1e-5. This holds in every variant. |
| fig3c-component-3-no-difference | reproduced | Cell 37: t = 1.87, p = 0.07; the code's filter order gives p = 0.20. The result is fragile, because one 512 MB ASR variant gives p = 0.021. The 64 MB default of version 2.4, which the paper names, decides. |
| fig3c-components-above-chance | reproduced | Cell 39: in the same condition, components 1 and 2 (0.0033, 0.0037) exceed chance (about 0.0026) and component 3 (0.00095) does not. This fits readings (a) and (c) in all five seeds. Reading (b) fails, since nothing exceeds chance in the other condition. |
| fig3b-classify-left | reproduced | Cell 41: 92.26%, within 9.783 of 97.83 and above the computed chance of about 65.6 to 66.0%. The code's filter order gives exactly 97.83%. |
| fig3b-classify-right | reproduced | Cell 43: 78.64% (paper 80.05), above the computed chance of 65.3 to 66.3%. |
| figs2-patterns-similar | reproduced (rests on an assumption) | Cell 45: by eye, the sign-aligned maps agree rank by rank. The weakest match is component 2, all against left (\|r\| = 0.70), where the upper left-ear electrodes differ. Left against right, which share no participants, gives 0.84 to 0.87. |
| disc-isc-less-above-chance-than-cap | reproduced | Cell 47, same condition: 32 of 36 against 41 of 41 participants, and 2 against 3 components. Both cEEGrid counts are also lower under readings (b) and (c). I confirmed the quoted cap EEG sentences in Rosenkranz et al. (2021). |
| fig4b-entropy-decreases | reproduced | Cell 51: rho = -0.826, p = 1.8e-08 (paper -0.81). Using all 16 channels gives -0.818. |
| figs3-entropy-individual | reproduced under reading (b) only | Cell 53: 13 decreases, 3 increases and 20 with no significant change, against 12, 3 and 21 in the figure. The Results text (12, 5, 19) fails on increases. I recounted the supplementary panels as 12, 3 and 21. |
| fig4c-alpha-increases | reproduced | Cell 55: rho = 0.818, p = 3.4e-08 (paper 0.82). |
| fig5-gain-isc-correlate | not_reproduced | Cell 57: rho = 0.077, one-sided p = 0.33 (paper 0.3, p = 0.04). It is positive but not significant, so it also misses the partial criterion. The code's filter order gives 0.144, p = 0.20. Only 1 of 16 printed combinations meets the criterion. |
| figs4a-gain-entropy-none | reproduced | Cell 59: rho = -0.305, p = 0.070 (paper -0.22, p = 0.19). All 12 runs give p from 0.066 to 0.086, so the absence is close to the threshold. |
| results-gain-entropy-none-within | reproduced under D1 (a) | Cell 61: 0 of 36 participants have p < 0.05 under (a), in every channel set. Under (b) it is 1 or 2 of 36, which would be not reproduced. The outcome depends on D1. |
| figs4b-isc-entropy-none | reproduced | Cell 63: rho = 0.051, p = 0.77 (paper 0.06, p = 0.73). All variants give p ≥ 0.56. |

## B. Problems

I found no coding error that changes an outcome.

1. **[affects a conclusion] D1 decides two claims (cells 7, 8, 21, 61).**
   - fig2b and results-gain-entropy-none-within change outcome under reading (b).
   - The choice of (a) is an inference, because neither the README nor the sidecars mention a delay. It is a reasonable one: the N1 falls at about 105 ms in both studies, where uncorrected markers would put it near 160 and 175 ms.
   - The decoding optimum of 95 to 140 ms under (a) supports it too.
   - Both conclusions should state this dependence.

2. **[affects a conclusion] The fig5 result varies with preprocessing (cell 57).**
   - Rho runs from -0.013 to 0.327 across the printed combinations.
   - The one combination meeting the criterion (rho = 0.327, p = 0.026) joins D1 (b), the code's filter order and 512 MB of ASR memory. D1 (b) is the less supported reading, and 512 MB is not the version 2.4 default.
   - "Not reproduced" stands. The conclusion should add that the notebook's 95% interval for a rho of 0.3 with 36 participants, -0.04 to 0.58, includes the value found. This is a failure to recover the correlation and does not show it is absent.

3. **[does not affect a conclusion] Artifactual channels do not match the paper (cell 49, `bad_channels`).**
   - The paper reports one channel in each of three participants. The notebook flags 5 to 9 participants depending on the draw, sometimes with two channels each.
   - The cell prints the flags without noting the mismatch.
   - The thresholds and window rules match `clean_channels.m`. Every entropy outcome is the same for all five draws and for all 16 channels.

4. **[does not affect a conclusion] Chance levels were computed for the main variant only (cells 39, 47).**
   - The circular-shift levels exist only for the Methods' filter order, although the code's order is a declared variant.
   - The variant means in cells 35 and 37 suggest the same pattern, but this was not tested.

5. **[does not affect a conclusion] The cap EEG component count for the other condition is an interpretation (cell 47).**
   - The value 1 comes from "only the first component was clearly above chance", which is a verbal description.
   - Readings (b) and (c) depend on it. Reading (a) does not, and it is enough for the claim.
   - The samples also differ, 41 against 36 participants. For reading (a) this is harmless, because all 41 cap participants were above chance.

6. **[does not affect a conclusion] The Octave comparison is asserted without output (cell 12).**
   - The text reports agreement of about 1e-11 for the decoder and 1e-8 uV for ASR, and says the comparison is not run there.
   - It covers one participant and does not mention `bad_channels`, `pmtm`, the filters or the ISC functions.

7. **[does not affect a conclusion] Fourteen participants do not pass the alignment control individually (cell 14).**
   - The control supports the block, envelope and side labels for the group (20.5 of 30 segments, 15 expected). The notebook discloses the limit.

**Checks that found no problem**
- **Source comparison:** I read `ceegrid.py` against the paper's code (v1.1), mTRF-Toolbox 2.1 and clean_rawdata at the cited commit. The lag rounding, regularization matrix, tie-breaks, single-segment error index, shrinkage, ISC formulas, entropy bins and 64 MB default all agree.
- **Synthetic tests:**
  - Cross-validation matched a brute-force version to within 1e-12, and nested held-out counts matched for the one hyperparameter pair tried.
  - A known lag of 109 ms was recovered in the 95 to 140 ms window.
  - ISC was near zero on noise and separated the groups when a signal was added.
  - `signed_rank` matched SciPy.
  - ASR removed an inserted burst and left the clean data before it unchanged.
- **Leakage:** the scored participant is excluded from the ISC projections, and held-out segments are excluded from nested selection and training. The optimism of standard cross-validation is part of the paper's method.
- **Claims file:** I found no place where it misreads the paper. Its notes on the 8 to 12 Hz against 2 to 8 Hz conflict, the 5 against 3 increases and the one-sided test in fig5 are correct.
- **Archive:** snapshot 1.0.2 lists 308 files, with the envelopes and `subj_info.mat` present and no audio, as the notebook says.

## C. What I could not check

1. **Real-data intermediates.** I did not download recordings or re-run the notebook, so values such as the ASR output and N1 latencies are taken from its outputs. Printing the Octave comparison from cell 12 would cover the decoder and ASR.
2. **How close the flagged channels are to the threshold.** `process` computes the share of low-correlation windows (`low`), but the notebook never prints it. Printing it per flagged channel against the 40% limit would show whether the mismatch in B3 comes from the random draw.
3. **Strength of the D1 evidence.** Cell 7 prints N1 latencies without amplitudes or waveforms. A plot of the average beep response per study with its standard error would let a reader judge the troughs.
4. **Source of the fig5 discrepancy.** The paper gives no per-participant values. A table of gain, chosen hyperparameters and ISC effect per participant would allow comparison with the published Figure 5 and show which participants drive the change between variants.
5. **Sum-score chance levels.** Cell 47 prints only the counts above chance. The levels appear only as lines in the cell 39 figure, for the first seed. Printing them would let the 32 and 10 be checked.
6. **The paper's main figures.** They were not in the materials, so the chance line in Figure 2A and the maps in Figure 3D were checked only through the text, legends and code.
7. **Protocol documents and attempt record.** `docs/protocol.md`, `docs/archives/` and the attempt record were not in the directory. I followed the instructions in the request and took the claim count from the claims file.
