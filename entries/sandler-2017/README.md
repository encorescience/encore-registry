# Sandler et al. (2017) from Dryad n410t

Tests the findings of [Sandler et al. (2017)](https://doi.org/10.1371/journal.pcbi.1005624) that can be tested on
[Dryad n410t](https://doi.org/10.5061/dryad.n410t) (version id 21633). The dataset holds the filters the authors estimated between
hippocampal CA3 and CA1 in control and THC sessions, and their global principal dynamic modes (gPDMs). The spike trains, the behaviour and the
labels of sessions and animals are not in it.

| Claim | Outcome |
|---|---|
| THC does not change the theta power of the feedforward filters | Reproduced |
| THC does not change the excitatory index of the feedforward filters | Reproduced |
| Shapes of the three feedforward gPDMs | Reproduced, on an assumption |
| Third feedback gPDM blocks theta, first promotes it | Reproduced, on an assumption |
| Average filter spectra have theta peaks | Partially reproduced, on an assumption (feedback only, 4 to 9 Hz) |
| THC lowers the theta power of the feedback filters by 20.8% | Partially reproduced, on an assumption (13.1%; the size depends on how the spectrum is computed) |
| THC raises the excitatory index of the feedback filters by 3.5% | Partially reproduced (0.41 points, P = 0.043) |
| Three gPDMs are sufficient | Blocked: methods underspecified |
| Example system of Figure 2 | Blocked: metadata insufficient |
| First and third feedforward gPDMs not related to behaviour | Blocked: data missing (their strengths do not differ between conditions) |
| The other 21 claims | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the
paper's method.

Checks made on the files: the MD5 of each file; the filter counts, which equal the paper's (2139 feedforward, 707 feedback); no empty, repeated
or non-finite filters; and the Laguerre functions, which agree with the stated alpha of 0.6 and show that six were used. The order of the columns was
checked too. Neighbouring feedforward filters are clearly more alike than chance, so they are not independent and their P values, which follow the
paper's test, are probably too small. For the feedback filters the excess is small, and their P values may be too small.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/sandler-2017-01.yaml`](../../attempts/sandler-2017-01.yaml).

- `reproduce_sandler_2017.ipynb`: the analysis. It takes less than a minute.
- `filters.py`: loading the files, filter spectra, the excitatory index, the tests and the modes. It reads the files where the registry's
  workflows place them, as Dryad needs a token (docs/archives/dryad.md).
