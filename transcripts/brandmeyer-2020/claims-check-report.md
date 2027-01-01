The claims file for `brandmeyer-2020` is ready for an attempt (`ready: true`). I made seven corrections, including one added claim, and left five points open.

**Checker result:** `claims/brandmeyer-2020.yaml: 23 claims, 21 quotes, 23 statistical values, 4 problems`

The four problems are the p-values of `fig7-nback-rt-means` (.004, .04, .07, .03). They are printed only in the image of Figure 7, and I confirmed them there. All quotes pass. I also checked the file against Figures 5 to 8 and the 2017 feedback script.

**Changes by claim**
- **`training-theta-increase-vs-sham` (added):** the Discussion says theta rose over sessions 1 to 8 compared with controls, and no claim covered this. Its criterion uses the slope t-test and the ANOVA planned in the Methods.
- **`training-theta-session-difference`:** the statement fixed "sessions" as the six blocks of a day, while the criterion also accepts days. I removed that gloss.
- **`fig5a-sham-no-theta-trend`:** percent change is now said to be of log power, marked as an assumption. Before, the deciding test was open.
- **`nonresponders-quarter`:** the note that the "total power" rule cannot give three participants now covers all 24 participants, not only the group of 12.
- **`fig6-nf-spectra-pre-post`:** I added the online filtering and cleaning step from the Methods.
- **`table1-nback-correct-no-group-effect`:** I removed a conclusion about accuracy that the paper does not draw.
- **Header:** the theta measure now has its filter type, artifact-rejection settings and dB scale. It also notes that the Discussion gives a different band (4-7 Hz), and that the Figure 7 p-values do not fit contrasts with a single error term.

**Still open**
- **Figure 7:** the test behind the p-values is not named. With one shared error term, all four may be impossible to match at once.
- **Added claim:** the paper reports no statistic for it, and may mean only the two correlations of Figure 5A.
- **Non-responders:** the text and the Figure 5 legend give different rules.
- **Figure 8:** the electrodes are read off a small map. The epochs, spectral estimate and permutation statistic are not given.
- **Training data:** the paper points to ds001787, not ds004350, and no public source for the training recordings is known. The training claims may turn out to be blocked.
