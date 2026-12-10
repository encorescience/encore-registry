# Joshi, Comrie, Bray et al. (2026) from dandiset 001634

Tests the findings of [Joshi et al. (2026)](https://doi.org/10.7554/elife.109375) that can be tested on
[DANDI:001634](https://dandiarchive.org/dandiset/001634/0.260826.2320), a Spyglass export of nine rats with medial
septal PV stimulation on a linear track and a W-track.

| Claim | Outcome |
|---|---|
| The code's rat names match the dandiset's subjects (link) | Reproduced |
| Both groups completed more than 300 W-track trials | Reproduced (group means; one rat has 202) |
| Targeted rats are impaired on outbound learning | Reproduced (with the 2023 rats from the code repository) |
| Inbound learning does not differ | Reproduced (with the 2023 rats) |
| Targeted rats' outbound choices are at chance | Partially reproduced |
| Running speed, targeting by trial-type interaction | Reproduced |
| 10 Hz rhythmic stimulation entrains the LFP | Reproduced |
| Entrainment at 6, 12.5 and 20 Hz | Reproduced |
| Closed-loop stimulation suppresses theta | Reproduced |
| Running velocity unchanged by stimulation | Not reproduced |
| Phase targeting, mean vector length 0.4 | Not reproduced |
| Theta falls about 200 ms after stimulation onset | Partially reproduced |
| SWR rate and length unchanged (two claims) | Reproduced |
| Choice-point occupancy | Blocked: metadata insufficient |
| Units, cross-correlations, place fields, decoding and replay (15 claims) | Blocked: metadata insufficient |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The files do not say which stimulation each epoch received, which part of it was stimulation-on, or which rats are
targeted; the protocol and intervals are found from the laser events, laser power and target phase are assumed, and
the groups come from the paper's code. The roughly 16,650 analysis files do not say what each holds, so sorted units
cannot be assigned to epochs or curations; stored decoding and place-field results cover two rats. Ripples are
detected here from the stored LFP. The attempt record, with the reasons and the differences from the paper's method,
is [`attempts/joshi-2026-01.yaml`](../../attempts/joshi-2026-01.yaml).

Checks made in the notebook: counts of subjects, days, epochs and protocols; position units, ranges and sampling
rate; the head position at well pokes against the same pokes moved by 3 s (position and events share a clock);
phase locking of the LFP at the laser pulses against the pulses moved by 0.2 to 1 s (LFP and laser events share a
clock); LFP values and sampling rate.

- `reproduce_joshi_2026.ipynb`: the analysis. It takes about 40 minutes, most of it streaming LFP and position.
- `msstim.py`: finding and loading the day files, laser protocol and intervals, well entries and trial outcomes,
  processed position, reference-electrode LFP, spectra and scores as in the paper's code, and ripple detection.
