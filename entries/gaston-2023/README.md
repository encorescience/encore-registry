# Gaston, Brodbeck, Phillips & Lau (2023) from ds004276

Tests the findings of [Gaston et al. (2023)](https://doi.org/10.1162/nol_a_00084) on
[OPENNEURO:ds004276](https://openneuro.org/datasets/ds004276/versions/1.1.0), MEG recordings of 18
participants who listened to 1,000 isolated words. The comparison with continuous speech uses the
audiobook recordings of Brodbeck et al. (2022), read from
[OPENNEURO:ds007870](https://openneuro.org/datasets/ds007870/versions/1.3.4).

| Claim | Outcome |
|---|---|
| Probe accuracy of all 24 participants | Blocked: data missing |
| Probe accuracy of the included participants (at least 69%, mean 83%) | Reproduced |
| Variance explained by the full model (2.9%, r = 0.25) | Partially reproduced |
| The first phoneme needs no predictors of its own | Reproduced |
| Phoneme surprisal improves the model in single words | Reproduced |
| The surprisal effect lies in the superior temporal gyrus | Reproduced |
| Cohort entropy does not improve the model in single words | Reproduced |
| Surprisal explains more than entropy in single words | Reproduced |
| The outcomes do not depend on the exclusions | Blocked: data missing |
| Correlation of surprisal and entropy, single words (0.39) | Reproduced |
| Correlation of surprisal and entropy, continuous speech (0.41) | Not reproduced |
| Effect size of surprisal, single words (d = 1.62) | Reproduced |
| Effect size of entropy, single words | Partially reproduced |
| No difference between hemispheres, single words | Reproduced |
| No difference between hemispheres, continuous speech | Reproduced |
| Ratio of entropy to surprisal, single words | Not reproduced |
| Surprisal in monosyllabic and in longer words | Partially reproduced |
| Surprisal improves the model in continuous speech | Reproduced |
| Entropy improves the model in continuous speech | Reproduced |
| Surprisal and entropy explain equally much in continuous speech | Not reproduced |
| Effect sizes in continuous speech | Reproduced |
| The ratio is higher in continuous speech, all data | Not reproduced |
| Effect sizes in continuous speech, matched amount of data | Partially reproduced |
| The ratio is higher in continuous speech, matched amount of data | Reproduced |
| Two peaks in the response to surprisal | Reproduced |
| Both peaks lie in the superior temporal gyrus | Not reproduced |
| Current directions of the two peaks | Reproduced |
| The early peak is not significant in the right hemisphere | Reproduced |
| No difference between hemispheres in the response | Not reproduced |
| The current matches a dipole in auditory cortex | Partially reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and
the differences from the paper's method.

Checks made: the recordings of all participants were compared with each other for copies; predictors
moved by 60 s explain almost nothing; the fast boosting was compared with a plain transcription of
Eelbrain's algorithm, on simulated and recorded data; the map test was run on data without an effect;
the timing of the audiobook against the responses was checked in every listener; tests that draw random numbers were repeated under five seeds; the details the
paper leaves open were run in each reading. The attempt record, with the reasons and the differences
from the paper's method, is [`attempts/gaston-2023-01.yaml`](../../attempts/gaston-2023-01.yaml).

The paper fits its models on the l1 error at every source. For computing time the maps and the deciding
values here use the squared error, and the l1 error is used beside it at a coarser grid of sources, in
the region of interest and for the response to surprisal. The maps were not run on the l1 error. Five
outcomes in the region of interest depend on which error decides: the effect size of surprisal and the
ratio in single words, the effect sizes in continuous speech with all data and with the matched amount
of data, and the ratio with the matched amount of data. The mean ratio of entropy to surprisal is unstable, because participants with a small surprisal
value dominate it.

- `region_of_interest.ipynb`: effect sizes, hemispheres and ratios in the region of interest, for the
  single words and the audiobook. It took 73 minutes.
- `single_words.ipynb`: behaviour, maps and response functions for the single words. It took 66 minutes.
- `single_words_variants.ipynb`: short and long words, and the region of interest without ICA and with
  another edge detector. It took 42 minutes.
- `continuous_speech.ipynb`: the predictors, timing and maps of the audiobook. It took 45 minutes.
- `arithmetic.py`: fixes the instruction set and the number of threads, so that runs on
  different x86 processors with AVX2 should give the same numbers. On an AMD EPYC 9V74, which has AVX-512,
  the OpenBLAS setting ends in a segmentation fault during signal space separation, so the notebooks do not
  run there as they are. Without that setting they run, with slightly different numbers.
- `meg.py`: reads KIT recordings in FIF from OpenNeuro as a stream, cleans them (temporal signal space
  separation, filter, ICA) and builds the source space and inverse operator on the FreeSurfer average
  brain.
- `stimuli.py`: word alignments, cohort surprisal and entropy, auditory spectrograms and onsets.
- `trf.py`: boosting with cross-validation as in Eelbrain, with the l1 or the squared error, and
  cluster-free (TFCE) permutation tests on the cortical surface.
- `analysis.py`: the paper's models and region of interest measures, built on the other three.

The notebooks need about 8 GB of memory and four processor cores.
