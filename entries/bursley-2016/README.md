# Bursley, Nestor, Tarr & Creswell (2016) from OpenNeuro ds000168

Tests the findings of [Bursley et al. (2016)](https://doi.org/10.1371/journal.pone.0127522) on
[OPENNEURO:ds000168](https://openneuro.org/datasets/ds000168/versions/1.0.0), snapshot 1.0.0: block
fMRI and accuracy scores of 35 subjects who learned the names of fictitious animals and were tested at
once or after a two-minute vocabulary task.

| Claim | Outcome |
|---|---|
| Recall is better after the distractor task (8.73 against 7.94 of 16) | Reproduced |
| Vocabulary accuracy does not differ between the two tasks | Reproduced |
| Vocabulary reaction time does not differ | Blocked: data missing |
| Encoding activates PrC, left MFG, left DLPFC and right precentral gyrus | Partially reproduced (assumption) |
| Peak t-values and cluster sizes of Table 1 | Not reproduced |
| Left DLPFC patterns discriminate the two vocabulary tasks | Not reproduced |
| PrC patterns discriminate them | Not reproduced |
| Left MFG discriminates them marginally | Not reproduced |
| Right precentral gyrus does not discriminate them | Reproduced |
| The hippocampi do not discriminate them | Reproduced (assumption) |
| Encoding in left DLPFC is classified as the distractor-condition task | Not reproduced (assumption, unstable) |
| Encoding in PrC is not | Reproduced (assumption) |
| No rise of that classification over the encoding period | Not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Two subjects, sub-07 and sub-11, have identical image files. The recording follows sub-07's task order and not sub-11's,
so sub-11's own images are missing and the image analyses use 34 recordings. The paper used SPM8 in MATLAB;
here its steps are re-implemented from its source, with ANTs for coregistration and normalization.

Three things to know before using the outcomes. The encoding map result (two of four clusters) depends on
counting any local maximum as a peak and on the normalization. The null results of the pattern analyses are
weak evidence of absence, as slow signal change probably leaves the classifier little power. The two results
on encoding activity depend on which mean is removed from the encoding volumes, which the paper does not say.
The one for left DLPFC is unstable: it also depends on whether the first 4 encoding volumes are dropped, and its
readings give all three outcomes.

Checks made that passed: block counts, order and timing against the paper; every recording fits its own
subject's task order better than the other one; the blocks and the images share a clock; the normalized
images overlap the template, shown for the three with the lowest correlation; the realignment finds a known displacement; the classifier separates
encoding from vocabulary blocks.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/bursley-2016-01.yaml`](../../attempts/bursley-2016-01.yaml).

- `reproduce_bursley_2016.ipynb`: the analysis. It takes about 20 minutes on 4 CPUs, nearly all of it
  the processing of the images, of which it streams 3.75 GB.
- `offline.py`: loading, labelling of the blocks, realignment, normalization, first and second level,
  and the pattern analyses. Other notebooks on this dataset can import it.
