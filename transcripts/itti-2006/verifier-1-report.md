## A. Outcomes

Tally over the 21 claims: 10 reproduced, 6 partially reproduced, 4 not reproduced, 1 blocked.

| Claim | Outcome | Reason |
|---|---|---|
| valid-sample-count | reproduced | 19 selections meet the paper's rule. Selection A has 13,770 frames, 45 traces and 320,469 samples (paper 324,036 ± 32,404). The outcome holds for every onset and blink reading (cell 12). |
| gaze-stays-inside-display | not_reproduced | 1,140 valid samples (0.36%) lie outside the display in A, and 1,001 with blinks left out. The count is above zero in every reading (cell 14). The README also says gaze may leave the screen. |
| table1-three-humans-predict-one | partially_reproduced | Human 76.34 against 52.21 ± 4.78; random 99.99; 84.4% of samples below random, p ≈ 0. The readings span 70.4 to 79.8, so none is within tolerance (cell 37). |
| table1-random-at-chance | reproduced | With the claim's own seed: 100.023, 100.012 and 99.944, all within 0.1. Four of its five seeds pass, and 16 of all 25 draws. The "not_reproduced" main row uses another claim's seed (problem 1). |
| table1-nsnf-salience | partially_reproduced | 83.24 against 87.51 ± 1.25; order and test hold (68.9% of samples). Only the all-235-trace reading is within tolerance (86.34) (cell 25). |
| table1-nsf-salience | partially_reproduced | 77.06 against 81.85 ± 1.82; order and test hold. Only implementation T is within tolerance (80.06) (cell 27). |
| table1-sf-salience | partially_reproduced | 56.33 against 77.24 ± 2.28; order and test hold. Every reading gives 51 to 60, about 17 to 26 points from the paper (cell 29). |
| foveation-improves-salience | reproduced | −6.18 points, 82.5% of samples lower, p ≈ 0, 45 of 45 traces. The same in every reading (cell 33). |
| shifting-improves-salience | reproduced | 83.24 > 77.06 > 56.33. S.F is lower in 78.1% and 71.3% of samples, p ≈ 0 (cell 35). Much of the gain also appears with gaze from another clip (problem 5). |
| table1-features-above-chance | partially_reproduced | All 15 orders and tests hold, but only 3 of 15 scores are within tolerance (cell 44). |
| salience-better-than-each-feature | reproduced | NS.NF salience 83.24, best feature 93.02. Holds in every reading (cell 46). |
| salience-better-than-intensity | reproduced | Margins of +12.6, +18.4 and +37.8 points (cell 48). |
| foveation-improves-flicker-orientation | reproduced | Flicker −7.70 and orientation −4.42, against at most 1.72 for the others. Both have most samples lower, p ≈ 0 (cell 50). |
| foveation-intensity-unchanged | not_reproduced | Change −0.36, close to the paper's, but 67.2% of samples are lower with p ≈ 0, where the criterion needs p ≥ 0.1 (cell 52). |
| shifting-feature-changes | partially_reproduced | Flicker (−7.97) and motion (−5.68) improve and colour worsens (+1.06), but intensity (−1.30) and orientation (−3.97) improve. Most motion samples lie on the other side (share lower 0.445) (cell 54). |
| table2-variant-affects-human-scores | reproduced | All six p ≤ 8.6e-148 (cell 57). On the 45 trace means, colour and intensity show no effect (p = .59, .54). |
| table2-variant-barely-affects-random | reproduced | No feature has p < .05 with any of the claim's five seeds, and every random F is far below the human F (cell 59). |
| intensity-least-affected | not_reproduced | Main run: colour 339 < intensity 498. This is fragile: selection B and the border-excluded reading give the paper's order (cell 61). |
| fig5-human-tail-towards-zero | reproduced | Tail differences of 0.255, 0.345 and 0.547; random is more concentrated at 1 in all three variants (cell 41). |
| all-variants-between-humans-and-chance | not_reproduced | S.F (56.33) scores better than the human-derived map (76.34); fraction 1.85 against 0.476 (cell 39). The lowest human-derived reading (70.43) is still above every S.F score. |
| saccade-transients-seldom-in-saliency-map | blocked (methods_underspecified) | The paper gives no measure, threshold or count. |

**Blocked claim, archive check.** I listed the contents of all four zips through the API.
- The archive holds 50 original clips, 235 original traces, scripts and `results_*` files.
- The README says its model outputs come from software revision 9830, with one result line per saccade. Neither the README nor the file list shows a shifted, eye-centred variant.
- The notebook's own S.F maps could be inspected, but any test would need an invented measure. No part is testable, so blocked is right.

## B. Problems

1. **[affects a conclusion] Wrong random draws in the readings tables (cells 21, 31, 59, 63).**
   - `slim` takes its draws from the table2 claim's seed, so the main row for table1-random-at-chance says "not_reproduced" while the claim's own seed says "reproduced".
   - The rows for integrated features, M and T use `random_all`, which is a different draw (the table1-random claim's first seed).
   - Their changed outcomes in the two random-score claims are therefore confounded with the draw. For example, T uses the same colour maps as the main run, yet its colour F is 6.96 against 0.61.
   - Neither pattern should be read as an effect of the implementation.

2. **[affects a conclusion] The foveation constant best supported by the paper was not run for NS.F (cells 9, 10, 18).**
   - The notebook's fit to Figure 3 puts the coarsest level at 600 to 800 pixels, not the claims file's 400 or 530.
   - Only S.F was run at 640, on 300 frames. The "S.F at 640 px" row reuses NS.F at 400.
   - NS.F rises from 77.37 to 78.80 between 400 and 530, and its tolerance starts at 80.03. A larger distance could therefore change table1-nsf-salience to reproduced.
   - The claims file's [K] readings, measured on the schematic Figure 2, look doubtful for the same reason.

3. **[affects a conclusion] The 240 Hz reading is confounded for flicker and motion (cells 18, 21; `Model.step`, `score_clip`).**
   - Motion compares successive model inputs. At 240 Hz the video frame is unchanged for about seven of eight inputs, so motion is empty or driven by foveation jitter.
   - In my synthetic test, NS.NF motion was undefined in 88% of samples at 240 Hz, against 5% at frame refresh.
   - The notebook compares NS.F at 240 Hz with NS.NF at frame rate and does not say so.
   - This plausibly explains the NS.F motion score of 101.1, the "not_reproduced" for table1-features-above-chance and the "partially" for foveation-improves-flicker-orientation in that column. I gave these no weight.

4. **[affects a conclusion] intensity-least-affected depends on the clip selection.** Nineteen selections fit the paper and only two were scored, with opposite outcomes. "Not reproduced" is the main-run result, not a stable finding.

5. **[affects a conclusion] Much of the improvement with realism is not specific to the gaze (cell 20).**
   - With gaze from another clip, NS.F still gains 5.65 of 6.71 points, and S.F gains 20.26 of 30.55 over NS.NF.
   - My synthetic test, with gaze independent of content, also gave S.F 88.5 against NS.NF 99.1.
   - The criteria are still met, but the interpretation of foveation-improves-salience, shifting-improves-salience and the S.F tail must carry this caveat.

6. **[does not affect a conclusion] The main model `R` departs from the Methods.**
   - The Methods sum all feature maps after two competitions, which is `M`. `R` adds a within-category competition and a division by map count.
   - It was chosen on one printed map (R 0.906, M 0.741), although T fits better (0.936).
   - It is stated as an assumption, and `M` gives the same outcome for every claim not subject to problem 1.

7. **[does not affect a conclusion] The brightness of the photograph is not mentioned.** The paper says Figure 3 shows it slightly brighter than used. The notebook uses the printed version without stating this or varying it. The inpainted rectangle and grey padding appear only in the helper. S.F misses its value by 21 points, so this belongs among the possible causes.

8. **[does not affect a conclusion] Many readings are short runs.** The onset, five-level, 640-pixel and 240 Hz readings use one trace per clip and 160 or 300 frames. The "partially" entries for table2-variant-affects-human-scores there also appear in the matching short main-setting rows, so they come from the subset, not the reading.

9. **[does not affect a conclusion] Reading [clips] (b), all traces, was run only for NS.NF.** The foveation claims were not tested on it, and the notebook does not say why.

10. **[does not affect a conclusion] The random score is 100% on average by construction.** Table1-random-at-chance checks the sampling code and the size of the noise, not the model. The 0.1-point tolerance is only about two standard deviations of a draw (0.04).

11. **[does not affect a conclusion] The sensitivity of the human-derived score is not resolved.** Blobs of 1.4 and 2.8 degrees give 61.4 and 47.9. The paper's 52.21 would need blobs wider than its stated 0.7 degrees, or some other difference.

**Checks that passed**
- On synthetic inputs: sign-test direction, the 34 × 24 sampling area, equation 3, score column order, the human-derived map and the foveation levels.
- By reading the code: the leaky integration and the S.F coordinates.
- Trace counts per observer match the archive listing.
- I found no hard-coded result; the paper's values are used only for comparison. No model is trained, so there is no leakage.

## C. What I could not check

- **NS.F with the coarsest level at 600 to 800 pixels.** A full-clip NS.F run at 640 and 700 would settle problem 2.
- **Stability across clip selections.** The five features' human F values for more of the 19 selections would settle problem 4.
- **The 240 Hz reading.** NS.NF at 240 Hz, and the number of undefined samples per feature in each 240 Hz run, would show how much is artefact.
- **Reading effects on random scores.** The readings tables recomputed with each claim's own seed and the same draw in every row would separate reading from draw.
- **The cause of the low S.F score.** S.F with a darkened photograph, and example S.F maps beside Figure 4c, would help. Only the NS.NF map was compared with the paper.
- **Toolkit and cited-paper details.** I did not have the toolkit code, Itti et al. (1998) or Itti & Koch (2001b), so I could not confirm the filter parameters attributed to them.
- **The clip-selection function on real frame counts.** I did not download the data. A printed list of categories and frame counts per clip would allow the 19 selections to be recounted.
