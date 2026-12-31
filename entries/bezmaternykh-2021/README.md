# Bezmaternykh et al. (2021) from OpenNeuro ds002748 and ds003007

Tests the findings of [Bezmaternykh et al. (2021)](https://doi.org/10.1155/2021/8846097) on
[ds002748](https://openneuro.org/datasets/ds002748/versions/1.0.5) (resting state fMRI of 51 patients
with mild or moderate depression and 21 healthy controls) and
[ds003007](https://openneuro.org/datasets/ds003007/versions/1.0.1) (29 of the patients scanned twice,
untreated or before and after psychotherapy or neurofeedback). The images are preprocessed, split into
20 and 17 group independent components, matched to the paper's networks, and the correlations between
their time courses are compared between groups and sessions and with depression scores.

Of 47 claims, 5 are reproduced, 5 partially reproduced and 37 not reproduced. "On an assumption" marks
an outcome that differs between readings of a detail the paper leaves open, or that would without the rule
on recovered components given below.

| Claim | Outcome |
|---|---|
| `s1-components` | Reproduced, on an assumption |
| `s1-seven-pairs-five-after-motion` | Not reproduced |
| `s1-dmn-lfr-ic1-ic9` | Not reproduced, on an assumption |
| `s1-within-dmn-ic1-ic16` | Not reproduced, on an assumption |
| `s1-dmn-lfr-ic9-ic16` | Not reproduced |
| `s1-dmn-ecn-ic11-ic13` | Not reproduced, on an assumption |
| `s1-visual-audial-ic5-ic8` | Not reproduced |
| `s1-rfr-cerebellum-ic2-ic20` | Not reproduced |
| `s1-dmn-language-ic11-ic17` | Not reproduced, on an assumption |
| `s1-visual-language-ic5-ic17` | Partially reproduced, on an assumption |
| `s1-dmn-lfr-most-discriminating` | Not reproduced |
| `s1-zsrds-dmn-lfr-combined` | Partially reproduced, on an assumption |
| `s1-no-correlation-within-groups` | Reproduced, on an assumption |
| `s2-components` | Partially reproduced |
| `s2-nt-ic3-ic17` | Not reproduced |
| `s2-nt-ic7-ic11` | Not reproduced |
| `s2-nt-ic7-ic17` | Not reproduced |
| `s2-nt-ic10-ic12` | Not reproduced, on an assumption |
| `s2-nt-ic10-ic14` | Not reproduced |
| `s2-tr-ic1-ic3` | Reproduced, on an assumption |
| `s2-tr-ic5-ic13` | Not reproduced, on an assumption |
| `s2-tr-ic11-ic16` | Not reproduced |
| `s2-tr-ic14-ic16` | Not reproduced |
| `s2-tr-ic15-ic17` | Not reproduced |
| `s2-cbt-ic1-ic3` | Partially reproduced, on an assumption |
| `s2-cbt-ic5-ic11` | Not reproduced |
| `s2-cbt-ic5-ic13` | Not reproduced, on an assumption |
| `s2-cbt-ic14-ic16` | Not reproduced |
| `s2-cbt-ic15-ic17` | Not reproduced |
| `s2-nfb-ic1-ic3` | Not reproduced |
| `s2-nfb-ic11-ic16` | Not reproduced |
| `s2-nfb-ic13-ic14` | Not reproduced |
| `s2-decrease-untreated-increase-treated` | Partially reproduced, on an assumption |
| `s2-nt-change-correlations` | Not reproduced, on an assumption |
| `s2-nt-baseline-correlations` | Not reproduced, on an assumption |
| `s2-cbt-baseline-correlation` | Not reproduced, on an assumption |
| `s2-cbt-no-change-correlations` | Not reproduced, on an assumption |
| `s2-nfb-change-correlations` | Not reproduced, on an assumption |
| `s2-nfb-baseline-correlations` | Not reproduced, on an assumption |
| `s2-nfb-smn-unrelated-to-outcome` | Not reproduced, on an assumption |
| `s2-tr-change-correlations` | Not reproduced, on an assumption |
| `s2-tr-baseline-correlations` | Not reproduced, on an assumption |
| `s2-dmn-ecn-unrelated-to-outcome` | Not reproduced, on an assumption |
| `s2-untreated-mostly-improve` | Reproduced |
| `s2-symptoms-improve-both-conditions` | Reproduced |
| `two-pairs-shared-between-studies` | Not reproduced |
| `no-result-survives-correction` | Not reproduced, on an assumption |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The paper used SPM12, GIFT and the FNC toolbox, which need MATLAB; their steps are re-implemented
here. An independent component analysis depends on its input. Through the anatomical
image, the route of the main reading, three of the paper's 13 components of study 2 (IC12, IC14, IC17) were
not recovered, and one more of study 2 (IC3) and two of the 11 of study 1 (IC11, IC16) have only poor
counterparts. By the direct route IC12 was not recovered either, and IC14 and IC17 have weak counterparts. "Not reproduced" for a claim on a component that was not
recovered means that the component is missing here. It is not evidence against the paper's effect, and a
significant result on such a component is not counted as support either.

Three outcomes (`s1-dmn-ecn-ic11-ic13`, `s2-tr-ic5-ic13`, `s2-cbt-ic5-ic13`) are not reproduced when images
are normalised through the anatomical image, as assumed, and are reproduced when they are normalised
directly, provided the time courses are detrended and, for the first, anatomy is used in the matching.
`s1-visual-language-ic5-ic17` and `s2-nfb-baseline-correlations` change with the route too. The notebook
ends with a table of what each outcome rests on.

Checks made on the data: the counts of patients, controls and sessions, the values of the paper's
Table 1, the acquisition settings and slice times, head motion, how well every image is aligned to the
template, and recordings deposited more than once within and between the two datasets. The problems
found are in the attempt record,
[`attempts/bezmaternykh-2021-01.yaml`](../../attempts/bezmaternykh-2021-01.yaml), with the reasons for
each outcome and the differences from the paper's method.

- `reproduce_bezmaternykh_2021.ipynb`: the analysis. It takes about an hour with four processes, most
  of it reading and aligning the images.
- `rsn.py`: reading the snapshots, preprocessing, group independent component analysis with ICASSO,
  matching of components, lagged correlations and the tests. Its docstring says where each parameter
  comes from.
