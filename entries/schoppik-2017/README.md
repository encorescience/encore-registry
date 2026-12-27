# Schoppik et al. (2017) from Zenodo record 3372782

Tests the findings of [Schoppik et al. (2017)](https://doi.org/10.1523/jneurosci.1711-17.2017) that
can be tested on [Zenodo record 3372782](https://doi.org/10.5281/zenodo.3372782), which holds traced
vestibular neurons of larval zebrafish, eye rotations during body tilts before and after ablation, eye
rotations evoked by channelrhodopsin, and the authors' MATLAB code.

| Claim | Outcome |
|---|---|
| 23 of 27 traced vestibular neurons project to nIV | Reproduced |
| 25 of 27 have only an ascending axon, 2 also descend | Partially reproduced |
| The projection to nIV is stable from 5 to 11 dpf | Reproduced |
| Ablating the neurons removes the vestibulo-ocular reflex (gain down 94.5%) | Reproduced |
| The remaining gain is the same nose-up and nose-down | Reproduced |
| Facial nucleus lesions do not change gain or range (two claims) | Reproduced |
| Nitroreductase and KillerRed ablation impair the reflex (two claims) | Reproduced |
| Light on channelrhodopsin fish turns the eyes down | Reproduced, on an assumption |
| The rotation grows with flash duration, up to 45 degrees/s | Reproduced |
| Siblings without channelrhodopsin do not respond | Reproduced, on an assumption |
| Ablation abolishes the light response | Reproduced |
| The light response has no vertical component | Reproduced (six fish, weak test) |
| Pan-neuronal activation turns the eyes down | Reproduced |
| It does so less than the labeled neurons alone | Reproduced, on an assumption |
| 10 of 12 sparsely labeled fish respond, by 0.23 degrees | Reproduced |
| Brightness of the MLF projection predicts the response | Reproduced (fragile) |
| Model, output depends on inputs and not on population size | Reproduced |
| Model, output saturates with inputs | Reproduced, on an assumption |
| Model, small populations share temporal structure | Reproduced, on an assumption |
| Model, larger populations encode the input better | Reproduced |
| Model, basal activity lowers fidelity and keeps that advantage | Reproduced, on an assumption |
| Swim bladders stay normal after late ablation | Reproduced |
| All 12 sparsely labeled fish have collaterals to nIV | Blocked: metadata insufficient |
| Labeled population, its axons, electroporated neurons, synaptic puncta, saccades after ablation, early ablation and the swim bladder (seven claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and
the differences from the paper's method.

Checks made on the data: MD5 of every file, table velocity and step labels against the eye traces, the
light channel against the trial counter, the duration of the light, recordings deposited twice, somata
against traces, and the brightness table against the images. Before using the files, note that the
light channel of fish 95, 96 and 109 to 126 is not on the clock of the trials, that the somata of
traced cells 12 to 14 are exchanged in `processed.mat`, that the KillerRed recordings are marked as
baseline although they follow the treatment, and that the types of fish 120 and 123 differ
between the table and the authors' code. The attempt record, with the reasons and the differences from
the paper's method, is [`attempts/schoppik-2017-01.yaml`](../../attempts/schoppik-2017-01.yaml).

- `reproduce_schoppik_2017.ipynb`: the analysis. It takes about ten minutes, half of it streaming the
  9 GB of the record, which has to be read from start to end because it is in `tar.gz` archives.
- `schoppik.py`: streaming and reading the archives, the fish of each figure, the measures for tilts and
  light responses, and the model. Other notebooks on this record can import it.
