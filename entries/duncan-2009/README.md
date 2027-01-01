# Duncan, Pattamadilok, Knierim & Devlin (2009) from OPENNEURO:ds000107

Tests the findings of [Duncan et al. (2009)](https://doi.org/10.1016/j.neuroimage.2009.03.014) on
[OPENNEURO:ds000107](https://openneuro.org/datasets/ds000107/versions/00001), snapshot 00001: two runs of a
one-back localiser with words, consonant strings, objects and scrambled objects, in 49 subjects.

| Claim | Outcome |
|---|---|
| behav-accuracy | Reproduced |
| behav-dprime-category | Reproduced (assumption) |
| behav-dprime-no-run-effect | Reproduced (assumption) |
| behav-rt-category | Reproduced |
| behav-rt-no-run-effect | Reproduced (assumption) |
| group-words-ventral-peak | Reproduced |
| group-objects-ventral-peak | Partially reproduced |
| group-ventral-objects-words-equal | Reproduced (assumption) |
| group-objects-lateral-peak | Partially reproduced |
| group-words-lateral-peak | Partially reproduced |
| group-lateral-objects-over-words | Partially reproduced |
| words-over-consonants-group-only | Reproduced (assumption) |
| inter-words-all-have-peak | Reproduced |
| inter-words-rostrocaudal-spread | Partially reproduced (assumption) |
| inter-words-peak-anatomy | Blocked, not runnable |
| inter-words-distance-to-group | Reproduced |
| inter-objects-all-have-peak | Reproduced |
| inter-objects-peak-anatomy | Partially reproduced (assumption) |
| inter-objects-distance-to-group | Partially reproduced (assumption) |
| intra-peak-distance | Not reproduced (assumption) |
| intra-peaks-same-place | Partially reproduced (assumption) |
| intra-peaks-far-apart | Partially reproduced (assumption) |
| fig3a-overlap-lowest-threshold | Partially reproduced |
| fig3a-overlap-falls-with-threshold | Reproduced (assumption) |
| fig3a-overlap-highest-thresholds | Reproduced (assumption) |
| froi-missing-at-highest-threshold | Partially reproduced |
| fig4-fewer-and-separate-voxels | Reproduced |
| fig3b-contiguous-lowest-threshold | Reproduced |
| fig3b-contiguous-highest-threshold | Reproduced (assumption) |
| fig3b-similar-to-fig3a | Partially reproduced |
| active-voxels-threshold-effect | Reproduced |
| active-voxels-no-run-effect | Reproduced (assumption) |

"Assumption" marks an outcome that rests on a detail the paper leaves open. A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Checks made on the data: trial and target counts, block timing, the events' clock against the images, each
run against the other run's events, left and right, duplicate recordings, file checksums, alignment of the two
runs (with images of four subjects), the image headers for acquisition times, and the first level on simulated noise. The imaging claims are
also shown with the first level Z corrected for its spread on noise, with a wider ventral outline, over every choice of 45 of the 49 subjects (approximate
for the group maps), and the effect of choosing between the two passes in one subject's events files is shown. The problems found are in the attempt record,
[`attempts/duncan-2009-01.yaml`](../../attempts/duncan-2009-01.yaml), with the reasons and the differences from the
paper's method. Anyone who uses this dataset should know that the `trial_type` labels are wrong for three of the four conditions.

- `reproduce_duncan_2009.ipynb`: the analysis. It takes 30 to 45 minutes on four cores, most of it the
  preprocessing of 98 runs. Its last cell prints the peak memory: about 6 GB in the main process, and 4 GB in the largest of four workers.
- `localiser.py`: reading the snapshot, the preprocessing and statistics that replace FSL 4.0, the masks, the
  overlap measures, and the claims' criteria as code.
