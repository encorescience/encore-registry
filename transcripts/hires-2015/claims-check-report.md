I checked the claims file and corrected it. It is fit for an attempt (`ready: true`).

**Checker result:** `claims/hires-2015.yaml: 45 claims, 42 quotes, 16 statistical values, 2 problems`. Both problems are false alarms. The flagged p-values (2.30e-5 in fig3c-touch-spikes-l5 and 1.0e-5 in fig5-modulation-correlations) appear in the paper exactly as recorded; the checker misses them because of the trailing zeros. The file parses and every quote matched.

**Changes, by claim:**
- **table1-l4-outside:** the Table 1 row has 18 values, but the file listed only 15 and its rule counted 17. I added the missing median latency (18 ms, 10% tolerance) and listed the two zero medians for spikes per touch, so the rule now counts 18.
- **fig3c-touch-spikes-outside:** the arithmetic was wrong. With 10 cells and a median of 3.6%, at most five cells can be at 0%, not four. The conclusion still holds: the six cells without a latency were not all set to 0%.
- **text-whisking-rates, whisking-rate-l4-no-change, whisking-rate-l5-increase, table1-l4-c2:** the file treated "do whisking periods include touch?" as open. The Methods settle it: whisking epochs exclude touch, and touch is added only to define exploration time. I replaced that with the question the paper does leave open: whether the licking and 70 ms post-touch exclusions also apply to whisking time. The paper states them only for whisking cycles.
- **fig3c-touch-spikes-l4c2 and the claims built on it:** the touch window starts at a latency taken from a spike histogram around touch, and the file did not say which one. The Figure 3 supplement legends say the windows were computed from all touches. I added this as an open detail, with all touches as the first reading and first touches as the second.
- **fig6d-not-refractory:** the Results say "a median refractory period of 2.3 ms", which allows each cell its own minimum spike interval (median 2.3 ms in Table 1). The file had fixed 2.3 ms for every cell, so I added both readings.
- **example-cell-ff-around-touch:** the file gave two pass rules without saying where they came from. I added the sources. The "within 0.1 of 1" bound is the protocol's 10% of the paper's approximate value. The "below 1 at the peak" rule comes from the Results and Figure 6A.

**Still open:**
- **whisking-rate-l4-no-change:** the file records the Wilcoxon signed rank test for L4, but the paper names that test only for L5, in the same sentence.
- **l5-higher-rates:** the paper reports no test. The rank-sum test and the rule for a partial result were added by whoever wrote the claims.
- **latency-determinable:** the 0 to 50 ms search window is borrowed from the paper's decoding methods; the paper gives none for latency.
- **Rules carried over from the earlier check:** these also come from the claims writer, not the paper:
  - the all-values rule for the Table 1 claims;
  - which cells and touch groups are judged in fig6s1b-clusters-less-variable;
  - the comparison rules in fig6d-not-refractory;
  - what "poor" means in fig4a-touch-detection-outside;
  - the ordering condition in fig3d-phase-only.

Every main finding of the paper has a claim, and none comes from outside the paper. I added the check entry dated 2026-12-14, nothing was committed, and the file contains no em dashes or "rather".
