I wrote `claims/ciliberti-2018.yaml`. The quote checker reports 37 claims, 32 quotes, 17 statistical values and 0 problems. Nothing was committed.

**Text read.** The version of record, PMC6207426, as JATS XML from Europe PMC. This covers the Results, Discussion, Methods, all figure and figure-supplement legends, and Tables 1 to 4. The paper has no separate supplement, so nothing the results rest on is missing. There was no PDF, so no value was read from a figure. One cell of Table 1 (dataset 2 REST replay bursts) is garbled in the text as "68b) F"; I recorded it as 68, which the totals in the Results fix.

**Code read.** The paper's analysis code, from its archived copy `elifesciences-publications/Ciliberti_Elife2018_RealTimeReplay` at commit d29a411. I did not read the Falcon server; the analysis code reimplements its classifier in `simulator.py`. The code settles several details:
- The sessions dated 2017-08-23, 24 and 25 are datasets 1 to 3.
- The MUA threshold is in SD above the RUN1 MUA mean.
- The parameter grid is 0 to 12 in steps of 0.25 SD (MUA) by 0 to 1 in steps of 0.05 (sharpness), with a 75 ms lock-out.
- The scoring rules for split joint events.
- The speed analysis uses RUN2 only.
- The latency "90% CI" is the 5th to 95th percentile of the latencies, not an interval on the median, so I used 10% tolerances.

**Claims.** 37 claims: 32 with quotes, 5 inferred from Tables 1 to 3. Two claims record statistics: the χ² test of the MCC (χ² > 50, p < 2×10⁻¹²) and the Fisher z comparisons of Table 4 (p < 0.001 and p < 0.01 for REST; RUN2 not significant). The three latency claims record the paper's printed "90% CI" intervals as intervals. Every claim has expected values or a criterion. For values printed to two decimals, the tolerance is at least 0.005.

**Open details and the readings named for each:**
- **Which "test dataset" Figure 1c used:** any of the three sessions. The compression levels plotted are read as 1, 1.5, 2 and 2.5.
- **REST and RUN2 summary values for FOR, FDR and content accuracy:** either the median over the three epochs of that type, or pooled confusion matrices. The medians match the text for FOR and FDR. For content accuracy, the median gives 0.99 for RUN2 where the text says 0.95, so pooling is likely there.
- **"Long reference replay bursts":** all detected bursts over 100 ms (the Figure 4 legend) or replay bursts over 100 ms (the text).
- **Table 2 latencies:** all detected bursts or true positives only.
- **N in χ² = N×MCC² and in the Fisher test:** the sum of the confusion-matrix cells or the number of bursts. For the Fisher test: one- or two-sided, and whether the live MCC is the simulated value or the Table 3 value.
- **Reward platform in linear position:** beyond the 90 cm arm, or the last 20 cm of each arm.
- **Burst rate denominator:** epoch length or recorded time.
- **Epoch for Figure 1d and the Figure 5 supplements:** taken as dataset 1 REST (from the code's config) and dataset 2, with the other epochs shown.
- **Integration-window grid and the thresholds used there (Figure 5, supplement 3):** live or optimized thresholds.
- **Burst detection:** the code's config differs from the Methods (5 ms bins, no smoothing, no detrending). The Methods govern and the code's values are a variant.

**Qualitative words with no number in the paper.** "Small", "very few", "a few laps", "largely unaffected", "dramatically", "low correlation" and "low" stress-test latency got thresholds that I chose, and each criterion says so. Every one of these choices is the reader's, not the paper's.

**Missing from the paper.**
- No code computes the χ² or Fisher tests; they come from the Methods alone.
- The Methods' equations are lost in the flattened text, but their content is restated in words and in the code.
- The stress-test recordings may not be in hc-19; that claim leaves this to the author.
- Values shown only in figures are not recorded.
