# Filzmayer et al. (2020) and SPARC dataset 124

Checks the findings of [Filzmayer et al. (2020)](https://doi.org/10.1038/s41598-020-70216-6) against
[SPARC:124](https://sparc.science/datasets/124), version 2
([doi:10.26275/0khe-2os4](https://doi.org/10.26275/0khe-2os4)): voltage-imaging traces of 158 neurons of
the submucosa of the pig colon, in 54 files, under compression or stretch.

None of the 39 claims can be decided from the dataset.

| Claims | Outcome |
|---|---|
| Counts and burst frequency by colon region (4) | Blocked: metadata insufficient (no region label) |
| Effect of age on responsiveness (1) | Blocked: metadata insufficient (no region label; pooled comparison shown) |
| Reproducibility of responses (2) | Blocked: data missing (one recording per neuron) |
| Percentage of responsive neurons (2) | Blocked: data missing (no neuron totals) |
| Neuron areas under stretch (4) | Blocked: data missing |
| Both stimuli in one ganglion (3) | Blocked: data missing |
| Staining and neuron counts (13) | Blocked: data missing |
| Human tissue, and pig against human (10) | Blocked: data missing |

For the age claim, the notebook compares the age groups with the regions pooled. The number of responsive
neurons per ganglion does not differ. The burst frequency does not differ under compression; under stretch
the result depends on how spikes are detected, which the paper does not say.

Checks made: file hashes, trace lengths against the frame rate, ages, frame numbers, stimulus marks,
repeated traces, subject identifiers, and version 1 against version 2. The problems found are in
[`attempts/filzmayer-2020-01.yaml`](../../attempts/filzmayer-2020-01.yaml).

- `reproduce_filzmayer_2020.ipynb`: the checks and the age comparison. It takes under a minute.
- `men_traces.py`: loading the files, spike detection and burst frequency. Other notebooks on this dataset
  can import it.
