# Volfart et al. (2020) from Dryad m8t391m

Tests the findings of [Volfart, Jonas, Maillard, Colnat-Coulbois and Rossion (2020)](https://doi.org/10.1371/journal.pbio.3000659)
on [DRYAD:m8t391m](https://doi.org/10.5061/dryad.m8t391m) (version 55448), which holds averaged scalp EEG of 12 and 20
participants and intracerebral EEG (SEEG) of seven patients watching sequences of faces and names in which the identity changes at 0.571 Hz.

| Claims | Outcome |
|---|---|
| Experiment 1, scalp and ROI responses, topography, noise, individual significance, base rate (9) | Reproduced (3 rest on an assumption) |
| Experiment 1, fixation-cross task and face recognition | Partially reproduced (rests on an assumption; the questionnaire is not deposited) |
| Experiment 2a, significant harmonics over the scalp, overall and by condition (2) | Partially reproduced (1 rests on an assumption) |
| Experiment 2a, condition and hemisphere effects, Face Name against the sum of the controls, base rate (17) | Reproduced (4 rest on an assumption) |
| Experiment 2a, noise level of the left and right ROIs | Not reproduced (rests on an assumption; under the other reading of the noise measure, three of four versions would reproduce it) |
| Experiment 2a, fixation-cross task by condition | Blocked: metadata insufficient |
| Experiment 2b, SEEG (8) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The SEEG files of patients P1, P2, P4 and P5 hold no signal, and those of P6 hold 14.9 s of each 59.5 s
sequence. All seven anterior temporal contacts the paper reports are in P1, P2, P5 and P6.

Checks made on the data: counts of participants, conditions, channels and samples; the common average reference;
duplicated recordings; the headers of the three conditions against each other; the base rate in the stimulus events against the EEG spectrum; the 50 Hz line against the stated
sampling rate of the SEEG files; the number of sequences per patient; the coordinates the paper prints against the coordinate files.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/volfart-2020-01.yaml`](../../attempts/volfart-2020-01.yaml).

- `reproduce_volfart_2020.ipynb`: the analysis. It takes about a minute.
- `facename.py`: loading the Letswave files, the frequency-domain measures with the readings the paper leaves open, the
  statistics, and the fixation-cross events. Other notebooks on this dataset can import it.
