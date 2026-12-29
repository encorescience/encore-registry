# Heiser et al. (2025) from dandiset 001184

Tests the findings of [Heiser et al. (2025)](https://doi.org/10.1038/s41467-025-58688-4) that can
be tested on [DANDI:001184](https://dandiarchive.org/dandiset/001184/0.240829.1458), version
0.240829.1458, the version the paper cites. The dandiset holds, per imaging session, the dF/F of
all CA1 ROIs, their masks, and the VR position, speed, licks, reward zones, trials and SI task
performance of 20 mice of the paper and one more. It holds no matches of cells across sessions, no
CASCADE spike rates, no histology and no sensorimotor tests.

| Claim | Outcome |
|---|---|
| Outcome groups from the 75% rule (4 No-Recovery, 5 Recovery) | Partially reproduced |
| Group by time interaction of task performance | Reproduced |
| Expert mice lick mostly in reward zones | Reproduced |
| No group difference in licks per trial or running speed | Reproduced (rests on the post-hoc test) |
| Task performance correlates with place cell ratio, stability, firing rate | Partially reproduced |
| Within-session decoder above chance in the healthy condition | Partially reproduced |
| Decoder accuracy and sensitivity lower early after stroke | Partially reproduced (rests on the post-hoc test) |
| Decoder recovers late in Recovery mice | Partially reproduced (rests on the post-hoc test) |
| Mean pairwise correlation does not differ between groups | Reproduced |
| Highly synchronous pairs are mostly place cells | Partially reproduced |
| Fewer synchronous place cell pairs in No-Recovery mice early | Not reproduced |
| More synchronous noncoding pairs in No-Recovery mice | Partially reproduced (rests on the post-hoc test) |
| Spatial synchrony declines in No-Recovery mice early | Reproduced (rests on the post-hoc test) |
| Synchronous place cells of sham mice in reward zones | Reproduced |
| Synchronous place cells of Recovery mice close to reward zones late | Partially reproduced |
| Pairwise distance does not predict synchrony | Reproduced |
| Histology and sensorimotor claims (ten claims) | Blocked: data missing |
| No sex differences (VR performance only; other measures need data the dandiset lacks) | Partially reproduced |
| Claims on cells matched across sessions (18 claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made on the data: subjects, sessions and ROI counts against Table S2; the phase and day in
each file's description; frame times against the behaviour clock; imaging rate; dF/F, position and
speed ranges; reward-zone positions against the Methods and the paper's code; sex against Table S2; running epochs against speed; the file's
SI performance against the Methods' formula; and a clock check (spatial tuning and lick placement
with the behaviour shifted by 20 s). Problems found: 9 mice lack their last session; 18 sessions
have position on a 0 to 170 cm scale; one session has NaN timestamps; a few ROIs have extreme
dF/F; mouse 121 is not in the paper; no file names the outcome groups; the reward zones are 33.3 cm
wide, not 40 cm as the Methods say.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/heiser-2025-02.yaml`](../../attempts/heiser-2025-02.yaml).

- `reproduce_heiser_2025.ipynb`: the analysis. It takes about 40 minutes with 4 processes, most of
  it streaming the files and the place-field shuffles.
- `heiser2025.py`: loading, place cells, within-session stability, the Bayesian decoder, pairwise
  measures and statistics, with the source of each parameter. Other notebooks on this dandiset can
  import it.
