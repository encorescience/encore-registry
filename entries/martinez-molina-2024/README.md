# Martinez-Molina et al. (2024) on OpenNeuro ds005571

Tests the claims of [doi:10.1038/s41467-024-54244-8](https://doi.org/10.1038/s41467-024-54244-8) on
[ds005571](https://openneuro.org/datasets/ds005571/versions/1.0.1), snapshot 1.0.1, and, for the claims whose
data are not in it, on the paper's tables on Zenodo (10.5281/zenodo.13919426).

| Notebook | What it tests |
|---|---|
| `behaviour_msit_tms.ipynb` | Reaction times, accuracy and drift diffusion models in the MSIT and in the TMS sessions |
| `behaviour_zenodo.ipynb` | The same for the Go-Nogo experiment without TMS and the two behavioural replications |
| `fmri_msit.ipynb` | BOLD response to conflict expectation and to conflict |
| `eeg_tms_cells.py` | Not a notebook yet. The cells prepared for the EEG claims: its run was stopped for time, and these claims are blocked |

Helpers: `data.py` reads the snapshot and the Zenodo tables, `ddm.py` samples the hierarchical drift diffusion
models, `behaviour.py` holds the trial tables and model definitions, `fmri.py` and `eeg.py` the two imaging
analyses, `plots.py` the plotting style. Each docstring says where its settings come from.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

## Checks made on the data

- MSIT: the accuracy column follows from the stimulus and the response in every trial. The trial column restarts
  with each run of one type. The onsets were fitted to the BOLD signal under shifts of up to 100 s; three
  participants are on another clock.
- TMS sessions: stimuli of the events files lie on their EEG markers (7 exceptions). Reaction times taken from the
  markers agree with the events files where those hold any. The TMS labels were compared with the intervals
  between the pulses; five sessions disagree.
- Every anatomical and functional image was requested at its pinned address. No anatomical image can be read.

## What stands in for the paper's software

JAGS, FSL and the MATLAB toolboxes LAN, Brainstorm and DUNEuro are not in the locked environment. The models are
sampled with NUTS, and the steps of FSL and LAN are written in Python, with ANTs for the registration. The source
claims are blocked, because they need the anatomical images.
