# Perronnet et al. (2017) from OpenNeuro ds002336

Tests the findings of [Perronnet et al. (2017)](https://doi.org/10.3389/fnhum.2017.00193) on
[OPENNEURO:ds002336](https://openneuro.org/datasets/ds002336/versions/2.0.2), snapshot 2.0.2, which
holds the simultaneous EEG and fMRI of ten participants. They imagined moving their right hand
without neurofeedback (NF) and with EEG, fMRI and combined (bimodal) NF.

| Claim | Outcome |
|---|---|
| Clenching the hand activates M1, premotor cortex and cerebellum | Not reproduced (assumption) |
| Execution and imagery activate similar networks | Not reproduced (assumption) |
| All NF conditions activate premotor cortex and SMA on both sides | Not reproduced (assumption) |
| Conditions with fMRI feedback activate a right frontal and parietal network | Not reproduced (assumption) |
| fMRI-NF activates left insula and right visual cortex | Not reproduced (assumption) |
| Bimodal NF activates right M1, right MTG and left IPL | Not reproduced (assumption) |
| Activations are most widespread in bimodal NF | Not reproduced (assumption) |
| fMRI laterality is above zero in the first NF run | Reproduced |
| fMRI laterality is higher in the first NF run than in the third | Not reproduced |
| fMRI laterality does not differ between conditions | Reproduced |
| In EEG-NF right M1 is negative and left M1 near zero | Partially reproduced (assumption) |
| fMRI laterality is higher in the first NF run than before NF | Not reproduced (seed) |
| Motor fMRI activation depends on the condition | Not reproduced (assumption, seed) |
| Motor fMRI activation is higher in bimodal NF than in EEG-NF | Partially reproduced (assumption) |
| Motor fMRI activation is not higher in fMRI-NF than in EEG-NF | Reproduced (seed) |
| fMRI-NF and bimodal NF exceed imagery before NF (fMRI) | Not reproduced |
| Bimodal NF exceeds imagery after NF (fMRI) | Not reproduced (assumption) |
| The first two NF runs exceed imagery before NF (fMRI) | Not reproduced |
| Motor fMRI activation is above zero in every NF condition | Reproduced |
| EEG laterality is above zero in the second NF run | Not reproduced (assumption) |
| EEG laterality rises over the runs, not significantly | Reproduced |
| EEG laterality does not differ between conditions | Reproduced |
| Over the runs EEG laterality rises while fMRI laterality falls | Reproduced (assumption) |
| The post-hoc EEG measure is above zero in every NF condition | Reproduced (assumption) |
| The post-hoc EEG measure does not differ between conditions or runs | Reproduced (assumption) |
| EEG-NF exceeds imagery without NF (EEG) | Not reproduced (assumption) |
| fMRI-NF exceeds imagery without NF (EEG) | Not reproduced |
| Bimodal NF exceeds imagery before NF (EEG) | Not reproduced (assumption) |
| Each NF run exceeds imagery before NF (EEG) | Not reproduced (assumption) |
| The third NF run exceeds imagery after NF (EEG) | Not reproduced (assumption) |
| Without NF, fMRI activation is above zero and the EEG measure is not | Partially reproduced |
| Whether the bimodal run felt like two tasks | Blocked: data missing |
| Which signal was easier to control | Blocked: data missing |
| Attention to both dimensions of the feedback | Blocked: data missing |
| Whether the fMRI update was slow | Blocked: data missing |

"(assumption)" marks an outcome that another reading of a method detail the paper leaves open, or
another block timing, would change. "(seed)" marks one that is not the same under all five seeds of
the image registration, which has a random part. The seven group map claims rest on reading the paper's FWE
correction as a voxel-level one, which leaves every map empty, so they say little about the paper's
findings. At cluster level most of the regions the paper
names are active, and five of the seven would be reproduced and two partially reproduced. The outcomes
of the condition ANOVA and of bimodal NF against EEG-NF and against imagery after NF change with the
motor area or the smoothing, so they are unstable and not clear failures. The outcome of fMRI-NF and
bimodal NF against imagery before NF (fMRI) depends on one participant, xp102. Without xp102 it would be
partially reproduced under four of the five seeds and reproduced under the fifth.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made on the data: the files of each run, the run order on two clocks, the block timing
against the scanner triggers, the trigger and volume counts, the registration to the template, the stored motion parameters and BOLD scores against the images, and
the units, rate and blocks of the corrected EEG. The problems found, the reasons for each outcome
and the differences from the paper's method are in the attempt record,
[`attempts/perronnet-2017-01.yaml`](../../attempts/perronnet-2017-01.yaml).

- `reproduce_perronnet_2017.ipynb`: the analysis. It takes about 20 minutes once the packages are
  installed, most of it the fMRI pipeline, with four participants at once and about 3 GB of memory for each.
- `xp1.py`: loading the files from the snapshot, the fMRI pipeline, the group maps, and the
  laterality and post-hoc measures. Its comments say where each parameter comes from. Other notebooks
  on this dataset can import it.
