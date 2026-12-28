# Safari, Mirnajafi-Zadeh, Hioki & Tsumoto (2017) from FIGSHARE:6739514

Tests what can be tested of [Safari et al. (2017)](https://doi.org/10.1038/s41598-017-12958-4) on
[FIGSHARE:6739514](https://doi.org/10.6084/m9.figshare.6739514.v1), version 1. The deposit was made for
a later study of cell type classification. It holds 36 membrane-potential recordings made in vivo
(7 PV, 10 SST, 19 pyramidal), without currents, stimulus times, condition labels or cell identifiers.

| Claim | Outcome |
|---|---|
| Resting potential of pyramidal cells in vivo, -70.2 mV | Not reproduced (-57.2 and -63.5 mV over 4 cells; rests on assumptions) |
| The other 33 claims: synaptic currents, light responses, histology, slices, visual responses during manipulation | Blocked: data missing (for the light responses, one SOM neuron appears to be there without a description of the pulses) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made: the MD5 of every file read, the content of every recording file, identical traces, the
scale of each recording, simultaneity of recordings that share a name, the period of the visual
responses, spikes locked to a repeated stimulus, and the neuron each recording belongs to, by matching the
spikes in the authors' `AP.sav` with those in the recordings. The recordings in `complete_code.zip` are
byte for byte those of the three data zips and are counted once.

The record, with the reasons and the differences from the paper's method, is
[`attempts/safari-2017-01.yaml`](../../attempts/safari-2017-01.yaml).

- `reproduce_safari_2017.ipynb`: the analysis. It takes under a minute.
- `safari.py`: streaming the files, spike detection, the match with `AP.sav`, responses per grating and the masks used for the resting potential.
