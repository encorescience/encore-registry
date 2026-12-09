# Barzo, Szocs, Toth et al. (2025) from dandiset 001281

Tests the findings of [Barzo et al. (2025)](https://doi.org/10.7554/elife.100390) that can be tested
on [DANDI:001281](https://dandiarchive.org/dandiset/001281/0.251110.1752), which holds current-clamp
step recordings of 457 human layer 2/3 pyramidal cells from 98 patients aged 1 month to 85 years,
with each patient's age, sex, surgical procedure and brain region. The subthreshold, action
potential and firing features are computed from the sweeps and compared across seven age groups,
between surgical procedures and between sexes.

| Claim | Outcome |
|---|---|
| Cohort: 109 patients, 498 cells, counts per age group | Partially reproduced |
| Patients by sex, region and surgery | Partially reproduced |
| 457 cells from 99 patients, Table 1 group sizes | Reproduced |
| Subthreshold features differ across age groups | Reproduced |
| Resting potential most depolarized in infants | Partially reproduced |
| Resting potential shifts negative before 40 years | Reproduced |
| Input resistance drops most after the first year | Reproduced |
| Tau highest in infants, conserved after | Partially reproduced |
| Sag ratio highest in late adulthood | Reproduced |
| Sag ratio rises consistently with age | Partially reproduced (resting on an assumption) |
| Input resistance and tau rise after 40 years | Reproduced |
| Infant cells differ between first and second half-year | Reproduced |
| Action potential features differ across age groups | Reproduced |
| Rheobase, half-width, up-stroke and amplitude by age | Reproduced (4 claims) |
| Infant cells separate on a UMAP | Reproduced |
| F-I slope does not differ across age groups | Not reproduced |
| First AP latency longest in infants | Not reproduced |
| Adaptation lower under 13 years, lowest in early childhood | Partially reproduced |
| No passive differences by surgery, with exceptions | Partially reproduced |
| No active differences by surgery, with exceptions | Not reproduced |
| Passive differences by sex | Not reproduced |
| Active differences by sex | Partially reproduced |
| About 10% of cells burst | Reproduced (resting on an assumption) |
| Soma depth, morphology and spines (11 claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The dandiset holds no series resistance, so the paper's 331-cell set for the action potential
features cannot be formed and those claims use all 457 cells. It also holds no break-in resting
potential, soma depth, reconstructions or spine labels. Checks made in the notebook: counts of
patients and cells per age group against Table 1, the units and ranges of the voltage and current
series, the step protocol of every cell, that each voltage sweep follows its stimulus in time,
and that no recording is deposited twice. The attempt record, with the reasons and the
differences from the paper's method, is
[`attempts/barzo-2025-01.yaml`](../../attempts/barzo-2025-01.yaml).

- `reproduce_barzo_2025.ipynb`: the analysis. It takes about 14 minutes, most of it streaming the
  457 files.
- `pyramidal.py`: loading the files, the features of Table 4 under each reading the claims file
  names, and the statistics. Other notebooks on this dandiset can import it.
