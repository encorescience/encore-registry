# Filzmayer et al. (2020) and SPARC dataset 124

Checks the findings of [Filzmayer et al. (2020)](https://doi.org/10.1038/s41598-020-70216-6) against
[SPARC:124](https://sparc.science/datasets/124), version 2
([doi:10.26275/0khe-2os4](https://doi.org/10.26275/0khe-2os4)): 158 voltage-imaging traces (157 distinct) of
neurons of the submucosa of the pig colon, in 54 files, under compression or stretch.

None of the 39 claims can be decided from the dataset.

| Claims | Outcome |
|---|---|
| Counts and burst frequency by colon region (4) | Blocked: metadata insufficient (no region label; no second application) |
| Effect of age on responsiveness (1) | Blocked: metadata insufficient (no region label; pooled comparison shown) |
| Reproducibility of responses (2) | Blocked: data missing (one recording per neuron) |
| Percentage of responsive neurons (2) | Blocked: data missing (no neuron totals) |
| Neuron areas under stretch (4) | Blocked: data missing |
| Both stimuli in one ganglion (3) | Blocked: data missing |
| Staining and neuron counts (13) | Blocked: data missing |
| Human tissue, and pig against human (10) | Blocked: data missing |

For the age claim, the notebook compares the age groups with the regions pooled. The number of deposited
traces per ganglion does not differ. The burst frequency depends on how spikes are detected, which the paper and
its protocols do not say: under stretch it is higher at 24 weeks, significantly so at some settings, and under
compression it differs only in some variants that leave out detections near the stimulus. The detector also picks up
tissue movement during compression, so its burst frequencies should not be quoted as measurements.

Checks made: file hashes, trace lengths against the frame rate, ages, frame numbers, stimulus marks,
repeated traces, subject identifiers, file names against folders, every text cell of every sheet, the
readme and metadata records for missing labels, the legends against the traces, version 1 against version 2,
the SPARC portal for other deposits, and both linked protocols. The problems found are in
[`attempts/filzmayer-2020-01.yaml`](../../attempts/filzmayer-2020-01.yaml).

- `reproduce_filzmayer_2020.ipynb`: the checks, the age comparison and a figure of every trace. It takes about a minute, and
  also reads the SPARC portal's search and the two protocols on protocols.io.
- `men_traces.py`: loading the files, spike detection and burst frequency. Other notebooks on this dataset
  can import it.
