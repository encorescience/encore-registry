**The claims file is ready for an attempt** (`ready: true`).

Checker result: `claims/gherman-2018.yaml: 46 claims, 45 quotes, 30 statistical values, 0 problems` (same result before and after my edits).

I read the full text and Supplementary file 1. I also read the authors' plotting script, `plot_code_Sep2018.m`, whose archive md5 matches the one in the file. I did not open the deposited data, the group maps or the dataset. No claim ids or expected values changed. Every main finding has a claim, and every claim comes from this paper or is marked as a registry link check.

## Changes by claim
- **`fig4a-ratings-positive-decision`, `ratings-negative-decision`, `fig4b-ratings-negative-rating-phase`**: the statements left out regions named in the quoted sentences, so I added them:
  - amygdala/hippocampus
  - anterior insula/frontal operculum
  - occipital and middle temporal regions
- **The three claims above and `ratings-positive-rating-phase`**: the statistics gave only the cluster threshold. They now name the peaks that passed and the printed range of peak Z.
- **`fig5-vmpfc`, `fig5-precentral`, `fig6-ppi`**: the statistics now name the clusters that passed, and say no Z or size is printed.
- **`vmpfc-not-in-ratings`**: an effect of either sign now counts, because the paper gives no sign.
- **`vmpfc-not-in-ratings`, `rating-phase-no-vmpfc`**: the location of any overlap is now reported.
- **`fig5s1-pcc-without-ratings`, `fig5s3-regressor-correlation`, `fig5s5-out-of-sample-regressor`**: statements reworded to match what the paper says.
- **`fig2g-repeat-same-direction`**: averaging the repeat probability is now cited to the code, because the Methods wording differs.
- **`fig2g-repeat-same-direction` and the two `repeat-no-…` claims**: how correct and error trials are balanced is now named as open.
- **`fig6-ppi`**: the passage on choosing seed voxels had been misdescribed. It is now quoted, and I added a fourth reading based on time course correlation.
- **`component-stimulus-duration`, `rating-phase-no-vmpfc`, `fig5s4-separate-phase-glms`**: choices the file made itself are now labelled as such.
- **Opening comment, M5**: accuracies are now said to be fractions, and equation 4 is noted as garbled in the supplied text.

## Still open
- No PDF was supplied, so I could not see equation 4 or any figure.
- The paper prints no p-value per cluster. The p < 0.05 entries are its corrected threshold, kept because passing it is the reported result.
- The paper does not say whether its "relevant VMPFC cluster" includes the part in the ventral striatum. An overlap found only there would not clearly contradict it.
- The 8 mm margin, the three-quarters and one-half rules for peak tables, and the atlas regions are the file's own choices, and it says so.
- The 162-voxel limit came from permutations of positive effects only, but the paper also applies it to negative ones. The criteria follow the paper.
