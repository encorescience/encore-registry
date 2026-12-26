# Gaucher et al. (2020) from DRYAD:9ghx3ffd9

Tests the findings of [Gaucher et al. (2020)](https://doi.org/10.7554/elife.53462) that can be tested on
[DRYAD:9ghx3ffd9](https://datadryad.org/dataset/doi:10.5061/dryad.9ghx3ffd9) (version id 68505). The deposit holds the authors'
Matlab scripts, tuning-peak counts per neuron, and for ferrets a position, a best frequency (BF) and a selection flag per neuron.
The neuronal responses, the mouse BFs and the microelectrode recordings are not in it. For mice, peak counts and the authors' cumulative
curves of local BF scatter allow two claims about all neurons to be tested.

| Claim | Outcome |
|---|---|
| In ferret A1, 693 of 3604 imaged neurons (19.23%) are frequency sensitive | Reproduced |
| A higher percentage of ferret neurons is frequency sensitive with GCaMP6m (32.29%) than with GCaMP6f (10.81%) | Reproduced |
| In the example ferret field, 26.5% of neurons are sensitive to frequency or frequency and level combinations; their mean BF is 14.7 kHz, BFs range from 2.2 to 19.9 kHz, and 9% lie more than one octave from the mean | Blocked: metadata insufficient |
| In ferret A1, BFs vary less within a field among single-peaked neurons (1.34 octaves) than among double-peaked (2.16) and complex neurons (3.05) | Partially reproduced |
| In ferret double-peaked neurons, the local variability of the second peak is comparable to that of BFd | Reproduced |
| BFs of single-peaked neurons follow the global tonotopic gradient of ferret A1, high frequencies dorsal and low ventral (r = -0.40) | Partially reproduced |
| BFs of double-peaked neurons (BFd) follow the global tonotopic gradient (r = 0.46) | Partially reproduced |
| BFs of complex neurons also follow the global tonotopic gradient (r = 0.32) | Partially reproduced |
| BFs of double-peaked neurons vary more around their fitted tonotopic gradient than those of single-peaked neurons | Reproduced |
| BFs of complex neurons vary more around the tonotopic gradient than those of single-peaked or double-peaked neurons | Reproduced |
| The second peak of double-peaked neurons does not change systematically along the tonotopic axis | Reproduced |
| The octave difference between the two peaks of double-peaked neurons is not systematically ordered along the tonotopic axis, in the paper's reading of a weak correlation (r = 0.13, p = 0.046) | Not reproduced |
| The two peaks of double-peaked neurons are on average 1.74 octaves apart, and the distance does not depend on whether BFd is the lower or the higher peak | Partially reproduced |
| With all imaged ferret neurons included, BF scatter around the global tonotopic gradient still increases with FRA complexity | Reproduced |
| When all imaged neurons are included, complex FRAs are more common overall and mice still have more single-peaked neurons than ferrets | Partially reproduced |
| With all imaged neurons included, local BF scatter still increases with FRA complexity in ferrets and mice | Reproduced |
| 37 other claims (response strength, reliability, correlations, bandwidth, mice, microelectrodes, control traces) | Blocked: data missing |

The files do not define the selection flag. That it marks the paper's frequency-sensitive neurons is an assumption, and every
tested claim about those neurons rests on it.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks that passed: the 32 ferret fields and 3604 neurons of the paper are recovered exactly, as are its 1962 mouse neurons; the tones
match Table 1; 3595 of the 3604 neurons match the points of the authors' figures one to one, and the other nine, with more than three peaks, are in no figure; and the authors' cumulative curves are
reproduced from the recovered fields and widths. Both published versions (68502 and 68505) hold the same files. Not matched: the spread of field depths, the field widths, and the agreement of automatic
and visual classes.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/gaucher-2020-01.yaml`](../../attempts/gaucher-2020-01.yaml).

- `reproduce_gaucher_2020.ipynb`: the analysis. It runs in about a minute.
- `a1maps.py`: loads the ferret neurons, recovers their fields, field widths and second peaks, and computes the local and global
  measures of BF scatter. Other notebooks on this dataset can import it.
