**Checker result:** `claims/campbell-2023.yaml: 25 claims, 24 quotes, 33 statistical values, 0 problems`

**Ready:** yes. I recorded `ready: true` under `checks`. No claim ids, statements, quotes, statistics or expected values changed; the corrections are to the criteria and the opening comment.

## Changes by claim
- **Opening comment:**
  - The last four exclusions are worked out as three hazardous drinkers and one control.
  - It now notes that the paper says "five categories" but lists six, and that the race counts fall short of the group sizes.
  - It also sets out the arithmetic behind the points below.
- **`demographics-groups-matched`, `audit-bdi-group-difference`, `alcohol-image-ratings`:** added a robust test as a reading, because the Methods say robust variants were used where group was a predictor. For the ratings, averaging over six images is now marked as a standard choice; the paper does not state it.
- **`fig2a-exploration-peaks-post-insertion`:** the means are now taken within each group.
- **`fig2a-exploit-more-than-explore`** (its readings are shared by `fig2a-explore-more-than-worst` and the Figure 2B claims): added the reading where a tied option counts as both best and worst. The printed differences and Supplemental Figure 1 together put the three choice probabilities above 1, which this reading can explain.
- **`fig2b-hd-explore-alcohol`, `fig3-hd-p3a-alcohol-exploration`:** the printed p-values match uncorrected ones, so the uncorrected p is also shown.
- **`fig2c-hd-higher-alcohol-bonus`:** corrected and uncorrected p are now named readings, since they can give different outcomes here.
- **`fig2c-bonus-group-cue-interaction`:** cites the passages on joint or separate fits, and shows the main effects.
- **`pomdp-fit-choice-correlation`:** added Spearman beside Pearson, and noted that the printed interval is too wide to be one for the mean.
- **`bonus-iev-coefficient-correlation`:** the criterion now says the statement is a reading, because the paper does not name the variables.
- **Three-way P3 claims (Figures 3, 4 and 5):** direction follows the paper's words, and the signed values are shown beside it.
- **`fig4-bonus-p3a-stronger-alcohol`:** removed the "average over groups" reading, because the paper prints that average separately (0.078).
- **`fig4-bonus-p3a-hd-only`:** replaced the earlier guess of 0.11. If the interaction is treatment coded, the paper's numbers imply 0.116 in one group and 0.04 in the other.
- **`fig5-bonus-p3b-no-relation`:** an effect in controls alone no longer fails a claim about hazardous drinkers.

## What remains open
- **Which group has the 0.04 in Figure 4:** the paper's words imply controls, but the coding that fits Figure 2 would imply hazardous drinkers.
- **Signs of the P3 interactions:** under that same coding, the printed signs contradict the paper's words.
- **P3 amplitudes to non-alcohol cues:** the abstract says the groups did not differ, but no test is reported, so there is no claim for it.
- **Details missing from the text:**
  - the POMDP equations and parameters
  - what was correlated to give M = 0.737
  - the EEG baseline and rejection rules
  - the variables used for the Mahalanobis outlier step
- **Not checked:** the images of Figures 1 to 5 were not supplied, and I did not read the code deposited with the dataset.
