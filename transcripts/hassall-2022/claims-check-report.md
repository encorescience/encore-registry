The claims file for `hassall-2022` is ready for an attempt (`ready: true`), after eight corrections or clarifications and three added claims.

**Checker**
- On the main text plus the SI text, which I extracted from the PDF: `35 claims, 32 quotes, 96 statistical values, 0 problems`.
- On the main text alone, it lists 78 values as not found. All of them are confidence bounds printed only in the SI tables. The original file gave the same 78.

I also read the SI pages for Figs. 3 to 6 and 9, and the paper's code at the commit the file cites. The statistics, expected values and tolerances match the paper.

**Changes, by claim**
- **Header, regularisation:** the extra penalty on a component's last weight applies to the cue and response/probe components only, not the scaled one.
- **Header, artifact limits:** the code's step test counts only upward steps. The file now says when to use that and when to use the absolute difference.
- **`sifig3-erp-ramping`:** the code uses the Methods' limits for the short production cue epochs, and its own limits only for the others.
- **`fig4a-scaling-index-production`:** the code drops no trial for its response time. A disabled axis limit in the figure script hints at the formula that can go negative; both formulas are still run.
- **`sifig4-pc2-shifts-latency`:** the file did not say which PCA rows are used. The code uses all electrodes and bins, while the SI legend says P3 only; both are now named.
- **`fig5e-pc2-decision-time`:** the decision-making script bins trials before dropping artifacts, and sets no response-time limits.
- **`sifig9-vif-low`:** the 5% margin is now defined for the cue and response/probe columns, and marked as a choice the paper does not make.
- **Added, all on data outside this dataset:** `fig3cd-scaled-negative-central`, `fig3cd-topographies-distinct` and `fig4d-original-is-mixture-decision`. The paper states these findings beyond production and perception, but the file covered only those two tasks.

**Still open (recorded under `checks`)**
- **Perception model:** the Methods run the scaled component from cue to probe; the code runs it from cue to target time. SI Fig. 9 fits the code. Both are run.
- **PCA electrodes:** the Methods, the SI legend and the code each give a different set.
- **Scaling index formula:** the code's function for it is missing from the repository.
- **Findings judged by eye:** the paper gives no measure for them, so the criteria use the registry's own and say so.
- **Main figures:** they were not supplied, so I checked only their legends.
- **No claim made:** the Discussion's remark on activity just before the target or decision has no claim for those two tasks.

Nothing was committed or pushed.
