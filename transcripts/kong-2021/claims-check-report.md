**Checker:** `claims/kong-2021.yaml: 55 claims, 55 quotes, 62 statistical values, 0 problems` (54 claims before my edits).

I also recomputed the header's p-values and chi-square values and read both linked repositories at the recorded commits. The header's figures and its description of the code hold up.

**Ready:** yes. I recorded `ready: true` in the new `checks` entry. No ids were changed, and nothing was committed.

## Changes by claim
- **Header:**
  - M5 now leaves out robot attempts made within 10 s of the last one, as the Methods say.
  - O4 gains a reading in which both cells fire above 0.1 Hz in all four epochs. It also applies to `fig1-pair-counts` and `figs1def-pellet-pairs`.
  - T2 now says where one-way ANOVA between cell types comes from.
- **`fig1e-presurge-synchrony`, `fig1g-postsurge-synchrony`:**
  - I removed "as a group", which the paper does not say.
  - The old test for "no correlated firing" could hardly fail. It now uses the share of selected pairs also synchronous in the other epochs, with bounds this file sets from the paper's counts (7 and 29 pairs).
- **`fig2d-nest-proximal-similar`:** new claim. The paper reports no difference between nest and proximal cells and pools them on that basis.
- **`figs2-1c`:** the 9 to 10 s window is now labelled as this file's choice.
- **`figs2-3e`:** goodness of fit can produce all four printed chi-square values, so it is named as the best supported reading.
- **`figs2-4ab`, `figs2-4eh`:** the statements now say what the paper says.
- **`figs2-4c`:** pre- and post-surge pairs are now taken together.
- **`figs2-4eh`, `app1e`:** Wilcoxon signed-rank and paired t-tests are not in the paper, so I replaced them with tests the Methods list.
- **`fig3j` (both claims):**
  - The 180 s score for a failed trial is now marked as not stated in the paper.
  - The no-light claim gains a per-trial reading. An exact Mann-Whitney test on nine untied rats cannot give the printed p of 0.7843.
- **`app1e`:** the difference must now be gone by the first five trials, as the text says, not the first ten. The quote was extended to include that sentence.
- **`depends_on`:** five claims pointed to a result they do not use and now name the claims that select their cells and pairs. `figs2-4eh` gained the two synchrony claims it takes its pairs from.

## Still open
- Supplementary file 1 was not supplied. Its table 1F names the test behind each p-value, so readings T1 to T4 stay open.
- Kim et al. 2015 was not supplied, so the map-making settings are open. Parts of the theta analysis are not specified either, and the two theta claims that test for an increase may have to be blocked.
- No PDF was supplied, so I could not check values shown only in plots. It also remains unclear which comparisons the p-values in Figure 2D and Figure 2-figure supplement 3C belong to.
- The Discussion says Robot-paired and nonRobot-paired distal cells fire at comparable rates, citing Figure 2G and 2H. Those legends describe spatial correlations, so I wrote no claim for it.
