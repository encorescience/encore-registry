# Chen, Lu, King, Cacucci & Burgess (2018) from EBRAINS dataset R6ZZ-400

Tests the findings of [Chen et al. (2018)](https://doi.org/10.7554/elife.34789) that can be tested
on [EBRAINS R6ZZ-400](https://doi.org/10.25493/R6ZZ-400) (v1), which holds one real (R) and one
virtual (VR) random-foraging trial for each of 11 mice, with sorted units from CA1 and the
dorsomedial entorhinal cortex. The training, fading beacon, cue rotation, cylinder and trial-order
recordings, the ages and the LFP are not in it, so 17 of the 39 claims are blocked.

| Claim | Outcome |
|---|---|
| Counts of CA1 cells and place cells | Not reproduced |
| Counts of dmEC cells, grid cells and head-direction cells | Not reproduced |
| Counts of speed cells | Not reproduced |
| Running speed similar in the 60 and 90 cm VR | Reproduced (recording trials only) |
| Place cells: similar rates, lower spatial information, more directional in VR | Reproduced |
| Place fields larger in VR by 1.44 | Partially reproduced |
| Place field expansion similar in 60 and 90 cm VR | Not reproduced |
| Place cell differences in each VR size | Partially reproduced |
| Place cell directionality near and away from walls | Partially reproduced |
| Grid cells: similar rates and gridness | Reproduced (stored gridness) |
| Grid scale larger in VR by 1.42; similar in 60 and 90 cm VR | Reproduced (assumed VR units) |
| Grid cell spatial information lower in VR | Partially reproduced |
| Grid cell directionality with standard and pxd binning | Reproduced (stored grid classification) |
| Grid cell differences in each VR size | Reproduced (stored grid classification) |
| Head-direction cells similar in R and VR (all, and 60 cm VR) | Reproduced, on 25 cells not 12 |
| Head-direction tuning shifts kept within mice | Not reproduced |
| Firing rate against speed similar in R and VR | Partially reproduced |
| Field size against speed | Not reproduced |
| Training, fading beacon, cylinder, trial-order, rotation, age and LFP claims (17) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The unit of VR positions is not given: every VR trial spans 0 to 67.33 units in both arena sizes.
The analysis assumes this range is the arena width (60 or 90 virtual cm) and shows the raw units as
a variant; several grid and field-size outcomes rest on this. The paper's VR speeds and 90 cm grid
expansion fit this reading. Grid cells are classified with the gridness and shuffles stored in the
file, the authors' own classification; own gridness with own shuffles gives fewer grid cells and is
shown as a variant for every grid claim. Mouse 864's VR positions span about 45 units, not 67.33,
which is shown as a finding and as a variant where it matters. The attempt record, with the reasons and the differences from
the paper's method, is [`attempts/chen-2018-01.yaml`](../../attempts/chen-2018-01.yaml).

Checks made on the data: counts of mice, trials, trial lengths and VR sizes; position, speed and
head-direction ranges; the 50 Hz position clock and the spikes' position-sample index; positions
against the LED positions smoothed with a 400 ms boxcar, and speed against the displacement of the
positions; own spatial information against the values stored in the file (r = 0.997); own gridness
against the stored gridness; the stored classification against the 99th percentile of its stored
shuffles; the cell lists of R and VR; the OSF deposit against the file, and its LFP.

- `reproduce_chen_2018.ipynb`: the analysis. It takes about 27 to 38 minutes, most of it the own grid shuffles.
- `vrnav.py`: loading the file from the EBRAINS data proxy, rate maps, spatial and directional
  information, gridness, grid scale, the pxd model, shuffles and the per-cell table. Other notebooks
  on this dataset can import it.
