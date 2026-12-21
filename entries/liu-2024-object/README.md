# Liu, Ayzenberg & Lourenco (2024) from OSF:q4yce

Tests the findings of [Liu et al. (2024)](https://doi.org/10.1038/s41598-024-51677-5) on the OSF
project [q4yce](https://osf.io/q4yce/), which holds the trial-level responses and reaction times of
the adults and children of Experiments 1A, 1B, 2A and 2B, the PSEs fitted from them, the models' PSEs
per object, the geometric feature table and the 15 principal components of the ResNet-50 features.
Every file is pinned at its OSF version and checked against its SHA-256.

| Claim | Outcome |
|---|---|
| Adults and children set PSEs below the ground-truth critical angles | Reproduced |
| Adults' PSEs are closer to the ground truth than children's | Reproduced |
| The models' PSEs are above the ground truth and closer to it than humans' | Not reproduced |
| Linear trends of PSE across objects in Experiments 1A and 1B (two claims) | Partially reproduced |
| No object, age or interaction effect in Experiment 2A | Reproduced |
| Object, age and interaction effects in Experiment 2B; adults distinguish the objects, children do not | Reproduced (assumption) |
| Adults are more accurate than children in every experiment | Reproduced |
| 1A interaction: children lower for the lowest aspect-ratio object only | Reproduced |
| 1B: object effect, no age effect, no interaction | Reproduced |
| 2B: children lower than adults for both objects | Reproduced |
| Five- and six-year-olds do not differ; no order effect for adults; height check (three claims) | Blocked: data missing |
| Models' PSE trends in Experiment 1A | Not reproduced |
| Models' PSE trends in Experiment 1B | Partially reproduced |
| Models' PSE differences in Experiment 2A | Partially reproduced (seed sensitive) |
| Models' PSE differences in Experiment 2B | Partially reproduced (assumption) |
| The geometric models together fit human responses; centroid and height are the significant predictors | Reproduced |
| Variance partitioning of centroid and height | Reproduced (seed sensitive) |
| ResNet-50 fits human responses and shares most of its variance with centroid and height | Reproduced (assumption: the correct answer among the SVM's features) |
| ResNet-50's components correlate most with the centroid | Reproduced |
| Reaction times do not differ between ground and table responses | Partially reproduced |
| Reaction times and the proportion of falling responses | Not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The deposited PSE tables are logistic fits of the deposited trials, and with them the paper's ANOVAs
and contrasts come out to the printed digit. The models were retrained from the deposited features
with the settings of the paper's script; the deposited ResNet-50 PSEs are reproduced only when the
SVM is given the correct answer as a feature, as the Methods say and, as far as the deposited files
show, the script does (it fits on a table it never defines, inferred to be the deposited one that
holds the answer). The attempt record,
with the reasons and the differences from the paper's method, is
[`attempts/liu-2024-object-01.yaml`](../../attempts/liu-2024-object-01.yaml).

Checks made on the data: the participant counts against the paper's final samples, trials per
participant and the tilt ranges against the design, the response coding, the deposited PSEs against
refits of the trials, the ground-truth critical angles against the paper's scripts, that the object
codes mark the objects shown (PSEs against critical angles, with the labels shuffled as a control),
repeated recordings (shared reaction times), every column of the nine tables and the content of the
paper's knitted analyses, and which end of each 1A object is down in the stimulus images (the
labels file gives base 0.6 and top 1 for objects three and four, where the images show base 1 with
top 0.6 and base 1 with top 0.8).

- `reproduce_liu_2024.ipynb`: the analysis. It takes about eight minutes, most of it retraining
  the models under five seeds.
- `stability.py`: loading the files, psychometric fits (R's glm algorithm), the mixed-design tests,
  the model retraining of the paper's script and variance partitioning. Other notebooks on this
  dataset can import it.
