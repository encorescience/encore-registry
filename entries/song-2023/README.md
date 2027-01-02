# Song et al. (2023) from OpenNeuro ds004562

Tests the findings of [Song et al. (2023)](https://doi.org/10.3389/fnhum.2023.1221944) on
[OpenNeuro ds004562](https://openneuro.org/datasets/ds004562/versions/1.0.4), snapshot 1.0.4: fMRI of 22 people who
erased dots with a cursor that was rotated by +90 or -90 degrees or mirrored.

| Claim | Outcome |
|---|---|
| Erasing speed 1.7 dots/s in rotation and 2.4 in mirror contexts | Reproduced |
| Slightly faster on day 2 than on day 1 | Reproduced |
| The two rotation contexts do not differ in speed | Reproduced |
| Mirror is faster than either rotation on both days | Reproduced |
| Speed above zero in every context | Reproduced |
| Cursor trajectories follow the required direction | Reproduced |
| Nine regions active during erasing | Reproduced (assumption) |
| Same regions active in the three contexts | Reproduced (assumption) |
| Preparation activates eight regions, largely those of erasing | Reproduced (assumption) |
| Less DLPFC, basal ganglia and cerebellum, more occipital pole, in preparation | Reproduced |
| Visual direction decoded from the occipital area | Reproduced |
| Movement direction decoded from nine regions | Reproduced (assumption) |
| The two rotation contexts are told apart in eleven regions | Reproduced (assumption) |
| No whole-brain result for rotation against mirror in erasing | Reproduced |
| Preparation tells rotation from mirror in the occipital pole | Reproduced |
| With FDR the cerebellum also tells them apart in preparation | Reproduced |
| Preparation does not tell the two rotations apart | Reproduced |
| Occipital pole region tells rotation from mirror in erasing | Reproduced |
| Cerebellar region tells rotation from mirror in erasing | Partially reproduced (assumption) |
| Faster rotation goes with lower -90 against +90 accuracy, nine regions | Reproduced |
| Faster mirror goes with lower rotation against mirror accuracy, thirteen regions | Reproduced (assumption) |
| No positive correlation in either analysis | Reproduced |
| SFG, IFG, TP and MTG correlate for the rotations only | Not reproduced (assumption) |
| SPL and precuneus tell the rotations apart but do not correlate | Not reproduced (assumption) |
| Most regions that tell the rotations apart also correlate | Reproduced (assumption) |
| Four-direction accuracy does not rise with rotation speed | Reproduced |
| BOLD does not fall with rotation speed | Reproduced |
| Neither four-direction accuracy nor BOLD explains the mirror correlation | Reproduced |
| Context regions largely overlap the visual and movement regions | Not reproduced (assumption) |
| Movement direction is decoded in the activated regions | Reproduced (assumption) |

Outcomes marked (assumption) rest on a choice the paper leaves open, mostly which atlas was used and when a region was
called significant. The notebook shows the other readings.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The correlations of Figure 10 use accuracies whose training and test data come from the same blocks. The notebook also
runs them with held-out blocks, where most of the effect is gone (those maps are also noisier, so this does not show that the correlation is
absent), and shows with simulated data that signals of single blocks alone raise
such accuracies (section "Figure 10 uses maps without held-out blocks").

Other limits: the absence of a result for rotation against mirror is near the threshold, though it holds under every variant run that keeps the
performance difference in the model. The cerebellar voxels of the preparation map look like the edge of the occipital cluster. Several maps are so large that they touch nearly every region
of the atlas, so a listed region is easily found.

No outcome changes under the code's rule for outlier trials, which differs from that of the Methods. The arithmetic is fixed to one instruction
set, because voxel counts differed slightly between two types of processor.

Checks of the data against their description: counts of subjects, blocks, trials and volumes, the direction sequence,
the range of trial durations, the match of the raw files to the events tables, the start positions and range of the cursor,
the slice spacing, images stored twice (none), the clock shared by events and images, the motion correction, and the registration of each subject. The attempt record, with the
reasons and the differences from the paper's method, is
[`attempts/song-2023-01.yaml`](../../attempts/song-2023-01.yaml).

- `reproduce_song_2023.ipynb`: the analysis. It takes 50 to 60 minutes on four processors, a third of it
  from the raw images to each subject's maps and the rest for the permutation tests.
- `song.py`: loading, preprocessing, first-level models, searchlight decoding, normalisation, permutation tests with
  TFCE, and the regions. Other notebooks on this dataset can import it.
