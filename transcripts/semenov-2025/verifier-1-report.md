## A. Outcomes

Counting from the claims file (44 claims), I reach an outcome on 36 and find 8 blocked. The notebook tests 35 and blocks 9; the difference is `fig3-extrapolated-threshold`.

| Claim | My outcome | Reason |
|---|---|---|
| ap-amplitude-duration | partially_reproduced | First-AP peak is 11.0% (within 11.3 ± 0.9). Durations are 20 to 23 ms to F0, or 4 to 5 ms at half height; neither is 8 ± 0.7 (cell 21). |
| fig1-pure-sine-excites-all | not_reproduced | 2 kHz: 28/29. 20 kHz: 15/17 (88%), below 90%, with two neurons silent up to 288 and 324 V/cm (cell 23). One more excited neuron would pass. |
| fig1-onset-delay | not_reproduced | Median latency at threshold is 62 ms, outside 90 to 220. The latency fall (38/38) and sustained firing (40/42) hold. 20 kHz alone gives 123 ms, 2 kHz 47 ms (cell 25). |
| fig1-max-rate-ceiling | not_reproduced | Median ceiling is 39 Hz, with 9/29 neurons in range. The slope part holds (32/32). O3 (a) gives 59 to 62 Hz and passes, so this rests on the adopted O3 (b) (cell 27). |
| fig1-more-and-longer-aps | reproduced | Count rises in 36/36, duration in 24/36; all readings agree (cell 29). |
| fig1-excitation-block | partially_reproduced | 3/7 under the adopted reading. O4 (a) with O3 (b) gives 4/7, so n is too small to be firm (cell 31). |
| fig1-20khz-needs-twice-the-field | not_reproduced | Ratios are 2.07, 2.40, 3.19 and 2.97, so three are out of tolerance. One group has n=1 and no p value. O7 (a) gives partially_reproduced (cell 35). |
| fig2d-5ap-above-1ap | not_reproduced | By the letter: at 2 kHz pure, 93.0 against 93.6 V/cm. These are different neurons (n=15 and 10). Within neurons, 5 APs need more field in 26/27 (cell 37). |
| fig2d-modulated-thresholds-higher | partially_reproduced | Only 20 kHz, 5 APs is significant (p=0.031, n=11 against 2); nothing goes significantly the other way (cell 39). |
| threshold-2khz-unmodulated | not_reproduced | 93.6 (bracketed) or 75.5 (all) V/cm against 57.7 ± 3.6, under all readings (cell 41). See B1. |
| fig2-modulated-locks-to-beats | partially_reproduced | 97% of APs fall near beat peaks (chance 50%) and the maximum is 7 APs. Sustained depolarization is flagged in 5/84 sessions (6%) (cell 43). |
| fig2c-pure-more-aps | reproduced | Pure waves gave more APs in 47/49 pairs, and a lower threshold in 14 neurons against 0 (cell 45). |
| fig3b-low-conductivity-halves-threshold | blocked: data_missing | No 250-ms NaGlu session exists. |
| fig3-extrapolated-threshold | not_reproduced | The criterion needs only the NaCl mean × 2/16.4. Cell 51 prints 11.4 (bracketed) and 9.2 (all) against 7 ± 0.7. See B2. |
| fig3-not-heating | blocked: other | No neuron was tested at 63 V/cm in both solutions, the block the criterion names. The arithmetic matches only with 2/π. |
| fig3c-sustained-firing-2s | partially_reproduced | Parts (i) and (ii) hold in 4/4 neurons. The block is seen in 2/4, which is not more than half (cell 49). |
| figs1-eight-neurons | not_reproduced | 3 neurons. The archive also lists 3 subjects in 65 files. |
| figs1-aps-as-emission-decrease | reproduced | Decreases outnumber increases in 3/3 neurons under every reading (cell 56). |
| figs1-near-threshold-delayed-aps | reproduced | 3/3 under the adopted reading, at least 2/3 under the others; n=3 (cell 58). |
| figs1-stronger-field-shorter-delay-sustained-firing | reproduced | Correlations are negative in 3/3 and all neurons show sustained firing. One correlation is only −0.24 (cell 60). |
| figs1-culminates-in-sustained-depolarization | partially_reproduced | 1/3 under O4 (b), 2/3 under O4 (a) (cell 62). |
| figs1-noisier-than-fluovolt | reproduced | Height/SD is 7.8 against 12.8. The SD alone goes the other way (0.55% against 0.89%) (cell 64). |
| figs1-effects-same-as-fluovolt | partially_reproduced | Two of the three claims it depends on are reproduced. |
| figs2-neurons-tested | reproduced | 6 TTX neurons and 12 inferred vehicle neurons (cell 70). |
| figs2-before-firing-then-depolarization | reproduced | 20/20 fire and 14/20 end in sustained depolarization (cell 72). |
| figs2-depolarization-reversible | not_reproduced | 9/12 (75%) in the Figure 1 and 3 data, which decide. 001271 gives 38/38. The failures are three sessions of two neurons (cell 74). |
| figs2-ttx-abolishes-aps | reproduced | 6/6 neurons, 278 APs before and 0 after (cell 76). |
| figs2-ttx-blocks-sustained-depolarization | reproduced | Absent after TTX in 6/6 neurons and 9/9 fields (cell 78). |
| figs2-vehicle-keeps-response | not_reproduced | 12/12 still fire, but depolarization is kept in 5/7. The two "lost" neurons fire more APs at that field, which looks like rundown (cell 80). |
| fig4-polarized-poles-face-electrodes | reproduced | 13/13 with a known direction, so at least 13/17 (cell 98). See B6. |
| fig4-orientation-time-constants | blocked: metadata_insufficient | There are no shape or alignment labels. |
| fig4-no-pole-difference | not_reproduced | Charging τ differs (p=0.029) under the adopted reading. 11 of 16 readings and the dark-level variant find no difference (cell 104). |
| fig4-discharging-slower | partially_reproduced | +0.58 us, p=9e-5, larger in 29/34. The parallel group cannot be told apart (cell 106). |
| fig4-pooled-time-constants | not_reproduced | 0/4 within SEM (0.57, 1.50, 0.96, 1.20 us), and at most 1/4 under any reading (cell 102). |
| fig4-full-charge-within-3us | not_reproduced | Longest is 7.4 us; 29/34 are below 3 us (cell 108). |
| fig5-carrier-antiphasic | blocked: metadata_insufficient | C7 is not named in the files. |
| fig5-whole-cell-depolarization | blocked: metadata_insufficient | Same. |
| fig5-sine-asymmetry-c7 | blocked: metadata_insufficient | Same. |
| figs3-sine-asymmetry-c8 | blocked: metadata_insufficient | C8 is not named in the files, but see B9. |
| fig5fg-no-migration | blocked: metadata_insufficient | The 16 ROIs are not in the dataset. |
| fig6b-pulse-sensitivity | not_reproduced | 13.7 ± 1.0 against 28 ± 2.5, with 8/18 ROIs in range. Subtracting the camera level gives 25.8 and 18/18, which would pass (cell 114). |
| fig6c-sine-sensitivity | partially_reproduced | p<0.0001 at both ROIs in 8/9 cells, but one ROI is at 0.9%. Subtracting the camera level would pass (cell 116). |
| fig6d-sine-less-than-pulse | partially_reproduced | Smaller in 18/18 and the ratio of 38% is in tolerance. The mean of 5.2 is not 11.8 ± 1.7 (cell 118). |
| threshold-depolarization-estimate | not_reproduced | 0.49% and 4.9 mV, against 0.68 ± 0.11% and 6.8 ± 1.1 mV (cell 120). |

**Blocked claims checked on the archive (API metadata only)**
- **Figures 3A and 3B:** all 250-ms sessions in 001032, 001033, 001035, 001271 and 001272 name NaCl. Only 001030 and 001031 (2-s stimuli) name NaGluconate. 001034 is titled part 3 but has the same number of files per subject as 001032, so the real part 3 may never have been deposited. Draft versions hold no extra files for the datasets I checked (001034 and 001048 were not checked).
- **Figure 4 orientation:** 001273 gives electrode position only ("Up and Bottom", "Right and Left", or "not specified"), with no shape labels. Four cells were imaged in both directions, so only an unlabelled comparison is possible.
- **Cells C7 and C8:** no labels or ROIs were found in the 001274 metadata.

## B. Problems

1. **[affects a conclusion] Nominal volts used as delivered field** (cell 15; `load_fast`).
   - The files say the real amplitude was smaller, by a frequency-dependent factor not given. The notebook mentions this once, and does not carry it into any threshold claim.
   - It inflates all V/cm values and can distort the 20 to 2 kHz ratio. A factor of about 0.76 would turn 75.5 into 57.7 V/cm.
   - 001273's own text shows the possible size, for a different electrode: 40 V nominal was 25 V measured, and 80 V was 62 V.
   - It bears on `threshold-2khz-unmodulated`, `fig1-20khz-needs-twice-the-field`, `fig3-extrapolated-threshold` and `threshold-depolarization-estimate`. These failures should be stated as conditional on nominal volts.

2. **[affects a conclusion] `fig3-extrapolated-threshold` is blocked but testable** (cells 1, 50, 51). The criterion defines the value as the NaCl mean × 2/16.4. The notebook computes it and then does not judge it.

3. **[affects a conclusion] Camera level left in F0** (`optical`, `DARK`; cells 114 to 120).
   - The level is about 208 counts, against a median of 467 in lit images of 001274, so dF/F0 is diluted by about 1.8. My synthetic check turns a true 28% per kV/cm into 15.5%.
   - The paper does not mention background subtraction, so the default is defensible. It is still an open detail that flips `fig6b`, `fig6c` and `fig4-no-pole-difference` to reproduced.
   - It is shown only as a "variant" and left out of the counts of readings. The conclusions should name it.

4. **[affects a conclusion] Bracketed thresholds leave tiny groups** (cells 33 to 39). O7 (b) gives n=1 and n=2 for modulated 20 kHz. `fig1-20khz` gets its outcome partly from an undefined p value, which the code counts as a failure. `fig2d-5ap-above-1ap` fails because the two means come from different neurons. Both change under O7 (a).

5. **[affects a conclusion] Outcomes that hang on one adopted reading.** These are `fig1-max-rate-ceiling` (O3), `fig1-excitation-block` and `figs1-culminates` (O4), and `fig4-no-pole-difference` (weights, amplitude, scaling, ROI). They follow the claims file's rule but should be reported as fragile.

6. **[affects a conclusion] Centroid choice in `poles`** (cell 98). The adopted centroid uses only pixels within 128 of the image centre. With the whole outline the result is 7/13, or 7/17 overall, which would fail. The restriction is reasonable, as outlines include second neurons, but the criterion does not give it. The files give no polarity, so "towards the cathode" is untested and the "cathode side" and "anode side" labels are inferred from the response.

7. **[does not affect a conclusion] Soma mask departs from the criterion** (`dff`; cells 7, 8, 17, 18). The claims file calls the Otsu mask best supported. The notebook adopts the whole 16 × 16 frame and relabels both O1 readings as variants, so "the readings agree" excludes O1.
   - The choice is justified: Otsu picks membrane strips and detects "APs" before the stimulus in 58% of sessions.
   - It should be declared as a deviation, because Otsu would change `fig1-max-rate-ceiling` and `figs2-before-firing-then-depolarization`.

8. **[does not affect a conclusion] 17 experiments, not 19** (cell 82). Only the lowest voltage per cell and direction is used, although the criterion says to use all. The 22 available sets were never run together. Two of the 17 are at 60 and 100 V, not the 40 V of the rest. The 40 V variant is shown only for the pooled time constants, which miss widely anyway.

9. **[does not affect a conclusion] C8 may be identifiable** (cell 121). In shape and pole layout, 6_20240523 (cell 96) resembles the cell in Figure S3A. 7_20240523 behaves like C7: sine ROI 2 is 93 to 94% smaller and both ROIs depolarize. The claims file requires labels from the dataset, so the block stands. Choosing C7 by its result would be circular. The Figure 5 legend also cites 12 sessions, while these cells have at most 5 per rate.

10. **[does not affect a conclusion] No bleaching correction for 001030 in `figs2-depolarization-reversible`** (cell 74). F2 requires it. Without it, 001030 contributes 0/0 sessions, although c7 and c8 show the block in cell 49. Adding both as passes gives 11/14 (79%), still below 90%.

11. **[does not affect a conclusion] O4 (b) flags sessions with no depolarization** (`finish`; cell 43). Four of the five flagged modulated sessions have a mean dF below F0. When the recording is too short after the stimulus, the code silently uses O4 (a) instead. The fifth session keeps the outcome partial.

12. **[does not affect a conclusion] Vehicle change is inferred from pauses** (`change_time`). The rule is stated. It is weak for 13_20240731 (167 s) and ambiguous for 14_20240801 (320 and 327 s).

13. **[does not affect a conclusion] Unscaled fits hit the author's 20-us limit** (`fit_kinetics`; cell 102). This happens in 5 to 9 of 68 values, so those means reflect the limit. The adopted fits have none.

14. **[does not affect a conclusion] Labelling.** The 5-SD row in cell 76 is called a "reading", but the criterion calls it a variant. The 1-ms smoothing in `find_aps` is a stated assumption and is supported by the TTX control (0% false APs, against 35% without it).

**Claims file against the paper:** I found no misreading that changes an outcome.

**Helper checks on synthetic data:**
- `find_aps` found 4 of 4 APs, and none on a bare plateau.
- `fit_kinetics` recovered 0.70 and 0.90 us.
- `loess` with the sine regression recovered a slope of 10.0 for a true 10.
- There is no train/test split, so leakage does not arise.

## C. Could not check

- **Delivered field:** it needs the oscilloscope calibration by frequency, which is not in the files' text. A table showing which calibration factor would bring each threshold claim into tolerance would show how much depends on it.
- **Pixel-level steps:** I did not download data, so copies, relabelled neurons, unlit images and reversed files rest on the printed outputs. These look consistent.
- **Relabelled neurons:** results with the original subject names are not shown. By my count `fig1-pure-sine-excites-all` would still fail (16/18 at 20 kHz).
- **Reference region:** it stands in for the paper's debris ROI and is only drawn. Its trace during the pulse would show whether it really does not react.
- **Figure 4 with all 22 sets, and `fig4` claims at 40 V only:** adding these rows would settle B8.
- **C8:** full-size images of the nine cells beside Figure S3A would allow a match by shape.
- **Figures 1 to 6:** their images are not under `paper/`, so nothing read only from them could be compared.
