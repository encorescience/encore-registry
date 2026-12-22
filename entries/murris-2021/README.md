# Murris, Arsenault, Raman, Vogels & Vanduffel (2021) from EBRAINS 2WE9-RYF

Tests the findings of [Murris et al. (2021)](https://doi.org/10.1016/j.neuron.2021.02.013) on
[EBRAINS 2WE9-RYF](https://doi.org/10.25493/2WE9-RYF), version v1, which holds the behavior and
fMRI of two macaques before and after face or body cues were paired with electrical stimulation of
the ventral tegmental area (VTA-EM).

| Claim | Outcome |
|---|---|
| SNR at the parathreshold level, faces and bodies, each monkey | Reproduced |
| Cues at the 70% threshold SNR impaired M1's color task | Blocked: data missing |
| High SNR cues reduced color discrimination | Reproduced |
| Cue duration affected color discrimination | Reproduced |
| Parathreshold cues did not affect it | Reproduced |
| Interference tests: effect of cue duration | Reproduced |
| Interference tests: no effect of cues | Reproduced |
| Interference tests: no effect of visual field | Reproduced |
| Association sessions: no difference with and without VTA-EM | Reproduced |
| Association sessions: no effect of hemifield | Reproduced |
| Larger d-prime gain for the paired category at the highest SNR | Reproduced |
| The same in each monkey and in four of five rounds | Reproduced |
| General d-prime gain at SNR 2 to 4 | Reproduced |
| No selective d-prime gain at SNR 1 and 2 | Reproduced |
| Trend for a larger gain in the left field at SNR 3 | Reproduced |
| Selective gain in each field at the highest SNR | Reproduced |
| Selective gain at SNR 2 in the right field, from M2 | Reproduced, depends on the seed |
| Higher sensitivity in the left field | Reproduced |
| Selective reaction time change at SNR 1 and 2 | Reproduced |
| The same at SNR 2 in each monkey | Reproduced |
| Bias toward the paired field at SNR 0 to 2 | Reproduced |
| The bias at SNR 0 in each monkey | Reproduced |
| fMRI: six regions with an increased categorical response | Reproduced, on an assumption |
| fMRI: three regions with a decreased one | Reproduced |
| fMRI: the changes are consistent across monkeys | Reproduced, on an assumption |
| Positions along the right temporal lobe | Blocked: not runnable |
| Positions along the left temporal lobe | Blocked: not runnable |
| No patch changed its categorical response | Reproduced |
| No difference between patch networks | Reproduced |
| Visual response grew more in the paired and object networks | Reproduced |
| Visual response grew more in the right hemisphere | Reproduced |
| More right than left patches affected | Partially reproduced, depends on the seed |
| No difference in temporal SNR between hemispheres | Blocked: methods underspecified |
| Other locations than in the 2019 study with gratings | Reproduced, on an assumption |
| Pixel classifier near perfect at 5% SNR | Not reproduced, on an assumption |
| AlexNet layer 1 classifier near perfect at 5% SNR | Reproduced, on an assumption |
| Monkeys below the classifiers | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

The whole-brain claims are tested on the t and p maps the authors deposited. Their models were not
refitted, because the betas per run and voxel are not in the dataset. For the pixel classifier the
outcome depends on whether the face images keep their size (88.7% and 92.9% correct at 5% SNR) or
are enlarged to fill the image (99.8% and 99.9%), which the paper does not say. The attempt
record, with the reasons and the differences from the paper's method, is
[`attempts/murris-2021-01.yaml`](../../attempts/murris-2021-01.yaml).

Checks made of the data against its description: cue durations, numbers of runs, sessions, bins
and patches, the range of d-prime, the pairing of each round against the labels of the VTA-EM
trials, and the categorical betas against the visual ones. Files were compared by checksum to find
copies. The problems found are listed in the summary of the first notebook.

- `reproduce_murris_2021.ipynb`: behavior, maps and patch responses. About nine minutes.
- `classify_pixels.ipynb`: the pixel classifiers of Figure S5. About 19 minutes.
- `classify_alexnet.ipynb`: the AlexNet classifiers, and the monkeys beside all classifiers. About
  41 minutes, nearly all of it computing kernels.
- `murris.py`: loading of every table and map, the mixed models with their bootstrap, and the
  tests. Other notebooks on this dataset can import it.
- `classifiers.py`: the base images rebuilt from the deposited samples, the noisy images,
  AlexNet's first layer and the support vector machines.
