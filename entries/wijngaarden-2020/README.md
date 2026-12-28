# van Wijngaarden, Babl & Ito (2020) from Dryad 8cz8w9gnj

Tests the findings of [van Wijngaarden et al. (2020)](https://doi.org/10.7554/eLife.59816) on the authors'
[Dryad deposit](https://doi.org/10.5061/dryad.8cz8w9gnj) (version 89894), which holds summary measures per neuron for
eight rats recorded in retrosplenial cortex (RSC).

| Claim | Outcome |
|---|---|
| 485 of 5415 recorded RSC cells (9.0%) are border cells, with an EMD score to the boundary template below the cut-off and an average firing rate above 0.5 Hz. | Partially reproduced (rests on an assumption) |
| The EMD score of a cell is unrelated to its overall firing rate (Pearson's r = 0.037, p = 0.42). | Reproduced |
| A border cell's EMD score correlates weakly with its preferred firing distance (r = 0.17), cells tuned nearer the wall being more similar to the template. | Partially reproduced |
| The original border score identifies only a small fraction of the RSC border cells found with the EMD method. | Reproduced |
| Border cells and other recorded RSC cells have similar average firing rates (2.97 against 3.25 Hz, p = 0.955). | Reproduced (rests on an assumption) |
| Rate maps of border cells are more stable between the first and last recording sessions than those of other cells (spatial correlation 0.52 against 0.20). | Partially reproduced |
| 190 of the 485 border cells (39.2%) are significantly tuned to the egocentric direction of the wall. | Reproduced |
| Only 190 of the 666 RSC cells with egocentric direction tuning (28.5%) are also border cells by the EMD score. | Not reproduced |
| Border cells keep their egocentric preferred direction when the set-up is rotated (median shift 0 degrees between A and B1). | Reproduced (rests on an assumption) |
| Most RSC border cells prefer distances very near the wall, with a main peak at 5 cm, and some have fields up to 20 cm away. | Reproduced |
| The preferred wall directions of border cells are biased by hemisphere towards the contralateral side (mean -114 degrees in the left hemisphere, 41 degrees in the right). | Blocked, metadata insufficient: the file does not say which angle a row of the boundary maps is, and plausible layouts give every outcome |
| The other 60 claims (manipulations, inactivation, MEC, barrel field, decoding, motion) | Blocked: 43 data missing, 17 metadata insufficient |

In all, 10 of 71 claims are tested and 61 blocked (43 data missing, 18 metadata insufficient).

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Checks made on the data: rats, days and neurons against the paper; duplicated neurons (none found); units and ranges of
every measure; the rate maps against the rates; `spatialCorr` against the maps, which identifies the regular recordings on 75 of 82 days (on the other seven
only the first recording is assumed to be regular, which decides whether the share of border cells is within tolerance); the
EMD scores against an Earth Mover's Distance computed here; the axes of the boundary maps. The clock of the spikes cannot be
checked, as no time series are deposited.

- `reproduce_wijngaarden_2020.ipynb`: the analysis, about one minute on four cores.
- `rsc_border.py`: loading, the border cell selection, border score, EMD and circular tests, with the source of each parameter.

The attempt record is [`attempts/wijngaarden-2020-01.yaml`](../../attempts/wijngaarden-2020-01.yaml).
