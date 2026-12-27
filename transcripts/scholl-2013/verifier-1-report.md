**A. Outcomes** (26 claims in `scholl-2013.yaml`: 9 tested here, 17 blocked)

| Claim | Outcome | Reason |
|---|---|---|
| lgn-osi-population | reproduced | Cell 15: under the clipped readings, mean, SD and median fall within tolerance for every selection. All cells with no ANOVA give 0.189/0.142/0.153, n = 72. Controls with no ANOVA give 0.185/0.134/0.156, but n = 52, not 53, because 20 cells carry the muscimol flag. The "keep" readings fail because cell 11 has OSI −3.40. |
| lgn-sine-square-same | blocked (metadata_insufficient) | No field records the waveform (cell 18). The archive's file list holds only `mouselgn.zip` and the docs. |
| lgn-sine-square-paired | blocked (data_missing) | Each file holds one set of 12 directions (cell 18), so no neuron was recorded under both waveforms. |
| lgn-tuned-fraction | reproduced | Cell 20: all cells with no ANOVA give 29–30 tuned of 72 (0.40–0.42) under every S/N reading. With the claims file's ANOVA applied, the fraction holds (0.40–0.415) but the count drops to 21–22, outside 30 ± 3. So the outcome rests on not applying the ANOVA. |
| lgn-horizontal-overrepresentation | partially_reproduced | Cell 22: under convention (a) the 0° bin is the largest (10 vs 8 in the 30° bin) with all 6 bins occupied, and the mean axis is 8°, Rayleigh p = 0.003. Under convention (b) the 90° bin holds only 2. The data do not settle the convention, so the result rests on (a). |
| lgn-tuning-width | reproduced (fragile) | Cell 24: 3 of 48 combinations meet both mean and SD. Examples: no ANOVA, S=pre, N=clip, DC, free preference gives 37.1/22.6; ANOVA, S=blank, N=clip, DC, free gives 40.4/21.2. The likely main reading (no ANOVA, S=blank, N=clip, DC, free) gives an SD of 24.44, just outside 22 ± 2.2. |
| lgn-direction-selectivity | not_reproduced | Cell 27: the SD is never within 0.25 ± 0.025 (0.296–0.59). The fraction significant under bootstrap readings (i)/(ii) is 0.40–0.68 against 0.83. Only reading (iii) reaches 0.83–1.0, and that reading is biased toward 1. The mean (0.39–0.51) is in range in about half the rows. |
| fig2-example-cells | blocked (metadata_insufficient) | No panel identifiers. Matches are listed in cell 30. 2C (OSI 0.50, DSI 0.89) matches only cell 13, and only under S=pre. |
| lgn-rf-orientation-match | blocked (data_missing) | There are no sparse-noise data in the archive's file list or in the zip. |
| muscimol-lgn-osi | partially_reproduced | Cell 32: mean, SD and median are within tolerance in 7 of 8 rows (e.g. 0.200/0.166/0.141), and the rank-sum test gives p = 0.39–1.0, not significant. The count is never 19: 20 with no ANOVA, 18 with it (tolerance 0). |
| fig3-example-cells | blocked (metadata_insufficient) | No panel identifiers. No muscimol-flagged cell matches 0.07 under any reading (cell 30). |
| mouse-v1-vm-less-than-lgn | blocked (data_missing) | No V1 records in the archive. Its LGN median part (0.15) is testable and holds: 0.151–0.157 (cell 15). |
| mouse-v1-vm-simple-complex-same | blocked (data_missing) | No V1 records. |
| mouse-lgn-vs-v1-simple-vm-same | blocked (data_missing) | No V1 records. Only the LGN median is testable, and it holds. |
| mouse-v1-spike-osi-higher | blocked (data_missing) | No V1 records. |
| mouse-v1-spike-simple-complex-same | blocked (data_missing) | No V1 records. |
| mouse-v1-extracellular-osi | blocked (data_missing) | No V1 records. |
| mouse-v1-depth | blocked (data_missing) | No V1 records. |
| peak-rate-not-related-to-osi | partially_reproduced (LGN part only) | Cell 35: the LGN median of 14.7 ± 1.47 is met only with the ANOVA applied and spontaneous rate not subtracted (14.40 for all 53 cells; 14.18 for controls). There the slope is also within 0 ± 0.002. With no ANOVA the median is 9.5–11.8, which fails. The V1 part is blocked. |
| osi-ci-larger-for-selective | partially_reproduced (LGN part only) | Cell 38: CI width rises with OSI under every reading (Spearman ρ 0.39–0.61). A slope inside 8.7 ± 6.8 that is stable across seeds appears only with the ANOVA applied, all cells, S=pre, N=keep, reading (a): 5.4–6.0 over five seeds (cell 39). Other matches are unstable (9.3, bootstrap SD 347, −21.7 at another seed) or sit on the edge (1.88–1.93 against a 1.9 bound). Clean readings give 0.7–1.6. The V1 part is blocked. |
| fig4b-tuning-curves | blocked (data_missing) | No V1 or cat records. The LGN part is shown (orthogonal response 0.56 ± 0.31, cell 41) but not judged. |
| cat-lgn-osi | blocked (data_missing) | No cat records. |
| cat-lgn-less-than-mouse-lgn | blocked (data_missing) | No cat records. The mouse part is lgn-tuned-fraction. |
| cat-v1-vm-higher | blocked (data_missing) | No cat records. |
| cat-v1-spike-osi | blocked (data_missing) | No cat records. |
| mouse-no-lgn-to-v1-increase | blocked (data_missing) | No V1 or cat records. |

I checked the archive directly. The S3 listing and `filelist.txt` hold only `docs/*`, `checksums.md5`, `filelist.txt` and `mouselgn.zip` (72 files plus a README). So every data_missing block is confirmed. The only blocked claims with a testable part are the three that use the LGN median or tuned fraction, as noted in the table.

**B. Problems**

1. [affects a conclusion] **Response criterion (cells 13, 15–38).** The notebook's main analysis drops the claims file's ANOVA (reading A). It states this as an assumption and gives a reasonable reason: the paper says "72 relay cells" and "median OSI 0.15, n = 72". But the claims don't all hold under the same selection:
   - lgn-tuned-fraction needs the ANOVA off (count 30 of 72).
   - The peak-rate LGN median and the stable osi-ci slope need it on (53 cells).
   
   No single selection reproduces all of them, and the notebook does not say so.
2. [affects a conclusion] **Possible misreading in the claims file (lgn-osi-population, muscimol-lgn-osi).** The claims file reads the paper's "n = 53" as the cells recorded without muscimol (72 − 19). In the data, the claims file's own ANOVA passes exactly 53 of 72 cells. On those 53, mean, SD and median all match (0.193/0.152/0.157, cell 15, row 5). This suggests "53" may mean the cells passing the response criterion. The claims file does not name that reading, and it only judges the count under reading (a).
3. [affects a conclusion] **Muscimol flag count (cells 32–33).** The flag marks 20 cells against the paper's 19. With the ANOVA, the split is 18/35, so neither selection gives 19/53. The notebook reports this but cannot resolve it. It decides the count part of muscimol-lgn-osi and the 52-vs-53 count in lgn-osi-population.
4. [affects a conclusion] **Too few ANOVA variants (`visual_anova`, cell 10).** The paper's criterion is "ANOVA between spontaneous firing rate during blank periods and visual stimuli". Two other reasonable readings were not run: blank against the pooled stimulus trials, and blank against the preferred direction. Either could keep many more cells, perhaps all 72. The notebook says "no reading tried here keeps all 72", but it tried only two.
5. [affects a conclusion] **Too many readings (`lgn-tuning-width`, cell 24; `osi-ci`, cells 38–39).** Tuning width passes in 3 of 48 combinations, and the osi-ci slope passes only under the S=pre, N=keep readings. The keep readings produce OSI > 1 or < 0 and DSI > 1 (cells 10 and 27). Calling these "reproduced" rests on choosing among many readings, some of which yield impossible values. The notebook gives no leading reading.
6. [does not affect a conclusion] **Biased bootstrap reading (`dsi_boot`, reading iii).** Choosing the preferred direction anew in each resample pushes DSI positive, so the fraction significant is about 1.0 by construction. Only this reading approaches 0.83.
7. [does not affect a conclusion] **Undefined resamples dropped (`ci_widths`).** `nanpercentile` silently drops up to 2348 of 10,000 undefined resamples for one cell under the clip readings, which biases that cell's CI. The stable matching reading (S=pre, N=keep) is not affected.
8. [does not affect a conclusion] **Uninformative slope tolerance (`peak-rate`, `boot_pca_slope`).** The PCA uses unscaled variables, and the rate's variance dominates, so the OSI-on-rate slope is close to an ordinary regression slope and close to 0. The 0 ± 0.002 test is weak. Spearman ρ (−0.27 to 0.18, mostly not significant) is the more telling figure.
9. [does not affect a conclusion] **Synthetic tests of the helpers.** I tested `trial_coefficients`/`peak_responses` (F0 and F1 recovered from simulated Poisson trains), `osi`, `dsi`, `fit_two_gauss` (σ = 30 recovered exactly with the DC term) and `boot_pca_slope` (slope 2 recovered). All are correct.
10. [does not affect a conclusion] **Stimulus parameters differ from the Methods (cell 44).** 42 of 72 cells were shown 1.0 s or 4.0 s gratings, and cell 2 at 1 Hz; the Methods say 1.5 s and 2–4 Hz for mouse. This fits the descriptor's "many of these neurons are in the dataset" and leaves open whether the deposited set is the paper's set. The notebook reports it without drawing that conclusion.

**C. What I could not check**

- **The zip's README** (`mouselgn/README`) is listed in cell 3 but never printed. It might explain the muscimol flag, the waveform or which cells the paper used. Printing it would settle whether lgn-sine-square-same is really metadata_insufficient.
- **Proxies for the waveform groups.** There are 11 cells at 4 s and 11 at contrast 64, which echoes the paper's 11 paired cells, but nothing ties them to the waveform. A cross-table of duration × contrast × scan rate against cell number would show whether any field splits the cells 48/24.
- **ANOVA pass counts** under the blank-vs-pooled and blank-vs-preferred variants. These are needed to judge problem 4.
- **Selection consistency.** A single table of every testable claim under one selection (ANOVA on vs off), with S=blank, N=clip, would show how much the outcomes depend on the choices in problems 1 and 5.
