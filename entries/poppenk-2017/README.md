# Poppenk & Norman (2017) from OpenNeuro ds002311

Tests the findings of [Poppenk and Norman (2017)](https://doi.org/10.1162/jocn_a_01132) on
[OPENNEURO:ds002311](https://openneuro.org/datasets/ds002311/versions/1.1.0), which holds fMRI and behaviour of 23
participants who recalled scenes from word cues while tracking 1 or 5 moving dots.

| Claim | Outcome |
|---|---|
| Localizer and Phase 5: 5-target accuracy at the 85% goal (two claims) | Reproduced |
| Localizer: more accurate with 1 target | Reproduced |
| Phase 5: more accurate with 1 target | Reproduced, on an assumption |
| Phase 5: faster with 1 target | Partially reproduced (the paper's value with medians taken per run) |
| Localizer: no RT difference with the number of targets | Reproduced |
| Accuracy and RT do not differ between cues and lures (two claims) | Reproduced |
| The classifier tells cues from lures above chance | Partially reproduced (more accurate than reported) |
| Evidence on lures does not depend on the number of targets | Reproduced |
| Phase 5: more evidence with 1 target than with 5 | Not reproduced (right direction with one atlas, not significant; depends on the seed; two earlier runs gave reproduced) |
| Phase 5: less evidence on lures than on cues | Partially reproduced (one ratio stronger than reported) |
| Trial-wise evidence is not far from normal | Partially reproduced |
| Phase 6 accuracy: no significant differences (two claims) | Reproduced |
| Phase 6: slower after reactivation; no difference between 5 and 1 targets (two claims) | Reproduced |
| Phase 6: less classifier evidence after 5 targets | Not reproduced (right direction, not significant) |
| Phase 6: no other difference in classifier evidence | Reproduced |
| Weakening numerically greatest after 5 targets | Partially reproduced (all three measures if late answers count as wrong) |
| Dot speed, trials to criterion, and every claim on visualization ratings (11 claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences
from the paper's method.

The attempt record, with the reasons and all the differences from the paper's method, is
[`attempts/poppenk-2017-01.yaml`](../../attempts/poppenk-2017-01.yaml).

## How the analysis differs from the paper's

- The classifier covers 21 of 23 participants (20 in Phase 6), and four participants lack one or two Phase 5 runs,
  because 23 image files cannot be decompressed.
- The recall mask comes from fsaverage's parcellations carried to each participant by registration, not from FreeSurfer
  v5.1. For two participants with an unreadable T1w file it was made from the EPI alone. The registration draws samples at
  random, and masks made with different seeds differ somewhat (smallest Dice over all pairs of seeds 0.62 to 0.93 per
  participant), so every classifier result is given under five seeds. The ranges over seeds do not include the error of the
  alignment of the EPI to the T1w image, which is the same for all five, so they understate the masks' uncertainty.
- Two runs of an earlier version, with an unseeded registration at 2 mm, gave reproduced for the effect of the number of targets
  on the classifier in Phase 5, which is not reproduced here. The two classifier effects not found here are therefore weak evidence
  against the paper.
- The deposited images appear to be motion and distortion corrected already. They were realigned once more to the
  localizer's mean image, and no distortion correction was applied. Despiking follows AFNI's rule in Python.
- The paper does not state the scaling of voxels, the labels behind the named gyri, the volume called TR 0, how the
  5-target conditions are combined, whether medians are taken per run, or how answers after 2.5 s are scored. Each was run
  under the readings shown.

## What was found about the dataset

- 23 of 184 image files are damaged: read whole, they hold no byte 0x20, and they cannot be decompressed.
- There are no visualization ratings, no data from Phases 1 and 2, no README and no participants table.
- Response times in the memory tests change unit, from milliseconds to microseconds, above 2.5 s.
- The sidecars of three of the four tasks give a repetition time of 1 s; it is 2 s.
- The onsets in the events files are those of the probe or the choice display, not of the trial or the word, and no file says so.
- Answers after 2.5 s are scored in `acc`; the paper's accuracy ratios are obtained when they are counted as wrong.
- The BOLD files have been resampled, which the dataset does not say, and all 138 hold 36 slices 3.9 mm apart
  where the paper gives 34 slices of 3 mm.
- Two Phase 6 runs hold 334 volumes in place of 335; the other 21 hold 335.

Checks made: trial counts per condition, the constancy of each word's condition across phases, `acc` against the
responses, the trial grid, volume counts, distinct image checksums, residual motion, and whether the events and the
images share a clock (the localizer's labels are decoded best at the paper's 4 s delay).

- `reproduce_poppenk_2017.ipynb`: the analysis. Most of its time goes to registration and realignment of the images.
- `motmem.py`: loading, the recall mask, alignment and realignment, filtering, the ridge classifier and the bootstrap ratio.
