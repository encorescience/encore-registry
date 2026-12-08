I checked the claims file for yang-2025-integrator and corrected it. I'd call it ready for an attempt, and I set `ready: true`.

**Checker result (after my changes):** `claims/yang-2025-integrator.yaml: 36 claims, 36 quotes, 42 statistical values, 0 problems`. It said 47 statistical values before; the difference is the five entries I removed (below).

**Changes, by claim:**
- **fig2d-trial-history-regression:** I removed the statistics entry (p < 0.05, 30 mice), because the paper reports no test for Fig. 2d. I corrected the Methods paragraph cited. I also reworded reading (iii), which wrongly said the Statistics section names a signed-rank test for this figure.
- **ed2-single-cell-ramping:** I dropped the reading "37% of all neurons". The text says "37% of these", and the legend's "about a quarter" matches 59% × 37% = 22%, so the legend supports the other reading.
- **fig3bcd-population-scaling:** corrected the Methods paragraph. The criterion now says its slope measure and its four-of-five bound are set here; the paper gives no test.
- **ed4-alm-str-coupling, ed4-trial-history-predicts-slope, fig6-onset-and-hazard:** I removed per-session significance thresholds recorded as statistics. They only count sessions, so they are method, and they now sit in the criteria. I also corrected the source and Methods paragraphs of ed4-trial-history-predicts-slope, and named its pre-cue amplitude window as open.
- **ed2k-iti-predicts-lick:** the tolerance was 4.0. The larger side of the paper's interval (19.4 to 26.5 around 22.8) is 3.7, so I changed it to 3.7.
- **ed2l-trial-history-encoding:** all eight p-values compare the switching and constant delay conditions, and are uncorrected; the file mostly labelled them only by window. I fixed the labels. The rule "at least five of eight" had no source, so I replaced it with the paper's Bonferroni-corrected comparison. The legend doesn't say whether the correction is over 4 or 8 comparisons, so both readings are named.
- **ed5d-trial-history-mode-predicts, ed5k-cue-intensity, ed9-feedforward-models:** corrected which paragraphs the sources point to.
- **fig4fghi-alm-recovery:** the statistic's label now says it is an across-trial correlation, tested across sessions.
- **ed11-rewind-direction:** corrected which states are excluded: those whose control vector points towards zero. The criterion now says its median-angle rules are set here.
- **ed6-effect-attenuation, ed12-weak-alm-silencing:** parts of each statement had no test in the criterion. I added the post-silencing lick test (Extended Data Fig. 6b) and the V-shaped decay and recovery (Extended Data Fig. 12d).
- **fig5hk-str-rewind, ed1-network-models, ed9-feedforward-models:** the criteria now say which bounds were set here, not taken from the paper.

**Still open:**
- The Supplementary Information was not supplied, so fig2c-block-adaptation's switch-time measure and suppfig7-d2-and-dms rest on the main text alone.
- There was no PDF, so the time windows of Extended Data Fig. 2l and the bilateral p-values of Fig. 5d, which appear only on the figures, could not be read.
- Several criteria use bounds the paper does not give: fig5cd-unilateral-half, ed7c-alm-decodability-recovers, fig5lo-alm-rewind and fig2c-block-adaptation. Each says so.
- I did not re-read the paper's code during this check.

All 36 ids are unchanged and the paper's main findings each have a claim. I made no commit.
