# McGuire, Nassar, Gold & Kable (2014) from OpenNeuro ds003772

Tests the findings of [McGuire et al. (2014)](https://doi.org/10.1016/j.neuron.2014.10.013) on
[OpenNeuro ds003772](https://openneuro.org/datasets/ds003772/versions/1.0.1), which holds the scans
and task events of 32 participants in a predictive inference task.

| Claim | Outcome |
|---|---|
| Participants learned more from surprising outcomes; the behavioural coefficient for change-point probability is positive (median 0.53). | Reproduced |
| Participants learned more when their beliefs were more uncertain; the behavioural coefficient for relative uncertainty is positive (median 0.32). | Reproduced |
| Participants deviated from the normative model with a tendency to use less flexible learning rates; the fixed learning-rate coefficient is positive (median 0.39). | Reproduced |
| Participants modulated their learning by reward value, which was irrelevant to the task; the reward coefficient is positive (median 0.03). | Reproduced |
| The behavioural regression fits trial-by-trial updates very well (median r2 0.967). | Reproduced |
| Updates carry a rightward bias, towards the joystick's home position (positive intercept, median 0.32), and a tendency to avoid the edges of the display (positive edge term). | Reproduced |
| The behavioural results are equivalent when main effects of each term are added, when predictors are mean-centred before the interactions are formed, or when high-noise and low-noise runs are analysed separately. | Reproduced |
| Estimated directly on single trials, the overall learning rate is 0.55, and it is greater after change points (0.94) than otherwise (0.51). | Reproduced |
| Learning rates tend to decrease over successive trials without a change point (median within-participant Spearman correlation of lag and learning rate -0.11). | Reproduced |
| The effect of surprise on learning adapts to the noise level; intermediate prediction errors raise learning in low-noise runs and lower it in high-noise runs relative to an average surprise function. | Reproduced |
| Behavioural coefficients for CPP and RU are highly correlated across participants (r2 0.64). | Reproduced |
| The home-position procedure decouples updating from motor amplitude; the selected bucket position has no correlation with update magnitude (median r 0.00). | Reproduced |
| Few trials are invalid; none in 18 participants, 0.2 to 2.8% in 13, and 10.2% in one. | Blocked (data missing) |
| The model's CPP and RU time courses are robust to halving or doubling the assumed hazard rate (median correlations of at least 0.98). | Partially reproduced |
| The predicted BOLD time courses for CPP and RU are largely uncorrelated (median r 0.10). | Reproduced |
| CPP has positive BOLD effects in a large posterior cluster of visual regions, DMFC, posterior cingulate, superior frontal sulci and bilateral anterior insula, and negative effects in ventral striatum, medial temporal lobes, superior temporal gyri and left lateral PFC. | Reproduced |
| RU has positive BOLD effects in intraparietal and posterior parietal cortex, cerebellum, DMFC, anterior and lateral PFC, superior frontal sulci and bilateral anterior insula, and negative effects in ventromedial PFC and medial temporal lobes. | Partially reproduced |
| Reward value has positive BOLD effects in ventral striatum, DMFC, bilateral anterior insula and parietal cortex. | Partially reproduced |
| Visual cortex and posterior cingulate cortex respond selectively and positively to CPP. | Reproduced |
| Bilateral lateral occipital cortex shows selective negative effects of CPP. | Reproduced |
| Posterior parietal cortex extending to the intraparietal sulci, bilateral cerebellum, lateral occipital cortex and anterior PFC respond selectively and positively to RU. | Reproduced |
| Ventromedial PFC, medial parietal cortex and bilateral medial temporal lobes show selective negative effects of RU. | Partially reproduced |
| Bilateral ventral striatum responds selectively and positively to reward value, and no region shows a selective negative effect of reward. | Reproduced |
| After large change points, CPP-selective regions show a rapid BOLD response peaking around 5 s, and RU-selective regions a slower one peaking around 10 s. | Reproduced |
| Positive effects of CPP, RU and reward value converge in bilateral occipitoparietal cortex, bilateral anterior insula, DMFC, posterior cingulate cortex and right lateral PFC. | Not reproduced |
| Small areas in right posterior insula show overlapping negative effects of CPP, RU and reward. | Reproduced |
| Connectivity of the common regions depends on the task; interaction terms that match a factor to its own region (CPP with occipital, RU with right anterior PFC) exceed mismatched terms. | Reproduced |
| The PPI contrast is not significant when RU-selective parietal cortex or cerebellum takes the place of right anterior PFC. | Reproduced |
| The PPI contrast is above zero (uncorrected) in each common region except DMFC and PCC, and only the right parietal region survives Bonferroni correction. | Reproduced |
| Across participants, BOLD responses of the common regions to CPP and RU predict behavioural sensitivity to the same factors (r2 0.44 with seven regions as predictors). | Not reproduced |
| Correlations between individual regions and behaviour for the normative factors are generally positive, and only that of DMFC survives correction for seven tests (r 0.47). | Not reproduced |
| Individual differences in the BOLD response to reward relate only marginally to reward effects in behaviour (r2 0.40, p 0.060), and no single region survives correction. | Reproduced |
| Residual fluctuations in learning rate, not captured by the behavioural model, correlate with BOLD in two DMFC clusters, one superior and one rostral and inferior in the cingulate sulcus. | Partially reproduced |
| The two residual-related DMFC clusters show no significant effects of CPP, RU or reward, even when tested as regions of interest. | Not reproduced |
| Residual learning-rate effects are weakly present in the common regions; coefficients tend to be positive, and only the left parietal cluster is significant after correction. | Partially reproduced |
| Trial-wise BOLD of the inferior DMFC region, but not of the superior one, explains significant variance in updating beyond the behavioural model. | Partially reproduced |
| The coefficient of trial-wise BOLD is greater than zero in the models of both DMFC regions, suggesting that either region could account for variability in behaviour. | Partially reproduced |
| Trial-wise BOLD of the common regions also improves the behavioural model, in six of the seven regions. | Partially reproduced |
| Learning is greater on trials with higher BOLD in the common regions; median coefficients are positive in all seven and significant in right and left parietal cortex and PCC only. | Partially reproduced |
| In the common regions BOLD follows both absolute prediction error and normative learning rate orthogonalized on it, so the effects are not due only to larger errors or eye movements. | Partially reproduced |
| In a follow-up session of 13 of the participants, the behavioural effects of a fixed learning rate, CPP, RU and reward are again all positive. | Blocked (data missing) |
| In the follow-up session saccade counts rise with CPP and RU and not with reward, and this is carried by absolute prediction error; normative learning rate orthogonalized on it has no effect. | Blocked (data missing) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Several outcomes lie near a threshold or rest on one choice: the reward effect in behaviour, the residual cluster
in DMFC, the PPI by region, the residual effect in the common regions, and the absence in the individual
differences for reward. The notebook's summary says what each depends on. The common regions are 6 mm spheres
at the printed peaks, because the conjunction does not give the paper's clusters.

Checks made on the data: counts of participants, runs and trials; age and sex against the paper; the
noise label of each run against the spread of its outcomes; change points against changes of the
state; repeated runs; image shapes and slice times; and the clock of the events against the images.

The paper used FSL and AFNI, which cannot be installed from PyPI into a locked environment, so the
preprocessing steps are done with other software, listed in `prep.py`. NumPy, OpenBLAS and Numba are held to one instruction set (AVX2), which the
processor must have, because results at a threshold otherwise change with the processor. The attempt record, with the
reasons and the differences from the paper's method, is
[`attempts/mcguire-2014-01.yaml`](../../attempts/mcguire-2014-01.yaml).

- `reproduce_mcguire_2014.ipynb`: the analysis. It takes about 40 minutes (the last cell prints the time), most of it preprocessing
  the raw images, and about 12 GB of memory.
- `prep.py`: reading the snapshot and preprocessing one participant in memory.
- `model.py`: the normative model, the behavioural regression, the first-level designs and the
  cluster-mass permutation test.
- `regions.py`: the printed peaks, the rules for a region being found, and the region analyses.
