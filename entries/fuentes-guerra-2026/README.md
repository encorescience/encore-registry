# Fuentes-Guerra Toral et al. (2026) from OpenNeuro ds007180

Tests the findings of [Fuentes-Guerra Toral et al. (2026)](https://doi.org/10.1523/eneuro.0076-26.2026) on
[OpenNeuro ds007180](https://openneuro.org/datasets/ds007180/versions/1.0.0), EEG of 25 people who held two images in
memory while an uninformative cue flashed at the place of one of them. The dataset holds the EEG and its triggers only. The
trial tables, with responses and image numbers, are read from the paper's OSF project,
[osf.io/e3gxj](https://osf.io/e3gxj).

| Claim | Outcome |
|---|---|
| The trial tables on OSF match the triggers in the EEG, trial by trial | Reproduced |
| Faster responses when the cued item is probed (678 against 715 ms) | Reproduced |
| No significant effect of cueing on accuracy | Reproduced, narrowly |
| Bayes factor of 0.28 for accuracy | Partially reproduced |
| Lower drift rate on incongruent trials, by 0.31 | Reproduced, at the edge of the tolerance; partially with HDDM's own sampler |
| The drift-rate-only model has the DIC closest to zero | Partially reproduced |
| Animacy of the cued item decoded from 128 to 520 ms after the cue | Partially reproduced; reproduced in about half of 100 balanced draws and on curves averaged over them (assumption) |
| Decoding above chance before the probe | Not reproduced, borderline; significant in about 40% of 100 balanced draws, and on curves averaged over them when smoothed (assumption) |
| Decoding holds when run within each cue side and averaged, 200 to 1,000 ms | Partially reproduced (assumption) |
| The same, before the probe | Reproduced, depends on the seed (assumption) |
| Decoding is mostly posterior | Reproduced, on the claims file's measure, as the paper gives none (assumption) |
| Potentials to the probe differ at 136 to 284 ms | Reproduced (assumption) |
| Potentials to the probe differ at 536 to 756 ms | Reproduced (assumption) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences
from the paper's method.

The authors' R script also reads the practice trials of five participants. With them the paper's means, SDs and SEs and its BIC
for accuracy are recovered, and the BIC for response times comes within 2.1 of the paper's. The main results here leave them
out: the Methods describe the practice as separate from the task and "without retro-cues", so a practice trial cannot be
congruent or incongruent. Each behavioural claim also shows the result with them.

The assumptions behind the EEG claims are the rules for choosing eye components and rejected trials, which the authors chose
by eye and did not deposit. Checks made on the data: participants, sex and age, channels, sampling rate, recording length,
trial counts, trigger intervals, duplicated recordings, agreement of triggers and trial tables, and whether the triggers and the signal
share a clock. The record, with reasons, deviations and findings, is
[`attempts/fuentes-guerra-2026-01.yaml`](../../attempts/fuentes-guerra-2026-01.yaml).

- `behaviour.ipynb`: response times, accuracy and drift diffusion models, about forty-five minutes, most of it sampling.
- `eeg.ipynb`: decoding, searchlight and potentials, twelve to twenty minutes, about half of it reading the recordings and computing their independent components.
- `exo_behav.py`: loading the trial tables, the mixed models of lme4 and the model and sampler of HDDM, in Python, with moves between
  the modes of its posterior.
- `exo_eeg.py`: streaming the recordings, epochs, components, trial rejection, decoding and the cluster test.
