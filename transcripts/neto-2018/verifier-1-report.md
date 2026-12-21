**A. Outcomes**

| Claim | Outcome | Reason |
|---|---|---|
| fig1d-gold-impedance-unstable | blocked (data_missing) | I listed the bucket myself. `evi-1/live` holds only the 15 recording tar.gz files, the docs, `checksums.md5` and `filelist.txt`. Both xlsx files have one sheet, and `orig/` holds only an old description. There are no 1 kHz impedance values anywhere. |
| fig1e-pedot-impedance-stable | blocked (data_missing) | Same as above. |
| fig2b-impedance-values | blocked (data_missing) | Same as above. Cell 16 also finds no file whose name mentions impedance. |
| fig2c-saline-noise | reproduced | Cell 21: pristine 5.61 (paper 5.7 ± 0.4), PEDOT 3.82 (3.9 ± 0.4), reduction 32.0% (30 ± 3), Mann-Whitney p = 6.8e-17 with PEDOT lower. The SD reading (0.44, 0.36) matches the stated ± 0.4; the SEM reading (0.06, 0.05) does not. |
| fig2c-saline-rms-median-similar | reproduced | Cell 23: ratio of mean sigma_RMS to mean sigma_Median is 1.002 (pristine) and 1.007 (PEDOT), well inside the 10% margin. Per channel it ranges 0.988 to 1.033. |
| fig2d-thermal-noise | blocked (data_missing) | There are no impedance spectra in the archive (checked as above). No part can be tested. |
| electronic-noise | reproduced | Cell 25: sigma_Median 1.98 µV and sigma_RMS 2.05 µV, both within 2.0 ± 0.1. All 32 channels are below 4 µV, so the two channel readings are identical. |
| fig2h-urethane-noise-reduced | reproduced | Cell 27: pristine 8.39 (8.4 ± 0.4), PEDOT 5.81 (5.8 ± 0.5), reduction 30.7%, p = 3.4e-17, which is below 0.0001. The SDs (0.39, 0.47) match the stated spreads. |
| fig2h-ketamine-noise | reproduced | Cell 29: pristine 15.52 (15.4 ± 1.2), PEDOT 15.00 (14.8 ± 1.3). The "likely preserved but masked" part is interpretive and not judged. It is consistent with the output: a 0.53 µV difference against 1.79 µV in saline, with PEDOT lower in 5 of 6 recordings. |
| fig2h-ketamine-noisier-than-urethane | reproduced | Cell 31: ketamine is higher for both types (15.52 vs 8.39, 15.00 vs 5.81). The distributions do not overlap. |
| fig2h-rms-exceeds-median-in-vivo | reproduced | Cell 33: 4 of 4 groups, and every one of the 288 channel values. |
| units-sorted | blocked (data_missing for reading a; reading b not run) | No sorting files exist in the archive (cells 16–17; confirmed by my own listing). The "103" in cell 4 is DataSummary.xlsx's copy of Table S1, not a reproduction. Reading (b), a fresh Kilosort run, is possible with the deposited raw data. The notebook calls it too_large but gives no evidence for that (see B1). |
| fig2i-largest-p2p-electrode-type | blocked (depends on units-sorted) | No units. It would be testable under reading (b) of units-sorted. |
| fig2i-p2p-similar | blocked (depends on units-sorted) | Same as above. |
| voltage-divider-loss | reproduced | Cell 35: 7.14%, 0.76% and 18.75%. The 0.76% is outside the ±0.1 tolerance, but the criterion explicitly accepts a value that rounds to the printed one, and it rounds to 1%. |

Totals: 15 claims, of which 9 are reproduced and 6 are blocked.

**B. Problems**

1. [affects a conclusion] units-sorted, cell 0 table and cell 18. The too_large reason for reading (b) comes with no timing, resource estimate or attempted run. The deposited raw data (about 11 GB compressed, 11 in vivo recordings of 9–17 min) is what reading (b) needs. Blocking it may be justified, but as recorded it is an unsupported statement. It decides the outcome of three claims (units-sorted and both fig2i claims).
2. [does not affect a conclusion] Cells 12–15, channel 3 on probe P2. Its saline noise (5.39 µV) sits inside the uncoated range, yet it is kept as PEDOT, as the paper's code does. The notebook reports variants without it (cells 21 and 27), and every outcome is unchanged. This is handled well.
3. [does not affect a conclusion] Cells 21, 27 and 29, statistics. The Mann-Whitney tests treat 48 or 96 channel values as independent. In fact they are the same 16 electrodes per type on one probe, re-measured in 3 (urethane) or 6 (ketamine) recordings, so the p-values are inflated. This follows the paper's criterion, and the urethane and saline effects are so large that the outcomes stand. Separately, the unjudged ketamine p = 0.0036 should not be read as evidence that the paper's Fig. 2H marking is right or wrong.
4. [does not affect a conclusion] Cell 8, sampling rate. The shorted recording shows no amplifier band edge below 9 kHz (−2.6 dB at 9 kHz), so its stated 30 kHz is not confirmed by the spectrum. The rates of the in vivo files rest on their ReadMes alone. A rate error would shift the filter band only modestly.
5. [does not affect a conclusion] electronic-noise, cell 25. The channel SD is 0.29 µV, which matches neither the stated spread of ±0.1 nor the SEM of about 0.05. The criterion tests only the mean, so the outcome stands. The meaning of the paper's ±0.1 is left unexplained.
6. [does not affect a conclusion] Cell 18 states that the paper's kampff-lab.org data link returned a 404. That check was not run in the notebook, so the statement is unverifiable from the record.

Helper check: I ran `evi1.noise_per_channel` and `evi1.bandpass` on synthetic white noise (10 µV through 0.195 µV/bit at 30 kHz). sigma_Median came out at 9.59 µV and sigma_RMS at 9.59 µV, against an expected 9.66 µV for that band. The filter is at −3 dB at 250 Hz and at 0.95 × Nyquist. Both behave correctly.

The signed reading of the int16 P3 file (no offset) is supported by its ReadMe, its loading code and its median of 0. I found no misreading of the paper in the claims file. The filter band (250 to 9,500 or 14,250 Hz), the n values per group, and the voltage-divider formula from Fig. S5D all match the paper's text.

**C. What I could not check**

- Whether reading (b) of units-sorted is really infeasible. A timed Kilosort run on one recording, or a stated resource estimate, would settle it.
- Whether Fig. 2H marks the ketamine pristine-vs-PEDOT comparison as NS, given the notebook's p = 0.0036. Only the figure image would show it, and it is not supplied.
- The mean values printed in parentheses in Fig. 2C and 2H, which would let the sigma_RMS comparisons be checked against the paper's own numbers. The figure image would be needed.
- The true sampling rate of the shorted recording. A spectrum of that file out to 15 kHz over more than its first second would have let me check it.
- The kampff-lab.org link. Running that request inside the notebook would have recorded the result.
