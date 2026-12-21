I checked `claims/locatelli-2021.yaml` against the paper and the file is ready for an attempt. The only problem the checker reports is one p-value it can't match because of a garbled glyph; I confirmed it by reading.

**Checker result:** `claims/locatelli-2021.yaml: 30 claims, 30 quotes, 62 statistical values, 1 problems`. The problem is `fig5a-calcium-hyp-greater` p = 3.7e-6: the text prints it as "3.7e�6", with the minus sign lost. Read by hand, the value is right.

**Changes, by claim:**
- **golgi-passive-properties:** the criterion described an "IV" protocol and a -70 mV holding for the voltage steps as if from the Methods. Both came from the dataset description; the paper only says "responses to voltage steps". The holding potential is now marked open, with -70 mV as the reading.
- **golgi-resting-potential-firing:** the quote now runs on to the Vm value (-50.0 mV) the claim rests on. The criterion now says the 1 to 10 Hz firing range is one of the features the paper used to identify Golgi cells, so it is also a selection rule.
- **fig1c-isolated-mepsc-latency:** the "every pulse of a 50 Hz train" reading came from the dataset description, not the paper, which used single stimuli at 0.1 Hz. It is now a variant that does not count toward reproduction.
- **fig1c-multimodal-latency:** assigning later peaks by their order within each cell was not the paper's method. How peaks are grouped across cells is now open, with two readings: order within the cell, or the nearest reported group latency. The criterion now names the 85 cells (85 plus 8 with isolated d-EPSCs makes the 93).
- **fig1c-isolated-depsc-latency (new claim):** the 8 cells with isolated d-EPSCs and their peak latencies had no claim, although Figure 3 uses such cells.
- **fig3ab-isolated-inputs:** now depends on the new claim.
- **fig2d-ratio-no-correlation:** the paper does not say which cells make up n = 8 (LTP) and n = 12 (LTD), and those counts match no group in Table 1. This is now marked open, with a reading and a variant.
- **fig6cd-apv-ltd-intact:** the d-EPSC LTD (printed p = 0.05) was in the statement but not required. It is now required at p <= 0.05, with a partial outcome if it fails. Whether "LTD magnitude against control" means the m-EPSC or the d-EPSC is now open: m-EPSC is the reading, following the Figure 6C legend, and d-EPSC a variant.
- **Opening comment:** added that the D-APV LTP group has n = 6 in the Results and n = 5 in Table 1. The Table 1 ANOVA degrees of freedom fit n = 6.

All changes and open items are recorded under `checks` with `ready: true`. Nothing is committed.

**Still open:**
- The Fig. 5A p-value above, which the checker cannot match.
- **fig7ab-blockers-basal:** two printed results don't fit their paired t tests (mibefradil m-EPSC -6.5 ± 1.5%, p = 0.16; nifedipine d-EPSC -16.8 ± 1.36%, p = 0.7). The claim is judged on the tests alone, so its outcome does not depend on these numbers.
- **Table 1:** the drug labels appear swapped against the Results, with nifedipine at -58.2 mV and mibefradil at -43.5 mV. I could not render the PDF to tell whether this is just how the table's columns were extracted.
