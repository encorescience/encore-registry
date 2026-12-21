# Lanfranco, Katyal, Hägerdal, Luan, Nos & Ehrsson (2025) from OSF fm96c

Tests the findings of [Lanfranco et al. (2025)](https://doi.org/10.1073/pnas.2503629122) that can be
tested on [OSF:fm96c](https://osf.io/fm96c/), the project the paper's Data Availability statement names.
It holds aggregated tables, one value per participant and condition: d', meta-d', rubber hand bias and
metacognitive bias for Experiment 1 (32 participants); d' and meta-d' by number of touches and asynchrony
for Experiment 2 (44); mean decision response times (65) and v-ratios (40) for Experiment 3; d' and PAS
rating counts for Control Experiment 1 (32). Every file is at version 1, and each is read at that version
with its SHA-256 checked.

| Claim | Outcome |
|---|---|
| Experiment 1: d' rises with asynchrony, is above zero from 31 ms and not at 18 ms | Reproduced (3 claims) |
| Experiment 1: meta-d' rises with asynchrony, is not above zero at 18 ms | Reproduced (2 claims) |
| Experiment 1: meta-d' above zero from 31 ms, with the 52 ms Bayes factor 4.5 | Partially reproduced (BF+0 3.54) |
| Experiment 1: Table S2 means of d', meta-d' and M-ratio | Reproduced (2 claims) |
| Experiment 1: Bayesian ANOVA on single-subject M-ratio, BF01 = 6.199 | Not reproduced (BF01 1.43) |
| Experiment 1: rubber hand bias and PAS bias | Reproduced (2 claims) |
| Control Experiment 1: d' at chance, PAS mostly "unclear" | Reproduced (2 claims) |
| Experiment 2: effects of touches and asynchrony on d' and meta-d', no interactions, above zero per touch level | Reproduced (7 claims) |
| Experiment 3: v-ratio constant across asynchronies | Reproduced |
| Hierarchical M-ratio fits (Experiments 1 and 2) | Blocked: data missing (3 claims) |
| Control Experiment 2 and its comparisons with Experiment 1 | Blocked: data missing (7 claims) |
| Experiment 3: HDDM drift and boundary, v-ratio drift, response times | Blocked: data missing (4 claims) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The deposited Experiment 1 values give Table S2's means and SDs to the third decimal, and every
frequentist test run on Experiments 1 and 2 and on Control Experiment 1 gives a statistic within
tolerance of the printed one (the two largest differences are F = 2.398 against 2.34 and F = 4.202
against 4.02, where the printed effect size implies 4.20). The one claim not reproduced is a Bayes factor:
with the priors the paper states, the Bayesian ANOVA on the deposited M-ratios gives BF01 = 1.43, and
the printed 6.199 is matched only with a fixed-effect prior scale near 1 (0.951 to 1.024). The
response time claim is blocked, as the post-decision times are not deposited; of its decision-time
half, the deposited times show no asynchrony effect between groups (p = 0.053 on all 65) but a strong
one within participants (F(3, 120) = 20 to 27 on 41 rows, the design the printed degrees of freedom
fit). The attempt record, with the
reasons and the differences from the paper's method, is
[`attempts/lanfranco-2025-01.yaml`](../../attempts/lanfranco-2025-01.yaml).

Checks made in the notebook's data check: the SHA-256 of every file; row and column counts against the
paper's participant numbers; missing values and duplicated rows (none); the Experiment 1 means and SDs
against Table S2; which control experiment the control folder holds; the asynchronies of Experiment 2
from the column names; the trial count of the control PAS table (300 per participant, 60 per
asynchrony); the deposited questionnaire against Table S1. The project holds no time series, so no
clock could be checked. Problems found (each with a cell tagged `finding-...`): no trial data, no
Control Experiment 2, no code, no data dictionary or participant identifiers, 40 v-ratio participants
where the paper has 41, and exclusion criteria that differ from the paper's inclusion test.

- `reproduce_lanfranco_2025.ipynb`: the analysis. It runs in under a minute.
- `rhi.py`: reading the project's files at their pinned versions, repeated-measures and between-groups
  ANOVAs with the Greenhouse-Geisser rule, one-sided JZS Bayes factors, the Bayesian repeated-measures
  ANOVA of Rouder et al. (2012) by numerical integration, and Tukey HSD for a within factor. Other
  notebooks on this project can import it.
