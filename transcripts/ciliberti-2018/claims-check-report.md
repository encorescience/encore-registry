The claims file is ready for an attempt, with the corrections below.

**Checker result:** `claims/ciliberti-2018.yaml: 37 claims, 32 quotes, 17 statistical values, 0 problems`. I ran it before and after my edits, and it gives the same line both times.

I recomputed every number taken from Tables 1 to 4, and all of them match the paper. That includes the totals 3506 and 1238, the joint share of 25.8%, and the six-epoch medians in Tables 2 and 3. Every one of the paper's main findings has a claim, and nothing comes from outside the paper.

**Changes, by claim:**
- **Opening comment, `reference-burst-counts`:** The Methods give the detrending span as "7.5 s (750 samples)", with a 2.6 s half-life. That only fits 10 ms samples, but the histogram uses 1 ms bins. The span is now named as open, with two readings: 750 bins of 1 ms, or 7.5 s. The criterion now says how the count is judged across them.
- **`reference-burst-durations`:** It had no criterion and left out the REST and RUN2 interquartile ranges the Results give. I added both.
- **`table1-bursts-per-epoch`:** The statement says RUN2 burst rates are higher than REST rates, but nothing tested that. I added the per-session comparison.
- **`latency-long-bursts`:** The statement now says "long reference replay bursts", as the paper does, in place of "long bursts".
- **`table4-rest-suboptimal`:** Table 4's gains equal the optimal correlation minus the Table 3 live correlation in five of the six epochs. I noted that this favours reading (b), the Table 3 live values.
- **`table4-run2-lower-mua`:** The threshold ("at least three times") contradicted its own explanation ("4.1 rounded down"). It is now stated as a choice made here. Which live rate to compare against (simulated, or Table 2) is named as open.
- **`figs1-3-run1-decoding`:** The error measure is now open between the median in-arm error the figure supplement plots and the median error over all estimates.
- **`fig1e-added-latency`:** The figure legend and the Methods define added latency differently. The criterion keeps the Methods' definition, because the quoted sentence is about the output pulse, and runs the legend's as a variant.
- **`figs1-2-stress-test-scaling`:** The statement says the 4-core machine performs like the 32-core one up to 24 tetrodes, which was untested. I added a comparison and marked its 10% margin as a choice.
- **`run2-false-positives-moving`:** The criterion took RUN2 only for the in-burst fraction without basis. The epochs are now open: RUN2 alone, or REST and RUN2 pooled.
- **`figs5-3-window-tradeoff`, `fig6a-latency-and-nonburst`, `figs6-1-sensitivity-drives-mcc`:** Ranges and bounds the paper does not give are now marked as choices made here.

**Still open (recorded under `checks`):**
- I could not read the linked analysis code, so the details the criteria take from it are unchecked. These include script names, the threshold sweeps, the percentile interval, the sharpness window and the MUA threshold units.
- The Abstract and Introduction claim average sensitivity and specificity over 70% and content accuracy over 95%. The table means are 0.66 for specificity and 0.93 for accuracy. The claims follow the Results medians instead, which the tables do reproduce.
- Several criteria rest on thresholds the paper does not give: 10% in two places, one quarter, five laps, and |r| < 0.5. Each is marked as a choice.

The file is ready (`ready: true`). Nothing is committed.
