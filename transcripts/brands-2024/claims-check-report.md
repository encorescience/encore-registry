**Checker:** `claims/brands-2024.yaml: 30 claims, 30 quotes, 19 statistical values, 0 problems` (28 claims and 0 problems before my edits).

I checked every claim against the full text, Figures 3 to 9, the supplement figures and tables the file relies on, the review replies and the authors' code. I did not open the dataset. No expected value, recorded statistic or claim id needed correcting, and every claim comes from this paper.

**Changes by claim**
- **`fig4c-lotc-more-sustained-than-votc` (new):** the Discussion states this finding and Figure 4C stars it at 67 and 267 ms, but it had no claim.
- **`fig8c-dn-overestimates-nonpreferred-recovery` (new):** the Results state that the model overestimates recovery for non-preferred stimuli at short intervals, but it had no claim.
- **`s2-single-stimulus-independent-of-preference`:** the statement now includes the DN model and "overall", as the quoted sentence does.
- **`fig4-dn-predicts-response-shape`:** the "five of six durations" margin is now marked as not given by the paper.
- **`fig7c-exponent`:** I added more evidence that the Figure 7C panels may be mislabelled: the sigma interval passes the code's upper bound of 1.
- **`s7-s8-preference-effect-by-threshold`:** I added the model's differences read from the figures.
- **Shared methods in the header:**
  - Added the reported epoch rejection and electrode inclusion rates, as checks.
  - Noted that S2 Table and the Methods disagree on PHC1 and PHC2.
  - Added code variants: extra trial exclusions before fitting, electrodes that prefer scrambled images dropped, and means plotted where the legend says medians.
  - Noted that d' has no stated time range.
  - Noted that the Figure 3B legend also allows scaling the prediction.

**Still open** (recorded under `checks`)
- The text and Figure 7C disagree on the direction of the exponent n. The claim follows the text, and only the authors can settle it.
- Six electrodes were assigned by hand and are not named, so no rule recovers all 79.
- The paper does not settle the broadband bands kept, the time base of the z-score and d', or the fit residual. The header lists the possible readings.
- The paper defines no measure for sustained level, second-response decay, normalization-pool rise or offset response. The criteria use stand-in measures and say so.

**Ready:** yes, `ready: true`. Nothing was committed or pushed.
