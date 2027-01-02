# Tisdall & Mata (2023) from OpenNeuro ds004711

Tests the findings of [Tisdall and Mata (2023)](https://doi.org/10.3758/s13415-022-01060-6) on
[OpenNeuro ds004711](https://openneuro.org/datasets/ds004711/versions/1.0.0), snapshot 1.0.0: MRI of adults
aged 16 to 81 during the Balloon Analogue Risk Task (BART) and a delay discounting task.

| Claim | Outcome |
|---|---|
| The paper's table of participants can be linked to the dataset | Reproduced |
| Risk taking does not differ between linear and exponential balloons | Reproduced |
| Participants earn less on exponential balloons (5.90 against 7.00 CHF) | Reproduced |
| Earnings are similar across age groups | Reproduced |
| Correlations between the BART indices | Reproduced |
| The sooner option is chosen more often when it is available today | Reproduced |
| Sooner choices fall as the reward difference grows | Reproduced |
| Reaction times in delay discounting are flat across conditions | Reproduced |
| Correlations between the delay discounting indices | Reproduced |
| Group map, reward against control balloons | Partially reproduced |
| Group map, pump number on reward against control balloons | Partially reproduced |
| No voxel differs between linear and exponential balloons | Not reproduced |
| Group map, trials with against without a today option | Reproduced |
| No voxel differs between two-week and four-week delays | Not reproduced |
| Behavior converges within the BART and not with delay discounting | Reproduced |
| Average and parametric contrasts correlate within each region | Partially reproduced |
| The two delay discounting contrasts are separate | Reproduced |
| Pumps are sporadically, immediate choices mainly not, related to activation | Reproduced |
| Age correlates with BART activation in anterior insula and MPFC | Reproduced |
| Age is not correlated with behavior or delay discounting activation | Reproduced |
| Age correlates with numeracy, working memory and income | Reproduced |
| Most of 768 age effects are null (624) | Reproduced |
| 58 positive and 86 negative age effects | Partially reproduced |
| More age effects than with shuffled age | Reproduced |
| Age effects in anterior insula, MPFC and nucleus accumbens (seven claims) | Partially reproduced |
| Age effect on adjusted pumps for exponential balloons (4 of 32) | Reproduced |
| No age effect on other behavior, immediacy, accumbens (delay discounting and parametric) or thalamus (six claims) | Reproduced |
| The outcome matters more than the covariates | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Some outcomes lie close to a threshold. The permutation test (p = 0.044) and the age effect on MPFC for the delay
contrast (2 of 32) hold under the first seed of the registration and not under a second. No age effect in thalamus
(smallest p 0.051) rests on the analysis mask, on how the two BART runs are joined, and on a rule for the coregistration of one participant.

The main difference is that SPM12, which needs MATLAB, is replaced by a pipeline in Python with the same
steps. Its activation values correlate 0.46 to 0.88 with the paper's own. The paper's table of participants
(OSF project fwezy) gives the covariates that the dataset lacks and says which participants the paper
analysed. The attempt record, with the reasons and all differences, is
[`attempts/tisdall-2023-01.yaml`](../../attempts/tisdall-2023-01.yaml).

Checks made on the data: no image or table is deposited twice, trial counts and types, units of the event
times, payoffs against the paper's equations, head motion against the paper's limit, the clock of the events
against activity in the left motor cortex, and the coverage of each region.

- `reproduce_tisdall_2023.ipynb`: the analysis, which decides every outcome. It takes about 50 minutes on 4 CPUs and
  10 GB of memory, most of it preprocessing the images of 178 participants, which are streamed and not stored.
- `registration_seed.ipynb`: the images and every imaging claim again under a second random seed of the registration. It
  takes about 50 minutes too. Two outcomes change, the permutation test and the age effect on
  MPFC for the delay contrast (see above).
- `agerisk.py`: reading the files, the preprocessing and first-level models, the regions, the group test and
  the specification curve. Other notebooks on this dataset can import it.
