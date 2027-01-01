# Keren et al. (2021) from OpenNeuro ds003709

Tests the findings of [Keren et al. (2021)](https://doi.org/10.7554/elife.62051) on
[ds003709](https://openneuro.org/datasets/ds003709/versions/1.0.0), which holds a gambling task with
mood ratings and the unprocessed fMRI of 51 of the paper's 72 adolescents. The paper's online
adults are not in the dataset. Their trial tables come from the paper's OSF project
([vw7sz](https://osf.io/vw7sz)).

| Claim | Outcome |
|---|---|
| The adolescent sample (72, 55 female, 43 depressed, MFQ 5.81) | Partially reproduced |
| Baseline mood falls with MFQ score | Reproduced |
| Healthy adolescents start with higher mood than depressed ones | Reproduced |
| Mood declines in the random task | Not reproduced |
| Mood changes over the structured task, up, down, down | Partially reproduced |
| Mood changes over the structured-adaptive task, up, down, up | Reproduced |
| The structured-adaptive task changes mood most | Partially reproduced |
| Primacy predicts mood better than Recency: random task | Partially reproduced |
| The same: structured task | Reproduced |
| The same: structured-adaptive task | Reproduced |
| The same: adolescents | Reproduced |
| The same: depressed adolescents | Partially reproduced |
| Primacy against four Recency variants: adolescents | Reproduced |
| Primacy against four Recency variants: random, structured, structured-adaptive, depressed (four claims) | Partially reproduced |
| Mood changes do not differ between adults and adolescents | Reproduced |
| Mood changes do not differ between healthy and depressed adolescents | Reproduced |
| Primacy beats models with a decaying window | Partially reproduced |
| The expectation weight exceeds the RPE weight | Reproduced (a change to partially reproduced is proposed) |
| Primacy is better without telling gambles from certain trials | Partially reproduced |
| Simulated data are attributed to the right model | Partially reproduced |
| Activity before ratings follows the expectation weight in ACC and vmPFC, and the cluster's values (two claims) | Not reproduced |
| This relation is stronger for Primacy than for Recency | Not reproduced |
| No such relation for the Recency models | Reproduced |
| Mood is encoded in a striatal cluster | Not reproduced |
| No region encodes mood negatively | Reproduced |
| Few participants noticed the manipulation | Blocked: data missing |
| Baseline mood and CESD in adults; adults at high risk (two claims) | Blocked: CESD scores not public |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made on the data: counts of trials, blocks and ratings; ranges of ratings and amounts; the
task's outcomes against its design; the clock of the events against the scans (it holds in 49 of 51
participants, and could not be shown for sub-23613 and sub-23937); overlap of the scans with the
template brain, with pictures of every participant; the paper's deposited group images against the
same clusters computed here; the fitted weights against those the authors' notebooks print; the
claims on the structured task again with one file for each participant number.

Four points to know before using the outcomes. The scale of the lab's mood ratings is not described
and is assumed, one scale for all claims. The printed medians of the model comparisons are matched
only when a pair is a rating position, which the paper does not state. Fourteen participant numbers of
the structured task have two files each. All are used, and with one file per number the size of the
difference between the two weights no longer agrees with the paper, which is why a change is proposed
for that claim. And the brain analysis would find an effect of the expectation weight as large as the
paper's in little more than half of samples, so not finding that effect is weak evidence. An effect of
mood as strong as the printed one would be found in about nine of ten.

- `reproduce_keren_2021_behavior.ipynb`: the sample, mood over time and the mood models. It takes
  about four minutes.
- `reproduce_keren_2021_brain.ipynb`: preprocessing and group tests of the fMRI. It takes about 50
  minutes with four processes, under 2 GB each.
- `keren.py`: loading the dataset's and the OSF project's trials, the mood models, their fit and
  streaming error, and a mixed model.
- `kerenmri.py`: the paper's AFNI steps in Python, the group regression and the clusters.

The record, with the reasons and the differences from the paper's method, is
[`attempts/keren-2021-01.yaml`](../../attempts/keren-2021-01.yaml).
