# Sollai et al. (2017) from PhysioNet unicaprop

Tests the findings of [Sollai et al. (2017)](https://doi.org/10.1038/srep40353) that can be tested
on [PHYSIONET:unicaprop](https://physionet.org/content/unicaprop/1.0.0/) version 1.0.0, which holds
one filtered ElectroTastegram (ETG) recording of the response to PROP for each of 39 subjects, with
gender and PROP taster category. The TAS2R38 genotypes, papilla densities, bitterness ratings and
control recordings the paper used are not in it.

| Claim | Outcome |
|---|---|
| 13 non-tasters, 15 medium tasters, 15 super-tasters | Blocked: the dataset is a class-balanced subset of 39 |
| PROP evokes negative monophasic potentials | Reproduced |
| Amplitude ranges from 5.8 mV (non-taster) to 138.3 mV (super-taster) | Not reproduced |
| Maximum derivative of 130, 56 and 21 mV/s in representative subjects | Not reproduced |
| Amplitude differs with taster status, NT < MT < ST | Reproduced (resting on an assumption) |
| Maximum derivative differs with taster status | Not reproduced |
| Amplitude time courses of the taster groups are parallel | Not reproduced |
| Rate time course depends on taster status | Partially reproduced |
| Rate at 2.5 s about twice as high in super-tasters as in non-tasters (and PAV/PAV against AVI/AVI) | Partially reproduced (genotype half not testable) |
| Claims on genotype, papillae, bitterness ratings and controls (19 claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/sollai-2017-01.yaml`](../../attempts/sollai-2017-01.yaml).

Checks made on the data (in the notebook's data check): every file against the version's
SHA256SUMS.txt; record count, length, sampling rate and units against the project page; taster
categories and genders against the page; that the signals are low-pass filtered at 6 Hz, as the
page says; that no record is a copy of another; and when the deflection starts against the page's
"about 6 seconds" before PROP application. There is one signal per record and no annotation, so no
two streams could be compared for their clock.

- `reproduce_sollai_2017.ipynb`: the analysis. It takes two to three minutes, 30 to 50 s of it
  reading the files.
- `etg.py`: loading the records with their checksums, the onset of the deflection, the
  two-exponential fit and its maximum derivative, the amplitude and rate measures, and the
  one-way and repeated measures ANOVAs with Newman-Keuls and Duncan's tests. Other notebooks on
  this dataset can import it.
