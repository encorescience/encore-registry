# Xiao, Sharma, Kreiman & Livingstone (2024) from dandiset 000628

Tests the findings of [Xiao et al. (2024)](https://doi.org/10.1038/s41593-024-01631-5) that can be
tested on [DANDI:000628](https://dandiarchive.org/dandiset/000628/0.240501.1912), which holds spike
rasters, image presentations and ClusterFix fixations of 679 free-viewing sessions in 13 macaques.
The region of each unit, the eye-tracker lag of each session and each unit's response latency come
from the tables of the paper's code (https://github.com/willwx/free_viewing at commit 8b0c4af),
linked to the dandiset by the claim `code-db-link`.

| Claim | Outcome |
|---|---|
| Sessions and units link to the code's tables | Reproduced |
| 679 sessions, 883 h, 13 monkeys, 4.6 million fixations | Reproduced |
| Monkeys per area (CIT 8, AIT 7, V4 3, V1 2, V2 1, PIT 1) | Not reproduced (CIT 9, AIT 8) |
| Presentations of 1.5 s in 410 sessions, 16 x 16 dva images in 487 | Reproduced |
| Fixation 276 ms, saccade 50 ms and 5.4 dva | Reproduced |
| Rates rise after image onset and return after offset, every area | Not reproduced (holds in 2 of 6 areas) |
| 26,975 of 66,260 neurons visually selective | Reproduced |
| 95.7% of them more consistent for return fixations, 60.7% significantly | Reproduced |
| Example neuron, current- and previous-return self-consistency | Reproduced |
| Gaze-specific self-consistency time courses in every area | Reproduced |
| The same within and between presentations | Reproduced |
| Zeroth against nonzeroth fixations (r 0.28 and 0.35) | Partially reproduced |
| Self-consistency rises for closer returns down to 0.25 dva | Partially reproduced |
| Return, same-image and distant self-consistency stay apart over 1.5-s presentations | Not reproduced (in 2 of 5 areas; CIs overlap) |
| Face-neuron analyses (Figs. 2, 5f, Extended Data Fig. 1), Fig. 5a-c, Fig. 5h,i | Blocked: not run within the time limit |
| Model analyses (Figs. 6 and 7, Extended Data Fig. 9b) | Blocked: not runnable here |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The record, with the reasons and the differences from the paper's method, is
[`attempts/xiao-2024-01.yaml`](../../attempts/xiao-2024-01.yaml).

Checks made on the data: counts of sessions, subjects, hours and fixations against the paper and the
dandiset description (the units after the code's and the Methods' unit rules, 66,745 and 63,734, are
0.7% above and 3.8% below the paper's 66,260); units, ranges and sampling of the variables used (raster
rows at 1 ms, fixation positions and durations, presentation durations, image sizes); recordings
deposited twice (none share raster length, presentation and fixation counts); the rasters' starting
time (0 s in every session) and the presentation positions (-11 to 11 dva, consistent with dva since a
median 92.8% of fixations measured from them land inside the image); and the shared clock of rasters,
presentations and fixations, by the rate rise after image onset (412 of 418 sessions with 1.5-s
presentations) and by current-return self-consistency rising after fixation onset (650 of 679
sessions). Neither check passed in 11 sessions, where the clock is not established: Bf210826,
Ot200324, Ot200422, Ot200425, Ot200426, Ot200429, Pa210616_2, Re200908, Sw200320, Ve210413 and
Ve210414. Six of them have at most 37 return pairs and five have 639 to 20,697 (Re200908, 142 min). A
scan over offsets of -10 to 10 s between rasters and behaviour shows a response to image onsets in 7
of the 11, and no clear response at any offset in Bf210826, Re200908, Ve210413 and Ve210414, nor in
Re200911 and Re200923, which passed one check; the code's list of visually selective units has none in
the three Re sessions. Without the 11 sessions, fig3b, fig1g, fig3h, fig4a and fig4c give the same
outcomes.

- `reproduce_xiao_2024.ipynb`: the analysis. It takes about 45 minutes, most of it streaming the 679
  raster and image files with six workers.
- `xiao2024.py`: loading the files, linking them to the code's tables, the fixation selection, the
  self-consistency measures and the population statistics of the paper's code. Other notebooks on
  this dandiset can import it.
