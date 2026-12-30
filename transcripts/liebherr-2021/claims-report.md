I wrote `claims/liebherr-2021.yaml` with 25 claims. The checker reports 0 problems: every quote is found word for word, and the schema and p-values pass. Nothing is committed.

**Text read**
- **Main text:** the PubMed Central full text (PMC8595363), with Methods, tables and legends.
- **Supplement:** the docx, with Figures S1 to S8 and Table S1.
- **Not supplied:** the images of Figures 1 to 4. I read their legends and the Results instead, and took no values from any figure.
- **Code not read:** the paper's code is only inside ds003620, whose files a reader may not open. The file says so, and tells the author to follow that code wherever it settles an open detail.

**Claims**

| | Number |
|---|---|
| With a quote | 24 |
| Marked `inferred` (from Table S1, no sentence states it) | 1 |
| With statistics | 20 |
| With a criterion | 25 |
| With expected values | 2 |

The claims cover behaviour (3), grand averages (3), the MMN window (5), the P3 window (8), midline channels (1), and gait (5, counting the step-time and variability effects separately from the two absence claims) — see the correction below.

**Details the paper leaves open, with the readings named**
- **Count outliers:** the count is normalized as a ratio to, or a difference from, the presented deviants.
- **EEG preprocessing:** three details are not given.
  - Manual trigger editing has no stated rule.
  - The artifact subspace reconstruction window criterion is either off or the default.
  - The ICA seed is missing, so any fixed seed is used.
  - The deposited preprocessed data may settle all three.
- **Tukey family:** all 12 cells, or within each cell. The printed p-values support all 12.
- **Sidak family:** all contrasts together, or per level.
- **Step-time variability:** log variance or log SD. Both give the same tests, and the intercept fits variance.
- **Gait intervals:** long intervals are kept, or those spanning block breaks are dropped. The median deviation is raw or scaled.
- **Topographies:** the centro-parietal set, where the MMN difference was read, and how the walking conditions or tasks are combined. The paper gives no numerical rule for these visual findings, so the rules in those three criteria restate its words.

**Weak point in the paper:** the missing P3 effect for ignored tones on campus (p = 0.588) appears to rest on the Tukey correction. Table 2 implies about p = 0.03 uncorrected. The criterion uses the paper's test and shows the uncorrected contrast as a variant.

**Missing from the paper**
- Mean counts are not given as numbers, so the count claims rest on tests alone.
- There is no test for deviants staying similar across environments (MMN), or for standards being less negative while walking (P3). The first is reported without deciding its claim; the second is judged on the estimates.

**Correction to the breakdown above:** gait has 4 claims, and the P3 window has 9 with the standards claim included.
