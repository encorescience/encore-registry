# Larosa et al. (2025) from ZENODO:14647059

Tests the findings of [Larosa et al. (2025)](https://doi.org/10.1016/j.bpsgos.2025.100455) on
[ZENODO:14647059](https://doi.org/10.5281/zenodo.14647059), the only version of the record. It holds
the tracking and CA1 miniscope recordings of 9 control, 10 resilient and 8 susceptible mice during
cohousing with an aggressor (72 recordings) and in the social interaction test (22). The second
cohort, the social memory tests and the attack and weight data of the paper are not in it.

| Claim | Outcome |
|---|---|
| Control and resilient mice stay longer than susceptible mice near the CD1 in the SIT | Partially reproduced (rests on an assumption) |
| Susceptible mice spend more time in the corners in the SIT | Partially reproduced (rests on an assumption) |
| Resilient and susceptible mice had similar defeats | Blocked: data missing |
| Resilient mice keep closer to the neighbor than controls in cohousing | Reproduced |
| Resilient mice keep a smaller head angle than controls in cohousing | Reproduced |
| Resilient mice are closer to the target than susceptible mice in the SIT | Reproduced |
| Both stressed groups, not controls, turn more to the target when the CD1 is there | Reproduced |
| SIT session 2: susceptible mice farther than resilient, smaller angle than controls | Reproduced |
| Both stressed groups spend more time within 10 cm | Reproduced |
| Resilient mice spend less time beyond 25 cm | Reproduced |
| Susceptible mice face the neighbor longer than controls | Reproduced |
| Facing increases from defeat 2 to 8 in susceptible mice | Reproduced |
| No group difference in compass direction | Reproduced |
| Both stressed groups move less than controls | Reproduced |
| Higher inferred spike rate in resilient than in control mice | Reproduced |
| CSI of the ensemble above 95% of shuffles | Reproduced (rests on an assumption) |
| CSI lower for running speed and head direction | Reproduced (rests on an assumption) |
| The 40% ensemble fires more at close than at far encounters | Reproduced |
| The 10% ensemble fires alike at close and far encounters | Not reproduced (rests on an assumption) |
| Close above far in every group and session but susceptible mice after defeat 2 | Reproduced |
| CSI higher in resilient than in susceptible and control mice | Reproduced |
| Larger social ensemble in resilient than in control mice | Not reproduced |
| About half of all neurons are active again across cohousing sessions | Not reproduced (rests on an assumption) |
| 50 to 70% of ensemble neurons are active again, alike across groups | Reproduced (rests on an assumption) |
| Fewer ensemble neurons reactivated in the SIT in susceptible mice | Not reproduced (rests on an assumption) |
| Similar number of social bouts in cohousing | Reproduced |
| Fewer social bouts in the SIT in susceptible mice | Reproduced |
| Both stressed groups initiate fewer approaches | Reproduced (rests on an assumption) |
| Both stressed groups escape more often | Not reproduced (rests on an assumption) |
| Less spatial information in the ensembles of both stressed groups | Not reproduced |
| More spatial information in susceptible than in resilient mice in the SIT | Reproduced (rests on an assumption) |
| Avoidance in a second cohort | Blocked: data missing |
| Avoidance is specific to the CD1 strain | Blocked: data missing |
| Controls explore a less novel mouse less | Blocked: data missing |
| Short-term social memory impaired by stress | Blocked: data missing |
| Social novelty preference impaired by stress | Blocked: data missing |
| Long-term social memory impaired by stress | Blocked: data missing |
| Novelty preference before stress predicts interaction | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and
the differences from the paper's method.

The measures of behavior, spike rate, ensembles and similarity match the paper's own values recording by
recording. Two results turn on a difference between the paper's code and its Methods: the size of the
ensembles (Figure 3C), which the authors' own rule reproduces, and their spatial information in
cohousing (Figure 4C). Results that rest on an assumption concern zones of the interaction test, the
matching of neurons across sessions, the scoring of approaches and escapes, and tests the paper does
not name.

Three things limit what the outcomes say:

- The sessions of the interaction test last about 300 s in most mice and about 155 to 190 s in three of
  six susceptible mice and one control. The lower number of social bouts of susceptible mice is
  confounded by this. Over the first 150 s of each session, the length the Methods give, it and the
  distance result of Figure 1D would not be reproduced.
- The matching of neurons is a rewrite of CellReg. Its results follow the paper's values per mouse only
  weakly, so the three outcomes on reactivation cannot be separated from the matching.
- The zone times follow the paper's TopScan times only weakly, and the rule for escapes hardly follows
  the paper's scores.

Checks made on the data: counts of mice, sessions and neurons against the paper; sampling rates;
the span of the tracking against the 44 cm field; duplicated files and recordings; the common clock of
video and imaging, through the relation of activity to running speed (seen in 81 of 94 recordings
singly); and every measure against the paper's table of values.

The matching of neurons was checked on a made-up session with known matches, by the agreement of the
alignments of a mouse with one another, and by overlays.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/larosa-2025-01.yaml`](../../attempts/larosa-2025-01.yaml).

- `reproduce_larosa_2025.ipynb`: the analysis. It takes about twelve minutes, five or six of them
  reading the files (2.5 GB without the repeated SIT files, streamed).
- `csds.py`: reading the recordings, bouts, ensembles, similarity, spatial information, zones and the
  paper's statistics.
- `cellreg.py`: matching neurons across sessions, after CellReg.
