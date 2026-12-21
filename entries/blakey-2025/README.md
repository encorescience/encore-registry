# Blakey, Rafetseder, Melis, Veit & Virányi (2025) from OSF:qr6ne

Tests the findings of [Blakey et al. (2025)](https://doi.org/10.1111/cdev.70020) on
[OSF:qr6ne](https://osf.io/qr6ne/), the project that holds the study's trial table for 54 dogs,
43 children and 35 pigs, its data dictionary, the R analysis script and its workspace. The
project has no file versions as a whole; the files read are pinned by version and SHA-256 at
the project state of 2025-08-01T17:03:07.

| Claim | Outcome |
|---|---|
| 36 children, 39 dogs and 21 pigs included; 7, 15 and 14 failed the criterion | Reproduced |
| Sex and age of the included subjects | Reproduced (dog and pig ages not in the data) |
| Evidence following: full model better than null, chi2(11) = 59.72 | Reproduced |
| No effect or interaction of informant on evidence following | Reproduced |
| Species x action interaction on evidence following | Reproduced |
| Decline over actions in children, dogs and (marginally) pigs | Reproduced |
| Children decline more than dogs and pigs; dogs and pigs alike | Reproduced |
| Dogs follow with probability 0.909, pigs 0.576 | Reproduced |
| At sound, children and pigs at chance, dogs above 75% | Reproduced |
| First trials: full model better than null | Reproduced |
| First trials: no informant effects or interactions | Reproduced |
| First trials: following declines over actions | Reproduced |
| First trials: dogs > children > pigs | Reproduced |
| Latency: full model not better than null | Reproduced |
| Peeking lengthens latency | Reproduced |
| Peeking counts (111 dog, 25 pig, 1 child trials; 44% Unreliable) | Reproduced |
| First-trial latency: full model better than null | Reproduced |
| First-trial latency: no informant effects or interactions | Reproduced |
| First-trial latency: dogs faster than children and pigs, children and pigs a trend | Reproduced (resting on the coding of action in the stored fits) |
| Transfer: no preference, no species difference | Reproduced |
| Transfer: Reliable informant preferred in 49.78% of trials | Reproduced |
| Inter-rater agreement | Blocked: data missing |

The paper's models are fitted in R with lme4, lmerTest and emmeans. R is not available in the
registry's locked environments, so `mixed.py` implements the same objective functions in JAX
(the Laplace deviance of binomial GLMMs, the profiled ML and REML deviance of LMMs, lmerTest's
Satterthwaite tests, and pbkrtest's Kenward-Roger adjustment). Fitted to the model data rebuilt
from the trial table, they give the log-likelihoods the script prints, within 0.01, for 11 of
the 14 models whose log-likelihood it prints; one null model is fitted here to a higher
likelihood than the script's, and the two Transfer models are 0.02 lower (they reach the
script's values when started from its stored estimates). The R workspace the script starts from
is read with `rdata.py`, a reader of R's serialisation format: its model data objects hold the
trials rebuilt here. The deviance computed here at the estimates of six of its stored LMM fits
(the full and null latency models over all trials, the full first-trial latency model and the
three first-trial REML fits) equals their stored deviance; this was not checked for the stored
GLMM fits, but the fixed effects of the full evidence-following model equal those of its stored
fit within 0.001. The stored first-trial latency fits code action 1, 2, 3, though the
script recodes it to -1, 0, 1; the analysis follows the stored fits. The attempt record, with the reasons and the differences from the
paper's method, is [`attempts/blakey-2025-01.yaml`](../../attempts/blakey-2025-01.yaml).

Checks made of the data against their description: subject counts by species and inclusion
flag; the flag against the first four Demonstrator trials; the trial sequence against Table 1;
the Reliable and Unreliable informants' reward schedule (always correct, and 50% with the first
trial of each action misleading); `follow_cue` against the choice and the action side; the
latency units and its logarithm; the nesting of subjects in colour dyads; the Transfer phase's
preferred informant against the script's reconstruction; the model data objects of the R
workspace against the trials rebuilt here; and the current files on OSF against the pinned
versions.

- `reproduce_blakey_2025.ipynb`: the analysis. It takes about 23 minutes, almost all of it
  fitting the mixed models.
- `ared.py`: reading the files and building the model data and designs of the paper's script.
- `mixed.py`: the mixed models, the likelihood ratio tests, and the Satterthwaite and
  Kenward-Roger tests.
- `rdata.py`: a reader of R workspaces (R's XDR serialisation, byte code included).
