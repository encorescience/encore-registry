**Checker result:** `claims/peng-2018.yaml: 31 claims, 27 quotes, 9 statistical values, 0 problems` (30 claims and 0 problems before my edits).

**The file is ready for an attempt** (`ready: true`). I checked it against the full text, the supplement and Figures 1 to 9. The stored text has no main figures, so I read those in the publisher's open PDF. Quotes, statistics, expected values and both trial tables agree with the paper. I didn't look at the dataset, and nothing is committed.

**Changes to statements**
- **fig6-innocuous-no-modulation:** it said neither drug changed the response. The paper says only that no clear modulation was seen. The criterion now also notes that the Figure 6 axes say "normalized".
- **fig5c-min-t-morphine-vs-placebo:** added "significantly", as in the paper.

**Changes to criteria**
- **fig4c-morphine-60min-attenuation:** corrected a false claim that the pre-scan value is -1 by construction. That holds for single channels, not for the four-channel average that is tested.
- **fig7-s1-channels:** the Figure 7 axis is labelled normalized, which the file had missed. I added two readings, the missing outcome and the dependence on `s1-responders`.
- **fig3a-innocuous-weaker, figs15-rating-no-effect, figs1-vas-not-significant:** filled in results that had no outcome or were not judged. figs15 also shows the placebo visits as a variant.
- **fig3b-lateral-pfc-no-response:** the 7 to 10 s window is now marked as an assumption.
- **s1-responders:** the cluster may be required in one or both pre-scans; both readings are named.
- **fig8c-s1-morphine-attenuation:** now says the paper names the test for 30 min only.

**Additions**
- **figs11-hbt-s1 (new claim):** Supplementary Figure 11 was neither claimed nor listed as left out.
- **Header:** added the evidence favouring a one-tailed between-visit test, and the reason the match to plasma concentration is not a claim.

**Still open**
- **Not given in the paper:** the artifact thresholds, the extent of the BA 10 and S1 areas, and which three subjects were discarded. The file names readings for each.
- **s1-responders:** a "clear" S1 increase is undefined, and reading (b), any positive mean, is a low bar.
- **fig3a-noxious-ba10-decrease:** its p < 0.05 is both the finding and the channel selection rule. I kept it under `statistics`.
- **Supplementary Figure 15:** the panel titles contradict the legend. The file follows the legend.
