**Checker's result line:** `claims/abadchi-2020.yaml: 38 claims, 38 quotes, 46 statistical values, 8 problems`

All 38 quotes match. The 8 "problems" are p-values the checker could not find in the text:
- Six are in the text as powers of ten, and I confirmed them by reading.
- Two (below 1e-9 and 1e-7) are printed only in the image of Figure 6, supplement 1B ii. I read the figure images on the publisher's site.

**Changes by claim**
- **Opening comment, M8:** two open details are now named: the length of the peri-SWR trace, and whether later ripples in a bundle count as events.
- **fig1c-voltage-tracks-lfp:** Pearson is marked as a standard choice.
- **fig1s2-emg-pupil:** the 50 ms limit for "zero lag" was not in the paper, so 1 s is now a second reading. The peak must also be positive.
- **fig2s5-unrestrained-lfp:** M2 was counted as somatomotor, but Figure 2C i does not include it. Both groupings are now readings.
- **fig2s2e-intervals-not-poisson:** intervals under 50 ms are left out, because SWR detection removes them by construction.
- **fig4b-wave-direction:** the statement and quote had left out that directionality weakens laterally. I added this with a test, and cited the p-values from supplement 1C.
- **fig5a-negative-ai-proportion:** a significant result outside tolerance had no outcome; it is now partially reproduced.
- **fig2s3, fig3s1, fig5s2 and fig7s2 (conditions-similar):** finding none of the paper's exceptions (or, for fig7s2, only some) had no outcome; it is now partially reproduced.
- **fig6s1-rsc-follows-mua-quartiles and fig6s2-conditions-similar:** p-values printed in the panels were missing and are added.
- **fig6b-other-regions-follow-mua:** new claim. The Results say the effect generalizes to other neocortical regions, and no claim covered it.
- **fig7c-bundled-in-rsc-quartiles:** the legend's single p fits QR1 only, since QR4 carries four stars. This is noted in the claim.

**Still open**
- **fig5s3-no-delayed-activation:** the paper judges this by eye, so there is no decision rule. The author must state an assumption or block the claim.
- **Asymmetry index:** the paper does not say how the RSC signal is kept from going below zero. The reading that subtracts the minimum is inferred.
- **Thresholds:** none are given for bundled ripples, neocortical peaks or up- and down-states. The readings are borrowed from SWR detection.
- **Condition comparisons:** the paper names no test. The rank-sum test is inferred, and the five printed p-values match its exact values.

**Ready:** yes. The check entry is recorded with `ready: true`, and nothing was committed.
