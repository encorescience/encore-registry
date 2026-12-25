The claims file for `taswell-2018` is fit for an attempt. I corrected several criteria and one incomplete claim, and marked it `ready: true`.

**Checker:** `claims/taswell-2018.yaml: 53 claims, 53 quotes, 104 statistical values, 0 problems`

I read the paper's text, all its figures and the supplement. Every recorded statistic matches the paper and is a result, not a threshold. Every main finding has a claim, and none comes from outside the paper. I changed no ids or recorded statistics.

**Changes, by claim**
- **Accuracy ANOVAs (8 claims on fig2 to fig5, 4 on figs1 to figs4):** Reading (a) left out the random Monkey by Condition by Trial term. The printed Condition by Trial denominators (38, 398, 135, 313) need that term, so I added it.
- **Claims of absence:** This covers fig2, fig3, fig6c, inverse temperature, autocorrelation, fig7ab, fig7cd, and the Group by Condition part of figs2 to figs4. They left two ANOVA readings standing, but the protocol judges absence on the paper's own test. They are now judged on (a), with (b) as a variant.
- **`fig7ab-aborts-no-group-effect`:** The outcome ignored the "no task interactions" half of the statement. Group by Task now counts.
- **Four fig6ab claims and `figs5-other-fits-unbiased`:** I added the Monkey by Model vs. Behavior error term that the printed F(1,5) requires.
- **Four fig6ab claims:** Averaging tasks of 12 and 18 trials per condition is now named as open.
- **`fig5-no-single-condition-group-effect`, `deficit-specific-to-gain-pairs`:** The F(1,5) was cited as if printed for task 4. It is now cited as task 3's, with 4 denominator degrees of freedom for task 4's six animals.
- **`bic-prefers-cue-model`:** I added that the CUE model was more often best in every animal, and the 57% printed for each group.
- **Header:** I noted that the Discussion and Results conflict on loss-loss learning in tasks 2 and 3.

**Still open (the paper does not say)**
- Whether model performance means fitted probabilities or simulated choices.
- The level and coefficient of the learning correlation, and whether the loss-loss tests in tasks 3 and 4 use the correlation or accuracy against chance.
- What the zero-token percentages are a percentage of.
- How reaction time is defined.
- Results for the additional models i to iii. `other-models-no-better` covers only the separate inverse temperature for losses.

The criteria name the allowed readings for the first four. All five are recorded under `checks`. Nothing was committed or pushed.
