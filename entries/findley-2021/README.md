# Findley et al. (2021) from dandiset 000217

Tests the findings of [Findley et al. (2021)](https://doi.org/10.7554/elife.58523) that can be
tested on [DANDI:000217](https://dandiarchive.org/dandiset/000217/0.220125.2004), version
0.220125.2004. The dandiset holds per-session trial tables of 25 mice and, in 122 files, the
thermistor sniff signal. It holds no tracking, calibration or odor-map recordings, so the claims on
movement, motifs, occupancy and the Figure 1 calibrations are blocked.

| Claim | Outcome |
|---|---|
| Most mice are above chance in their first 100:0 session, at 75 ± 9.2% | Partially reproduced |
| 19 of 26 mice exceed 80% within four 100:0 sessions | Blocked: data missing |
| First 80:20 session about 60%; 17 of 24 mice exceed 70% within seven more | Partially reproduced |
| Chance performance on odor omission trials (p = 0.9989) | Not reproduced |
| Performance drops from 100:0 to 80:20 to 60:40 | Reproduced |
| Equal performance at 90:30 and 30:10 | Reproduced |
| Shorter sniffs and inhalations during trials than in the ITI, in every mouse | Partially reproduced |
| Trial duration and tortuosity claims (3), sniff time course and sampling (2) | Blocked: data missing (tracking) |
| Novel odorant and naris occlusion | Blocked: metadata insufficient |
| Figure 1 calibrations and odor maps (4), Figure 3F and Figures 5 to 10 (23) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The odor omission claim fails under the claims file's selection (52.8% correct, one-sided p =
0.0011); with the paper code's rule that drops sessions with high 0:0 performance, p = 0.9988. A
question about this is in `questions/findley-2021.yaml`.

Checks made: the subject, session and folder counts; the level codes against the folders and the
percent correct per level; `chosen` as correct against the ordering by difficulty and the longer ITI
after errors; trial durations; the sniff sampling rate against the trial table; and the clock of
each sniff signal against its trial table, by the peri-initiation sniff rate against shifted trial
starts. The checks found trial tables copied into 123 other session files and sniff signals copied
across sessions (122 files hold 27 recordings), both without any mark in the files. The attempt record,
with the reasons and the differences from the paper's method, is
[`attempts/findley-2021-01.yaml`](../../attempts/findley-2021-01.yaml).

- `reproduce_findley_2021.ipynb`: the analysis. It takes about 15 minutes, most of it streaming
  the 1121 trial tables and the 122 sniff signals.
- `findley.py`: listing and streaming the files, the trial tables, sniff detection, the epoch
  labels and the alignment check. Other notebooks on this dandiset can import it.
