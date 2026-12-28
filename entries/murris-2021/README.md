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
| fMRI: six regions with an increased categorical response | Reproduced on the authors' map, on an assumption |
| fMRI: three regions with a decreased one | Reproduced on the authors' map |
| fMRI: the changes are consistent across monkeys | Reproduced on the authors' map, on an assumption |
| Positions along the right temporal lobe | Blocked: data missing |
| Positions along the left temporal lobe | Blocked: data missing |
| No patch changed its categorical response | Reproduced |
| No difference between patch networks | Reproduced |
| Visual response grew more in the paired and object networks | Reproduced |
| Visual response grew more in the right hemisphere | Reproduced |
| More right than left patches affected | Partially reproduced, depends on the seed |
| No difference in temporal SNR between hemispheres | Not reproduced, on assumptions about the measure |
| Other locations than in the 2019 study with gratings | Reproduced on the authors' maps, on an assumption |
| Pixel classifier near perfect at 5% SNR | Reproduced |
| AlexNet layer 1 classifier near perfect at 5% SNR | Reproduced |
| Monkeys below the classifiers | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

The whole-brain claims are tested on the t and p maps the authors deposited. The models their criteria
name were not run, because the betas per run and voxel are not in the dataset. The peaks of Table 1, at
which Figures 4A and S6A are judged, are extremes of the same maps. Figure 6 is judged on the deposited masks.

Two outcomes on single patches (Table S4) depend on the type of bootstrap. The criteria name a parametric
one. With resampled rows, as `lm.boot` in the authors' scripts does, and the claims' own seeds, "More right
than left patches affected" would be reproduced and "No patch changed its categorical response" would not.

Temporal SNR is not defined in the paper. Every measure of it tried here, on all 203 raw runs, finds a
difference between the hemispheres in at least two of the four tests, with or without slow drift. Under four
other seeds of the registration it is at least one. None is the measure of the paper's Table S6, whose level lies between
those found here. For the whole brain in raw images the differences have the signs of Table S6, and the
disagreement is mainly in the p values.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/murris-2021-01.yaml`](../../attempts/murris-2021-01.yaml).

Checks made of the data against its description: cue durations, numbers of runs, sessions, bins
and patches, the range of d-prime, the pairing of each round against the labels of the VTA-EM
trials, and the categorical betas against the visual ones. Files were compared by checksum to find
copies. The problems found are listed in the summary of the first notebook.

Running times are those on the 4-CPU GitHub Actions runner of this attempt, where they differed between
runs by up to a factor of two.

- `reproduce_murris_2021.ipynb`: behavior, maps and patch responses. About 12 minutes.
- `classify_pixels.ipynb`: the pixel classifiers of Figure S5. About 19 minutes.
- `classify_alexnet.ipynb`: the AlexNet classifiers, and the monkeys beside all classifiers. About
  60 minutes, nearly all of it computing kernels.
- `classify_alexnet_seeds.ipynb`: the main reading of the AlexNet classifiers under five seeds. About 18 minutes.
- `tsnr.ipynb`: temporal SNR of the two hemispheres, from the raw fMRI runs. About 40 minutes, much of
  it reading 34 GB.
- `murris.py`: loading of every table and map, the mixed models with their bootstrap, and the
  tests. Other notebooks on this dataset can import it.
- `classifiers.py`: the base images rebuilt from the deposited samples, the noisy images,
  AlexNet's first layer and the support vector machines.
- `epi.py`: tSNR maps of the raw runs and their registration to D99 space.
