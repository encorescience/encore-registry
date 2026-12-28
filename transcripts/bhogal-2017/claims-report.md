I wrote `claims/bhogal-2017.yaml`. The quote checker reports 15 claims, 14 quotes, 11 statistical values and 0 problems. Nothing is committed.

**Text read:** the version of record, open access from Europe PMC (PMC5539125). That covers the main text, Methods, Tables 1 and 2 and the figure legends. The paper has no supplement. No PDF was supplied, so I worked from the figure legends and the Results sentences that cite them.

**Code read:** the paper links no repository of its own, and its own MATLAB programme for mean, SD and Poincaré analysis is not shared. It names PhysioNet software for three methods, and I read those tools as served on 2026-11-30:
- **`dfa.c`** (dfa 1.0.0) integrates the series, detrends linearly in boxes, and uses box sizes from 4 to N/4.
- **`sampen.m`** (sampen 1.0.0, matlab 1.1-1) standardizes the series by default, so r = 0.2 means 0.2 × SD.
- **`mse.c`** (physiotools) defaults to scales 1 to 20, m = 2 and r = 0.15. I found no MATLAB MSE code on PhysioNet, although the paper says it used "MATLAB codes".

**Claims:** 15 in all. 14 have quotes; one (no age difference in sample entropy) is marked `inferred` because only Table 2 states it. 8 claims carry statistics and all 15 have criteria. One claim (OSV entropy compared with heart rate and respiratory rate variability) is `data: with_inputs`, because its comparison values come from the literature; the rest use the dataset. Three are claims of absence, each judged on the paper's two-tailed Student's t-test at p < 0.05:
- no age difference in mean SpO2, SD of SpO2 or the DFA exponents
- no age difference in sample entropy
- no sex difference

**Details the paper leaves open, and the readings named:**
- **Participants:** (a) all 36, as Tables 1 and 2 count them; (b) 35, because the Results say one participant was excluded.
- **Artifacts:** (a) the series as deposited; (b) out-of-range values replaced by the series mean, dropping recordings with more than 5% of them. The paper's visual scan cannot be repeated.
- **DFA ranges:** (a) α1 over 4–16 samples and α2 over 16–64; (b) α1 over 4–16 and α2 over 16 to N/4.
- **MSE parameters:** m = 2 with (a) r = 0.2 or (b) r = 0.15. The tolerance is then (i) r × SD of the original series or (ii) r × SD of each coarse-grained series. Scales 1 to 20 follow from the ANOVA degrees of freedom and the `mse.c` default.
- **MSE ANOVA:** (a) two-way ANOVA without replication on the 40 group-by-scale means, which matches the reported F(1, 19) and F(19, 19); (b) a mixed ANOVA on the participant values.
- **Unnamed tests:** the correlations of the α values and of summed MSE with mean SpO2, and the sex comparison, do not name a test. I used Pearson correlation and the t-test, which the paper uses elsewhere.
- **Standard choices** that cannot change the outcome: the Poincaré SD1/SD2 formulas, and n − 1 for the SD.

**Gaps and inconsistencies in the paper:**
- Mean sample entropy is 0.877 in the text but 0.89 in Table 1. The tolerance covers both.
- The tolerances on descriptive means are the between-participant SDs the tables print, which is the protocol's "stated spread". They are loose.
- The sex comparison has no data shown, no test named and no numbers.
- The MSE-with-scale finding (Figure 6) has no reported test, so it is judged on direction alone.
