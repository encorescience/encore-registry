## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig1-sensor-specifications | partially_reproduced | The maps are 128 x 32 (cell 14). The traces run at 43.5 frames/s, outside 45 to 55. The 0 to 2 s and -2 to 6 s axis of Supp. Fig. 4b supports this, as 348 frames / 8 s = 43.5. The pitch is untestable, and the criterion has no "partial" rule, so this grade is my judgment. |
| suppfig1a-ph-sensitivity | not_reproduced | With pH 4.01/6.86/9.18, the central pixels give 43.4 to 45.0 mV/pH and all pixels 38.9 (cell 16); the lower limit is 46.44. The slopes do exceed 32.8. The recording behind 51.6 (about 2.30 V at pH 4.01, buffer 10.01) is not deposited, so this is a miss on another calibration, not a refutation. |
| suppfig1b-defective-pixels | blocked (data_missing) | Neither the 12 sensor maps nor the Supp. Fig. 1b map is in the archive. The paper gives no threshold for "dark". |
| suppfig1c-ph-levels-distinct | partially_reproduced | All Tukey p values are far below 0.001. The ranges overlap with all pixels and under every dark-pixel exclusion (cell 18). They separate only when 14 to 17% of pixels are trimmed on both sides, which is close to circular. |
| suppfig1d-inter-pixel-variation | reproduced | Medians are 0.0061, 0.00369 and 0.01712, and the means are also within tolerance. All are below 0.027 (cell 20). |
| suppfig2-insertion-depth | blocked (data_missing) | There are no white-light voltages and no border in the archive. |
| suppfig3-histology-v1 | reproduced (weak, by eye) | The tract is plain in caudal dorsal cortex above the hippocampus (cell 22). Placing it in V1 is an assumption, as the criterion says. |
| fig2c-direction-specific-patterns | reproduced (weak) | (a) Both signs occur under every measure. (b) The mouse is higher in 8 of 8 directions under all intervals and regions (cell 26). Part (a) is nearly guaranteed because ddpH sums to zero. |
| fig2d-no-change-in-saline | reproduced | 0.60, 0.66 and 0.47% of pixels are significant in the three saline experiments, against a 5% limit (cell 28). It does not matter which one is the representative. |
| fig3-more-large-changes-in-brain | reproduced | The mouse is higher in 8 of 8 directions under (a), (b) and (c). Under (a) the totals are 5063 against 1648 pixels (cell 30). |
| fig3a-direction-of-shift | partially_reproduced | 4 of 6 directions agree by median and by interval (a) counts; 135 and 270 degrees fail (cell 32). The mean gives 3 of 6 and interval (b) gives 2 of 6, so this holds only under the more favorable readings. |
| fig3b-no-shift-in-saline | reproduced | 8 of 8 saline medians lie inside interval (a) (cell 34). The mouse medians do too, so the test does not discriminate. |
| fig4-more-pixels-beyond-threshold | reproduced | The mouse median is higher in 8 of 8 directions for acid plus alkali (cell 36). |
| fig5a-significant-pixels-differ-by-direction | blocked (data_missing) | There are no trial values and no significance map. The counts do bear on part of it; see B1. |
| fig5b-anova-brain-vs-saline | reproduced | The group effect in the model with interaction is F = 8.322, p = 0.0050, with brain higher (cell 38). The error df is 80; the printed 95 is the total. |
| fig5c-pooled-brain-vs-saline | partially_reproduced | Student p = 0.0034 (72 against 24) and 0.032 (9 against 3), with brain higher (cell 40). Neither reaches 0.001. |
| suppfig4a-three-response-types | blocked (data_missing) | There are no trial values, pixel time courses or category counts. |
| suppfig4b-time-constants | partially_reproduced | 0 of 8 combinations match, and no single constant is within tolerance. Every fast constant is below 1 s (5 to 332 ms, cell 42), which meets the partial rule. |

**Archive check for the blocked claims.** The Figshare API lists one version with two files, the workbook and the Supp. Fig. 3 TIFF. The description names only Figs. 2c, 2d, 4, 5b, 5c and Supp. Figs. 1c, 1d, 3 and 4b. The four blocks are justified, but three have testable fragments:
- **suppfig1b:** the Supp. Fig. 1c map has 1.0 to 3.3% dark pixels, depending on the cut (0.2 to 0.05 V, cell 18). This brackets 2.89% but comes from another recording.
- **suppfig4a:** the Supp. Fig. 4b sheet shows that all three categories occur in every mouse, pooled over directions. It does not give their shares.
- **fig5a:** see B1.

## B. Problems

1. **[affects a conclusion] Cell 12, fig5a.** "None can be run" leaves out evidence the notebook already has. The Fig. 5b counts come from the paper's own test. Over eight directions, no mouse exceeds 1.46% of 4096 pixels, or 2.67% of 2240 brain pixels (cell 28). Whichever reading the paper used, the ">5% of pixels" condition therefore fails for every mouse. The claim can stay blocked for the other readings, but this should be stated.

2. **[affects a conclusion] Cell 40, fig5c.** The outcome depends on the pooling.
   - The workbook's "Fig. 5c" rows are per-direction means. An 8 against 8 test on them gives p = 3.5e-5, which probably explains the printed p < 0.001.
   - The claims file does not list this reading, and it conflicts with the legend's n of 9 and 3. By the criterion the outcome is partial.
   - The conclusion should state this. It should also say that Welch on 72 against 24 gives 3e-6, and that directions within an animal are not independent.

3. **[affects a conclusion] Cell 16, suppfig1a.** Only half of the criterion's combinations were run, and on a different recording from the one behind 51.6. A "not reproduced" verdict must carry that limit.

4. **[does not affect a conclusion] Cells 42 and 43, `fit_rising`: the "sub-second" result is nearly empty.**
   - 12 of 16 fast constants are shorter than one 23 ms frame, and several sit on the 5 ms search limit. They describe a step at onset, not a resolved time course.
   - Slow constants run from 0.45 to 100 s, so they are not identified.
   - With free amplitude signs, only 13 of 16 fast constants are below 1 s.

5. **[does not affect a conclusion] Cell 42: time zero is fixed and not varied.**
   - The from-zero equation forces y = 0 at a frame where the response has already jumped. The trace is already at 18 to 25% of its plateau one frame earlier.
   - In my synthetic test, a zero one frame late halved a 50 ms constant to 26 ms.
   - The bias pushes the fast constant down, so it is unlikely to turn the partial result into a match.

6. **[does not affect a conclusion] Cell 42: the printed constants are not shown to be excluded.** For the fit to the peak of the median with a constant, the separate 2% ranges contain the paper's fast and slow values for both responses. The notebook shows that the best fits differ, not that the paper's values fit badly.

7. **[does not affect a conclusion] Cells 5, 6 and 43: possible selection effect, not mentioned.** Pixels were sorted by stimulus against pre-stimulus on the same trials that are then plotted. This alone can produce steps exactly at 0 and 2 s, as seen here. The traces are weak evidence for real kinetics.

8. **[does not affect a conclusion] Cell 26, fig2c.** Correlations between direction maps have nearly the same median in mouse (-0.137) and saline (-0.131), both near the -0.143 expected for unrelated maps. They give no support for "distinct patterns". The mouse maps also have defective-looking end rows that inflate the means and the counts outside the interval. The count result survives without them (cell 24).

9. **[does not affect a conclusion] Cell 24.** Thresholds come from one saline map, so 5% of its pixels are outside by construction. The paper used three experiments. The notebook states this.

10. **[does not affect a conclusion] Cell 28, fig2d.** The deposited rates are far below the nominal 5%, or the 3.7% the notebook derives, so the 5% limit is very lenient. All nine mice would also pass as "no change".

11. **[does not affect a conclusion] Cell 36, fig4.** Acid alone gives 7 of 8 directions, mice 1 and 3 are below every saline experiment, and a per-experiment test gives p = 0.28. The result is a difference in medians, not a demonstrated group effect.

12. **[does not affect a conclusion] Cell 22, histology.** No basis for placing the tract in V1 is stated. The 1.10 mm surface-to-tip length is at odds with 2.0 mm insertion. At rows 1450 and 1500 the "slit" is the edge of the search window (column 1860), not the slit.

13. **[does not affect a conclusion] Claims file, suppfig1d.** It says the ± at pH 4.01 "cannot be an SD". Cell 20 shows it is: the SDs over 12 sensors are 0.00122, 0.00274 and 0.0117, matching the printed values. The inference failed because sensors 11 and 12 (0.041 and 0.050) lie beyond the drawn axis. The printed central values are medians.

14. **[does not affect a conclusion] Tension inside the paper, not noted.** Supp. Fig. 4a shows most brain pixels as significant at 90 degrees. The Fig. 5b counts never exceed 4.44% of the sensor in any mouse and direction.

**Helper checks on synthetic data.** `two_way` matches statsmodels for both models. `saline_interval` and `outside` give the expected 5% for (a) and (b). `step_frame` finds the true edges. `fit_rising` recovers a 250 ms constant, but not a 14 s one from a 2 s window, even without noise. I found no hard-coded results, unit errors or train/test leakage.

## C. What I could not check

- **Workbook block offsets in `load`.** I did not download the data. The zero sums, whole-number percentages and Fig. 5c row match support them. Printing the header cells beside each block would settle it.
- **Whether the paper's time constants fit acceptably.** This needs the residual sum of squares at (250.2 ms, 14.19 s) and (231.0 ms, 6.99 s) beside the best fit, plus fits with time zero shifted by one or two frames.
- **Whether the deposited traces are baseline-subtracted.** The notebook does not print the pre-stimulus mean per mouse.
- **fig3a in brain rows without the defective tip.** The notebook runs rows 25 to 110, not the brain rows with the tip removed (for example 59 to 111).
- **Brain border, trial-level tests and three-experiment thresholds.** The deposited data do not allow these.
- **Main-text figures, Eqs. 1 to 7, `docs/protocol.md` and `docs/archives/`.** These were not among my materials. I followed the instructions in the request and queried the public Figshare API directly.
