# Obermayer, Heistek et al. (2018) from EBRAINS dataset AXTS-EN0

Tests the findings of [Obermayer, Heistek et al. (2018)](https://doi.org/10.1038/s41467-018-06628-w)
that can be tested on EBRAINS [AXTS-EN0](https://doi.org/10.25493/AXTS-EN0) (v1), which holds
recordings of up to four cells at once in human temporal cortex from five patients: per cluster
a connectivity recording with 100 Hz presynaptic trains and, in 12 of 13 clusters, a current-step
recording.

| Claim | Outcome |
|---|---|
| Human L2/3 holds Martinotti-like interneurons that mediate disynaptic inhibition between pyramidal cells | Partially reproduced (rests on assumptions; not reproduced proposed for a third verification round) |
| Human lateral inhibition depends on presynaptic frequency, 50 to 150 Hz | Blocked: data missing |
| ACh shortens and lengthens human lateral inhibition, blocked by DHbE | Blocked: data missing |
| ACh depolarizes human putative Martinotti cells | Blocked: data missing |
| ACh advances and adds Martinotti cell APs in human pairs | Blocked: data missing |
| Mouse findings (19 claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Cells with a sag, a rebound AP and accommodation are present, and one cell without a step
recording receives a facilitating input and fires more during the train than late in the same
sweeps (0.55 APs per sweep in excess), but no cell with the intrinsic features receives a
facilitating input or is driven to fire, and no complete pyramidal cell to interneuron to
pyramidal cell loop is found. The verifier's second round reads the criterion as requiring one
such cell, which gives not reproduced; that change is proposed for a third round. The files do
not say which cells are interneurons, so candidates rest on feature thresholds the paper does
not give.

Checks made on the data: patient and cluster counts, the stimulus (15 pulses at 100 Hz from
200 ms) from the DAC epochs and the driven cells' APs, the rotation of the driven channel (sweep
index modulo 4), a shared clock (driven cells fire within 4 ms of each pulse), and which channels
hold a cell, the command of every sweep, and the baseline potential of every cell over each
file. The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/obermayer-2018-01.yaml`](../../attempts/obermayer-2018-01.yaml).

- `reproduce_obermayer_2018.ipynb`: the analysis. It takes about two minutes, most of it streaming
  the files.
- `lateral.py`: streaming the ABF files into memory, the step features, per-AP PSPs, the slow
  IPSP measures of the Methods and spike-triggered averages. Other notebooks on this dataset can
  import it.
