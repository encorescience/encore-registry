# Aerts et al. (2018) from OpenNeuro ds001226

Tests the findings of [Aerts et al. (2018)](https://doi.org/10.1523/eneuro.0083-18.2018) on
[OPENNEURO:ds001226](https://openneuro.org/datasets/ds001226/versions/5.0.1), version 5.0.1, which holds the
scans, connectivity matrices, tumor masks and test scores of 25 brain tumor patients and 11 controls. The
matrices are the authors' own; the simulations and all statistics are done anew.

| Claim | Outcome |
|---|---|
| The patients and controls are those of the paper | Reproduced |
| Mean fit of simulated to measured connectivity, r = 0.33 | Reproduced |
| The fit follows the agreement of structural and functional connectivity | Reproduced |
| The fit does not differ between groups | Reproduced |
| The fit does not depend on tumor size | Reproduced |
| Individual optimization improves the fit | Reproduced |
| Individual parameters beat average ones by 0.06 to 0.07 | Not reproduced, on an assumption |
| An average matrix with optimized coupling fits as well | Reproduced |
| Local inhibition J in tumor regions varies more in patients | Reproduced, on an assumption |
| J in tumor regions is higher in patients, as a trend | Not reproduced, on an assumption |
| J outside the tumor does not differ between groups | Reproduced |
| Region strength follows region size, r = 0.80 | Reproduced |
| Tumor regions are larger | Reproduced |
| Tumor regions have as many connections as others | Reproduced, on an assumption |
| Corrected for size, J in tumor regions is lower in patients | Reproduced, on an assumption |
| Corrected for size, it varies more in patients | Reproduced |
| Corrected for size, J outside the tumor is higher in patients | Reproduced, on an assumption |
| Global coupling G does not differ between groups | Reproduced |
| Test scores do not differ between groups | Reproduced |
| The participation coefficient is higher in glioma patients | Reproduced |
| Global efficiency and modularity do not differ | Reproduced |
| Higher global efficiency goes with a lower G | Partially reproduced, on an assumption |
| Higher global efficiency goes with a lower J outside the tumor | Not reproduced |
| J in tumor regions is not related to global efficiency | Reproduced |
| Modularity and participation are not related to the parameters | Reproduced |
| A longer reaction time goes with a lower J in tumor regions | Reproduced, on an assumption |
| Better sustained attention goes with a lower J in tumor regions | Reproduced, on an assumption |
| J outside the tumor is not related to the two scores | Reproduced, on an assumption |
| Working memory is not related to the parameters | Reproduced, on an assumption |
| The two repetition times give similar simulated networks | Reproduced |
| The modules are stable over runs | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Three things carry the most weight. The authors' simulator is not public, so the model is written here from the
equations and constants of their group's code, and how its local inhibition is tuned is an assumption. With it, two of
three subjects have their best coupling G at the upper limit of the paper's range; when G may go further, its link with
global efficiency is gone. The
simulations take steps of 1 ms for speed. With the authors' step of 0.1 ms three outcomes differ, and the attempt record
proposes these changes for a third verification round: the link between global efficiency and G to not reproduced, the
trend for J in tumor regions to reproduced, and the link between the fit and the agreement of structure and function to
not reproduced, as it is stronger than the paper's. The parcellations and lists of tumor regions are not in the dataset, so the tumor regions of glioma patients come from an
atlas moved into each patient's scan. And most folders of tumor masks hold another patient's mask than they
name; the masks are taken by their file names, which are right.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/aerts-2018-01.yaml`](../../attempts/aerts-2018-01.yaml).

- `reproduce_aerts_2018.ipynb`: the analysis, claim by claim. It takes 15 to 25 minutes, most of it simulation.
- `seeds.ipynb`: the claims on simulations under five seeds. It takes 15 to 25 minutes.
- `tuning_and_range.ipynb`: the same claims with G beyond the paper's range and under a second tuning rule. It takes
  15 to 25 minutes.
- `fine_step.ipynb`: the claims on fit and parameters with the authors' step of 0.1 ms, in all subjects. It takes about
  45 minutes.
- `tvbtumor.py`: loading the files, tumor regions, covariates, the simulator and the network metrics.
- `judge.py`: the tests and criteria of the claims, under every reading.
