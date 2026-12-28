I've finished steps 1 to 5 and the handover (step 6), at about 03:45 UTC. `entry.py all` passes with 0 errors, and the notebook ran in 657 s. Nothing is committed. I believe the claims file reads the paper correctly, so I asked a reader no questions.

## 1. Outcomes

| claim | outcome |
|---|---|
| fig2-humans-underestimate | reproduced |
| fig2-adults-more-accurate-than-children | reproduced |
| fig2-models-closer-and-above | not reproduced |
| fig3b-exp1a-linear-trend | partially reproduced |
| fig3b-exp1b-linear-trend | partially reproduced |
| fig3b-exp2a-no-object-difference | reproduced |
| fig3b-exp2b-object-by-age | reproduced, resting on an assumption |
| sfig1-adults-more-accurate | reproduced |
| si-exp1a-age-interaction | reproduced |
| si-exp1b-no-age-effect | reproduced |
| si-exp2b-children-lower-both | reproduced |
| si-children-age-no-difference | blocked (data_missing) |
| si-adults-no-order-effect | blocked (data_missing) |
| exp2a-height-check | blocked (data_missing) |
| fig3c-exp1a-model-trends | not reproduced |
| fig3c-exp1b-model-trends | partially reproduced |
| fig3c-exp2a-models | partially reproduced (seed sensitive) |
| fig3c-exp2b-models | partially reproduced |
| geometric-regression | reproduced |
| fig4ab-vpa-centroid-height | reproduced (seed sensitive) |
| resnet-regression-vpa | reproduced, but only with the correct answer among the model's inputs |
| fig5-resnet-geometry-correlation | reproduced |
| si-rt-no-simulation-effect | partially reproduced |
| si-rt-proportion-of-falling | partially reproduced |

## 2. The dataset, assumptions and questions

**Version.** OSF Storage holds 304 files, all at version 1, and the current API listing matches the target list exactly. The wiki is disabled, there is no README and there are no components.

**What it holds.** The project holds trial-level data for exactly the paper's final samples. The deposited PSE tables are logistic fits of those trials: my refits match them to 1e-5 degrees. With those PSEs, the paper's ANOVAs and t-tests come out to the printed digit.

**Problems in the data:**
- Experiment 1A has 139 of the design's 176 trials per participant (major).
- The 1B objects were shown at other tilt ranges than the paper states (minor).
- One 2A child has 204 trials instead of 156 (minor).
- There are no children's ages, no record of which of 2A and 2B each adult did first, and no height-check trials (major). This blocks three claims.
- The files disagree about which end of 1A objects three and four sits on the table, and about the cylinder's base radius (major). If the objects stand on their narrow end, their ground-truth critical angles would be about 19 and 20 degrees, not 38.6 and 28.4. I did not measure the images to settle it.

**Problem in the paper's code.** The ResNet-50 classifier was trained and tested with the correct answer (`fall`) as one of its features, which the Methods also describe. The deposited ResNet-50 PSEs are reproduced only that way. Without that column, ResNet-50 fits human responses with R² 0.22 instead of 0.79.

**Assumption.** For the 2B object effect I assumed unweighted (type III) means in the mixed ANOVA. They reproduce every within-subject F the paper prints; with weighted means the 2B object effect has p = 0.10 and that part of the claim fails.

**Questions for the paper's authors** (recorded as findings):
- How were the trend coefficients scaled? The paper's human values equal the orthonormal-contrast ones times √5/2 (1A) and √2 (1B).
- Were type III sums of squares used?
- What was the permutation scheme in the variance partitioning, and what unit do the RT ANCOVAs use?

**The paper's script.** The geometric models match the deposited PSEs only with C = 1, the default of the script's second loop; C = 0.1 does not match.

## 3. Where the protocol was unclear

1. **A step shared by many claims needs a seed, but the protocol gives seeds per claim.** The PSE bootstrap and the model retraining feed many claims. I seeded each from the first claim that uses it and ran all five seed offsets.
2. **There is no rule for a dataset that holds the authors' own fitted values.** The deposited PSE tables match one of the claims file's four PSE readings exactly. I ran all four readings from the raw trials and used the deposited tables as a check, not as a reading of their own.
3. **The outcome is unclear when the claim reproduces only by using the paper's flawed method.** I judged resnet-regression-vpa on the paper's code as written, showed the version without the answer column, and recorded the flaw as a finding about the paper.
4. **Some criteria have no "partial" rule for a middle case.** This came up in si-rt-proportion-of-falling and si-rt-no-simulation-effect. Where some parts held, I used partially_reproduced under the protocol's general definition. For fig3c-exp1a, where the criterion's partial clause explicitly fails, I used not_reproduced.
5. **A count from an outside computation cannot be checked here.** fig5's "15 components keep 90% of the variance" needs the ResNet-50 features and weights, which I did not use. I took the 15 from the deposited file and said so in a deviation.
6. **The severity rule is hard to apply to the object-geometry inconsistency.** It is an inconsistency between files that the data cannot settle. I rated it major, the cap the protocol sets for an unsettled problem.
7. **Mixed-ANOVA readings were not in the claims file.** It names no type of sums of squares. Weighted and unweighted means differ only for 2B, so that is the one outcome marked as an assumption.

## 4. Runtime and failures

- The notebook takes about 11 minutes, most of it retraining the models under five seeds.
- During development, a `%` in a format string broke one run, and I fixed it.
- Untracked dotfiles (`.bashrc`, `.profile`, `.idea`, `.vscode`, `scripts`, and others) appeared in the repository root. I did not create them and did not remove them; please check them before the workflow commits.

Files are in `entries/liu-2024-object`:
- `reproduce_liu_2024.ipynb`
- `stability.py`
- `README.md`

The attempt record is `attempts/liu-2024-object-01.yaml`.
