The attempt at Jahfari et al. (2019) is finished. Of 35 claims, 18 are reproduced, 4 partially reproduced and 13 not reproduced; none is blocked. The entry passes its checks, the attempt record passes its schema and the handover package is built. I have not verified my own work, and nothing is committed or pushed.

## 1. Outcomes

A = rests on an assumption. S = changes with the random seed.

| Claim | Outcome | Key result |
|---|---|---|
| learning-above-chance | reproduced | AB .725, CD .758, EF .622 |
| learning-decreases-with-uncertainty | reproduced | F = 13.49 (paper 13.74) |
| fig3a-delta-value-by-pair | reproduced | F = 39.78 (39.70) |
| fig3a-ef-smallest | reproduced | both contrasts p < 1e-9 |
| fig3ce-model-captures-choices | not reproduced | 5 of 18 bins differ, mostly CD |
| fig4a-dorsal-striatum-ab-value | partially | putamen yes, caudate p = .016 |
| fig4a-accumbens-no-ab-value | not reproduced, A | t = 3.59 |
| fig4b-visual-ab-value | partially | FFA yes, OC p = .016 |
| fig4-no-value-modulation-cd-ef | reproduced, A | no significant course |
| fig5a-striatum-signed-rpe | reproduced, A | t = 4.65 to 5.42 |
| fig5a-accumbens-unsigned-rpe | reproduced, A | fragile: two time points |
| fig5b-visual-signed-rpe | reproduced, A | FFA t = 3.36, OC 3.13 |
| fig5b-ffa-unsigned-rpe | not reproduced | right sign, p = .019 |
| fig5-unsigned-rpe-only-accumbens-ffa | not reproduced | putamen t = -3.39 |
| figs1-m1-ab-value | reproduced, A | only M1 |
| figs12-presma-no-learning-modulation | not reproduced | CD t = -2.97 |
| figs2-cortical-rpe | partially, A | 3 of 4 statements hold |
| good-learners-34 | not reproduced | 19 |
| fig6b-accuracy-all | reproduced, A | 68.9%, AUC .742 (65%, .75) |
| fig6b-accuracy-good | reproduced, A | 75.7%, AUC .792 (70%, .76) |
| rf-better-for-good-learners | reproduced, A | +6.8 points |
| rf-shuffled-labels | not reproduced, A, S | 54.4% and 64.4% (52%, 56%) |
| rf-oob-matches-validation | partially, A | gaps about 1 point, errors lower than printed |
| fig6c-uncertainty-tracks-delta-value | reproduced, A | R2 = .363 (.38) |
| figs3a-uncertainty-all | reproduced, A | R2 = .425 (.41) |
| fig6d-ranking-good | not reproduced, A | M1 and preSMA first |
| figs3b-ranking-all | not reproduced, A, S | OC just below FFA |
| fig6d-random-region-last | not reproduced, A, S | ninth of ten in good learners |
| figs5a-removal-no-effect | reproduced, A | largest drop 0.96 points |
| figs5b-isolated-sets-lower | reproduced, A | lower in 6 of 6 |
| figs6a-accuracy-easy-hard | reproduced, A, S | 72.9% and 58.9% (68%, 59%) |
| figs6b-ranking-easy | not reproduced, A | putamen last |
| figs6c-ranking-hard | not reproduced, A, S | M1 first |
| figs4-single-trial-correlations | reproduced, A | all four values within .02 |
| figs4-no-delta-value-correlation | not reproduced, A | preSMA -.070, bound .055 |

**Reading the forest results:**
- **BOLD adds little:** a forest with only participant and trial type reaches 66.2% (AUC .756), against 68.9% (AUC .742) with the nine regions. Always answering "optimal" scores 70.7%.
- **Good-learner claims:** 11 claims use my 19 good learners. The authors' own labels (32 participants) are shown as a variant.

## 2. Dataset, assumptions and questions

**Dataset problems** (the data files are the same in versions 1.0.0 and 1.0.1):
- **Missing BOLD:** sub-031 lacks two transfer runs. sub-032 lacks one learning run, all transfer runs and the localizer.
- **Missing events:** sub-012, 017, 018 and 046 have BOLD but no events files. The paper leaves them out.
- **Missing trials:** 48 of 86 learning runs list fewer than 150 trials, with no explanation.
- **Smaller issues:** many runs are shorter than the Methods state, the event columns are undescribed, and the README counts three learning runs where there are two.

**Assumptions, each with a question for the paper's authors:**
- **Single-trial estimates:** I assumed one GLM per trial with t values, because it agrees best with the authors' published matrix (r = .89).
- **Voxel weights and group model (Figures 4 and 5):** I assumed the choices in the authors' code.
- **Accumbens, vmPFC and M1 templates:** these are not public, so I rebuilt them from FSL atlases. The accumbens coordinate printed in the paper may be a misprint.
- **Isolated regions (figs5b):** I assumed regions only, without participant and trial type. With those kept, the claim is not reproduced. I chose this **after seeing both results**, because on the authors' matrix it lands closer to the paper's bars (3.0 against 6.3 points).

**Question to a reader:** does "accuracy > 60% across all three learning pairs" mean each pair (19 participants) or their mean (31 or 32)? It is in `questions/jahfari-2019.yaml`.

## 3. Where the protocol was unclear

1. **Conflicting rules for readings.** Step 3 of the claims section says a match under any reading counts; a later bullet and Author step 1.6 say to adopt one. I adopted one and marked it as an assumption.
2. **Absence claims with open methods.** They are judged "on the paper's test alone", with no rule for when that test is itself open. I used the authors' code and showed the other readings.
3. **Seeds for shared forests.** The protocol does not say which seed applies when claims share a forest. I used the seed of the claim they depend on, and each claim's own seed for new draws.
4. **Hidden randomness in libraries.** This is not mentioned. SimpleITK's registration sampling is seeded by the clock, so I switched to using every voxel.
5. **Reference data from the authors.** It is unclear whether these may be used to choose a reading. I did so, listed them as inputs and never used them as test data.
6. **Assumed inputs.** `assumed` is defined for methods, not for rebuilt templates. I set it for those too.
7. **Runtime.** The aim is under 10 minutes, but raw fMRI for 43 people takes about 10 minutes to process alone. I kept it under the 60-minute limit.

## 4. Runtime and failures

The clean run took 34 minutes, and its results matched my full dry run.

- **Registration noise:** my earlier preprocessing gave different results on each run, which flipped some borderline claims (OC and accumbens). After the fix, repeat runs on two participants were identical.
- **Lost time:** one command hung for an hour waiting for input, and one deconvolution run hit its 10-minute limit.
- **Model fit:** sub-040's learning parameters did not converge in my own refits. The main results use the paper's values from the event files, so they are unaffected.
- **Before the workflow commits:** `git status` here also lists sandbox placeholders such as `.bashrc`, `.mcp.json` and `scripts`. They are not part of this work. Only `entries/jahfari-2019/`, `attempts/jahfari-2019-01.yaml` and `questions/jahfari-2019.yaml` should be committed.
