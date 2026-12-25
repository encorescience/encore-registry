# Scala, Kobak et al. (2021) from dandisets 000008 and 000035

Tests the findings of [Scala, Kobak et al. (2021)](https://doi.org/10.1038/s41586-020-2907-3),
"Phenotypic variation of transcriptomic cell types in mouse motor cortex", on its two dandisets:
[DANDI:000008](https://dandiarchive.org/dandiset/000008/0.211014.0809) (1,328 Patch-seq neurons at room
temperature; version 0.211014.0809, the version this attempt was asked to use) and
[DANDI:000035](https://dandiarchive.org/dandiset/000035/0.211014.0808) (185 neurons at 34 degrees). The
claims are in [`claims/scala-2021.yaml`](../../claims/scala-2021.yaml) and the attempt record, with the
reasons and the differences from the paper's method, in
[`attempts/scala-2021-03.yaml`](../../attempts/scala-2021-03.yaml).

The files hold the membrane voltage of every current step and per-cell metadata (t-type, layer, read
counts). The 29 electrophysiological features are extracted from them with the paper's own code (the
mini-atlas repository at commit 3bf98a5), and they match the paper's feature table for 99.4% of the cells.
Claims that need the soma depth in µm, the five exclusions, hold times or yields take them from the
paper's metadata table, after a link claim shows that the files and the table agree; claims on gene
expression use the paper's count tables, morphometrics and the reduced reference transcriptomes of
Zenodo record 5118962.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and
the differences from the paper's method.

- `scala_000008.ipynb`: 35 claims on the main data set. About 25 minutes, most of it streaming and
  extracting the 1,328 files with four processes.
- `scala_000035.ipynb`: 8 claims on the 34 degree cohort, with the layer 5 Sst cells of 000008 for the
  comparison between temperatures. About 6 minutes.
- `scala.py`: reading the files, running the paper's extraction code, the ephys representation and the
  kNN classifier of the code, and the stand-in for glmnet.

Checks made on the data (in the notebooks' data-check cells): counts of cells, mice and sweeps; sampling
rate and sweep length; the step currents and their timing within the sweep; the stored stimulus and the responses of a file
whose steps start at -100 pA; the response to the
hyperpolarizing step against the period before it; the declared units against the values; every metadata
field of the files against the paper's table (all 1,328 cells agree on 18 fields); the extracted features
against the paper's feature tables.

What was found about the data: the field `cortical_thickness_um` of 000008 holds the cortical thickness
in 4x image units and `cortical_thickness_4x` holds the soma depth in 4x units; the µm soma depth, hold
time, yield and the paper's five exclusions are not in the files of 000008; the files of 000035 have no
cortical thickness or RNA family; the sweeps have no starting times, and each file holds a single series
of steps, so the interval between pulses and the repeated series of the Methods cannot be checked; the
declared units are volts and amperes for values in mV and pA; 146 files of 000008 and 11 of 000035 do
not follow the -200 to 1,380 pA steps of the Methods; one cell of the paper is not in 000008.
