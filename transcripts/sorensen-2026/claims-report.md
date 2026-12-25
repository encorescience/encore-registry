I wrote `claims/sorensen-2026.yaml` with 70 claims, and the quote checker reports 0 problems. A second reader still needs to check it. Nothing was committed.

**Text read**
- I read the version of record (PMC13877491): main text, legends, Methods and Extended Data legends.
- The supplied supplement PDF is only the Reporting Summary.
- I read the paper's code (`exc_vis_manuscript` at `7f187ac`) and IPFX 1.0.2, the version it pins.
- I looked at column names only in the code's per-cell tables. For the dataset, I saw only the archive's version listing (title, versions, asset count).

**Claims**

| | Count |
|---|---|
| Claims, all with quotes | 70 |
| With statistics | 18 (35 P values) |
| With expected values | 16 |
| With criteria | 69 |

One claim, `wnm-chrna6-line-validation`, is settled by its expected values alone. By data used:
- **DANDI recordings alone:** 2
- **Recordings plus published cell-type labels:** 19
- **Recordings plus gene expression or morphology:** 7
- **Data in other archives (NeMO, BIL, the code repository):** 42

**Left open by the paper, with the readings named**
- **Sweep quality:** the Methods' criteria, or all long-square sweeps. Both drop the code's list of failed sweeps.
- **Bursting:** a test on maximum instantaneous rate, or a limit of 100 spikes/s, which is a convention and not the paper's.
- **Depth trend, hump timing and electrophysiology UMAP start:** two readings each.
- **Sparse PCA settings:** not given, so the DRCME defaults are used.
- **Ion channels:** the legend compares Car3 with L6 IT-1, but the code uses L6 IT-2.
- **MET-type classifier:** how accuracy is averaged, and one classifier or several.
- **Whole-neuron tests:** which types are tested, which areas count as targets, the denominator for axon fraction, and which comparison or test family a P value belongs to.
- **"Similar", "often", "rarely":** the paper gives no limits, so I set them and marked most as "fixed here"; a few, such as "at least half", are stated without that mark.

For multiple comparisons, the Methods (Benjamini-Hochberg) come first, and the code's Holm adjustment is a variant.

**Missing**
- Supplementary Tables 1 to 5 and the Source Data were not supplied. No claim is taken from them.
- **Table 1** has the cell labels, which are also in the code repository.
- **Table 4** has the projection statistics.
- **Table 5** has the classifier settings. The classifier's code is not in the repository either.

**Inconsistencies in the paper**
- Inferred MET-type labels are given as 1,053 in the Results and 1,090 in the Methods. The figure legends support 1,053.
- The whole-neuron groups of 140 and 202 add up to 342, not 341.
- The text's citations of Extended Data Figs. 2 and 3 are swapped.
