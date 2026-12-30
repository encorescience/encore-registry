**Checker result:** `claims/liebherr-2021.yaml: 25 claims, 24 quotes, 27 statistical values, 0 problems`

The file is **ready** for an attempt. I checked every claim against the text, the tables and the supplement (Table S1 and the images of Figures S1 to S8). The recorded statistics and expected values match the paper. Each main finding has a claim, and no claim comes from outside the paper. No claim ids changed.

**Changes, by claim**
- **Opening comment, B2 and E5:** two citations pointed at the wrong Methods paragraph. B2 now cites Data analysis, paragraph 5, and E5 cites EEG preprocessing, paragraph 4.
- **Opening comment, E4:** the rounding range for the P3 difference in the Campus and Ignore cell was too narrow. It is now 0.10 to 0.22 uV, not 0.12 to 0.20. The argument that Tukey was applied over all 12 cells still holds; I recomputed it.
- **`table3-step-time-faster-campus` and `table3-step-time-variability-higher-campus` (and G1):** the paper does not say which 39 participants the gait models use. This is now named as open, with two readings. The two claims of no effect on gait refer to the same note.
- **`fig3-walking-erps-similar-but-reduced`:** the criterion gave readings (each task, or the mean of both) only for the peak latency. They now also cover the comparisons of window means.
- **`tables1-midline-topography`:** the statement was too broad. Cz is largest only when averaged over tasks and environments; Figure S7 shows Pz above Cz for Lab and Count in the MMN window. The statement and criterion now state the averaging.

**What remains open**
- The authors' code is inside the dataset, so it was not read. It may settle details called open, such as the artifact window criterion, the correction families, the gait variability measure and the gait sample.
- The images of Figures 1 to 4 were not supplied, so the topography claims rest on the text and legend.
- The paper does not list its "centro-parietal" or "frontal" electrodes, and gives no thresholds for what it describes by eye in Figure 3. The sets and rules in those criteria are the registry's readings.

The new `checks` entry records all of this. Nothing was committed or pushed.
