**The claims file for `srinivasan-2023` is corrected and ready for an attempt (`ready: true`).** Only `claims/srinivasan-2023.yaml` changed, no existing ids changed, and nothing was committed. I did not look at the dataset's data.

Checker: `claims/srinivasan-2023.yaml: 49 claims, 47 quotes, 0 statistical values, 0 problems`

## Main correction
The file said the paper links no code and that the model code is not deposited. The Data Availability statement, found only in the journal XML, links it at figshare doi:10.6084/m9.figshare.23994708. I read version 1 and used it to settle many details listed as open. Where the code and the Methods disagree, the Methods stay the main reading.

## Changes by claim
- **`mouse-fig1f`, `mouse-fig1g`:** tolerances are now the printed SEMs. The main response window is 2.5 s, as in the code, no longer whichever reading matched best.
- **`mouse-fig1h`, `fly-fig1e`:** the printed "r" values are R². Response size in mice is measured above the threshold.
- **`mouse-table-e-fractions`:** the reason for the 10% tolerance was added.
- **`mouse-fig2e`, `mouse-fig2f`:** the least-squares fit is confirmed, and the scale of 0.24 is now judged.
- **`mouse-fig2g` (both), `mouse-fige-overlap`:** the plotted points include each odor paired with itself, now stated. The partial rule for the Gamma fit could not be met at zero, so I fixed it.
- **`mouse-fige-similarity-uniform`:** the count of 3 pairs is no longer a condition.
- **`mouse-figb` (both), `figb-mouse-more-variable`:** the plotted Fano factor is the squared CV, not the Methods' definition.
- **`mouse-figc-unreliable`, `mouse-fig4e`, `mouse-fig4g`, `fly-fig4df`, `mouse-figd-bias`:** cell sets, correlation method and windows now come from the Methods and code.
- **`mouse-fig5c`, `mouse-fig5d`, `mouse-figh`:** cell sets and the 10% groups are settled by the code.
- **Decoder claims (`mouse-fig5e`, `mouse-fig5f`, `mouse-figc-knn-svm`, `mouse-figc-auc`, `fly-fig5ef`):** unsourced settings were replaced with the code's. These were 100 random splits, shrinkage LDA, k of 1, 3 or 5, and a penalty of 1.
- **`mouse-fig6` claims, `mouse-figi-discrimination`:** a guessed learning rule was replaced by the code's formula. A comparison value of 0.81 that measured a different ratio was dropped.
- **`mouse-fig8`:** the rule on the largest shift failed on the paper's own data because of 7 frames. It now uses the 99th percentile, which is my choice, made after seeing those data.
- **`fly-table-d`, `fly-fig4abc`, `fly-fig6abe`:** fly counts, the line's intercept and the second dataset list were noted.
- **Four model claims:** the code location was corrected in all four, and code differences were named for the single- and multi-synapse claims.
- **New claim, `model-fig3c-feedforward-noise-implausible`:** this main finding had no claim. Noise in projection neurons alone must reach about 80 to 100%.

## What remains open
- **Printed values the paper's own data do not give:** Figure 2G prints 0.18 and 0.35 against 0.22 and 0.45. Figure 4G prints 0.33 and 0.009 against 0.78 and 0.059. I kept the printed values as expected, so these claims may fail for that reason.
- **Figure 6 odor pairs:** nothing explains how the 28 similar and 17 dissimilar pairs were chosen.
- **Decoder folds:** the Methods describe 5 folds and the code uses one split.
- **Model count:** the Results give 2,500 viable combinations and S1 Text gives 1,290.
- **Figure 6 fly datasets:** the legend and the Data Availability statement differ.
- **Code version:** the authors' commit of the helper-function submodule is unknown, so I read its current main.
- **Figures:** I did not view the images. I checked panels against legends, S1 Text and the source data files.
- **Cut-offs:** several are a reader's choice, and some were set after seeing the plotted values. The file says so.
