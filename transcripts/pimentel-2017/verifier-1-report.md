**Round 1 verification: Pimentel et al. (2017) on `bidmc` 1.0.0**

I did not re-run the notebook or download any recordings. I read the notebook, helper modules, claims file and paper text, and ran the helper functions on synthetic inputs. I also checked two archive items. The live SHA256SUMS.txt hash matches the pinned one, and Borealis version 1.1 lists 42 `_8min.mat` files. The claims file has 33 claims. The notebook treats all as tested and none as blocked, so step 4 does not apply.

My outcomes follow the notebook's adopted reading except for K2, the FFT length in Karlen's method. There I use the unpadded FFT, for the reason in problem 1. That changes three outcomes, marked †.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| bidmc-valid-reference-windows | not_reproduced | 92.94–92.98% under all four readings, against 97.5 ± 1 (cell 18). |
| bidmc-reference-rr-range | partially_reproduced | 99.99% of windows are inside 4.5–27.5. One window (bidmc05, 4.15) is outside under both window readings (cell 20). Four SQI variants drop it and give reproduced. |
| bidmc-proposed-retention | reproduced | 95.6 / 96.6% against 94 ± 9.4 (cell 22). This depends on the S3 assumption: 70.8 / 70.9% under the header's first readings. |
| bidmc-karlen-retention † | partially_reproduced | Unpadded FFT gives 42.7–46.1% and 39.1–41.0%, outside 35 ± 3.5 and 34 ± 3.4, but far below the proposed method (cell 24). The adopted padded FFT gives 38.1 / 36.3%, which is reproduced. |
| bidmc-proposed-mae-32s | partially_reproduced | Median 5.43, outside 4.0 ± 0.4 but just inside the printed 1.8–5.5 (cell 26). Three variants (5.54, 5.88, 5.88) give not_reproduced. |
| bidmc-proposed-mae-64s | not_reproduced | Median 6.39 against 2.7 (1.5–5.3). All 24 readings agree (cell 28). |
| bidmc-comparators-mae-32s | not_reproduced | Medians 4.46 / 4.45 / 2.84 / 1.44, none within tolerance (cell 31). Unpadded, Karlen is 2.72, still none. See problem 2. |
| bidmc-comparators-mae-64s † | not_reproduced | Unpadded, Karlen is 2.99 and only Shelley (2.28) is within tolerance (cell 33). The adopted padded FFT gives Karlen 5.17, so two are within tolerance and the outcome is partial. |
| bidmc-methods-no-difference-32s | not_reproduced | χ² 41.77, p 1.9e-8. The closest variant (Nilsson by spectral peak) has p 0.045 (cell 35). See problem 2. |
| bidmc-methods-differ-64s | reproduced | χ² 38.85, p 7.5e-8. All readings agree (cell 37), but the method ordering is not the paper's. |
| bidmc-proposed-better-than-nilsson-64s | not_reproduced | The difference is significant but reversed: the proposed method has the higher error in every reading (cell 39). |
| bidmc-window-size-no-difference | reproduced | p 0.359, and all readings are above 0.05 (cell 41). |
| bidmc-larger-window-trend | not_reproduced | Only Fleming and Shelley improve at 64 s (cell 43). Fragile: three readings give reproduced and seven give partial. |
| bidmc-karlen-larger-error | not_reproduced | Karlen's median is lower than the proposed method's at both sizes, padded or not (cell 45). |
| bidmc-proposed-underestimates | reproduced | 57.0% of windows are under by more than 2, and 3.3% over (cell 47). |
| bidmc-underestimation-low-frequency | reproduced | 61.1% of underestimates are at or below 9 per minute (cell 49). This shows consistency only, not cause. |
| bidmc-spectrum-magnitude-weights-noise | reproduced | Median share 0.692, p 3.3e-6. Without the noise term, 0.673, p 0.0003 (cell 51). |
| bidmc-fleming-order-11-best | partially_reproduced | Order 11 gives 4.45 against a best of 4.24, and 3.40 against 3.28. Both are within 10% but not within 0.1 (cell 53). Both alternative inputs give not_reproduced. |
| capnobase-proposed-retention | reproduced | 95.8 / 96.7% against 92 ± 9.2 (cell 56). Depends on S2 and S3: 34% under the header's first readings, 77% matching troughs with onsets. |
| capnobase-karlen-retention | reproduced | 65.2 / 66.9% padded and 63.8 / 66.9% unpadded, against 61 ± 6.1 and 64 ± 6.4 (cell 58). |
| capnobase-proposed-mae-32s | partially_reproduced | Median 2.35, outside 1.5 ± 0.15 but inside 0.3–3.3 (cell 60). |
| capnobase-proposed-mae-64s | partially_reproduced | Median 2.44, outside 1.9 ± 0.19 but inside 0.3–3.4 (cell 62). |
| capnobase-comparators-mae-32s | not_reproduced | Medians 1.11 / 3.21 / 12.80 / 0.45. At most one is within tolerance (cell 64). |
| capnobase-comparators-mae-64s | not_reproduced | Medians 1.06 / 2.15 / 12.03 / 0.36. None is within tolerance, and one is with the unpadded FFT (cell 66). |
| capnobase-methods-differ-32s | reproduced | χ² 34.51, p 5.8e-7 (cell 68). Counting any repeated value as flat gives p 0.11–0.15, with only 21–23 recordings left. |
| capnobase-proposed-posthoc-32s | not_reproduced | Two of four comparisons match. Shelley has corrected p 0.10, and Nilsson has the lower error (cell 70). |
| capnobase-methods-differ-64s | partially_reproduced | Kruskal-Wallis p 4.3e-5, but Nilsson does not differ after correction (p 0.2) and has the lower error (cell 72). |
| capnobase-window-size-no-difference | reproduced | p 0.354, and all readings agree (cell 74). |
| capnobase-larger-window-trend † | partially_reproduced | Unpadded, Karlen's median change prints as 0.00 and the rule counts three of five methods improving (cell 76). The adopted padded FFT gives −0.05, so four of five and reproduced. |
| capnobase-reference-rr-range | reproduced | 78.8% of windows are in 9–22, and the maximum is 43.70 (cell 78). |
| capnobase-largest-errors-low-rr | not_reproduced | 35.1% of the largest 5% of errors lie below the median rate. The largest 1% gives 28.3% and the largest 10% gives 55.2% (cell 80). |
| capnobase-fleming-order-11-best | not_reproduced | Order 11 gives 3.21 against 1.80 (order 7), and 2.15 against 0.59 (order 5) (cell 82). |
| controlled-vs-spontaneous-no-difference | reproduced | p 0.715 at 32 s and 0.566 at 64 s (cell 84). This rests on the claims file's assumed test and dataset. |

## B. Problems

1. **[affects a conclusion] FFT padding for Karlen: claims header K2, `fft_rate(pad=True)`, `add_karlen`.**
   - Section IV-B says the window sizes "were selected as they did not need zero padding (for frequency-based analysis)". At 4 Hz, 32 s and 64 s are exactly 128 and 256 samples.
   - The claims file quotes this sentence but still lists the padded FFT as the main reading. I consider that a misreading, and the notebook adopts it without discussion.
   - When readings differ, the header's own rule is to adopt the one the paper best supports, which is the unpadded FFT.
   - This changes bidmc-karlen-retention, bidmc-comparators-mae-64s and capnobase-larger-window-trend.
   - Padding does match the paper's Karlen retention on BIDMC better, but that is a match to the result, not textual support.

2. **[affects a conclusion] Readings are varied only one at a time: `READINGS`, cells 31 and 35.** The claims header prescribes this, but it hides joint readings that could change two outcomes.
   - bidmc-comparators-mae-32s: Karlen by largest value gives 6.17 and Fleming on RIIV gives 5.29. Both are within tolerance, and each method's median is independent of the other's reading. Together they give partially_reproduced, not the "24 of 24 not_reproduced" shown.
   - bidmc-methods-no-difference-32s: Nilsson by spectral peak alone gives χ² 9.72, p 0.045 (the paper has 8.75, p 0.068). Combined with other permitted readings, p could pass 0.05. The unanimous "not_reproduced" is overstated.

3. **[affects a conclusion] The flat-line rule is the author's own: S3 in `READINGS`, column `K1s`, cell 15.**
   - A flat line is taken as a run of at least 1 s with no change. Neither the paper nor the claims header gives a minimum duration; the paper describes a hysteresis threshold on samples. It is stated as an assumption.
   - I find it reasonable. The PPG is quantised, and a 1% or 5% threshold rejects every window. On a clean synthetic pulse the 1% threshold gave K = 0.77.
   - It makes K about 1.0, so the flat-line part of the SQI does almost nothing. Both proposed-retention outcomes, bidmc-karlen-retention and capnobase-karlen-retention depend on it, as do the two CapnoBase "methods differ" outcomes.

4. **[affects a conclusion] Matching peaks instead of troughs with onsets: S2, `next_peak`.**
   - The text ("two different PPG peak detectors") supports this choice.
   - It is lenient, because each onset is moved to the highest sample in the next 0.5 s. Timing disagreement between detectors is largely removed, and F1 becomes close to a comparison of beat counts.
   - The CapnoBase retention outcomes depend on it (95.8% against 77.4%).

5. **[could affect a conclusion; not shown] Shelley takes the largest value in the band, including its edge: `fft_rate(..., peak=False)`.**
   - In my synthetic test (breathing 12 per minute, heart rate 66 or 68), it returned 65.0, the band edge. Requiring a local peak returned 12.0.
   - A local-peak reading was run for Karlen but not for Shelley, and no unpadded Shelley was run.
   - CapnoBase Shelley errors have an upper quartile of 44–45, which suggests the cardiac component is being picked. Some of that is probably true cardiac peaks below 65, which the paper's 4–65 range allows.
   - It bears on the CapnoBase comparator and post-hoc claims.

6. **[does not affect a conclusion] Some readings are skipped without saying so: cells 51, 53 and 82.**
   - Cell 51 omits A2, A3, A7 and S4, although all four can change the spectra or the windows kept. With p near 1e-6, a flip is unlikely.
   - Cells 53 and 82 omit S4. The order-11 outcome on BIDMC is close: the `wabp` variant gives reproduced.

7. **[does not affect a conclusion] The subjects are not independent: cell 10.**
   - The archive's 53 recordings come from 46 subjects, while the paper and claims header say 53 patients.
   - A per-subject check is given only for the proposed method's error (5.52 and 6.32, same outcomes). The BIDMC Kruskal-Wallis, post-hoc and Wilcoxon tests have none. Most of their p-values are too extreme for this to matter.

8. **[does not affect a conclusion] The low-frequency test is weak: cell 49.**
   - It has no chance comparison. Underestimates of a rate of 12–25 must fall between 4 and the reference minus 2, so many fall below 9 anyway.
   - The 0.05 Hz component (3 per minute) lies below the search range and cannot be seen.
   - Without the noise term the share is only 51.6%, and the share exceeds half in only 32 of 51 recordings.

9. **[does not affect a conclusion] Fleming at 1 Hz cannot exceed 30 per minute: `analyse`.** CapnoBase references reach 43.7. The choice is cited to reference 25, the limit is disclosed, and a 2 Hz variant was run with the same comparator outcomes.

10. **[does not affect a conclusion] The baselines behave very differently from the paper's.** Nilsson's error is 0.45 against 10.5 on CapnoBase, and 1.44 against 5.4 on BIDMC. Neither permitted automation comes near the CapnoBase value, so the paper's version of Nilsson was probably different. "Reproduced" for the methods-differ claims means only that some difference exists.

**Checks that passed**
- Numbers derive from the loaded, checksummed files, and units and sampling rates are consistent.
- No model is trained, so there is no train/test leakage.
- Window counts are 150 and 70 per recording, as expected.
- Burg's method recovered a known AR(2) process.
- `ref_rate`, `f1`, `posthoc` and `bonett_price` ran on synthetic inputs with plausible results.
- Using the CSV breath marks instead of the incomplete `.breath` files is justified by cell 8.

## C. What I could not check

- **Joint readings (problem 2).** Needed: the five-method Kruskal-Wallis at 32 s and the comparator count over all combinations of K2, K3, F1, L2 and N2.
- **Unpadded FFT as the main reading.** Needed: Karlen unpadded combined with each SQI reading, and the unrounded change in Karlen's CapnoBase median (printed 0.00).
- **Shelley's band-edge effect.** Needed: Shelley with a local-peak rule and with no padding, plus the number of windows whose estimate is 65.0 or matches the heart rate.
- **Fidelity of the beat-detector ports.** I read `beats.py` but did not have the MATLAB sources to compare. Needed: beat positions from the original and the port on one recording.
- **References 18, 19, 25 and 34 and the supplement.** They are not in the materials. I could not confirm the quotation from reference 25, the F1 definition, or the paper's own controlled-versus-spontaneous test.
- **Figures 2 to 4.** I worked from the text only, so claims-file statements that rest on the images (A2, A5, the Figure 3 means) are unverified.
