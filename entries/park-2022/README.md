# Park et al. (2022) from OpenNeuro ds004228

Tests the findings of [Park et al. (2022)](https://doi.org/10.1016/j.dcn.2022.101152) on
[OPENNEURO:ds004228](https://openneuro.org/datasets/ds004228/versions/1.0.1), snapshot 1.0.1: a 5-minute movie
fMRI run, a T1w image and questionnaire scores of 70 children, with observed parenting behavior for 30.

| Claim | Outcome |
|---|---|
| Sample of 70 children and sub-sample of 30 | Reproduced |
| Education, income and stressful life events | Reproduced |
| Positive and negative parenting composites | Reproduced |
| Interrater reliability of the parenting codes | Blocked: data missing |
| Parenting is unrelated to age, gender and race | Reproduced |
| More positive parenting goes with less negative parenting | Reproduced |
| Higher SES goes with more positive and less negative parenting | Reproduced |
| Stressful life events and parenting | Reproduced |
| Head motion and outlier volumes | Reproduced (rests on an assumption) |
| Outlier volumes, age and SES | Reproduced (rests on an assumption) |
| Events of the movie | Not reproduced |
| Average response to positive affect events | Reproduced (rests on an assumption) |
| Average response to negative affect events | Reproduced (rests on an assumption) |
| Average response to parent-child interaction events | Reproduced (rests on an assumption) |
| No whole-brain effects of age, gender or stressful life events | Reproduced (rests on an assumption) |
| SES and medial orbitofrontal cortex | Not reproduced |
| No other whole-brain effects of SES | Reproduced (rests on an assumption) |
| Negative parenting and the VTA | Not reproduced |
| Negative parenting and the left cerebellum | Not reproduced (rests on an assumption) |
| Maximum z and volume of the three clusters | Not reproduced (rests on an assumption) |
| Negative parenting, no effects during the other events | Reproduced |
| Positive parenting, no whole-brain effects | Reproduced (rests on an assumption) |
| VTA and cerebellum without the outlying parents | Partially reproduced (rests on an assumption) |
| Amygdala above baseline during positive affect | Reproduced (rests on an assumption) |
| Amygdala below baseline during the other events | Reproduced (rests on an assumption) |
| Amygdala more active during positive affect | Reproduced (rests on an assumption) |
| Amygdala during positive affect and SES | Reproduced |
| Amygdala during positive affect and stressful life events | Reproduced (rests on an assumption) |
| Amygdala during positive affect and negative parenting | Reproduced (rests on an assumption) |
| Amygdala during negative affect, no associations | Reproduced |
| Amygdala during interaction and stressful life events | Reproduced (rests on an assumption) |
| Amygdala during interaction, no effect of SES or parenting | Reproduced |
| Stressful life events without the outlying scores | Reproduced (rests on an assumption) |
| Negative parenting without the outlying scores | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The phenotype table holds the authors' own amygdala and motion values per child, which decide those claims; those outcomes
test the authors' final statistics and not their imaging. The whole-brain claims rest on maps computed here from the raw scans with substitutes for FSL, FreeSurfer and Nipy.
Values computed here are shown beside the deposited ones throughout.

Checks made: the same 70 children in table and images; TR, volumes and slice times of every run; one clock and
one movie for both datasets, from the correlation between children at shifted times; no recording deposited twice;
registration of every child; motion, outliers and amygdala responses computed here against the deposited values.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/park-2022-01.yaml`](../../attempts/park-2022-01.yaml).

- `reproduce_park_2022.ipynb`: the analysis. It takes 35 to 55 minutes by machine, most of it preprocessing the 70 scans.
- `seeds.ipynb` and `seeds_2.ipynb`: the whole-brain claims under four more seeds of the registrations, two in each.
  Each takes 45 to 75 minutes by machine.
- `park2022.py`: loading, preprocessing of one child, FLAME 1 and cluster inference, with the source of each parameter.
