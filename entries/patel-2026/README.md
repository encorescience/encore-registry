# Patel, Kim et al. (2026) from dandiset 001454

Tests the findings of [Patel, Kim et al. (2026)](https://doi.org/10.1038/s41593-026-02413-x) that can be
tested on [DANDI:001454](https://dandiarchive.org/dandiset/001454/0.260911.2319). The dandiset holds 205
whole-cell current-clamp recordings of BLA neurons, calcium imaging of BLA (21 mice) and of mPFC with
BLA-mPFC stimulation (9 mice) in a cued two-bottle-choice task, and mPFC imaging in a resident-juvenile
intruder task. It does not hold the home-cage drinking, ranks of the imaged mice, blood alcohol, the
optogenetic behaviour, or any interaction annotation or pose tracking for the social sessions.

| Claims | Outcome |
|---|---|
| Patch clamp: no rank effect in nonspecific BLA or in females | 2 reproduced |
| Patch clamp: isolation raises male BLA-mPFC firing and input resistance; females more excitable than males; rank 1 least excitable | 4 partially reproduced (3 resting on which group-housed male cells the paper used) |
| Patch clamp: isolation and nonspecific BLA neurons (Extended Data Fig. 2e) | not reproduced (one spike reading of two) |
| Patch clamp in isolated females (Fig. 2d, the three-way ANOVA, Supplementary Table 1) | 3 blocked: the recordings hold no voltage |
| BLA imaging: alcohol and water ensembles, absent correlations, bout duration | 4 reproduced |
| BLA imaging: modest cue response | partially reproduced (not transient) |
| BLA imaging: clusters (Fig. 3f) and BLA-mPFC response predicting alcohol bouts (Fig. 3k) | 2 not reproduced |
| BLA decoding (Fig. 3h, Extended Data Fig. 6b) | 3 blocked: too few bouts per mouse for the decoder |
| mPFC imaging: no water effects, fewer sucrose-excited neurons with stimulation, no change after isolation | 5 reproduced (4 resting on trial code 4 marking stimulation) |
| mPFC imaging: isolation and stimulation change alcohol and sucrose responses (Figs. 5b, 5d, 6c to 6f, 6k, Extended Data Fig. 8n) | 7 not reproduced (5 resting on trial code 4 marking stimulation) |
| Home-cage drinking, ranks, blood alcohol, unimplanted mice, optogenetic behaviour, stability cohort, social imaging | 29 blocked (28 data missing, 1 not runnable) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made on the data: sampling rates and trial structure against the Methods, cell and neuron counts
against the paper, the clock of licks, trials and traces (bouts within trial windows, responses at true
and shifted bout onsets, the trace start times), duplicated recordings among the imaging and patch-clamp
files, every data series of the patch-clamp files without voltage, the segmentation table's columns, the
stimulation trial code against the cue responses, and the current steps against the voltage responses. Problems found, each in a cell tagged `finding-*`: three pairs of imaging
sessions share identical traces under different mice; nothing labels which BLA mice are projection-defined;
the files hold 1.6 to 3.3 times the paper's neurons; cohort 9 traces are non-negative and three sessions
are on another scale; the forced-trial codes follow the bottle side, not the liquid their comment names;
11 of 14 isolated female BLA-mPFC cells hold the amplifier's secondary channel and no voltage; the recorded current steps of 11 cells are 2 to 3% larger than the nominal ones; lick times are stored as data with a meaningless rate; the stimulation trial code
also appears in the unstimulated BLA cohort, and nothing in the traces confirms it; two sessions hold 65,535
frames, and the clock of the one used could not be established.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/patel-2026-02.yaml`](../../attempts/patel-2026-02.yaml).

- `reproduce_patel_2026.ipynb`: the analysis. It takes about nine minutes, most of it streaming the files.
- `patel.py`: loading, lick bouts, z-scored responses, the pseudo-population decoder, the mixed ANOVA and
  the patch-clamp measures, each with where its parameters come from.
