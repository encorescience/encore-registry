# Horiuchi, Agetsuma et al. (2020) from Figshare item 11378433

Tests the findings of [Horiuchi, Agetsuma et al. (2020)](https://doi.org/10.1038/s41467-020-14571-y)
on [FIGSHARE:11378433](https://doi.org/10.6084/m9.figshare.11378433.v1), version 1, the source data
of the paper's figures: pH changes in mouse visual cortex measured with an implanted 128 x 32 pixel
proton image sensor during drifting gratings, and the same in saline.

| Claim | Outcome |
|---|---|
| Sensor of 128 x 32 pixels, 23.55 um, 50 frames/s | Partially reproduced |
| pH sensitivity of 51.6 mV/pH | Not reproduced |
| 2.89% of pixels are defective | Blocked: data missing |
| Voltages at three pH values are distinct and do not overlap | Partially reproduced (assumption) |
| Low inter-pixel variation over 12 sensors | Reproduced |
| Sensor inserted to about 2.0 mm | Blocked: data missing |
| Insertion tract in V1 | Reproduced (assumption) |
| Distinct maps for the eight directions | Reproduced (assumption) |
| No significant change in saline | Reproduced (assumption) |
| More pixels with large changes in the mouse than in saline | Reproduced (assumption) |
| Alkaline shift at 0, 90, 270 and acidic at 45, 135, 180 degrees | Partially reproduced (assumption) |
| No such shift in saline | Reproduced (assumption) |
| Higher proportion of pixels beyond threshold, 9 mice against 3 saline | Reproduced (assumption) |
| Significant pixels differ by direction (Figure 5a) | Blocked: data missing |
| Two-way ANOVA, brain against saline, F = 8.32 | Reproduced |
| Pooled t-test, brain against saline, p < 0.001 | Partially reproduced |
| Alkaline, acidic and neutral pixels in one experiment | Blocked: data missing |
| Time constants of the pH change | Partially reproduced (assumption) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The dataset holds processed values, not recordings or trials, so the steps before them are not
checked. The pH sensitivity is tested on a different calibration from the paper's, whose voltages are
not deposited.

Checks made on the data: file MD5s, the header cells above each block, counts of mice, saline
experiments, sensors, pixels and directions, missing values, that the maps sum to zero over directions,
that the percentages are whole counts of 4096 pixels, that the Fig. 5c rows are the means of the Fig. 5b
rows, and the frame rate from the edges of the stimulus. The last one failed: the time courses run at
43.5 frames/s, not 50.

The time courses of Supplementary Fig. 4b average pixels over the same trials they were selected on. The
notebook shows that noise without a response, sorted that way, can give nearly the same trace, so the
sub-second time constants are weak evidence of a real time course. This does not show that there is no
response: in Supplementary Fig. 4a nearly nine in ten pixels pass the sorting test (read by eye), where
such noise would pass 0.8% if it were independent between pixels and trials.

The attempt record is [`attempts/horiuchi-2020-01.yaml`](../../attempts/horiuchi-2020-01.yaml).

- `reproduce_horiuchi_2020.ipynb`: the analysis, under a minute.
- `protonmaps.py`: loading the workbook and image, the saline thresholds, the two-way ANOVA and the
  exponential fits. Other notebooks on this dataset can import it.
