# Reteig, Newman, Ridderinkhof & Slagter (2022) from OpenNeuro ds001810

Tests the findings of [Reteig et al. (2022)](https://doi.org/10.1371/journal.pone.0262718) on
[OPENNEURO:ds001810](https://openneuro.org/datasets/ds001810/versions/1.1.0), snapshot 1.1.0. The dataset
is the EEG of an attentional blink task before, during and after anodal and cathodal tDCS. The paper
analyses only behaviour, which is read here from the event codes of the EEG files.

| Claims | Outcome |
|---|---|
| Trial counts, and the 24 means of Table 1 | Reproduced |
| ANOVA of T2\|T1 accuracy: attentional blink, no group effect of tDCS, four-way interaction, learning across sessions (six claims) | Reproduced |
| ANOVA of T1 accuracy: mean, lag, block and session effects, no group effect of tDCS (six claims) | Reproduced |
| The effects of anodal and cathodal tDCS are not correlated (Figure 4), and the result is "no signal, inconsistent" (three claims) | Reproduced |
| Inferiority test, prediction interval, meta-analysis, pooled correlation, and the conclusion that study 1 was not replicated | Reproduced |
| Replication Bayes factor BF0r = 9.66 | Partially reproduced: 13.6 |
| T2\|T1 accuracy of the pooled studies, and the larger spread in study 1 (Figure 5) | Reproduced |
| The correlation in study 1, and the side effects of S1 Table (data on OSF, not in the dataset) | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The Bayes factor differs because 0.6% of the trials lack one or both answer codes in the event files. That
moves the correlation of study 2 from .02 to .07, and the Bayes factor changes fast with it. With the
authors' own task logs the same code gives 9.81. So this outcome reflects the archived data and is not a
failure of the paper's analysis.

Checks made: the event codes against the task's timing and against the authors' task logs, trial by
trial (no trial that both hold with both answers disagrees); the polarity and order of the visits across three sources
(`sessions.tsv`, `participants.tsv` and the names of the source files); the
paper's exclusion rule, which keeps the paper's 40 participants; and the sample's sex and age.

Data from outside the dataset come from the authors' OSF project,
[doi:10.17605/OSF.IO/Y6HSF](https://doi.org/10.17605/OSF.IO/Y6HSF): the accuracies of study 1, the side
effect questionnaire, and the task logs of study 2, which only check the event codes and the exclusions.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/reteig-2022-01.yaml`](../../attempts/reteig-2022-01.yaml).

- `reproduce_reteig_2022.ipynb`: the analysis. It takes two to three minutes. The task logs are the
  slowest step, as OSF limits the rate of requests.
- `ab_tdcs.py`: reading the event codes (from the event files, or from the Status channel of a source
  BDF file), the accuracies, the ANOVA and the replication statistics.
