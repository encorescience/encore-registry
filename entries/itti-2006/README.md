# Itti (2006) from CRCNS eye-1

Tests the findings of [Itti (2006)](https://doi.org/10.1080/13506280500195672) on
[CRCNS eye-1](https://crcns.org/data-sets/eye/eye-1) (doi:10.6080/K0TD9V7F), which holds the 50 video clips and
the 240 Hz eye positions of eight observers. A salience model is run on the raw clips (NS.NF), on clips foveated
at the eye (NS.F) and on clips shifted to the eye and embedded in a photograph of the room (S.F), and its maps are
read at the eye and at random locations. A score of 100% is chance and 0% is the maximum of the map.

| Claim | Outcome |
|---|---|
| 45 traces of 15 clips give 324,036 valid eye position samples | Reproduced |
| No observer looked outside the display | Not reproduced |
| Three observers predict a fourth with a score of 52.21% | Partially reproduced |
| Salience at random locations is at chance (100%) | Reproduced |
| Score at gaze on raw clips, 87.51% | Partially reproduced |
| Score at gaze on foveated clips, 81.85% | Partially reproduced |
| Score at gaze on shifted, embedded and foveated clips, 77.24% | Partially reproduced |
| Foveation improves the score | Reproduced |
| Shifting and embedding improve it further | Reproduced |
| All five features score above chance in all variants | Partially reproduced |
| Salience scores better than each feature | Reproduced |
| Salience scores better than intensity in all variants | Reproduced |
| Foveation improves mainly flicker and orientation | Reproduced |
| Foveation does not change the intensity score significantly | Not reproduced |
| Shifting improves flicker and motion and worsens the other three | Partially reproduced |
| The variant affects all scores at gaze | Reproduced |
| The variant barely affects random scores | Reproduced |
| Intensity is the feature least affected by variant, colour second | Reproduced (fragile) |
| Scores at gaze have a heavier tail towards 0%, growing by variant | Reproduced |
| The variants lie between human observers and chance, S.F half-way | Not reproduced |
| Saccade transients are seldom seen in the maps | Blocked: methods underspecified |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Foveation improves the score in every trace, and shifting improves it further in 43 of 45. The scores do not match in size, and the human-derived map predicts
gaze less well than the paper reports. A control with gaze recorded on another clip shows that much of the improvement from
foveation and shifting does not depend on where people looked in that clip.

The model is written anew from the paper and the papers it cites. Details they leave open are assumptions, listed with their
source in `salience.py`, and every open detail named by the claims file is run as a reading. The foveation constant is not given in the
paper; the one used fits its Figures 3 and 4b. The paper does not list its 15 clips: 19 selections fit its counts. The outcomes are those of one of
them, drawn with a seed, and the criteria are applied to all 19. Two outcomes depend on the clips: the score on raw clips, and the feature least affected
by variant, which also depends on the foveation constant.

Checks of the data against their description: file headers, sampling rate against clip length, status codes, ranges, frame counts,
duplicate traces, and the start of the clip in a trace, which was compared with the eye positions shown in the paper's Figure 3.

The photograph that S.F needs is embedded in the author's copy of the paper, read from the Wayback Machine and checked by its hash.
The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/itti-2006-01.yaml`](../../attempts/itti-2006-01.yaml).

- `reproduce_itti_2006.ipynb`: the analysis. It takes about 52 minutes on four processors, nearly all of it running the model.
- `readings_itti_2006.ipynb`: the same criteria with other choices for the foveation constant, the refresh, the onset and the
  brightness of the photograph (about 55 minutes). It decides no outcome.
- `salience.py`: loading the clips and traces, the salience model, the foveation, the three variants and the human-derived map.
- `measures.py`: the statistics and the criteria of the claims.
