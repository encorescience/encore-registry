# Verifier report, round 1: curic-2024

The claims file has 53 claims. The notebook tests 47 and blocks 6. My outcomes are 21 reproduced, 18 partially reproduced, 8 not reproduced and 6 blocked.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1c-qw-pcf-zero-crossing | reproduced (marginal) | Cell 25: only one of five values is inside 6 to 10, the mean of the recordings' crossings in centred bins (6.10). The others are 5.99, 5.78, 5.67 and 5.26. See B1 and B2. |
| qw-avalanche-rate | reproduced | Cell 27, reading (b): 11.9 (SD 6.3) per second against 13 ± 6. |
| fig1d-qw-size-exponent | reproduced | Cell 29: tau is 1.195. The geometric mean ratio is 10^3.58, which passes. The median, 10^3.33, does not, and neither do the other three domain readings. |
| s2-qw-duration-exponent | reproduced | Cell 31: alpha is 1.79 (0.33). The "most avalanches" domain gives 2.31. |
| qw-scaling-relation | reproduced | Cell 33: gamma is 0.301, predicted 0.346, and 10 recordings hold at one sigma (SD/code/s/overlap). With likelihood errors and the code's formula, 2 to 4 hold. |
| fig1d-space-shuffle | partially_reproduced | Cell 35: the domain departs more (0.72) than the tail (0.41). The plotted tails are parallel but offset by a factor of about 2.5, so the criterion's "tails together" is not met. |
| temporal-shuffle-system-sized | reproduced | Cell 37: one avalanche holds a share of 1.0000 and spans every segment, under five seeds. |
| fig2b-lowdose-pcf-unchanged | not_reproduced | Cell 39: pentobarbital is outside the QW band (-1.9, 1.7 and 2.1 SD). Several crossings are below 6. |
| fig2c-lowdose-size-exponents | partially_reproduced | Cell 41: all three means are within tolerance. The isoflurane ratio (10^3.66 to 10^3.79) and the ketamine ratio (above 10^4) are not below QW. |
| lowdose-duration-exponents | partially_reproduced | Cell 43: isoflurane (1.63) and ketamine (1.96) pass. Pentobarbital (1.34) fails. |
| lowdose-scaling-relation | partially_reproduced | Cell 45: the counts 6/6, 5/7 and 3/3 match under SD/code/s/quadrature. Predicted gamma fails for isoflurane (0.56) and pentobarbital (0.10). |
| fig2d-lowdose-ks-distance | partially_reproduced | Cell 47, reading (b): three of four means pass. Ketamine (0.078) fails and is below QW. |
| lowdose-size-exponent-not-different | reproduced | Cell 49: no Holm-corrected p is below 0.05 on the companion data under any domain reading. The lowest is 0.0546. |
| lowdose-ks-only-pentobarbital-differs | not_reproduced | Cell 51: pentobarbital p is 0.083 (Holm 0.25) under reading (b) and 0.62 under (a). |
| surgical-two-dynamical-modes | blocked (data_missing) | The filtered signal is public for one QW recording, and three ketamine recordings are absent. |
| s3-lowdose-phase-space-like-qw | blocked (data_missing) | Same missing signal. The deconvolved QW traces are themselves not Gaussian (cell 53). |
| fig3b-surgical-pcf | partially_reproduced | Cell 55: isoflurane is far below the band in the first bin (0.048 against 0.103) but above it at 5 pixels (+11.7 SD). The criterion covers all distances below the crossing. Ketamine and pentobarbital fall less. |
| fig3c-ketamine-characteristic-size | reproduced | Cell 57: local maximum at S = 1.06, density 0.856 against 0.012 for QW. |
| fig3c-isoflurane-fewer-large | reproduced | Cell 59: density is below QW in 26 of 30 and 14 of 18 bins, and both shares are smaller. |
| table1-surgical-not-scale-free | not_reproduced | Cell 61: no domain passes in 1 of 7 isoflurane and 0 of 6 ketamine recordings. Under (b) the counts are 3 of 7 and 0 of 6. |
| isoflurane-larger-radius-no-change | partially_reproduced | Cell 63, transients: KS distances do not differ (p = 0.90). At r = 14 the share above S = 1 exceeds QW (0.1005 against 0.0939), so the reduction survives only for S > 0.1. |
| pentobarbital-high-dose-exponents | reproduced | Cell 65: tau is 1.039 and alpha is 1.82. |
| pentobarbital-exponent-differs-from-qw | reproduced | Cell 67: p = 0.030 at 80 mg/kg, lower than QW. Holm over the two doses gives 0.059, and the paper has 0.004. |
| pentobarbital-high-dose-scaling | reproduced | Cell 69: gamma is 0.281, predicted 0.096, and 2 of 3 hold under quadrature. Under overlap with stats.s, 3 of 3 hold. |
| fig3d-surgical-ks-distance | reproduced | Cell 71, reading (b): 0.399, 0.744 and 0.169, all within tolerance. Isoflurane and ketamine exceed their low doses. |
| awake-like-ketamine-rate | partially_reproduced | Cell 73: 12.2 and 2.9 per second are both out of tolerance. The first is in the QW range and above every other recording (highest 4.1). |
| awake-like-exponents | partially_reproduced | Cell 75: both tau values pass (1.166 and 1.090). Isoflurane alpha (1.71) is outside 1.5 ± 0.1. |
| awake-like-scaling-relation | partially_reproduced | Cell 77: the 3/3 and 0/1 pattern appears with the slope's standard error and overlap. Both predicted gammas are out (0.234 and 0.119). |
| awake-like-lowest-ks-distance | reproduced | Cell 79: true within each drug under reading (b) of M5. |
| figs6b-awake-like-pcf | partially_reproduced | Cell 81: both curves lie inside the QW band and are closer than isoflurane 2%. All crossings are 5.0 to 5.9, below 6. |
| fig4-qw-initiation-regions | partially_reproduced | Cell 87: Gini is 0.419, within 10%. SSp-m, SSp-n and MOs are selected, but RSP is not. |
| fig4-pentobarbital-maps | partially_reproduced | Cell 89: Gini runs 0.419, 0.358, 0.397 as claimed. No upper-limb, lower-limb or trunk area is selected at 80 mg/kg. |
| fig4-isoflurane-maps | partially_reproduced | Cell 91: only the Gini part holds, and only with weighting (a). At 1% SSp is not selected and the RSP share rises. At 2% the mouth area leads, not the hind limb. |
| fig4-ketamine-maps | reproduced (fragile) | Cell 93: all three parts hold on transients. The Gini lead is 0.512 against 0.501. See B4. |
| figs7-awake-like-maps | not_reproduced | Cell 95: the isoflurane map correlates less with 1% (0.18) than with 2% (0.51), and its Gini (0.344) is out. Neither part holds for both drugs. |
| table1-lognormal-comparison | partially_reproduced | Cell 99: 6 of 7 signs match under every combination. Ketamine 10 mg/kg has the wrong sign under the pooled domain. |
| tables2-exponential-alternatives-worse | partially_reproduced | Cell 101: all medians are positive under the pooled domain, but four stretched medians are below the log-normal's. Stretched medians are about 2 or less, against 16 to 206 in the paper. |
| tables1-concatenated-exponents | partially_reproduced | Cell 103: 10 of 13 values pass with awake-like recordings only. The criterion needs 11. |
| heart-rate-differs-by-dose | blocked (data_missing) | No raw fluorescence is in either deposit. |
| fig5-heart-rate-variability | blocked (data_missing) | Same. |
| awake-like-heart-rate | blocked (data_missing) | Same. |
| figs8-qw-ei-balance | not_reproduced | Cell 105: 0.988 and Gini 0.030 at 0.1 to 15 Hz, both outside tolerance. The 8 to 13 Hz band gives 1.43. |
| figs8-anesthetic-ei-balance | not_reproduced | Cell 107: isoflurane 2% is lowest, but 3 of 8 means are within tolerance and four are needed. |
| figs9-early-late-stable | blocked (data_missing) | The double-length recordings are not deposited. |
| figs10-point-process | not_reproduced | Cell 109: the QW exponents differ by 0.149 against summed errors of 0.112. The above-1-SD trace also fails (0.101 against 0.087). |
| figs11-nearest-neighbour | partially_reproduced | Cell 111, transients: the point-processed value passes (1.40) and the other fails (1.28). See B3. |
| figs12d-deconvolved-sizes | reproduced | Cell 113: the difference is 0.003 against summed errors of 0.090. Reading (b) of the transients also passes. |
| figs12e-deconvolved-durations | reproduced | Cell 115: per-recording alpha is 1.89 against 1.79, and the means are 5.89 and 4.29 frames. This rests on the second reading. See B7. |
| figs13a-box-scaling-qw | reproduced | Cell 117: slope 0.427, or 0.407 on the 128 grid, against 0.41 ± 0.03. |
| figs13b-box-scaling-conditions | not_reproduced | Cell 119: the SD bars of isoflurane 2%, ketamine 100 mg/kg and pentobarbital 12.5 mg/kg do not overlap QW's. |
| pentobarbital-dose-independent | reproduced | Cell 121: Holm p is 0.91 for pentobarbital, 0.005 for isoflurane and 0.002 for ketamine. |
| companion-recordings-link | reproduced | Cell 20: counts and awake-like flags agree. The segment lengths match recording 2 only. |
| atlas-registration-link | reproduced | Cells 7 and 83: the pixels coincide with the mask, and the overlap is 0.886. At nominal scale it is 0.788. |

### Blocked claims, checked against the archive

I queried the Zenodo API for 19013351, 12725850 and 12690413.
- The files are as the notebook says: deconvolved traces, one sample recording with the avalanche lists, and a code zip.
- **Heart rate:** the sample recording is filtered at 0.1 to 15 Hz, which still contains the 4 to 15 Hz heart band. One QW heart rate might be extractable, but no between-condition claim could be tested.
- **Phase space:** isoflurane is complete in deconvolved form, and cell 53 already shows what can be drawn from it. I agree with blocking.

## B. Problems

1. **[affects a conclusion]** The justification for using deconvolved data is stretched (the markdown of every "dataset" claim). S7 compares avalanche sizes and durations, in QW only.
   - The notebook cites it for partial correlation, E/I, box scaling and initiation maps, under all drugs.
   - Cells 22 and 23 show that it does not carry over for recording 2: crossing 6.6 against 5.9, E/I 0.85 against 1.43 (8 to 13 Hz), box slope 0.471 against 0.428.
   - Failures in fig2b, figs6b, both figs8 claims and figs13b may come from the input and should not be read as evidence against the paper. The 0.471 slope of the original signal would itself fail figs13a.
   - The phase-space claims are blocked for this same reason, so the treatment is inconsistent.

2. **[affects a conclusion]** The partial correlation estimate does not match the paper's (`partial_correlation`, cells 22 and 25).
   - Figure S6b shows about 0.08 at 2 pixels and 0.038 at 3.5 pixels. The notebook has 0.103 at 1 and 0.006 at 3. On the paper's own signal it has 0.121 and 0.0016.
   - The estimator or the pixel grid therefore differs, and this is not discussed. The 256 grid was not considered for this function.
   - The figure's vertices are near 3.5, 5.5 and 7.5, so "centred on 2, 4, 6, as the axis of Figure S6b" is inaccurate. The fig1c pass depends on that placement.

3. **[affects a conclusion]** The event definition decides some outcomes (`binarize`). The adopted "trace rises" rule comes from samplecode.m. M1 applied literally is "trace above mean plus 1 SD".
   - figs11 is fully reproduced under the literal rule (1.196 and 1.385, four neighbours).
   - isoflurane-larger-radius also passes in full under it.
   - The QW Gini falls to 0.216 under it, and the ketamine 100 mg/kg Gini is no longer the highest.
   - The variants are printed, but these outcomes should be stated as dependent on the choice.

4. **[affects a conclusion]** Missing pixels are counted as zero initiations (`initiation_map`, cells 85 and 93).
   - Recording 28 has 437 pixels with no data (9.4%). Recordings 25 and 26 have 9% missing values.
   - In my synthetic test, zeroing 9% of pixels raised Gini by 0.003 to 0.004 for one recording of three, and by about 0.010 for all three.
   - The lead over the awake-like map is 0.011, and it reverses under `spike1sd` (0.502 against 0.504). Part 3 of fig4-ketamine-maps is not secure.

5. **[affects a conclusion]** The error reading for the scaling relation changes between claims (cells 32, 44, 68, 76). QW uses overlap with stats.s, the low doses and pentobarbital 80 mg/kg use quadrature with stats.s, and awake-like uses overlap with the slope's standard error.
   - The criteria allow one matching reading per claim, and all sixteen are printed.
   - SD/code/s/quadrature gives acceptable counts for the first three claims (9, then 6/5/3, then 2). Its likelihood-error counterpart then makes the awake-like ketamine recording hold, against the paper.
   - No single reading reproduces all four claims. The notebook should say so. Cell 76 justifies its choice as "the reading under which the paper's pattern can occur", which is selection on the outcome.

6. **[does not affect a conclusion]** Re-clustering the sample recording does not recover the authors' list (cell 20): 5,318 avalanches against 2,476, and 1.95e7 active pixel-frames against 6.9e6. The "elsewhere" claims therefore test the authors' avalanches, not the M1 procedure. This is reported but not explained.

7. **[does not affect a conclusion]** The first reading of figs12e, on concatenated exponents, is on a knife edge (cell 115): 1.82 against 1.45, a gap of 0.37, with bootstrap errors of 0.15 + 0.22 = 0.37. The notebook does not print the comparison. The bootstrap uses the analytic p, while the exponents use the pvcalc p.

8. **[does not affect a conclusion]** The log-normal medians of exactly 2.0 (cell 99) are only the penalty for one extra parameter. A truncated log-normal can mimic a power law, and my test on pure power-law data also gave 2.0. The agreement in sign says little about preference.

9. **[does not affect a conclusion]** Part 2 of fig4-ketamine-maps is weak. MOs is the largest atlas area, and at nominal scale it has the largest printed share in QW too (0.257). Share per pixel would be more informative. This is a weakness of the criterion.

10. **[does not affect a conclusion]** Reading (a) of the ketamine rates (cell 73) pairs dataset recordings 25, 26 and 28 with the first three companion entries. With three recordings missing, that order is assumed and not checked. The awake-like rate fails under both readings.

11. **[does not affect a conclusion]** Recording 15 (isoflurane 2%) uses the pseudo-inverse and has a first-bin value of -0.025 (cell 55), likely a numerical artefact. Without it the isoflurane mean is about 0.060, still far below QW.

12. **[does not affect a conclusion]** Unsupported statements: that the deconvolved traces "keep no heartbeat" (cell 122) is never checked, and the 0.8 cutoff for a hollow centre (cell 53) has no source. The heart-rate and S9 blocks do not mention the article's Source Data file, which the paper cites for Figures 5 and S9.

13. **[does not affect a conclusion]** The claims file misreads the paper in one place. Its header calls "ten of twelve within one sigma" and Table 1's 10/12 at two sigma an inconsistency. The text says the other two recordings held only within three sigma, so both counts are 10. The notebook differs here: all 11 testable recordings hold at two sigma under the adopted reading, and it has 11 testable recordings where Table 1 has 12.

### Checks that passed

- **Clustering:** `_cluster` matched brute-force connected components in sizes, durations and number of initiating points in 60 of 60 random cases.
- **Fits:** `size_fits` and `duration_fits` recovered known exponents to within 0.02.
- **Other helpers:** `fei_block` matched a direct implementation. `gini`, `holm` and `Alternatives` behaved as expected.
- **Cited code:** pvcalc.m does not refit its surrogates, as stated. calculateFEI.m takes an envelope and gives no band. `getdgamma` and samplecode.m are as described.
- **Leakage:** no analysis has a training and test split. A QW recording is excluded from its own KS reference.

## C. What I could not check

1. **Whether B4 reverses the Gini order.** Needed: Gini of the ketamine 100 mg/kg and awake-like maps over pixels with data in every recording, and the recordings' weights.
2. **Whether the partial correlation mismatch comes from the grid or the estimator.** Needed: the function for the sample recording with a regularised inverse, and in bins at 2.5 to 4.5 and 4.5 to 6.5 pixels.
3. **The pairing of companion and dataset recordings beyond isoflurane 2%.** Needed: the condition codes of the companion list in order, and avalanche-count correlations for recordings 25 to 54.
4. **The first reading of figs12e.** Needed: unrounded exponents and bootstrap errors.
5. **Whether the deconvolved traces hold a heartbeat.** Needed: a power spectrum of the mean trace at 4 to 15 Hz, beside the sample recording's.
6. **The main-text figures and Source Data.** They are not among my materials, so I could not compare Figure 1d's shuffled curve or Figure 3b with the notebook's plots.
7. **The numerical results themselves.** I did not download the dataset or re-run the notebook, as instructed.
