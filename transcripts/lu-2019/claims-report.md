I wrote `claims/lu-2019.yaml` with 17 claims. The quote checker reports 0 problems. Nothing was committed.

**Text read**
- I read the full text from Europe PMC (PMC6916681), including the Methods, Tables 1 and 2, and the figure legends.
- No PDF was supplied, so I read Figures 1 to 4 as images from Europe PMC's file bundle for the article.
- The paper links no analysis code.
- The supplement (Supplementary Tables 1 and 2, Supplementary Figure 1) was not supplied and is not in that bundle. I went ahead because only the remark on gender depends on it. Supplementary Figure 1 redraws Figure 4 on another colour scale.

**Counts**

| Field | Claims |
|---|---|
| Quote | 15 |
| Inferred, from "n.s." brackets in Figures 2 and 4 | 2 |
| Statistics | 11 (22 p-values) |
| Expected values | 11 |
| Criterion | 17 |

The gender claim's criterion sets no test.

**Tolerances:** for reported means, the tolerance is the standard error, SD/√30. The cluster bounds have their own tolerances, explained in that claim.

**Details the paper leaves open, with the readings named**
- **Sphericity adjustment:** applied only when sphericity is rejected, or always.
- **Post-hoc test:** not named. The one reading is paired t-tests with Bonferroni correction for three comparisons.
- **Artifact handling:** eyeblink and movement components removed by a stated rule, or none removed. All 16 trials are kept.
- **Filter type and order:** not given. EEGLAB's default is the standard choice.
- **N1 window:** the lowest value from laser onset to the N2 peak, or the most negative local minimum in that interval.
- **Spectrogram scale:** power or amplitude. The normalisation is also missing, so a mismatch in the absolute means alone counts as a deviation.
- **Epoch edges:** zero padding, or longer data.
- **Clusters:**
  - adjacency of 4 or 8 neighbours
  - the relevant interval or the whole epoch
  - two ways to form the "two-tailed" p-value
- **Region of interest:** the cluster found in the data or the printed rectangle. For the scalp map, the Cz cluster applied everywhere or each electrode's own.
- **P2 noise "trend" (p = 0.053):** direction alone, or direction with p < 0.10. That bound is conventional, not the paper's.

**Missing for a claim**
- `gender-no-influence` needs Supplementary Tables 1 and 2. Until they are supplied, it is marked `methods_underspecified`.
- The cluster-level p-value for Figure 4 is not printed.

**For the checker and author**
- **Printed errors:** Table 2 gives 0.91 as the F for P2 latency, but the text gives F = 0.06, p = 0.91. The oscillation result F(2,58) = 11.32 does not match its printed p = 0.003. The P2 bars in Figure 3 differ slightly from Table 2.
- **Sample size:** the archive titles the dataset "26 By Biosemi", while the paper reports 30 participants. The dataset may hold only part of the sample.
