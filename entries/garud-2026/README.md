# Garud & Morris (2026) on DANDI:001552

Tests the findings of [Garud & Morris (2026)](https://doi.org/10.64898/2026.04.07.716149) that rest on
[DANDI:001552](https://dandiarchive.org/dandiset/001552/0.250828.1728), version 0.250828.1728, the
version the paper cites: the NAc dLight photometry, cue, reward and lick events of Floeder et al.
(2025) in head-fixed mice in short-ITI and long-ITI Pavlovian sessions (the paper's Figure 4).

| Claim | Outcome |
|---|---|
| 18 mice with 16 to 24 sessions in both ITI conditions | Reproduced |
| Anticipatory licking higher in short-ITI sessions (Fig. 4A) | Reproduced |
| Dopamine below baseline late in the long ITI, and the short-ITI reward response not resolved (Fig. 4B) | Partially reproduced |
| The long-ITI dip deepens with training, r = -0.29 (Fig. 4D) | Partially reproduced |
| Anticipatory licking rises with training, r = 0.65 (Fig. 4C) | Reproduced |
| Twelve claims on the Krausz et al. (2023) data (Figures 2, 3 and 5) | Blocked: not runnable, the Mendeley Data download is refused to scripts |
| No velocity coupling without a spatial goal (Supplementary Figure S2) | Blocked: methods underspecified, the supplement was not available |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper leaves open how dF/F is formed, where the ITI starts, what an "observation" is in its rule
that drops bins with fewer than 20, how sessions are numbered and how its r is computed. The notebook
runs every reading the claims file names. For the trend of the dip (Fig. 4D) the slope is negative
under all 16 readings and significant (p < 0.05, never p < 0.001) under the 8 with the ITI from cue to
next cue and observations counted as trials, or observations counted as samples and session number
among long sessions. The notebook also shows variants the claims file does not name: the
dLight-ramp2 mice alone, a trial-level model, session number by date, the light-off samples left out
of dF/F. The baseline of the dip is the session's mean dF/F, so its level is set by the
normalisation; the long-ITI measure does not differ from the session's mean outside the trial
windows (a partly circular comparison, since that region holds the late ITI), but it lies below the
early ITI of the same trials in all 18 mice under every reading. A reader is asked about this
reading of baseline.

Checks made in the notebook: the asset list and blobs against the later published version (the same);
counts of mice, sessions, trials and rewards by group and condition; the cue-to-reward delay; the
event codes against the files' mapping; the photometry ranges and missing samples; the TTL channels
(ttl1 rises once in every session, within 0.3 s of the behaviour start; ttl2 at each cue for 8 s); the fit of photometry samples to
the event clock; the cue response with the cue times shifted, on the aligned clock and on the
files' own time base, with the sessions that do not peak at the cue or the reward listed; the
light-off samples near 0; and the session dates against the day labels.

What was found about the dataset: the photometry time base of 64 of the 144 FP files is 1000 times
too fast (the other 80 store 130 Hz, which is right); photometry and events are on different clocks,
offset by seconds to minutes and drifting by up to 5 s over a session, and only the
undocumented TTL channels relate them; two recordings are each deposited twice under two session
numbers; two different recordings of one mouse share a start time; and one event code is outside the
documented mapping. The record, with the reasons and the differences from the paper's method, is
[`attempts/garud-2026-02.yaml`](../../attempts/garud-2026-02.yaml).

- `reproduce_garud_2026.ipynb`: the analysis. It takes five to ten minutes, most of it streaming the
  358 sessions with events.
- `earlier_findings.ipynb`: written by the reconcile step, not by this attempt's author. It checks on this
  version the findings of the earlier attempt (`garud-2026-01`) that this attempt did not report: the lick
  code and the unmarked near-zero 470 nm runs (earlier finding 5), and the two findings on the Krausz table,
  whose download is refused. It takes about two minutes.
- `floeder.py`: listing and streaming the files, the TTL alignment of photometry to events, dF/F
  under both readings, reward-locked bins, and the measures of the claims. Other notebooks on this
  dandiset can import it.
