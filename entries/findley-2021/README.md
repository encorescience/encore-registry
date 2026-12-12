# Findley et al. (2021) from dandiset 000217

Tests the findings of [Findley et al. (2021)](https://doi.org/10.7554/elife.58523) that can be tested
on [DANDI:000217](https://dandiarchive.org/dandiset/000217/0.220125.2004). The dandiset holds 1121
files of 25 mice, each with a trials table (123 of them a copy of another session's table), and the
thermistor sniff signal in 122 of them. It does not
hold the nose, head and body tracking, the nose-poke events, the session notes, the odor maps or
the calibration recordings, so the claims of Figure 1 and every claim of Figures 3F and 4 to 10 are
blocked, and the claims that pair tortuosity, the sniff-rate map or head turns with a measure the
files hold are tested on that measure only.

| Claim | Outcome |
|---|---|
| Most mice are above chance in the first 100:0 session, 75 ± 9.2% correct | Partially reproduced |
| About 60% in the first 80:20 session; 17 of 24 mice exceed 70% later | Partially reproduced |
| Mice perform at chance on odor omission trials | Not reproduced |
| Performance drops with the concentration ratio | Reproduced |
| Equal performance on 90:30 and 30:10 | Reproduced |
| Sniffs are shorter within trials than between them, in every mouse | Reproduced |
| Omission trials and 100:0 trials last longer, 80:20 and 60:40 do not differ (duration holds, tortuosity missing) | Partially reproduced (3 claims) |
| Sniff time course (holds; sniff-rate map missing) | Partially reproduced |
| Faster sniffing on omission trials, none across gradients (sniffing holds; head turns and occlusion missing) | Partially reproduced |
| Most mice exceed 80% within four 100:0 sessions (16 of 22 here; 6 of the paper's 26 mice have no first sessions) | Blocked: data missing |
| Novel odor and naris occlusion | Blocked: metadata insufficient (2 claims) |
| Figure 1 calibration and odor maps, occupancy, kinematics and motif models | Blocked: data missing (27 claims) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and
the differences from the paper's method.

Checks made on the data: the codes of the trials table against performance by condition; trial
durations and inter-trial intervals, after correct and incorrect trials; every file's trials table against every other's; every sniff
signal against every other's; and the clock of each sniff signal against its file's trials, by the
sniff rate within trials against the same trials shifted in time, in each half of the session.

What was found: one 160-trial table is in 124 files of 14 mice (it is the table of mouse 2054's
interleaved session 3, whose sniff signal it matches), and two more are each in two files; 113 of the
122 sniff files hold one of 18 signals copied into later sessions; session numbers are missing in
many series; the occlusion condition and odor of each session are not given; the sniff signal's
`rate` attribute holds the sampling interval; every trials table starts with an all-NaN row. On the
paper's side, the odor omission result depends on an exclusion of sessions that the paper's code
makes and the Methods do not state, and which selects on the outcome tested.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/findley-2021-02.yaml`](../../attempts/findley-2021-02.yaml).

- `reproduce_findley_2021.ipynb`: the analysis. It takes about seven minutes, most of it streaming
  the 1121 files.
- `findley.py`: listing and reading the files, the codes of the trials table, sniff detection and
  the selection of trials and sniffs. Other notebooks on this dandiset can import it.
