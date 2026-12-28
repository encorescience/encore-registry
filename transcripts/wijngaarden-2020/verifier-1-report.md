## Verification, round 1: doi:10.7554/elife.59816 (Dryad 8cz8w9gnj, version 89894)

The claims file has 71 claims. The notebook tests 11 and blocks 60 (43 data missing, 17 metadata insufficient), and its ids match the claims file. I did not open the data or re-run the notebook. I ran helper functions on synthetic inputs and queried the Dryad API.

### A. Outcomes

**Tested claims**

| Claim | My outcome | Reason |
|---|---|---|
| fig1e-border-cell-fraction | not_reproduced (provisional, B1) | Cell 13: 543 of 6827 = 7.95%, below the 8.1% bound. The total (limit 5956.5) and the count (limit 533.5) are also too high. Every reading run is below 8.1%, but B1 describes one not run that could move this to partial. |
| figs1-2d-emd-independent-of-rate | reproduced | Cell 15: border cells r = 0.028, p = 0.51. The first, last and per-recording-rate variants all have p > 0.3. |
| figs1-2e-emd-against-distance | partially_reproduced | Cell 17: Pearson 0.265 to 0.297 and Spearman 0.220 to 0.262. All are positive with p < 1e-6 and outside 0.153 to 0.187. |
| figs1-2c-border-score-misses-cells | reproduced (provisional, B2) | Cell 19: 44.9% pass in either session and 25.2% in both, against a bound of 50%. The "either" result is close to the bound, and the score departs from the criterion. |
| fig1g-rate-not-different | reproduced (depends on reading) | Cell 21: p = 0.374, or 0.738 against other cells at 0.5 Hz or more. With border cells defined by the rate in each recording, p = 0.032 (B5). |
| fig1h-spatial-correlation-higher | partially_reproduced | Cell 23: border median 0.519 is within tolerance and p = 3.5e-150. The other cells' median of 0.192 is below 0.197, and 0.196 in the most favourable variant. |
| figs4-1a-egocentric-fraction | reproduced | Cell 25: 206 of 543 = 37.9%, within 35.3 to 43.1%. The 31.0% variant requires tuning in manipulated sessions too, which the paper does not ask. |
| figs4-1a-tuned-cells-with-distance | not_reproduced | Cell 27: 22.2% and 22.6%, below 25.65%. The counts of 927 and 912 exceed 732.6. |
| fig4j-distance-tuning | reproduced | Cell 29: the peak is at 2 or 4 cm, 51 to 79% prefer 10 cm or less, and 6 to 22% prefer 10 to 20 cm, for every map and both steps. |
| fig4i-hemispheric-bias | partially_reproduced | Cell 31: the mean and first maps meet the criterion (left -127 and -134, right 40 and 40; the -134 is on the limit as printed). In the last map the left Rayleigh p is 0.059 and only 50% are contralateral. The side also rests on an assumed axis (B3). |
| fig4g-border-cells-keep-direction | reproduced (conditional on session identification) | Cell 33: A to B1 p = 0.077 against alpha 0.013, and rotated back -90 degrees, p = 0.0008. The A to B1 median is -22.5 degrees, not 0, with n = 27 against 31 (B4). |

**Blocked claims**

The API lists one version and one file, `data_share.mat`, whose SHA-256 matches the notebook's. The usage notes name only per-neuron summary variables. They mention no session labels, spike times, trajectories, MEC cells, S1 cells or inactivation data.

| Claims | My outcome | Reason |
|---|---|---|
| 43 marked data missing | blocked, data_missing | Agreed. Parts of figs4-1d, figs6-1c, figs6-1d, fig6b and fig4h can be computed (B7). |
| 17 marked metadata insufficient | blocked, metadata_insufficient | Agreed that no label exists, but the notebook did not try to narrow down the sessions as it did for rotation (B6). |

### B. Problems

1. **[affects a conclusion] `regular_pair`, `cells`, cell 13: days without a `spatialCorr`.**
   - Seven two-recording days (434 neurons) have no `spatialCorr`, and the code treats both recordings as regular.
   - The archive defines `spatialCorr` as the correlation of the first and last regular session. A missing value therefore suggests that only one session was regular, for example before and after whisker trimming, or familiar and novel.
   - The assumption is stated, but this contrary evidence is not discussed, and "only the first recording is regular" was not run.
   - These days hold 64 of the 543 border cells. Only 10 more (553) would bring the percentage to 8.1% and change fig1e to partially reproduced.
   - Leaving out neurons without a value gives 479 of 6370 = 7.52%, which does not answer the question.

2. **[affects a conclusion] `border_score`, cell 19: distance pooled over fields.**
   - The criterion takes dM as the mean distance "of the field's bins". The code averages over all accepted fields together, and the docstring does not say so.
   - On a synthetic map with a wall field and a central field, the pooled version scores 0.43 (fails) and the per-field version 0.86 (passes).
   - The per-field version can raise the "either" figure of 44.9%, possibly past 50%. Pooling may be closer to Solstad et al., but then it should be a stated reading beside the other.

3. **[affects a conclusion] Cells 30, 31 and 9: which row is straight ahead.**
   - Row 8 as zero was chosen partly because it gives the printed means. Of the eight conventions shown, only that one puts both means in tolerance.
   - The notebook says the means are the weaker test but does not say that the contralateral share, which the criterion requires, depends on the same choice.
   - Cell 9 raises a doubt. The bins near the wall that are most often empty are rows 5 to 8. A rat's head is unlikely to be within 8 cm of a wall directly behind it, so these rows may be "behind", not "ahead". This is my inference from the counts.
   - The hemispheric difference and the mean and first map Rayleigh and Kuiper results do not depend on the axis.

4. **[affects a conclusion] Cells 8 and 33: identifying the rotation sessions.**
   - Using recordings 1 and 2 of rat 167 is reasonable, and it was not chosen from the tested measure.
   - Other rats were tested only pooled over days, so rotation on a few days of rats 97, 246 or 247 would be hidden.
   - The paper counts 384 cells in the rotation data and rat 167 has 315, so some of the paper's cells are probably elsewhere.
   - The test is weak: even from A to A', only 37% of cells stay within one row.

5. **[affects a conclusion] Cell 21: fig1g changes with an open reading.**
   - The rate reading left open in fig1e gives p = 0.032 under (b).
   - The Figure 1G legend supports the day average for the compared rate, not for the selection. The dependence must be stated with the outcome.
   - Pooling also hides opposite effects: rat 293 z = -4.87 and rat 294 z = 3.49.

6. **[does not affect a conclusion] Cell 7: session types not pursued.**
   - Methods say only the drop-edge experiment used A-B-A'. That makes the 21 three-recording days (rats 224, 293, 294) candidates for the drop-edge claims.
   - By my subtraction they hold about 112 border cells, against 25 in the paper, so they cannot all be drop-edge days.
   - The seven days in item 1 are candidates for trimming or a novel room. The block stands, but this belongs in the notebook.

7. **[does not affect a conclusion] Cell 36: figs4-1d is partly testable.**
   - Reading (a), a cut-off of 0.191 for every template, needs only the deposited maps. The notebook runs it on 80 neurons, and 6, 62, 76, 77 and 73 pass for rings 0 to 4.
   - That contradicts the claim under reading (a), probably because a fixed cut-off does not suit inner rings. Reading (b) needs spike trains.
   - The overlap with the original border cells, which the criterion asks for, is not reported.

8. **[does not affect a conclusion] Cell 21: medians or means.** The notebook's medians are about 1.6 Hz and its means 2.68 and 2.91 Hz. The paper's 2.97 and 3.25 Hz, which it calls medians, look like means. This should be noted.

9. **[does not affect a conclusion] Cell 29: far peak.** 57 of 543 cells peak in the last distance column, about 46 cm. The notebook calls this area the least visited, but shows no occupancy. These cells also raise the correlation in cell 17, which is 0.112 for cells preferring 20 cm or less.

10. **[does not affect a conclusion] Small code points.**
    - In `cells`, Python's `min` ignores a NaN in second place, so a missing egocentric percentile in the last recording could count as tuned. There are at most 6 such values.
    - `wrap` sends +180 to -180, so half-turns all count as negative in the signed-rank test.
    - `kuiper2` is conservative on 16-bin angles (false positive rate about 0.01 at 0.05).

11. **[does not affect a conclusion] Claims file.** I found no misreading of the paper in the tested claims. Two criteria rest on interpretation, and the file says so for the first: "fewer than half" for "a small fraction", and the sign convention in fig4i, which is derived from the paper's own contralateral conclusion.

**Chance levels.** The paper's are the 1st percentile for EMD and the 95th for tuning. The notebook states 0.25% for tuning in two independent recordings, which is correct. It gives no chance level for the EMD selection.

**What held up.** The regular pair is well identified where `spatialCorr` exists: at least 99.9% of neurons match on every day, against at most 4.5% for the next pair. All tested numbers derive from the loaded file, and there is no train/test step that could leak.

### C. What I could not check

| Not checked | Output that would settle it |
|---|---|
| Whether fig1e becomes partial | Border count and percentage with only recording 0 as regular on the seven days, and the cells passing in each recording there |
| Whether the border-score claim holds | Pass rates with dM computed per field, "either" and "both" |
| Which row is ahead | Share of empty bins by angle row and distance, for all rows, set against each convention's contralateral share |
| Whether fig4i depends on a few cells | Contralateral share under all eight conventions and for each rat |
| Whether rotation occurs in other rats | The four-turn map correlation for each day and recording, in every rat with four or more recordings |
| Whether wall, object or drop-edge days can be found | Per-day maps of bins where no neuron fired, for each recording, and border cell counts on three-recording days |
| Arena size, which the 16 cm² bins and the 2 cm step assume | Visited extent of the spatial maps by day (the paper used 50, 100 and 120 cm arenas) |
| Why the file has 6827 neurons and the paper 5415 | Probably not resolvable from the deposit; counts by rat and day under each candidate exclusion would help |
