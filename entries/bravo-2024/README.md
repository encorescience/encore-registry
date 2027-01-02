# Bravo, Glogowski, Stamatakis & Herfert (2024) from OpenNeuro ds006564

Tests the findings of [Bravo et al. (2024)](https://doi.org/10.1073/pnas.2320378121) on
[OpenNeuro ds006564](https://openneuro.org/datasets/ds006564/versions/1.0.1), snapshot 1.0.1. In it, 43 subjects
watched one film clip with consonant music, with dissonant music, in silence, and under a control instruction, during fMRI.

| Claim | Outcome |
|---|---|
| The dataset's subjects match those of the authors' figshare archive | Reproduced |
| The ratings table belongs to the dataset's subjects | Reproduced |
| Ratings differ between the conditions (MANOVA) | Reproduced |
| Mean ratings 3.05, 2.68 and 2.16 | Reproduced |
| Dissonant rated more negative than consonant | Reproduced |
| Dissonant rated more negative than visual alone | Reproduced |
| Consonant rated more positive than visual alone | Reproduced |
| Linear trend of the ratings | Reproduced |
| Dissonance > consonance in occipital gyri (Figure 1C) | Not reproduced |
| Dissonance > consonance in primary visual cortex (Figure 1C) | Not reproduced |
| No region responds more to consonance than to dissonance | Reproduced |
| Consonance > visual alone in auditory cortex (Figure 1A) | Reproduced |
| Dissonance > visual alone in auditory cortex (Figure 1B) | Reproduced |
| Dissonance > visual alone in visual cortex (Figure 1B) | Reproduced |
| Consonance > visual alone not in visual cortex | Reproduced |
| Dissonance > visual alone in attention and salience regions | Reproduced |
| Dissonance > visual alone in precentral gyrus and supplementary motor area | Reproduced |
| Attention and salience regions do not respond to consonance | Not reproduced |
| Intentions > appearance in parietal cortex (Figure 1D) | Reproduced |
| Control film with dissonant music, auditory cortex only (Table S6) | Reproduced |
| Control film with consonant music, auditory cortex (Table S6) | Reproduced |
| Control films, dissonant > consonant, no region | Reproduced |
| PPI, calcarine seed with right temporal cortex (Figure 2) | Not reproduced |
| PPI, occipital seed with right temporal cortex (Figure 2) | Not reproduced |
| PPI, both seeds with the middle occipital gyrus (Table 2B) | Not reproduced |
| PPI, both seeds with left temporal cortex (Table 2B) | Not reproduced |
| DCM, the feedback model wins (Table 2C) | Partially reproduced, under assumptions |
| DCM, dissonance modulates the feedback connection negatively | Not reproduced, under assumptions |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The dataset has no events, condition order or ratings. They come from the authors' figshare archive
(10.6084/m9.figshare.21345240.v1) and from the table that the dataset's README links to. The images are the
authors' preprocessed ones, so the attempt covers the statistics and not the preprocessing. SPM12 needs MATLAB, so its
statistics are written here in Python after its source code, and were not compared with its own output. The attempt record, with
the reasons and the differences from the paper's method, is
[`attempts/bravo-2024-01.yaml`](../../attempts/bravo-2024-01.yaml).

Checks made, and passed unless a finding says otherwise: grid, repetition time and number of volumes of the runs; the timing files of all
subjects of an order are identical; the images of the 38 subjects equal those in the figshare archive; no run is deposited twice; the
order in the ratings table equals the timing files; the range of the ratings; the clock of each run against the other
subjects and against the onsets; PPI and DCM code on simulated data.

- `reproduce_bravo_2024.ipynb`: the analysis. It takes about 25 minutes, half of it the stochastic DCM.
- `bravo.py`: loading the files, the first and second level, cluster inference, PPI and the figures.
- `dcm.py`: deterministic DCM and the random effects comparison of models.
- `sdcm.py`: stochastic DCM.
