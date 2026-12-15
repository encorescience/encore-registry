# Takasaki, Abbasi-Asl & Waters (2020) from CRCNS pvc-13

Tests the findings of [Takasaki et al. (2020)](https://doi.org/10.1523/eneuro.0255-19.2019) that
can be tested on [CRCNS pvc-13](https://doi.org/10.6080/K0NK3C7J), which holds near-simultaneous
two-photon and three-photon movies of GCaMP6s fluorescence from 23 image planes, 220 to 650 um below
the pia, in three experiments (Figure 3 and Figure 4A of the paper). Every movie is registered and
segmented with Suite2p, and contrast, motion, ROI counts, ROI match, trace correlation and the
empirical contrast ratio are compared across depth.

| Claim | Outcome |
|---|---|
| 1145 ROIs over the Figure 3 movies | Not reproduced |
| Superficial motion-correction SD below 2 um | Reproduced |
| 50 to 90 neurons per superficial image | Not reproduced |
| More than 80% of superficial three-photon ROIs matched in two-photon images | Reproduced |
| Superficial two-photon and three-photon trace correlation of about 0.8 to 0.9 | Reproduced |
| Three-photon contrast, motion and ROI count change little with depth | Reproduced (resting on an assumption) |
| Two-photon contrast declines to near zero at 650 um | Reproduced (resting on an assumption) |
| Two-photon motion SD about 25 um at 650 um | Reproduced (resting on an assumption) |
| Few two-photon ROIs in deep planes | Reproduced |
| ROI match and trace correlation decline beyond 350 to 400 um | Not reproduced |
| In-focus fraction falls with depth | Reproduced |
| In-focus and out-of-focus fluorescence equal at 400 to 450 um | Reproduced (resting on an assumption) |
| Measures robust to about 400 um, deteriorating between 400 and 550 um | Not reproduced |
| The model puts the 50% in-focus depth at 600 to 700 um | Reproduced (resting on an assumption) |
| Three-photon excitation almost free of out-of-focus fluorescence (model) | Reproduced |
| Direction preference and trial responses (Figure 3G to 3J) | Blocked: data missing |
| Depth limit equals the balance depth | Blocked: needs the direction match (change to reproduced proposed) |
| Mouse-to-mouse variability at 500 to 650 um | Blocked: needs the direction match (change to not reproduced proposed) |
| Figure 1 and the cubic power law | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The data set holds the movies only: there is no record of the visual stimuli, so the
direction-preference analyses cannot be repeated, and no frame rate, pixel size, or mouse for each
experiment. Three movie pairs hold unmarked frames without illumination (most of them dark in both movies of
the pair), which distort Suite2p's results on them unless they are cut (the analysis cuts them and uses them to measure the dark
level); the other 20 pairs hold none, so their dark level is assumed. The attempt record, with the reasons and the differences from
the paper's method, is [`attempts/takasaki-2020-01.yaml`](../../attempts/takasaki-2020-01.yaml).

Checks made on the data: the counts of experiments, planes, frames and image sizes against the data
description; equal frame counts of the two movies of each plane; the two movies' traces correlate
best at lag 0 in all 23 pairs (a shared clock); no movie duplicates another; value ranges of every
movie; frames without illumination, by their spatial SD.

- `reproduce_takasaki_2020.ipynb`: the analysis. It takes about an hour, most of it running
  Suite2p on the 46 movies (and again on the uncut three-photon movies of the three pairs with blank
  frames); the processing cell prints its run time.
- `pvc13.py`: streaming the archives, the Suite2p settings, trace extraction with the three-photon
  ROIs, the contrast, motion, match and contrast-ratio measures, blank-frame detection and dark levels, and the
  paper's model of in-focus and out-of-focus fluorescence. Other notebooks on this data
  set can import it.
