**Checker result**
- Main text only: `26 claims, 26 quotes, 40 statistical values, 9 problems`.
- All nine are p-values in `rt-other-pairs-null` and `fig3-vs-other-incentives-similar`. They are printed only in Supplementary Tables 1 and 2, and I read all nine there.
- With the supplement's text added, the result is `0 problems`.

I also compared the code details the file cites with the paper's repository at the recorded commit. They hold, apart from the gaps corrected below. No statement, quote, statistic, expected value or claim id changed.

**Changes, by claim**
- **`fig3-vs-condition-effect` and header V** (also applies to the three claims on pairs of conditions):
  - The file did not say that the code never extracts Small Gain and Small Loss z-stats. It derives them as the Large Gain (or Large Loss) z-stat minus the z-stat of the large-minus-small contrast, which is not the response to the small condition.
  - Each condition's own z-stat stays the main result, as the Results describe. The derived values are now a variant that must be shown, because the printed Figure 3 statistics appear to rest on them.
- **`teps-subscales-correlated`**: the paper does not say which participants r = .55 covers. Everyone with TEPS scores, as in the code, is now a second reading beside the final sample.
- **Header F** (connectivity claims): the response function was described from the activation template only. The connectivity template uses the double gamma for Neutral too, and the file now says so.
- **Header, inconsistencies**: I added the unclear end of the Results sentence on the LL>N slopes. The claim itself agrees with Supplementary Figure 2 and is unchanged.

The main findings all have a claim, and no claim comes from outside this paper.

**What remains open** (recorded under `checks`)
- The 46 participants are not listed, and the paper gives both 46 and 48.
- The ventral striatum mask's probability threshold is not given, and the mask file is not in the repository.
- The code does not say how its old and new reaction time measures differ.
- No source gives the model that tests moderation by consummatory pleasure, so the three readings stand.

**Ready for an attempt:** yes (`ready: true`). The open points are named in the file, with readings where the choice could change an outcome. Nothing was committed or pushed.
