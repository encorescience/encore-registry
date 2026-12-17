# Bianchi et al. (2022) from EBRAINS dataset VAV5-BXU

Tests the findings of [Bianchi et al. (2022)](https://doi.org/10.1016/j.bpj.2022.01.002) that can be tested on
[EBRAINS VAV5-BXU](https://doi.org/10.25493/VAV5-BXU) (version v1), which holds the laboratory 2 recordings: 7 CA1
pyramidal cells from two mice, each with five repeats of 500 ms steps from 0 to 450 pA, 350 traces. The claims on
the paper's NEURON model are tested on the model of laboratory 1 cell 203030003_R deposited in
[ModelDB 266900](https://modeldb.science/266900). The 32 laboratory 1 cells, and the other models of the paper, are
not public.

| Claim | Outcome |
|---|---|
| Laboratory 2 counts, input resistance and resting potential | Reproduced |
| The DBL rises with current in every cell | Reproduced |
| The DBL reaches up to 60 mV above rest | Reproduced |
| First AP amplitude unchanged between 0.15 and 0.4 nA | Reproduced |
| The spike threshold rises with current | Reproduced |
| The two modeled cells differ in DBL range, with firing frequency | Partially reproduced (with ModelDB traces; assumed reading of the currents) |
| The dynamic model fits the spike counts and DBL of cell 203030003_R | Partially reproduced |
| Model DBL within a few mV of the experiment | Reproduced |
| Predicted shifts of reversal potentials and kinetics | Reproduced |
| Implied changes of ion concentrations | Not reproduced (assumed initial concentrations) |
| DBL differs between laboratories; 10 mV threshold shift in cell 203030003_R | Blocked: data missing |
| Conventional, shifted, Nap and synaptic models (Figures 3, 4 and 9) | Blocked: models not deposited |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made on the data: the file list against the data descriptor, the shape, sampling rate and units of every
file, the step's onset and length in every file, that the deposited traces carry no junction correction, that the
response grows with the sweep index (the files do not record the current), and that no file repeats another.

The ABF files hold the membrane potential only, without the injected current, so each sweep's current is taken
from the Methods. The deposited NEURON model gives NaN as deposited, because one mechanism (can2.mod) uses an
unassigned variable; it is run under two readings of that variable, which agree. The attempt record, with the
reasons and the differences from the paper's method, is
[`attempts/bianchi-2022-01.yaml`](../../attempts/bianchi-2022-01.yaml).

- `reproduce_bianchi_2022.ipynb`: the claims on the recordings. It takes about a minute, most of it streaming the
  files.
- `model_bianchi_2022.ipynb`: the claims on the deposited model. It compiles and runs the model, in about two
  minutes.
- `dbl.py`: loading the ABF files from the EBRAINS data proxy into memory, and the DBL, spike and threshold
  measures.
- `model.py`: fetching, compiling and running the ModelDB model.
