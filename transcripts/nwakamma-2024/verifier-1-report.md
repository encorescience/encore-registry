# Verifier report, round 1: Nwakamma et al. (2024), OPENNEURO:ds003522 v1.1.0

My outcomes for the 25 claims are 17 reproduced, 3 partially reproduced, 5 not reproduced and 0 blocked. They use the notebook's main reading: both eyes-closed blocks, Methods order, Welch over joined segments, 1 Hz grid, one fit per region. The most reading-dependent outcome is `suppfig3-frontal-electrodes-drive`.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| table1-cohort-matched | reproduced | Cell 25: n 58/32, age 29.60/29.59 (p 0.997), female 22/16 (p 0.375), days 10.21. All are within tolerance and neither test is significant. |
| table1-education-differs | reproduced | Cell 29: 13.48 against 14.78 years, Welch p 0.023. It also holds for the 56/32 set and the EEG subset. |
| supptable1-preprocessing-quality | reproduced | Cell 31: p 0.338, 0.169 and 0.169. The control good-channel SD (7.28 against 4.01 in the paper) is inflated by sub-024. |
| suppfig1-model-fit | reproduced | Cell 33: mean R2 0.9920/0.9912 (whole brain) and 0.9916/0.9899 (FP), lowest 0.9576. It would be partial with Welch within segments, where one participant is at 0.925. |
| aperiodic-whole-brain-no-difference | reproduced | Cell 35: p 0.334 and 0.304, and not significant under any reading. The log odds are positive where the paper's are negative. |
| aperiodic-fp-no-difference | reproduced | Cell 37: p 0.477 and 0.591, and not significant under any reading. The sign is again opposite to the paper's. |
| peak-counts | not_reproduced | Cell 39: 2.86/2.65 (whole brain) and 3.23/3.04 (FP). Only one of four means is within tolerance; the 0.5 Hz grid gives two (partial). |
| group-peaks-alpha-beta1 | reproduced | Cell 41, reading (a): 9.97 and 20.72 Hz (mTBI), 10.39 and 20.13 Hz (control). Reading (b) fails for mTBI, but the criterion accepts either. |
| table2-whole-brain-periodic-no-difference | not_reproduced | Cell 43: beta bandwidth p 0.022. With Welch within segments, alpha frequency is significant instead (p 0.048). Four other readings give no significant measure. |
| fig2-fp-alpha-frequency-slower | reproduced | Cell 45: 9.837 against 10.476 Hz, log odds 0.699 (0.158 to 1.374), p 0.023. Only "last block only" loses significance (p 0.223). |
| table2-fp-other-periodic-no-difference | reproduced | Cell 47: the smallest p under any reading is 0.22. |
| suppfig3-frontal-electrodes-drive | not_reproduced | Cell 49: frontal p 0.161, parietal p 0.044, with the larger difference in the parietal ROI. This is the reverse of the claim. It depends on the reading (B1). |
| alpha-slowing-outside-canonical-band | reproduced | Cell 51: three mTBI participants are below 8 Hz in FP (5.16, 7.77, 7.98) and four in the frontal ROI. |
| supp-theta-power-increased | reproduced | Cell 55: whole brain p 0.023, FP p 0.023, log odds negative. It is significant under every reading. |
| supp-fp-beta1-power-decreased | partially_reproduced | Cell 57: log odds 4.34, positive and within 9.183 ± 8.68, but p 0.480. |
| supp-other-relative-power-no-difference | reproduced | Cell 59: smallest p 0.295 in the main reading and 0.078 across all readings. |
| supp-canonical-alpha-peak-slower | not_reproduced | Cell 61: over 8 to 12 Hz p is 0.081 (whole) and 0.143 (FP); over 9 to 12 Hz, 0.218 and 0.274. The direction holds. Both regions are significant only on the 0.5 Hz grid over 8 to 12 Hz. |
| whole-brain-alpha-difference-disappears | not_reproduced | Cell 63: the canonical difference is not significant (p 0.081 or 0.218), so there is none to disappear. The parameterized difference (0.421 Hz) is no smaller than the canonical one (0.367 or 0.247 Hz). |
| fp-alpha-slowing-more-pronounced | reproduced | Cell 65: 0.640 Hz against 0.322 or 0.201 Hz. The Hz comparison holds under every reading shown. |
| fig3-composite-lower | reproduced | Cell 69: log odds 1.068, p 0.040, means 0.608/0.968. |
| fig3-fluency-lower | reproduced | Cell 71: log odds 0.851, p 0.037, means 0.455/0.867. |
| table3-control-memory-no-difference | reproduced | Cell 73: p 0.234 and 0.292. |
| fig4-alpha-by-time-composite | partially_reproduced | Cell 78: b 0.023 per session, p 0.436, positive and within 0.049 ± 0.047. Without the one influential participant b is 0.087, p 0.050, which is still partial. "First block only" is significant (p 0.038). |
| fig4-simple-slopes | partially_reproduced | Cell 80: the mean and +1 SD slopes are significant (0.0012, 0.0037), but so is -1 SD (0.0337). The paper's pattern appears in three other readings and without sub-009. |
| fluency-no-interaction | reproduced | Cell 82: b -0.002, p 0.957, and not significant under any reading. |

**Blocked claims:** the notebook treats none as blocked, and I agree. The archive API lists 96 session 1 `.fdt` files. That fits the notebook's 44 mTBI, 26 control and 25 chronic participants plus one duplicate. sub-027 and sub-028 have the same file id, and no other EEG file is duplicated. The other 14 mTBI and 6 control recordings are not in this snapshot.

## B. Problems

1. **[affects a conclusion]** Cells 22, 23 and 49, open detail B2. The claims file names no main reading for joined against within-segment Welch, yet the notebook makes "joined" the main one without giving a reason.
   - The choice decides suppfig3. Within segments gives frontal p 0.017 and parietal p 0.180, which is reproduced.
   - It also decides suppfig1, which goes from reproduced to partial.
   - "Joined" is defensible, because 50% overlap of 2 s windows has no meaning inside a 2 s segment. This should be stated as an assumption, with the dependence shown.
2. **[affects a conclusion]** Cell 49, suppfig3. The result is unstable under small changes.
   - 63 channels or CPz restored: neither ROI is significant and the frontal difference is larger, which is partial.
   - First block only: reproduced.
   - The control count below 8 Hz (cell 51) goes from 1 to 0 with within-segment Welch, while the control frontal mean rises from 10.11 to 10.51 Hz. One control's peak selection may drive this. A firm "not reproduced" needs that caveat.
3. **[affects a conclusion]** Cell 43, table2 whole brain. The failure rests on beta bandwidth in 40 mTBI and 22 control participants, because eight have no beta peak. It is one of six uncorrected tests and disappears under four readings. The criterion still gives not reproduced, but it is weak evidence against the paper.
4. **[affects a conclusion]** Cells 78 and 80. sub-009 (alpha 5.16 Hz, near the edge of the search range) has a Cook's distance of 1.14 in the composite model. It moves the interaction from b 0.087 to 0.023 and changes the simple-slope outcome from reproduced to partial. Keeping it follows header D, but the conclusion must say so.
5. **[does not affect a conclusion]** Cells 3, 4 and 27. Exclusion is uneven. Control 3053 is dropped for earlier TBIs, while 3024 (pre-existing TBI), 3004 and 3056 (no loss of consciousness) and five people outside 3 to 14 days are kept.
   - The match to the printed means in cell 27 supports the paper having kept them.
   - No sensitivity run applies the paper's stated criteria.
   - Participant 3034 (new TBI between sessions 2 and 3) is not discussed for the longitudinal models.
6. **[does not affect a conclusion]** Cells 75, 78 and 82. Every random-slope fit is singular. Header F2 asks for the intercept-only fit beside each, but it is shown only for "main" and "first block only". For the main reading the two agree.
7. **[does not affect a conclusion]** Cells 53 and 61. The mean-of-log-power variant (B3) is not run for the canonical measures. Cells 63 and 65 also leave out the per-channel reading, although cells 43, 45 and 61 contain its numbers.
8. **[does not affect a conclusion]** Cell 53. Neither form of relative power gives the paper's six-band sum (1.0 and about 0.85, against 0.962/0.941), so the paper's definition is not recovered. Theta and the null bands agree under both forms.
9. **[does not affect a conclusion]** Cells 11 and 15, `process`. VEOG is submitted as a 64th EEG channel, found bad in all 70 participants, interpolated, and included in the average reference. This is argued from the paper's text, and the 63-channel variant is shown. That variant does change suppfig3 (item 2).
10. **[does not affect a conclusion]** `wavelet_clean`, `_bayes_threshold`. MATLAB's `wdenoise` is replaced by a reimplementation, and the helper module says so. It has not been compared with MATLAB or HAPPE output.
11. **[does not affect a conclusion]** Cells 18 and 19. sub-024 has 38 of 64 channels bad, including all six FP electrodes, so its FP spectrum is entirely interpolated. Only fig2 is repeated without it (p 0.023).
12. **[does not affect a conclusion]** Power. The EEG tests have 70 participants against the paper's 88. The non-significant results for canonical alpha, beta1 and the interaction have intervals that include the paper's estimates. They should be described as not confirmed, not as contradicted.

**Claims file:** I found no misreading of the paper. The numbers I compared with the text and the supplement match. Its notes on copying errors in Table 2 and on unequally spaced simple slopes are correct.

**Helper tests on synthetic data:**

| Function | Result |
|---|---|
| `bandpass` | Half gain at 0.5 Hz, about 1 from 1 to 100 Hz, zero at DC |
| `clean_line` | Removes 60.1 and 120 Hz, leaves 50 Hz unchanged |
| `wavelet_clean` | Removes a burst, keeps 10 Hz power |
| `bad_channels` | Finds the noisy and the flat channel, no others |
| `interpolate` | r 0.998 with the true signal |
| `keep_segments` | Rejects the planted segment, plus two of 59 noise segments |
| `fooof_fit` | Recovers planted peaks at 9.6 and 20 Hz |
| `mixed` (random slope) | Matches statsmodels on b, SE and covariance; false positive rate 3% in 300 simulations |

The notebook's own check of the logistic model against statsmodels (cell 76) also agrees. There is no train/test split, so leakage does not arise. The paper states no chance level for a selection.

## C. What I could not check

- **Fidelity to HAPPE 3.3.** I did not compare the port with the MATLAB source or its output. HAPPE's own output for one or two participants, beside the port's bad channels, kept segments and spectra, would settle it.
- **Which participants drive suppfig3.** A per-participant table of frontal and parietal alpha frequency under both Welch readings would show it.
- **Effect of sub-024 beyond fig2.** The whole-brain Table 2, suppfig3 and canonical alpha models without it would show it.
- **Effect of the paper's stated inclusion criteria.** fig2, fig3 and fig4 without 3004, 3024, 3056 and those outside 3 to 14 days, and fig4 without 3034's session 3, would show it.
- **Satterthwaite degrees of freedom against lmerTest.** One lmerTest fit of the main model would settle it. The normal-approximation p-values are nearly identical, so I expect no change.
- **Values in the scores sheet and the raw recordings.** I did not download data, so I relied on the notebook's printed checks.
