# Takasaki, Abbasi-Asl & Waters (2020) from CRCNS pvc-13

Tests the findings of [Takasaki et al. (2020)](https://doi.org/10.1523/eneuro.0255-19.2019) that
can be tested on [CRCNS pvc-13](https://doi.org/10.6080/K0NK3C7J), which holds near-simultaneous
two-photon and three-photon movies of GCaMP6s fluorescence from 23 image planes, 220 to 650 um below
the pia, in three experiments (Figure 3 and Figure 4A of the paper). Every movie is registered and
segmented with Suite2p, and contrast, motion, ROI counts, ROI match, trace correlation and the
empirical contrast ratio are compared across depth.

| Claim | Outcome |
|---|---|
| 1145 ROIs over the Figure 3 movies | Reproduced |
| Superficial motion-correction SD below 2 um | Reproduced |
| 50 to 90 neurons per superficial image | Not reproduced |
| More than 80% of superficial three-photon ROIs matched in two-photon images | Reproduced |
| Superficial two-photon and three-photon trace correlation of about 0.8 to 0.9 | Reproduced |
| Three-photon contrast, motion and ROI count change little with depth | Partially reproduced |
| Two-photon contrast declines to near zero at 650 um | Reproduced |
| Two-photon motion SD about 25 um at 650 um | Reproduced (resting on an assumption) |
| Few two-photon ROIs in deep planes | Reproduced |
| ROI match and trace correlation decline beyond 350 to 400 um | Reproduced |
| In-focus fraction falls with depth | Reproduced |
| In-focus and out-of-focus fluorescence equal at 400 to 450 um | Reproduced (resting on an assumption) |
| Direction preference and trial responses (Figure 3G to 3J), and three claims that depend on them | Blocked: data missing |
| Figure 1 and the cubic power law | Blocked: data missing |
| The model's predictions (Figure 4A lines) | Blocked: other |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The data set holds the movies only: there is no record of the visual stimuli, so the
direction-preference analyses cannot be repeated, and there are no dark frames, frame rate, pixel
size, or mouse for each experiment. The attempt record, with the reasons and the differences from
the paper's method, is [`attempts/takasaki-2020-01.yaml`](../../attempts/takasaki-2020-01.yaml).

Checks made on the data: the counts of experiments, planes, frames and image sizes against the data
description; equal frame counts of the two movies of each plane; the two movies' traces correlate
best at lag 0 in all 23 pairs (a shared clock); no movie duplicates another; value ranges of every
movie.

- `reproduce_takasaki_2020.ipynb`: the analysis. It takes about 40 minutes, most of it running
  Suite2p on the 46 movies.
- `pvc13.py`: streaming the archives, the Suite2p settings, trace extraction with the three-photon
  ROIs, and the contrast, motion, match and contrast-ratio measures. Other notebooks on this data
  set can import it.
