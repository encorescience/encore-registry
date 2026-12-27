# Schoppik et al. (2017) from Zenodo record 3372782

Tests the findings of [Schoppik et al. (2017)](https://doi.org/10.1523/jneurosci.1711-17.2017) that
can be tested on [Zenodo record 3372782](https://doi.org/10.5281/zenodo.3372782), which holds traced
vestibular neurons of larval zebrafish, eye rotations during body tilts before and after ablation, eye
rotations evoked by channelrhodopsin, and the authors' MATLAB code.

| Claim | Outcome |
|---|---|
| 23 of 27 traced vestibular neurons project to nIV | Reproduced |
| 25 of 27 have only an ascending axon, 2 also descend | Not reproduced (27 and 0 in the traces). A change to blocked is proposed, since the images show a branch that was not traced |
| The projection to nIV is stable from 5 to 11 dpf | Reproduced |
| Ablating the neurons removes the vestibulo-ocular reflex (gain down 94.5%) | Reproduced |
| The remaining gain is the same nose-up and nose-down | Reproduced |
| Facial nucleus lesions do not change gain or range (two claims) | Reproduced (six fish, weak tests) |
| Nitroreductase and KillerRed ablation impair the reflex (two claims) | Reproduced |
| Light on channelrhodopsin fish turns the eyes down | Reproduced, on an assumption |
| The rotation grows with flash duration, up to 45 degrees/s | Reproduced |
| Siblings without channelrhodopsin do not respond | Reproduced, on an assumption |
| Ablation abolishes the light response | Reproduced |
| The light response has no vertical component | Reproduced (six fish, weak test) |
| Pan-neuronal activation turns the eyes down | Reproduced |
| It does so less than the labeled neurons alone | Reproduced, on an assumption |
| 10 of 12 sparsely labeled fish respond, by 0.23 degrees | Reproduced, on an assumption |
| Brightness of the MLF projection predicts the response | Reproduced (fragile) |
| Model, output depends on inputs and not on population size | Reproduced |
| Model, output saturates with inputs | Reproduced, on an assumption |
| Model, small populations share temporal structure | Reproduced, on an assumption |
| Model, larger populations encode the input better | Reproduced, on an assumption |
| Model, basal activity lowers fidelity and keeps that advantage | Reproduced, on an assumption |
| Swim bladders stay normal after late ablation | Reproduced |
| All 12 sparsely labeled fish have collaterals to nIV | Blocked: metadata insufficient |
| Labeled population, its axons, electroporated neurons, synaptic puncta, saccades after ablation, early ablation and the swim bladder (seven claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and
the differences from the paper's method.

Checks made on the data: MD5 of every file, table position, table velocity and step labels against
the eye traces, the sign of the eye angle against the videos, the light channel against the trial
counter, the duration of the light, recordings deposited twice, somata against traces, traces
against their `.traces` files and the raw stacks, and the brightness table against the images.

Before using the files, note that the light channel of fish 95, 96, 109 to 124 and 126 is
not on the clock of the trials, that the somata of traced cells 12 to 14 are exchanged in `processed.mat`, that the
trace of cell 17 holds paths copied from cell 16, that the traces leave out at least one descending branch, that
the table's velocity channel has the opposite sign to its position (positive position is nose-down),
that the images called maximum projections are sums of slices, that the KillerRed recordings are
marked as baseline although they follow the treatment, and that the types and brightness of fish 120 and 123 differ
between the table and the authors' code. The attempt record, with the reasons and the differences
from the paper's method, is
[`attempts/schoppik-2017-01.yaml`](../../attempts/schoppik-2017-01.yaml).

- `reproduce_schoppik_2017.ipynb`: the analysis. It took 16 to 22 minutes in our runs, 3.5 to 5 of
  them streaming the 9 GB of the record, which has to be read from start to end because it is in `tar.gz` archives.
- `schoppik.py`: streaming and reading the archives, the fish of each figure, the measures for tilts,
  light responses and eye videos, and the model. Other notebooks on this record can import it.
