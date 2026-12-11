# Mills, Lee, Howe, Li et al. (2026) from dandiset 001203

Tests the findings of [Mills et al. (2026)](https://doi.org/10.1016/j.neuron.2026.08.012) that can be tested on
[DANDI:001203](https://dandiarchive.org/dandiset/001203/0.261103.1719), version 0.261103.1719. The dandiset holds
Open Ephys and Neuropixels recordings and Miniscope calcium imaging of the amygdalostriatal transition zone (ASt)
in a two-tone discrimination task and a contextual fear test.

| Claim | Outcome |
|---|---|
| ASt population trajectories for the two cues diverge (Figure 2Q) | Reproduced |
| Sustained ASt responses to CS-shock, not CS-reward (Figure S9) | Partially reproduced, on 10 of 15 ASt mice |
| CS identity decoded from ASt activity above chance (Figure 3H) | Partially reproduced, seed-sensitive, paired mice only |
| Single-trial trajectories differ between cues (Figure S8) | Partially reproduced |
| Imaging mice discriminate the cues (Figure S13) | Partially reproduced, on an assumed pixel scale and freezing reading; a change to reproduced is proposed for review |
| No change in activity between contexts (Figure S15) | Not reproduced, on assumptions |
| The dandiset holds the paper's electrophysiology units (link) | Blocked: no per-unit region in the files |
| Imaging responses and clusters of Drd1a+ and Drd2+ neurons (Figure 5H-M, 4 claims) | Blocked: curated neurons not marked |
| Region comparisons with TS and CeA, paired against unpaired ephys, GLM, behavior relations (17 claims) | Blocked: data missing |
| Motor-onset responses and behavior decoding (2 claims) | Blocked: pose not on the trial clock |
| US responses (2 claims) | Blocked: no US session |
| snRNA-seq on GEO (3 claims) | Blocked: not runnable |
| RNAscope and optogenetics (13 claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

Only the 12 Open Ephys sessions carry trial events. The 13 Neuropixels files, from 9 paired mice and the 4 unpaired
electrophysiology mice, have units but no trials, behavior or per-unit region, and no unit is labeled TS. The
pose of the Open Ephys sessions is not on the clock of their trials and spikes. The imaging files hold
uncurated ROIs, 2.4 to 4 times the paper's neuron counts, with no mark of the curated ones; their paired and
unpaired groups, read from the session descriptions, are the paper's. One
Open Ephys session and one imaging session are each deposited twice; the two imaging copies have the same pose and
cue events 19 to 72 s apart. The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/mills-2026-02.yaml`](../../attempts/mills-2026-02.yaml).

Checks made: trial, tone and event counts against the Methods, tone durations, frame rates, unit firing rates,
the clock of spikes against trials (responses at true and shifted onsets), the clock of imaging against the cue
events, and the clock of the pose against the shocks (movement at the shock).

- `reproduce_mills_2026.ipynb`: the survey of the dataset, the data checks, the electrophysiology claims and the
  summary of all claims. About 4 minutes.
- `imaging_mills_2026.ipynb`: the imaging claims and their checks. About 8 minutes, most of it streaming the
  files.
- `astz.py`: streaming the files, the cue z-scores, freezing and darting from the pose, and the calcium traces.
  Other notebooks on this dandiset can import it.
