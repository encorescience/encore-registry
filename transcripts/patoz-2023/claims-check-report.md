The claims file for `patoz-2023` is **ready for an attempt** (`ready: true`). I corrected several points in it.

**Checker result, after the edits:** `claims/patoz-2023.yaml: 23 claims, 22 quotes, 41 statistical values, 0 problems`

I compared every expected value, standard deviation and p-value with Tables 1 to 5 and found no transcription errors. Equation 1 is missing from the stored text, so I checked it against the article's XML at Europe PMC, and the file has it right. Each main finding has a claim, and none comes from outside the paper. I did not read the figure images or look at the dataset.

**Changes**
- **Peak detection (O5), affecting `table4-single-foot-peaks-similar`, `table4-force-variability` and `table5-force-asymmetry`:** I reversed the order of the two readings. The old first reading would make Fz,peak1 and Fz,peak2 the same as Fz,peak front and Fz,peak back, but Table 4 gives them different values.
- **Time of the total peak (O6), affecting `table4-time-to-total-peak-similar`:** the paper leaves open which foot-strike the time is counted from. I added two readings.
- **Outcome rule, all claims:** the criteria gave no outcome when the tests agree with the paper but a mean is outside tolerance. That now counts as partially reproduced. A reported difference that is absent or reversed counts as not reproduced.
- **`speed-matched-selection`:**
  - The tolerance on mean speed is now 0.22 (was 0.113), the paper's standard deviation, following the file's own rule.
  - The sexes in Table 1 are to be reported beside the selection.
- **`table1-pd-severity`:** I added a criterion, which names the open choice between total and motor UPDRS score.
- **`table4-single-foot-peaks-similar`:** I added the four missing means for peak times as a percentage of stride time.

**Still open**
- **Turns:** they were removed by hand with no rule given, so every gait claim rests on an assumption about them.
- **First and second peaks:** the Methods do not say how they were found. The preferred reading is inferred from Table 4.
- **Total peak window:** the Methods say stance, while the Table 4 legend says double support. Both stay as readings.
- **Borderline p-values:** the total peak and the variability of stance time in ms are both printed as p = 0.05 and counted as significant. Small processing differences could change those outcomes.

Nothing was committed or pushed.
