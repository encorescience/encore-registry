# Pavlov & Kotchoubey (2020) from OpenNeuro ds003655

Tests the findings of [Pavlov and Kotchoubey (2020)](https://doi.org/10.1038/s41598-020-72940-5) on
[OPENNEURO:ds003655](https://openneuro.org/datasets/ds003655/versions/1.0.2), snapshot 1.0.2, the raw EEG
and answers of 156 participants in a verbal working memory task.

| Claim | Outcome |
|---|---|
| Accuracy is lower in the manipulation task than in the retention task and falls with increasing memory load (main effects of Task and of Load). | Reproduced |
| Task and Load interact in accuracy. | Reproduced |
| Going from 6 to 7 letters lowers accuracy strongly in the retention task but has no effect in the manipulation task. All other pairwise differences between conditions are significant, except that between Retention of 7 and Manipulation of 5 letters. | Reproduced |
| The first 700 ms of the delay contain evoked responses, two spikes in the grand average ERP at Cz, which is why this period is left out of the spectral analysis. | Reproduced |
| During the delay theta is maximal at Fz, alpha at the posterior channels and beta at the central channels. | Reproduced |
| Theta power at Fz during the delay relates to working memory performance differently in the two tasks (Task by Performance interaction). The association is positive in the manipulation task and negative in the retention task. | Reproduced |
| Participants with high performance show a stronger theta increase in the manipulation task than in the retention task. | Reproduced |
| Theta power at Fz during the delay is higher in the manipulation task than in the retention task (main effect of Task). | Reproduced |
| The larger the difference in theta power between the manipulation and retention tasks (the theta executive index), the better the working memory performance. | Partially reproduced |
| Theta power in the manipulation task correlates positively with performance (rho = 0.2). | Partially reproduced |
| Theta power in the retention task does not correlate with behavioural performance. | Reproduced |
| Even at the lowest load of 5 letters, theta during retention does not correlate with accuracy. | Reproduced |
| Posterior alpha power during the delay is not related to performance, neither as a main effect nor in interaction with Task, Load or Hemisphere. | Reproduced |
| Alpha power during the delay is lower in the manipulation task than in the retention task, and higher over the right than over the left posterior channels. | Reproduced |
| Central beta power during the delay is negatively related to performance in the manipulation task but not in the retention task (Task by Performance interaction). | Reproduced |
| Beta power correlates negatively with performance in the manipulation task (rho = -0.23) and not in the retention task (rho = 0.02). | Partially reproduced |
| Central beta power during the delay is below baseline, and lower in the manipulation task than in the retention task. | Partially reproduced |
| The effect of memory load on central beta power differs between the two tasks (Task by Load interaction). | Reproduced |
| The beta executive index (Manipulation minus Retention) correlates negatively with working memory performance, with a magnitude similar to that of theta. | Reproduced |
| The difference in alpha power between the manipulation and retention tasks does not correlate with performance (rho = -0.05). | Reproduced |
| The theta and beta executive indices do not correlate significantly with each other. | Reproduced |
| A Bayesian linear regression of performance prefers the model with both the theta and the beta executive index over the models with one of them, which suggests that their contributions are largely independent. | Partially reproduced |
| With a residual change score in place of the difference, the theta index still correlates positively with performance. | Partially reproduced |
| With a residual change score in place of the difference, the beta index still correlates negatively with performance. | Reproduced |
| With a residual change score in place of the difference, alpha still does not correlate with performance. | Reproduced |
| The modulation of alpha power by memory load does not correlate with performance, neither over the whole task nor for the retention task only. | Reproduced |
| The EEG measures are internally consistent, with Cronbach's alpha of 0.94 to 0.97 for power in each task and overall, and of 0.83 to 0.89 for the difference between tasks. | Reproduced |
| Accuracy has a Cronbach's alpha of about 0.7 in each task and 0.77 overall, and of 0.51 for the difference between tasks. | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Two participants (`sub-146` and `sub-149`) hold the same recording, so 155 are analysed. The dataset has
no record of the ocular components and epochs the paper removed by eye, so these are chosen by a stated
rule. Every EEG outcome rests on that assumption, and every outcome on power also on a baseline averaged over the
trials of a condition.
Three trials of `sub-038` above 500 microvolts decide two of the beta outcomes, the two interactions with Task. The first
rule kept them; since the first verification round it does not, and these two outcomes became reproduced. Thirteen
outcomes on theta, alpha and beta change with the cleaning or with the trials and participants taken, and a table in the notebook lists
the readings that give another outcome for each claim.

Checks made on the data: number, sex and age of the participants, trials per condition, marker times against
the task's timing, accuracies against the response markers, copies of recordings, amplitude of the EEG, and the
timing of the evoked responses against the markers (established in 144 of 156 participants, and the
others are named in the notebook, which also gives every result without them). The effect of the ocular
cleaning, the trials that only the rule of 12 trials keeps, and the mixed model code (against statsmodels and exact
tests) are checked too.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/pavlov-2020-01.yaml`](../../attempts/pavlov-2020-01.yaml).

- `reproduce_pavlov_2020.ipynb`: the analysis. It streams 20 GB, which takes most of its time.
- `vwm.py`: loading, cleaning and wavelet power of the recordings, and the statistics (mixed model with
  Satterthwaite p-values, repeated-measures ANOVA, split-half reliability, Bayes factors). Other notebooks on this
  dataset can import it.
