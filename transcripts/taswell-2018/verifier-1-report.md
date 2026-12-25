# Verifier report, round 1: Taswell et al. (2018) on DANDI:002098

**How I judged claims with several readings.** I had no copy of `docs/protocol.md`, so this rule is mine.
- A claim takes the best outcome among the readings the criterion leaves open, and I name the reading it depends on.
- Where the claims file says the printed degrees of freedom (df) support ANOVA reading (a), I judged on (a).
- The notebook's extra variants, such as "(c) Group on sessions", do not count toward an outcome.

**Tally:** 53 claims in the claims file, the same 53 ids in the notebook, all tested. By my judgement: 32 reproduced, 12 partially reproduced, 9 not reproduced, 0 blocked.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig2-condition-effect | reproduced | Condition F(5,25)=68.8 and Condition×Trial F(85,440)=11.8. Both p<0.001, and both hold under (a) and (b). |
| fig2-best-conditions | reproduced | The top two are 2v-2 (0.822) and 2v-1 (0.816), in every animal. |
| fig2-no-group-difference | reproduced | (a): Group p=0.96, Group×Condition p=0.57. |
| fig2-loss-loss-learning | partially_reproduced | All animals p=0.001 (a) and 0.002 (b). Controls miss in both (p=0.054, 0.059); VS holds. |
| fig3-condition-effect | reproduced | Both effects p<0.001 under both readings. |
| fig3-no-group-difference | reproduced | (a): Group p=0.97, Group×Condition p=0.25. |
| fig3-2v1-no-group-difference | reproduced | F(1,5)=2.87, p=0.15. The deficit is 0.062, similar to tasks 3 and 4. |
| fig3-loss-loss-learning | reproduced | All animals p=0.012 (a) and 0.007 (b); neither group is significant alone. |
| fig3-null-vs-minus1-learning | reproduced, (b) only | (b): all 0.007, controls 0.057, VS 0.16, close to the printed values. Under (a) controls reach p=0.023, which is partial. |
| fig3-null-vs-minus2-learning | partially_reproduced | All animals are significant in (a), (b) and (c). Controls are not significant in (a) or (b), and both groups are in (c). |
| fig4-condition-effect | reproduced | Both effects p<0.001. |
| fig4-group-effect | not_reproduced | F(1,5)=0.16, p=0.71 under (a) and (b). Group means are 0.742 (VS) and 0.747 (controls). See B1. |
| fig4-2v1-group-uncorrected | partially_reproduced | 2v1 p=0.042 with VS lower, but -1v-2 has a smaller p (0.032). None is below 0.05/6. |
| fig4-loss-loss-learning | reproduced, (a) only | (a): all 0.007, controls 0.039, VS 0.19. Under (b) controls have p=0.053, which is partial. |
| fig5-condition-effect | reproduced | Both effects p<0.001. |
| fig5-group-effect | not_reproduced | F(1,4)=0.55, p=0.50. The direction is right (0.717 vs. 0.744). See B1. |
| fig5-no-single-condition-group-effect | reproduced | Smallest p is 0.090 (2v1). With 4 denominator df this is a weak test. |
| fig5-loss-loss-learning | reproduced, (a) only | (a): 0.0001, 0.035 and 0.004, nearly the printed values. Under (b) controls have p=0.088. |
| deficit-specific-to-gain-pairs | reproduced | The criterion is met in both tasks. It is weak support; see B4. |
| zero-token-loss-choices | partially_reproduced | Reading (a), novel, pooled: 11.9, 10.7, 12.7 and 2.5%. Task 2 misses 17.5%. |
| figs5-valence-overpredicts-task3 | reproduced | +0.048 in controls and +0.090 in VS; holds in all 12 runs. |
| figs5-other-fits-unbiased | partially_reproduced, (b) only | VALENCE fails in at least 3 other conditions in every run. CUE passes in 4 of 5 seeds under (b). Under (a) CUE fails in 2v1 (p≈0.02–0.03), so (a) gives not reproduced. |
| fig6ab-valence-overpredicts | reproduced | F(1,5)≈84, p=0.0003, positive in both groups in every run. |
| fig6ab-valence-overpredicts-vs-more | not_reproduced | Interaction p≈0.12 with the arcsine the criterion specifies. The direction holds, and the untransformed variant gives p=0.046 (a) and 0.036 (b). |
| fig6ab-cue-matches-behavior | reproduced, (a) only | (a): p≈0.14, difference ≤0.004. Under (b) it fails in 4 of 5 seeds, and under (a) limited to trials 1–12 it fails (p=0.0003). |
| fig6ab-cue-fit-by-group | not_reproduced | Interaction p is at least 0.18 in every run. The fit is not closer in VS in the main runs. |
| bic-prefers-cue-model | not_reproduced | Mean 56.8%, t=0.95, p=0.38. Controls are at 46% and VS at 71%, and Prima is at 27%. |
| other-models-no-better | reproduced | The extra temperature wins in about 13% of sessions. |
| fig6c-learning-rates-by-cue-and-task | partially_reproduced | (a): Cue p<0.001, Task p≥0.77 in the five seeds. Task is significant only under (b). |
| fig6c-lower-learning-rates-vs | not_reproduced | (a) p≥0.48, (b) p≥0.0526. See B3. |
| fig6c-no-group-interactions | reproduced | (a): both p>0.3 in every run. |
| fig6c-gain-cue-learning-rates | not_reproduced | The Group effect is never significant (lowest p=0.069, simplex under (b)). |
| fig6c-loss-cue-learning-rates | partially_reproduced | The Group absence holds. Group×Cue has p≥0.18 under (a). |
| fig6d-task3-group-by-cue | not_reproduced | Task 3 Group×Cue has p≥0.42 in every run. |
| inverse-temperature-by-task-not-group | reproduced | (a): Task p=0.003, Group 0.16, Group×Task about 0.2. It is optimizer-dependent: simplex gives partial and wide bounds give not reproduced. |
| autocorrelation-no-group-difference | reproduced | (a): kappa p≥0.096, lambda p≥0.25. |
| fig7ab-aborts-by-condition-and-task | partially_reproduced | (a): Condition p<0.001 in both block types; Task p=0.89 and 0.53. See B2. |
| fig7ab-loss-loss-most-aborted | reproduced, (a) | All four combinations hold over the Fig. 7 conditions. Within single tasks (b), tasks 2 and 4 fail. |
| fig7ab-aborts-no-group-effect | reproduced | (a): Group p=0.59 and 0.87, Group×Task p=0.45 and 0.96. |
| fig7-loss-loss-aborts-familiar-higher | not_reproduced | With the criterion's fraction, p=0.71 (a) and 0.26 (b). The outcome changes with the measure the paper plots; see B2. |
| fig7cd-rt-by-condition-and-task | partially_reproduced | (a)(i): Condition holds in both. Task has p=0.012 (novel) and 0.056 (familiar). Under (ii) Task fails in both. |
| fig7cd-loss-loss-slowest | reproduced, (a) | Holds in all four combinations under (i) and (ii). Grim shows the reverse in both block types. |
| fig7cd-rt-no-group-effect | reproduced | (a): every Group and interaction p>0.3. VS is slower by 13–19 ms. |
| figs1-familiar-condition-effects | reproduced | Condition F(5,25)=157, Group×Condition F=17.2, both p<0.001. |
| figs1-familiar-group-difference-loss-loss | reproduced | p=0.0059, below 0.05/6. VS 0.689, controls 0.437, no other condition significant. |
| figs1-familiar-loss-loss-chance | reproduced | t(6)=0.79, p=0.46. No group is above chance. |
| figs2-familiar-effects | partially_reproduced | Condition holds and there is no interaction. Group p=0.30, with VS higher. |
| figs2-familiar-loss-loss | reproduced | All 0.010, controls 0.18, VS 0.022. |
| figs2-familiar-null-vs-loss | reproduced | All six tests p≤0.013, under both (a) and (b). |
| figs3-familiar-effects | partially_reproduced | Condition holds and there is no interaction. Group p=0.46, with VS lower. |
| figs3-familiar-loss-loss | reproduced, (a) and (b) | All 0.026, controls 0.090, VS 0.23. The correlation reading (c) fails (p=0.11). |
| figs4-familiar-effects | partially_reproduced | Condition holds and there is no interaction. Group p=0.46, with VS higher. |
| figs4-familiar-loss-loss | reproduced | All 0.0002, controls 0.043, VS 0.006. |

## B. Problems

1. **[affects a conclusion] The claims file is wrong that the printed df support reading (a) for the Group effect** (cells 42, 50, 121, 127, 131; `accuracy_anova`).
   - The paper prints Group with 70, 31, 20, 32 and 40 denominator df, for Figs. 4, 5, S2, S3 and S4. Readings (a) and (b) give 5 or 4.
   - The paper's test therefore did not use only the variance between animals.
   - The notebook's variant (c), which tests Group against sessions, gives p=0.046, 0.0008, 0.002, 0.025 and 0.022. That matches the paper's significance in all five cases, and it is non-significant in tasks 1 and 2, as printed.
   - The two "not reproduced" and three "partial" outcomes therefore reflect the error term, not opposite data. Variant (c) treats sessions as replicates, so it does not support a claim about lesioned animals in general.

2. **[affects a conclusion] The abort criterion follows the Fig. 7 legend, but the paper plots another quantity** (cells 96, 97, 99, 105).
   - I compared the figures. The bars in Fig. 7A/B match each condition's share of a session's aborts. For familiar -1v-2 the paper shows about 0.27 and 0.26, the share is 0.275 and 0.264, and the aborted fraction is 0.262 and 0.266. For novel 2v1 the paper shows about 0.10–0.11, the share is 0.102 and 0.113, and the fraction is 0.154 and 0.166.
   - Under the share, familiar exceeds novel in all 7 animals (paired t p=0.008). Reading (b) gives F(1,5)=11.3, p=0.020, which would be reproduced. Reading (a) is undefined.
   - Shares sum to 1 per session, so a Task effect follows from having 6 or 10 conditions. This probably explains the printed F=4,653. It also leaves little room for a Group main effect.

3. **[affects a conclusion] The learning-rate results depend on a fit that does not match the paper's scale, and the notebook does not say so** (cells 60, 61, 80–90).
   - Fig. 6C shows about 0.12 and 0.05 for the +2 cue (controls, VS) and 0.145 and 0.107 for +1. The notebook has 0.034 and 0.023, and 0.046 and 0.053.
   - Inverse temperature sits at its bound of 50 in 74 of 528 sessions, and |kappa| at 20 in 46. Learning rate and temperature trade off, and a few rates of 1.0 pull the means.
   - The simplex variant moves Group to p=0.053 (all cues) and 0.069 (gain cues) under (b). It also moves BIC to 47% for CUE.
   - The "not reproduced" outcomes hold in every run tried, but they are weaker evidence against the paper than they look.

4. **[affects a conclusion] deficit-specific-to-gain-pairs passes its criterion without its premises** (cell 56).
   - Both claims it depends on are not reproduced.
   - In task 4, 2v1 is not significant (p=0.090) and its deficit (0.050) barely exceeds that of 1v-1 (0.047).
   - In task 3, the loss pair -1v-2 has the smallest p (0.032), with VS lower. Task 2 shows a similar 2v1 deficit (0.062).

5. **[affects a conclusion] No single reading of the learning correlation reproduces all the learning claims** (cells 25, 34, 36, 38, 46, 54). fig3-null-vs-minus1 needs (b), while fig4 and fig5 loss-loss need (a). The control p values involved lie between 0.023 and 0.088. Any conclusion must name its reading.

6. **[affects a conclusion] The model-performance readings disagree** (cells 65, 71). Reading (a) supports the CUE match in 2v1 averaged over tasks, but not in task 3. Reading (b) does the reverse. The task 3 CUE bias under (a) is at most 0.003, so its significance has little practical meaning. The paper's own Fig. S5 shows VALENCE below behaviour in 1v-2, as the notebook finds.

7. **[does not affect a conclusion] Zero-token task 2** (cell 58). Counting null-cue choices gives 17.2%, and all four values then fall within tolerance. This probably explains the printed 17.5%, but the paper's text says "loss cue", so the outcome stays partial.

8. **[does not affect a conclusion] Undefined tests are scored as failures** (cell 99). For the share variant, Task under (a) is F=nan, but the printed verdict is "partially reproduced". It should say undefined.

9. **[does not affect a conclusion] Parameter recovery is only fair and not discussed** (cell 14). Medians for the loss cues are 0.084 (true 0.05) and 0.051 (true 0.03), and kappa is 0.374 (true 0.2). The simulation also ignores the zero-token floor.

10. **[does not affect a conclusion] Group df under (a) for learning rates and temperature are 17–20, not the printed 5** (`rate_anova`, `session_anova`). This comes from Prima lacking task 4. In my synthetic test the result did not depend on labels, and false positives were 5–9% at a nominal 5%.

11. **[does not affect a conclusion] Data departures are shown but not tested for sensitivity** (cells 6, 8, 10, 11).
    - 40 of Sparkles' sessions have hold times of 315–420 ms.
    - 21.5% of Sparkles' choices were acquired within 80 ms.
    - Few sessions have nine novel and three familiar blocks (none in task 4).
    - Cash-outs come after 4–6 trials, not 4–7.

12. **[does not affect a conclusion] Pairwise tests use the residual error without Monkey×Condition** (`loss_loss_pairs`). This follows `multcompare` as the criterion asks, but it makes the p values too small.

**Checks that passed**
- `_nll` and its gradient match my independent implementation of Eqs. 1–4.
- The notebook's own checks of `anova` against hand calculations agree.
- The archive lists 864 files, and the session counts per animal and task match cell 3.
- Treating image sets 10–12 as familiar is well supported: first-trial accuracy is 0.83–0.94, against about 0.5–0.6 for sets 1–9.
- Leaving out repeated novel sets is reasonable and makes no difference in the task 1 ANOVAs.
- I found no train/test leakage; nothing is cross-validated.

**Blocked claims:** none, so there was nothing to check for step 4.

## C. What I could not check

- **Loader and raw values.** I did not download data, so the eye-trace reaction times and trial fields rest on cells 3–6. A few raw trials printed beside their derived rows would help.
- **MATLAB equivalence on unbalanced data.** The notebook tests only a balanced design. Output from `anovan` on one real task would settle it.
- **The paper's Group error term.** Expected mean squares and synthesized weights for Group, plus runs with other nestings, might recover F(1,70) and F(1,31).
- **Learning-rate robustness.** Useful additions would be the group tests without sessions at a bound, tests on medians, and a table against the Fig. 6C and 6D values.
- **Reaction-time robustness.** The Fig. 7C/D tests without Sparkles' short-hold sessions and without acquisitions under 80 ms would show whether the familiar Task effect (p=0.056) depends on them.
- **Protocol rules.** `docs/protocol.md` was not among my materials, so I could not check how it treats several open readings or `depends_on`.
