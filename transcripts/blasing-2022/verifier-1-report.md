**A. Outcomes** (16 claims in the claims file. The notebook marks all 16 as tested and none as blocked.)

| Claim | Outcome | Reason |
|---|---|---|
| table3-morphsqi-overall-range | partially_reproduced | Cell 23: no combination puts all four values within tolerance. The best one (bp, SOT:EKG 3, b_seg, Overall_phases) gets 3 of 4 (Hexoskin 0.0539 against 0.048), and Faros is lowest and Hexoskin highest. |
| table3-morphsqi-by-phase | not_reproduced | Cell 25: at most 8 of 16 values are within tolerance under any combination, and the criterion needs 12. Faros P4 is 0.0267 against 0.016, and P1/P3 values run 15 to 25% below the paper for every device. |
| morphsqi-rises-with-movement | reproduced | Cell 26, main reading: P2 is above P1 for all four devices, and P4 is above P1 for Hexoskin, NeXus and SOMNOtouch. The Faros share of beats with morphSQ ≥ 0.1 rises from 0 to 3.8%. NeXus and Faros have the smallest P2 rises, and P4 is highest for Hexoskin then NeXus. NeXus P4 is 0.0673 and Hexoskin P4 is 0.0807, both within tolerance. |
| table3-insufficient-proportion | partially_reproduced | Cell 27: the best result is 3 of 5 within tolerance with the order Faros < SOMNOtouch < NeXus < Hexoskin intact (bp/EKG 3/b, ins_all). Faros is 1.01 against 1.22 and SOMNOtouch 3.11 against 2.55. The order holds only narrowly (SOMNOtouch 3.11, NeXus 3.36). |
| p2-to-p3-quality-increase | reproduced | Cell 28, main reading: the share below 10% rises from P2 to P3 for Faros, Hexoskin and SOMNOtouch. NeXus falls from 98.88 to 97.94; the paper gives 98.88 to 97.51. |
| table4-reference-beats | reproduced | Cell 17: the per-phase counts match the paper exactly (5623, 6235, 6106, 9222; 27186 in all). The whole-record count is 42413 against 42364, within tolerance. |
| table4-heart-and-breathing-rate | reproduced | Cell 18: all eight values are within tolerance under every reading. The breathing channel is within 0.1/min of the paper. Peak HR runs 3 to 10% high in P1 to P3 (P1 reading a: 102.8 against 93.6, inside a 9.36 tolerance). |
| table4-fp-fn-overall | partially_reproduced | Cell 29: 6 of 12 counts within tolerance (7 with the refined variant). The FP+FN order NeXus > Polar > Hexoskin > SOMNOtouch > Faros holds. Faros (19/166), Hexoskin (554/445) and SOMNOtouch (212/293) are outside tolerance. |
| table4-misclassification-rates | not_reproduced | Cell 31: Polar P1 0.587%, NeXus P4 10.96% and Polar P3 6.88% are within tolerance, and FN in P1 is 0 for Faros, NeXus and SOMNOtouch. Polar P4 is 0.108% against 0.02% under every variant. The criterion has no partial level, so this is not_reproduced even though 3 of 4 rates match. |
| table4-ppv-fnr | partially_reproduced | Cell 32: 6 of 12 within tolerance pooled, 7 of 12 averaged over participants. NeXus has the lowest overall PPV and Faros the highest, and NeXus P4 (0.9448 / 0.0544) is within tolerance. |
| fig5-f1-insufficient-records | partially_reproduced | Cell 33: the two records below 0.90 match (NeXus x008 in P4; Hexoskin x006 in P2, which scores 0.917 in P4). Polar has 7 participants below 0.99, mostly in P3. SOMNOtouch has 3 or 5 participants with low F1 against the paper's 1, so not all counts match. Three further records fall below 0.90 (Hexoskin x007 in P4, Polar x005 and x011 in P3). |
| table5-smith-waterman-counts | not_reproduced | Cell 37: at most 1 of 15 counts is within tolerance under any combination, and no misplaced counts are within tolerance. NeXus FP/FN is 1500/1460 against 40/5. This rests on a pipeline that is probably faulty (B1, B2). |
| table5-misplaced-dominate | not_reproduced | Cell 38: misplaced counts exceed both FP and FN for no device under mis_a, and only for SOMNOtouch under mis_b. The concentration in a few participants does hold (top three hold 1.00 of Hexoskin's and 0.91 of NeXus's misplaced count). Same pipeline caveat as above. |
| nexus-one-participant-excluded | not_reproduced | Cell 34: without x008 (the participant with NeXus F1 below 0.90), P3 is 0.0118 against 0.015 and P4 is 0.0250 against 0.028. Both are outside tolerance under every reading, but both move in the paper's direction. |
| morphsq-noise-stress-test | reproduced | Cell 39: on nstdb 118 and 119, mean morphSQ in the noisy stretches falls monotonically from −6 to 24 dB. Spearman correlation of morphSQ with PPV is −0.965 (shown only; it does not decide the claim). |
| morphsq-and-sw-agree | not_reproduced | Cell 40: both morphSQ rankings are Faros, SOMNOtouch, NeXus, Hexoskin. The Smith-Waterman ranking swaps NeXus and Hexoskin (NeXus 3484 errors, Hexoskin 1588). This rests on the suspect NeXus RR series (B1). |

**B. Problems**

1. [affects a conclusion] Cells 13 and 35–40, `raw_rr` / `read_edf`: the NeXus sampling rate. The raw NeXus files for x004–x013 have 8192 Hz headers. The paper and the PhysioNet project abstract (API, 1.0.2) say 8000 Hz, and cell 13 notes the mismatch without acting on it. RR intervals are converted to ms with the header rate.
   - In cell 6, the 8192 Hz files are shorter than the synchronized record by a ratio of about 1.023 (for example 29.8 against 30.5 min), close to 8192/8000. The 256 Hz files x001–x003 show no such gap.
   - In my synthetic test, scaling a 300-interval reference by 8000/8192 makes `align_rr` return 18 FP and 18 FN (6%) with no real errors.
   - NeXus SW counts in cell 38 are paired FP ≈ FN in every 8192 Hz participant (for example x009: 157|157, while synchronized detection gives 0|10), including 297|293 in P1, where the paper has 0|0|0.
   - Reading the rate as 8000 Hz was never run. That reading could change table5-smith-waterman-counts, table5-misplaced-dominate and morphsq-and-sw-agree. The NeXus-versus-Hexoskin swap behind the last one is exactly what this artefact would cause.
2. [affects a conclusion] `align_rr` and the -1 deletion score: under this scoring, an insertion plus a deletion costs only -0.1, so jitter turns into paired FP/FN. My synthetic tests on identical-count sequences gave 7|7 with 15 ms SD jitter and 34|33 with 25 ms. The raw pipeline adds jitter through the author's own ±150 ms move to the largest absolute bandpassed value (`detect(refine=True)` in `raw_rr`), which the paper does not describe. Spline refinement alone was never run. The paired FP/FN for Hexoskin (x004: 56|50 against 0|11 synchronized) and SOMNOtouch fit this. No output compares raw RR intervals to their aligned reference, so the pipeline was never checked before its counts were compared to Table 5.
3. [affects a conclusion] `eplimited`: resampling to 200 Hz and scaling so the median per-second peak is 1000 units are the author's assumptions, run under one choice only. The Table 4 counts outside tolerance (Faros FP 19 against 10, SOMNOtouch 212 against 117, Hexoskin 554 against 393) could depend on them. I also could not check the port against the R package's C source.
4. [affects a conclusion] `bandpass` as used for morphSQ: only a zero-phase order-2 Butterworth was run for the bp reading. The paper does not give the filter, and filter shape changes the residual waveform. The by-phase and NeXus-exclusion values sit 15 to 25% below the paper in rest phases for every device, which looks like a scale effect of that kind.
5. [does not affect a conclusion] `align_rr`, misplaced count: it counts intervals, not beats. A single misplaced beat counts as 2 (synthetic test). The paper reports "misplaced beats", but halving does not bring any device into tolerance.
6. [does not affect a conclusion] Cell 32, note on O7: the claim that every channel covers the whole record is based only on NaN counts. Zero-filled or flat stretches would not show up, and value ranges are printed for x001 only.
7. [does not affect a conclusion] Cell 20: the SOMNOtouch lead is chosen by fewest eplimited errors on the same data the counts are then compared against. This follows the paper's "best channel" rule. The notebook also ran the dataset's own SOT:EKG lead, which fails on every measure.
8. [does not affect a conclusion] Cells 23, 25 and 27 search 30 to 120 reading combinations and keep the best. The criteria allow this, but where a match is found it is weaker evidence than a single pre-chosen reading would give.

Helper checks that passed on synthetic inputs:
- `morphsq` rises with added noise.
- `match` and `peak_hr` give correct values.
- `align_rr` gives 0|0|0 for identical sequences, FP=1 for a split interval and FN=1 for a merged one.

Phase limits are confirmed by the exact per-phase beat counts in cell 17.

**C. What I could not check, and the output that would settle it**

- NeXus true sampling rate: the median ratio of query RR to aligned reference RR, per device and participant, plus SW counts with NeXus at 8000 Hz.
- Raw RR quality: a histogram of query-minus-reference differences for aligned pairs, and SW counts with the ±150 ms peak move switched off.
- eplimited port fidelity: detections on an MIT-BIH record compared against the R package `eplimited` output, plus Table 4 counts with an alternative amplitude scaling.
- morphSQ sensitivity to filter design: Table 3 under another 3 to 20 Hz bandpass, for example order 4 or FIR.
- Device coverage (O7): per device and participant, the share of the record that is flat or zero.
- Paper material I could not see (Figures 1 to 5, Eqs 2 to 4, S3/S4 Figs): these limit any check of the Smith-Waterman gap scores and of the stress-test setup.
