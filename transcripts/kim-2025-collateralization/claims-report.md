I wrote `claims/kim-2025-collateralization.yaml` with 34 claims. The quote checker reports 0 problems. Nothing is committed.

**Text read**
- I read the full published article (iScience 28, 113089) as served by Europe PMC (PMC12341625), with its STAR Methods, legends and Table 1.
- I read the supplement (Figures S1 to S5, Tables S1 to S3), including its figures as images.
- The paper reports no original code. It cites dataset version 0.250712.1457.
- On the archive I read only the dataset's title and description.

**Claims**

| | Count |
|---|---|
| Claims | 34 |
| With a quote | 33 |
| Inferred (numbers only in Table 1) | 1 |
| With statistics | 4 (26 tests) |
| With expected values | 11 |
| With a criterion | 34 |

**Details the paper leaves open, with the readings named**
- **Fiber density, normalization:** area fraction or mean gray value.
- **Fiber density, weighting:** per rat or by strategy, using the labeling at the BLA or at the retro-AAV site. The ImageJ function, threshold and region outlines are not given.
- **Cell counts:** three sections or all in range, and counted once across z levels or in each. How cells and overlaps were detected is not given at all, so the author must record an assumption. All the percentage claims rest on it.
- **Qualitative terms ("marked", "sparse", "substantial"):** no thresholds are given. The criteria use the paper's own contrasts between regions or groups, and the cut-offs for partial reproduction are mine.
- **ANOVA:** with or without a sphericity correction.
- **Kruskal-Wallis tests:** the unit of analysis is not stated. The printed H for infusion site (30.29) cannot come from one value per rat.
- **"Bonferroni-Hochberg" correction:** the printed threshold gives the paper's 7 regions. On its own p-values, Benjamini-Hochberg gives 10 and Hochberg gives 4.
- **More branching in BM:** a share per rat, a pooled share, or a number of cells.

**Apparent inconsistencies in the paper, noted in the file**
- F = 4.08 with 20 rats gives p = 0.020, not the printed 0.028.
- Figure S3 shows more labeling in NLOT than at the infusion site, against the Discussion's "always of lower intensity".
- In rat 17, Figure S5's counts do not show a higher share of branching neurons in BM than in BL.

**Missing**
- The main article's PDF was not supplied, so I did not see the images of Figures 1 to 8. Figure S3 redraws the Figure 3 averages, and Figures S4 and S5 give the Figure 7 counts, so no claim was dropped for this.
- The paper gives no counts or method for the thalamic labeling, the distribution of third-stream cells, or the serotype comparison.
- It calls the anterior BL concentration significant but reports no test.
