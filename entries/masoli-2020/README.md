# Masoli, Tognolina, Laforenza, Moccia & D'Angelo (2020) from EBRAINS CHJG-7QC

Tests the findings of [Masoli et al. (2020)](https://doi.org/10.1038/s42003-020-0953-x) that can be
tested on [EBRAINS CHJG-7QC](https://doi.org/10.25493/CHJG-7QC) (version v1), which holds
patch-clamp recordings of cerebellar granule cells: 29 cells with 2 s current steps, 20 with the
voltage-clamp IV protocol and 15 with 5 mossy fiber pulses at 50 Hz. The paper's mossy fiber
trains, EPSC trains, TRPM4 recordings and images are not in it. The four published granule cell
models are run for the model claims.

| Claim | Outcome |
|---|---|
| Passive properties (Cm, Rm, Rs, cutoff frequency) | Not reproduced |
| 20.6% non-adapting, 66.7% adapting, 12.7% accelerating | Not reproduced |
| Firing stable over 500 ms, diverse over 2000 ms | Not reproduced |
| f initial rises linearly with current | Reproduced (assumes a -20 mV spike threshold) |
| The accelerating example has an IFC peak at 10 pA | Reproduced |
| k-means finds three adapting subtypes | Partially reproduced |
| Accelerating cells form their own cluster | Not reproduced |
| Average IFC by subtype converges at 20 pA | Reproduced |
| Models: adaptation emerges late, TRPM4 gives acceleration | Not reproduced |
| Models: K+ current in the ISI larger by about 8 pA | Not reproduced |
| Mossy fiber SFC and S/N (five claims) | Blocked: data missing |
| EPSC amplitude, paired-pulse ratio, release probability | Blocked: data missing |
| TRPM4 currents and staining (five claims) | Blocked: data missing |
| IFC against Cav2.2 in 150 models | Blocked: models not deposited |
| Model SFC and S/N by release probability | Blocked: not runnable (no synapse model) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper does not say how spikes were detected. Many spikes in these files peak just below 0 mV,
so the attempt counts spikes at -20 mV and shows every result at 0 mV too. The attempt record, with
the reasons and the differences from the paper's method, is
[`attempts/masoli-2020-01.yaml`](../../attempts/masoli-2020-01.yaml).

Checks made on the data: the file inventory and protocols; that the in-memory ABF reader gives
the same samples as pyabf reading the file from disk; the step currents, timing and holding
potential against the Methods; that the voltage response starts at the command onset (step files)
and that the capacitive transient peaks at it (IV files); that every sweep of an IV file has the
same first step; the amplifier mode of every file (the EPSP files are current clamp); that no
recording is deposited twice; the units of every channel; the spike threshold, with raw traces of
the events only a -20 mV threshold counts and the step claims run without cell 22118; the passive
fit on synthetic transients; the identity of the live paper's example recordings with the
dataset's files, by md5; and the identity of the four models with the live paper's, through the
Model Catalog's records.

- `reproduce_masoli_2020.ipynb`: the analysis. It takes about 18 minutes: about 2 to 3 to stream
  the files and about 15 to simulate the models.
- `grc.py`: reading the ABF files in memory, the firing measures (f initial, f final, IFC), the
  passive fit, the k-means, and the model simulations. Other notebooks on this dataset can import
  it.
