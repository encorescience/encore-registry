# Verification report, round 1: Khazaei et al. (2024), multimodal-nback-music 1.0.0

Readings are written as (impulses or decoder / missing responses / median span). HAI figures use the converged decoder unless stated.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| hai-music-differs | reproduced | Cell 17: 10/10 tests have p < 0.01 with SCR-peak impulses and the whole-experiment median, converged or capped at 1000 iterations. Other readings give 8, 3 and 4 of 10, so this depends on the reading. |
| hai-music-medians-separate | reproduced | Cell 19: 5/5 participants under the same reading. 1-back vs 3-back median differences are at most 0.11, against music differences of 0.38 to 0.82. Other readings give 2, 0 and 0. |
| hai-load-calming-no-difference | not_reproduced | Cell 21: every reading has at least one participant with p < 0.01. The reading that reproduces hai-music-differs gives participants 1, 3 and 4 (each p = 0.0012). |
| hai-load-exciting-p3-p4 | partially_reproduced | Cell 23: the best match is 4 of 5. With deconvolution, participants 3 and 4 are significant, but so is 5. The reading that reproduces hai-music-differs matches only 3 of 5. |
| hai-lower-exciting-p4-p5 | reproduced | Cell 25: all 4 differences are negative under both impulse readings with the whole-experiment median (-0.36 to -0.82). |
| hpi-1back-higher-than-3back | reproduced | Cell 29: 10/10 under all four "2 s" readings, 9/10 with missing reaction times excluded. Three p-values equal the paper's to the printed digits (exciting session: P1 5.3702e-23, P2 4.2647e-06, P5 3.7427e-08). |
| hpi-3back-higher-exciting | partially_reproduced | Cell 31 (a/2s/a): the exciting median is higher for 5/5, but only 3 have p < 0.01 (P3 0.029, P4 0.013). The best variant gives 4. |
| hpi-1back-music | reproduced | Cell 33 (a/2s/a): participants 1 to 4 have p < 0.01 and P5 has p = 0.06. No other reading matches more than 2 of 5. |
| hpi-elevated-exciting-except-p2 | reproduced | Cell 35, reading (a), a/2s/a: positive for participants 1, 3, 4 and 5, which meets the criterion. P2 is also positive (+0.119), so the paper's stated exception does not appear. Reading (b) gives 3 of 4. |
| hbo-performance-highest-3back | reproduced, on the criterion as written | Cell 39: only per-session decoder / 2 s / alignment (a) passes, with 5/5 in 3-back and 4/5 matching region and session. P4 rests on r = 0.853 against 0.852. The main decoder gives 4 and 3 (partial). See B1. |
| hbo-performance-left-pfc | reproduced, on the criterion as written | Cell 41: 4 left and 4 frontal for both decoders (2 s, alignment a). Only the per-session decoder gives the paper's exceptions (P2 and P1); the main decoder's non-left participant is P5. See B1. |
| hbt-energy-peak-exciting | partially_reproduced | Cell 43, energy (a): exciting for participants 1, 4 and 5, calming for 3, but calming for 2. Energy (b) gives only 1 and 5. This is fragile; see B2. |
| performance-trial-trends | partially_reproduced | Cell 45 (a/2s): 5/5 have inverted-U 1-back epochs in both sessions. The 3-back minimum is at trial 2 in all ten cases, never trial 3. |
| performance-drop-earlier-calming | not_reproduced | Cell 47: 0 of 5 (decoder a) and 1 of 5 (decoder b) under the 2 s reading. 4 of 5 appears only for decoder b with missing reaction times excluded, which the claims file calls a variant. See B3. |

No claim is treated as blocked. The archive has all the files the analysis uses.

## B. Problems

**1. [affects a conclusion] The claims file and notebook misread the performance epoch (claims header; cells 37 to 47; `epochs`).**
- The supplement's figures can be rendered. In Figures S1 to S5, the black performance curve is the same for all five participants in each condition.
- Calming 1-back, for example, runs from about 0.27 at trial 1 to 0.99 at trial 10 and 0.56 at trial 22 in every figure. Pixel traces correlate at 0.95 to 1.00 between participants.
- The paper therefore appears to have correlated each participant's HbO with one shared curve, probably a group average. The text does not say this.
- The claims file assumes a per-participant epoch, and the shared-curve reading was never run. It bears on both HbO claims and both performance-trend claims.
- "Lowest at the third trial" and "earlier drop" describe one shared curve per condition, so a "4 of 5 participants" criterion does not test what the paper saw.

**2. [affects a conclusion] The HbT result depends on the window edge (cell 43).**
- P2's calming peak is at 1161.4 s, the very start of the analysis window (1161.5 s in cell 4). It is an edge value, already high when the window opens.
- A slightly later start could move P2's peak to the exciting session, which would make energy (a) meet the full criterion.
- P4 is decided by a ratio of 1.001 under (a) and 0.998 under (b).
- The start of the window and the centred running mean are the author's choices, and no alternatives were run.

**3. [affects a conclusion] The handling of missed responses probably shapes the within-block epochs (`decode_performance`; cells 45, 47).**
- With the 2 s rule, the steepest fall is at trial 22 in 19 of 20 cases, with drops up to 0.84. The paper's shared curve has no such cliff.
- The mean first-trial value for calming 1-back is about -0.45, against about +0.27 in the paper's figure.
- A likely cause is missing responses clustering at the last trial, but response rate by position is never shown.

**4. [affects a conclusion] Impulse reading (a) is not the method in the cited works (`bateman_driver`, `impulses_from_driver`).**
- The claims file asks for deconvolution "as in those cited works". The notebook uses plain inverse filtering with fixed time constants (0.75 s and 2 s) from a different method.
- It is noise-sensitive. In my synthetic test, 30 true impulses gave 30 detections without noise, but 242 with 5 nS white noise per bin. Reading (b) gave 42.
- The two HAI load claims change with impulse extraction, so their outcomes are uncertain.

**5. [affects a conclusion] No single reading supports all the "reproduced" results.**
- hpi-1back-music needs the whole-experiment decoder, while hbo-performance-highest-3back needs the per-session decoder.
- hai-music-differs needs impulse reading (b), while the best hai-load-exciting result comes from (a).
- "Under one reading" permits this claim by claim, but the write-up should say so.

**6. [does not affect a conclusion] The claims file says the supplement pages could not be rendered and the r values were not read.** They are readable. The paper's top r values against the notebook's, for the same region (alignment a, 2 s):

| Participant | Region | Paper r | Notebook r (decoder a / b) |
|---|---|---|---|
| 1 | LB1 | 0.933 | 0.656 / 0.688 |
| 2 | RF1 | 0.768 | 0.752 / 0.764 |
| 3 | LF4 | 0.729 | 0.775 / 0.744 |
| 4 | LF3 | 0.822 | 0.852 / 0.853 |
| 5 | LF2 | 0.820 | 0.815 / 0.880 |

The figures also plot 22 points against "Trial", which supports alignment (a) over (b).

**7. [does not affect a conclusion] The participant-to-subject mapping is an assumption.** It is reasonable. The exact HPI p-values support participants 1, 2 and 5, and the HbO regions support 3 and 4. The notebook does not present this evidence.

**8. [does not affect a conclusion] Some decoder fits are weak (cells 14, 27).**
- gamma1 is negative for subject 3F with impulse reading (b), so larger impulses mean lower decoded arousal.
- alpha1 is near zero or positive for 6M and 11F, and for the exciting session of 4F, when missing reaction times are excluded. Those variants carry little reaction-time information.

**9. [does not affect a conclusion] Trials are strongly autocorrelated after smoothing.** The very small sign-test p-values are not evidence from 176 independent pairs. This is the paper's own method.

**10. [does not affect a conclusion] Dataset discrepancies are correctly reported.** I confirmed from the archive the identical `ohb` and `dohb` hashes, the 7.6294 Hz rate, the F/M naming mismatch and the 153 files. The `dohb` files are not used.

**Checks that passed**
- `sign_test` reproduces the paper's printed values, including 9.8706e-40 for 176 pairs all of one sign.
- `decode` matches supplement S1 to S22 and recovered simulated states (r = 0.99 performance-like, 0.98 arousal-like).
- Trial merging, clock-offset sign, trial windows and pairing are correct on reading. The numbers derive from the loaded data. There is no train/test split, so no leakage, and no claim states a chance level.

## C. What I could not check

1. **HbO and performance trends with the shared curve.** Needed: the 22-point performance epochs averaged over participants for each condition, for each decoder and missing-response rule, with the 64 correlations per participant recomputed.
2. **Whether P2's HbT peak is an edge effect.** Needed: HbT energy traces, plus the peak session for windows starting at the instruction, the first letter and a few seconds later, with centred and trailing averages.
3. **The cause of the trial-22 drop and trial-2 minimum.** Needed: response rate, accuracy and mean reaction time by trial position, and the full 22-point epochs. The notebook prints only first, peak and last values, and only for the main reading.
4. **The region-to-channel map.** I did not open `channel_conf.pdf`, because the brief allowed only the file list and metadata; I did read the landing page and three folder readmes. The map is internally consistent, and the r values in B6 support it. An image of the mesh in the notebook would settle it.
5. **Impulse quality.** Needed: a plot of skin conductance with detected impulses for each subject.
6. **Main-text Figures 4 to 8.** They were not supplied, so I could not compare the HAI, HPI or HbT plots.
7. **`docs/protocol.md` and `docs/archives/`.** They were not among the supplied files, so I followed the brief alone.
