**The claims file for `burleigh-2023` is ready for an attempt** (`ready: true`), after corrections to the criteria and opening comment. No claim id, quote, statistic or expected value changed.

**Checker:** `claims/burleigh-2023.yaml: 55 claims, 53 quotes, 80 statistical values, 22 problems`

All 22 problems are p-values that are not in the article text. I found each one in the supplement, as recorded, in tables held as images or in sections 2.2.5 and 2.5.5. The printed Bayes factors, and the t-test p-values I recomputed, follow from the printed t values, allowing for rounding.

**Changes**
- **Opening comment, slip 5:** only one SCR comparison is mislabeled as BF01 in the supplement, not two.
- **Opening comment, R1:** I added a rule for claims marked "(R1 a)" when the four excluded people cannot be identified.
- **Opening comment, M5 (new) and M2 (c):** the paper does not say which space the classifier's voxels come from. This is now named as open, with a main choice and a variant. M2 (c) is reworded to match.
- **`fear-other-pairs-not-different`:** the criterion left out the imagined CS- between phases. It is added, noting that the paper prints no value for it.
- **`fear-bayes-acquisition`, `fear-bayes-generalization`:** it was unclear what to conclude when both values are outside tolerance but above the evidence bound. This is now partially reproduced.
- **`wholebrain-imagery-acquisition`:** matching the peak alone no longer counts as reproduced, because the finding is a cluster spanning three regions. Partial matches now have an outcome.
- **`habituation-imagery-conjunction`:** "before conditioning" is now "in the habituation/practice runs", since the second phase's habituation follows the first phase's conditioning. Finding only one visual region now counts as partial.

**Still open**
- The right anterior insula map from Greening et al. (2022) is not printed or linked in the paper. Without it, the claims marked `with_inputs` cannot be judged as the paper tested them.
- The Harvard-Oxford atlas has no anterior insula label, so the whole-brain criteria use the whole insular cortex.
- The text and Table S2 disagree on the direction of one effort difference. It is reported, not judged.
- The main choice in M5 rests on the usual size of the amygdala, not on a number in the paper.
- The Discussion mentions no univariate amygdala effect, but the Results report no such test, so I added no claim.

The paper's main findings each have a claim, and no claim comes from another source. I did not see the main figures, as no PDF was supplied. I did not open the dataset, and nothing was committed.
