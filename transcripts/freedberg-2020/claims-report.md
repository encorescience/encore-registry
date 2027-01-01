I wrote `claims/freedberg-2020.yaml` with 16 claims. The quote checker finds every quote and value, with 0 problems. Nothing is committed.

**Text read**
- I read the version of record (PMC6957143, JATS): main text, Methods and legends.
- The publisher's XML lists no supplement, analysis code or correction. No PDF was supplied.
- I viewed Figures 1, 4, 5 and 6 on the publisher's site. I measured the shaded bands of Figures 5 and 6 in pixels, good to about 2 to 3 ms.

**Counts:** 16 claims, 16 with quotes, 4 with statistics (all the cluster test at p < 0.05) and 16 with criteria. Eleven have expected values.

**Details the paper leaves open, with the readings named**

| Detail | Readings |
|---|---|
| Pointwise test inside the cluster test | two-sample t, paired t, or the rank version of each |
| Baseline value compared | same-index sample, or mean over the baseline epoch |
| Hjorth neighbours | nearest four electrodes, or spherical-spline Laplacian |
| Removed channels | interpolated, or left out |
| Second ICA round (by hand, not reported) | TESA defaults, or TESA defaults plus review by eye |
| Window for the last significant epoch | full response epoch, or the 500 ms plotted |
| "Peak-to-peak across the scalp" | range across channels at one time (fits Figure 1), or within one channel |
| Latency of the 136 ms drop | start of the drop, or steepest fall |
| Start of the rises at 90 and 196 ms | two cluster-onset readings, or the preceding local minimum |
| Average overlap before 80 ms | all time points, or only those with a significant comparison |

Two criteria rest on assumptions because the paper gives no measure: the similarity of the Figure 4 maps, and what "did not affect our results" covers for the Hjorth transform.

**Where the paper disagrees with itself**
- **First-epoch onsets:** the text gives 30 ms to active-active and 89 ms to active-sham comparisons. Figure 6 shows the reverse. Both readings are named, and the figure's is marked as better supported.
- **M1 against DLPFC, "until 112 ms":** Figure 6 shows about 123 ms for this pair and about 113 ms for PPC-DLPFC.
- **First common epoch (126 to 152 ms):** Figure 6 has a gap of about 3 ms in it for PPC-DLPFC. The criterion bridges gaps of up to 5 ms and also shows the result without bridging.

**Missing from the paper**
- The analysis code and the list of rejected ICA components.
- A table of significant epochs. The per-comparison times in the file are figure readings.
- A definition of the "±" values. The 346 ± 26 ms figure matches a population SD across sites, so I used these spreads as tolerances.
