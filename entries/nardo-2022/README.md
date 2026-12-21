# Di Nardo, Morbidoni, Fioretti & Strazza (2022) from PhysioNet semg

Tests the findings of [Di Nardo et al. (2022)](https://doi.org/10.3390/s22134886) on
[PhysioNet semg 1.0.1](https://physionet.org/content/semg/1.0.1/), the walking sEMG and footswitch
recordings the paper used, and repeats the paper's simulation study on signals generated as its Methods
describe.

| Claim | Outcome |
|---|---|
| Simulation: every co-contraction detected, no false ones | Not reproduced |
| Simulation: larger error at 5 dB than at 10, 15 and 20 dB | Reproduced |
| Simulation: error falls as SNR rises | Reproduced |
| Simulation: no change in error above 5 dB | Not reproduced |
| Simulation: mean and median time delay within 5 ms | Partially reproduced |
| Simulation: Table 1 time delays | Not reproduced |
| Denoising raises the SNR of every signal | Reproduced |
| Table 2 SNR summary | Not reproduced |
| Table 2 SNR per subject | Not reproduced |
| 16,315 strides, at least 100 co-contractions per subject | Not reproduced |
| CWT and DT find the same number of co-contractions | Not reproduced |
| CWT and DT early-stance onset and offset agree over the population | Not reproduced |
| CWT and DT agree in every subject | Not reproduced |
| Co-contraction in early stance and late swing | Reproduced |
| Maximum frequency higher in swing | Partially reproduced |
| Minimum frequency more variable in stance | Not reproduced |

For the last claim, 1 of 48 combinations of readings meets the criterion as written, by a difference that
resampling the subjects shows to be a tie, and every other combination goes the other way; it is recorded as not
reproduced after a third verification round, a departure from the letter of the criterion.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper links no code, and most settings of its detectors are not stated, so most outcomes rest on
assumptions that the notebook states and varies. The attempt record, with the reasons and the differences
from the paper's method, is [`attempts/nardo-2022-01.yaml`](../../attempts/nardo-2022-01.yaml).

Checks made on the data, shown in the notebook: the file list and checksums against `SHA256SUMS.txt`, and
the differences from version 1.0.0; the sampling rate and channels of every header; which channel holds a
footswitch, a goniometer or sEMG, from the values; the eight-level footswitch code and its reduction to
gait phases; and the clock shared by each footswitch and its leg's TA and GL. Problems found: S13 and S28 are
one recording deposited twice; S21's left-leg labels are shifted by one channel; `RECORDS` lists S1, which
1.0.1 renamed S01; 1.0.1 labels the units of S01 and S21 as mV; and the recordings hold fewer strides than
the paper reports.

- `reproduce_nardo_2022.ipynb`: the analysis. It takes about five minutes, about half of it reading and processing
  the records. The files are read from PhysioNet's public bucket `physionet-open` on S3, where
  `physionet.org/files/semg/1.0.1/` redirects.
- `cocontraction.py`: loading the records with the channels taken from the values, footswitch phases and
  strides, band-pass and wavelet denoising, the db4 CWT and coscalogram intervals, the double-threshold
  detector, SNR, and the simulation. Other notebooks on this dataset can import it.
