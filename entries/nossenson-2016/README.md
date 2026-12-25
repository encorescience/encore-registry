# Nossenson, Magal & Messer (2016) from CRCNS bst-1

Tests the findings of [Nossenson, Magal & Messer
(2016)](https://doi.org/10.1016/j.neucom.2015.10.007) on [CRCNS
bst-1](https://doi.org/10.6080/K0HT2M77): 20 recordings of multi-unit activity from the brainstem
of anesthetized rats during bursts of white noise. The paper compares a detector built on a model
of the neural response with simple energy detectors.

| Claim | Outcome |
|---|---|
| 13 of 20 recordings have outliers | Not reproduced |
| Voltage histogram wider during the stimulus | Reproduced |
| Voltage histograms are Gaussian-like | Reproduced (assumption) |
| Mean response near zero, falling as 1/sqrt(n) | Reproduced |
| Variance peaks, then decays to a plateau | Reproduced |
| Variance undershoots after offset, then recovers | Partially reproduced |
| The fitted model matches the variance curve | Partially reproduced |
| Energy statistic: noise falls with memory | Reproduced (assumption) |
| Likelihood ratio has the flattest baseline | Reproduced |
| Shapes of the averaged statistics after onset | Reproduced |
| Likelihood ratio drops sharply at offset | Reproduced |
| Model detector: 90% detection at PFA below 5E-6 | Reproduced (assumption) |
| Energy detector Ts/8: 90% detection at PFA 0.007 | Reproduced |
| Ts/8 close to the model detector from PFA 0.01 | Partially reproduced (assumption) |
| Ts/2 lags and joins the others at PFA 0.2 | Reproduced |
| An outlier saturates the model detector | Reproduced |
| With outliers, energy detectors win at low PFA | Reproduced |
| Energy detector less affected by outliers | Reproduced (assumption) |
| After removal, model detector better at every PFA | Not reproduced (assumption) |
| At PFA 1.178E-4: 95.5% against 18.27% | Not reproduced (assumption) |
| Setting outliers to zero restores the ROC curves | Not reproduced (assumption) |
| Model detector better in 19 of 20 recordings | Not reproduced (assumption) |
| The gap is large only at very low PFA | Not reproduced (assumption) |
| Recording 1: curves cross at PFA 0.5 | Partially reproduced |
| Recording 1: lower performance of both detectors | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

(assumption) marks an outcome that rests on a choice the paper leaves open, or on one where the
paper and the authors' code differ. Two matter most.

- **The Kalman gains of the model based detector.** The analysis uses the gains of the paper's
  covariance model, for every claim. The authors' code, distributed with the data, drops one term of
  that model. With the code's gains, file 15 would not reach 90% detection at the paper's false alarm
  probability, while two other claims would be reproduced: 95.5% against 18.27% in file 5, and Ts/8
  close to the model detector. In file 5 the model detector would also be better up to PFA 0.015 at the
  one fit tried. The gap at very low PFA would be reproduced too, if files 10 to 12, left out of
  that variant, agree with the rest.
- **The fit of the model.** The paper asks for the maximum of a likelihood that has many local maxima.
  Each fit is the best of twelve searches and is not shown to be the highest. In file 5 the claim that
  the model detector is better at every PFA holds at that fit and fails at the highest likelihood
  found, so it is not reproduced.

The notebook shows both. The record, with the reasons and every difference from the paper, is
[`attempts/nossenson-2016-01.yaml`](../../attempts/nossenson-2016-01.yaml).

Checks made on the data, and what they showed:

- In files 1 to 9 the stimulus times are in channel 9, titled `CS`, not in channel 2 as
  documented. In files 1 to 6 channel 2 is an electrode channel.
- Files 7 to 12 hold one electrode channel and files 13 and 14 hold three, where the documentation
  gives four.
- Sampling rates run from 10 to 41.7 kHz; the paper says 15 kHz.
- The headers give the unit as volt with scale 1, but the values are 16 bit integers. The scale is
  only in the authors' code. Files 15 to 19 are about five times larger in amplitude, and nothing
  says whether their gain was the same.
- Nothing links the recordings to the paper's eight rats.
- File 20 is listed as a tetrode recording but has eight electrode channels. Its onset intervals
  vary between 2.45, 3.08 and 6.45 s; the table gives only their mean.
- The spectra fit the paper's account of which recordings were already filtered: files 1 to 19 have at
  most 5% of their power above 3500 Hz, file 20 has 28%.
- Checks that passed: every MD5 matches the archive's list, no trace is deposited twice, stimulus
  counts agree with supplement Table 1, and the voltage responds within 2 to 15 ms of the listed
  onsets in every file.

Files:

- `reproduce_nossenson_2016.ipynb`: the analysis. It takes about 50 minutes on four cores, nearly all of it in
  the fits and the model based detector. The arithmetic is pinned (`mua.PINNED`), because the end
  point of a fit can turn on rounding, which differs between processors.
- `mua.py`: loading, preprocessing, the model fit, both detectors and the ROC curves, with the source
  of each choice. Other notebooks on this dataset can import it.
