**Checker result:** `claims/uhlmann-2020.yaml: 25 claims, 24 quotes, 25 statistical values, 0 problems`. It gave the same line before and after my edits.

**The file is ready for an attempt** (`ready: true`). I found no wrong number, quote or source, and every main finding has a claim. The printed p-values and effect sizes follow from their F and t values, apart from the preparatory-session slope effect size that the file already flags. I also confirmed the file's main Psignifit4 defaults in that toolbox's code at the cited commit.

**Changes, by claim**
- **`table1-passive-over-active`**: the statement names peaks in the left superior frontal gyrus and right superior parietal lobule, but nothing tested them. I added both from Table 1 (T = 6.57 and 6.41, tolerance 10%) to the statistic, expected values and criterion.
- **`fig5b-interaction-pattern`**: the criterion cited the Figure 5 legend for extracting eigenvariates from the contrast images, but the legend does not name the images. This is now stated as an assumption, with its reason.
- **`interaction-not-in-sensory-areas`**: the criterion did not mention the right superior temporal gyrus. That region is suppressed in Table 1 and has an interaction local maximum in Table 2 (T = 3.34). The criterion now says why it does not affect the outcome and asks for the result there to be shown.
- **Opening comment**: it now says that the counts separating full from partial reproduction are the file's own judging rules, not the paper's.

**Still open, because the paper does not say**
- **Psychometric fits:** whether the asymptotes were free or fixed. Both readings are named.
- **Group fMRI model:** whether it had a subject factor. The printed T = 3.19 fits a model without one, but that is an inference.
- **Movement durations:** which session they come from. Both readings are named.
- **Sensory areas:** which regions count beyond the Discussion's examples. The paper also reports no separate test for that claim.
- **Figures:** no PDF was supplied, so the plots were not compared with the claims. No expected value rests on a plot.

The new check entry is at the end of the file. Nothing was committed or pushed.
