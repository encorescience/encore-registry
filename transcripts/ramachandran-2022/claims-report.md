I wrote `claims/ramachandran-2022.yaml`. The quote checker passes it: 23 claims, 23 quotes, 9 statistical values, 0 problems. Nothing was committed.

**Text read:** the author manuscript from PubMed Central (PMC9514023), full text: Methods, Results, Discussion, Conclusions and figure legends. The paper cites no supplement. No PDF was supplied, so I could not read anything printed only inside the figures:
- the neuron and pair counts under the violins in Figures 3B, 4A and 5B to 5D;
- the layer depths in Figure 1B;
- the bars of Figure 4B.

The paper links no analysis code (it says "custom code in MATLAB"), so I read none.

**Claims:**
- **Quotes:** all 23 have one; none needed an `inferred` note.
- **Statistics:** 9 entries across 8 claims. All are post hoc Wilcoxon tests after Kruskal-Wallis with Bonferroni correction, given as p bounds such as p < 1e-13, p < 1e-7 and p < 0.0005, plus two exact values (p = 0.14 and p = 0.99).
- **Expected values:** 4, in 3 claims: the 10 to 20 min durations, the "about half" of cases, and the "about 90%" of other neurons.
- **Criteria:** all 23 claims have one.
- **Claims of absence:** 3 (control against sham, no layer difference at 50 Hz, the sham L5 decrease). Each is judged on the paper's own test.
- **Data:** every claim uses the dataset's own recordings; the paper relies on no outside data.

**Details the paper leaves open, with the readings named:**
- **Units:** U1, all units; U2, units the dataset marks as noise or multi-unit are left out.
- **Bonferroni family:** B1, all 21 pairs of the 7 groups; B2, only the pairs the claim tests. The significance level is not stated; I used 0.05 after correction and noted whether each p is also below the bound the paper prints.
- **Wilcoxon test:** I read it as the two-sided rank-sum test, because the groups hold different sessions.
- **PSTH bin width:** not given. It cannot change the summed response, so 10 ms is used as a standard choice.
- **"SD of the baseline correlation for the specific recording"** (part of the threshold for a significant correlation change): S1, the SD over time of each pair's STTC; S2, the SD over time of the session's mean STTC; S3, the SD across pairs. Each is run with 10-min bins (Methods) and 5-min bins (Figure 4 legend).
- **When an increase in firing or correlation has ended:** E1, the value falls back below the baseline mean plus one SD; E2, it falls back below the baseline mean.
- **"These correlation changes" lasting about half the time:** (a) the 50 Hz sessions only; (b) all ultrasound sessions.
- **"50 Hz lower than all except 10 Hz":** (a) 50 Hz does not differ from 10 Hz; (b) the 10 Hz comparison is not claimed either way.
- **"Least correlation change" at 75 Hz:** (a) the smallest absolute mean change; (b) the smallest mean of absolute changes.
- **Significant firing change of one neuron:** never defined. F1, the change exceeds the neuron's SD over the pre-ultrasound bins; F2, it lies outside 3 SD of the sham group.
- **Layer boundaries:** L1, read from Figure 1B, which the text gives no numbers for; L2, L5 placed at the band of highest firing rate. Depth: D1, corrected for the 30° insertion angle; D2, distance along the probe.

**Missing or inconsistent in the paper:**
- **Figure numbers:** no group sizes or values appear in the text, only in the figures, so the counts in Figures 3B, 4A, 4B and 5 could not be used as expected values.
- **Session count:** the Methods give 60 ultrasound sessions plus 30 sham, but the Statistical Analysis speaks of "the thirty sessions analyzed".
- **Control sessions:** "five additional baseline sessions" in three animals could mean 5 in total or 5 per animal.
- **Figures 3 and 4 examples:** the "characteristic" example sessions are not identified, so those criteria are written over all sessions.
