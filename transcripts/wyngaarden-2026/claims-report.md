I've written `claims/wyngaarden-2026.yaml` with 26 claims. The quote and schema check passes with 0 problems when it is run on the main text plus the supplement. On the main text alone it flags 9 p-values, because they are printed only in Supplementary Tables 1 and 2. I did not commit or push.

**Text read**
- **Paper:** the PubMed Central full text (PMC13059662) and the supplement (Supplementary Methods 1 to 3, Tables 1 and 2, Figures 1 and 2).
- **Code:** `DVS-Lab/istart-mid-clean` at commit `e546e42`.
- **Beyond the code itself:** I saw model summaries and plots printed in its notebooks, and the column names and formulas of its merged table. I did not read participant values. From the dataset I read only the title.

**Claims**

| | Count |
|---|---|
| With quotes | 26 |
| With criteria | 26 |
| With statistics | 22 |
| With an expected value | 1 |
| Needing outside atlas or network maps (`with_inputs`) | 14 |

**Where the paper and its code disagree**
- **Sample size:** the Methods say 48, but the abstract, the degrees of freedom and the code say 46. I used 46.
- **HS>LS connectivity:** the code's contrast weights put small gains and losses on the high-stakes side, against the paper's definition.
- **LL>N connectivity:** the extraction script appears to take the Small Gain contrast as Large Loss.
- **Smoothing:** the connectivity template has 2.5 mm, while the Methods say 5 mm.
- **Aberrant reward sensitivity:** the paper prints t = 2.368, but the code prints -2.368, which fits the paper's wording.

For the three connectivity items, the main test follows the Methods and the code's version must be shown as a variant. The paper's printed connectivity values may depend on those code choices.

**Details left open, with the readings named**
- **Participants:** which 46 were kept. Either the Methods' exclusion rules, or the code's list of 47 less anyone without scores.
- **Reaction times:** all runs, or only runs that pass quality control.
- **Runs per participant:** all passing runs, or the code's assignment.
- **Ventral striatum mask:** the threshold is not given, so each threshold the atlas is distributed with is run.
- **HS>LS connectivity weights:** the activation contrast's weights, or equal weights within each group.
- **Consummatory pleasure moderation:** three possible models.
- **Motion and signal-quality covariates (aberrant reward sensitivity claim):** averaged over runs, or taken from the first run.

The code settles the reward sensitivity score as a demeaned decile score, so a plain sum of z-scores is a variant.

**Missing from the paper**
- There were no images of main Figures 1 to 4, so I read only their legends.
- The text gives no r for LG>N against reward sensitivity; the code's heatmap shows -0.37.
- It gives no values for the consummatory moderation test, the anticipatory pleasure interactions on connectivity, or the average reaction time correlation.
- The ventral striatum mask file is not in the repository.
