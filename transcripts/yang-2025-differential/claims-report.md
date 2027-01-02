I wrote `claims/yang-2025-differential.yaml`. The checker finds all 38 quotes and 70 statistical values in the text, with 0 problems.

**Text read**
- I read the PubMed Central full text (PMC12191227), including Methods, Tables 1 and 2 and the legends.
- `paper/` had no PDF, so I downloaded the publisher's open-access version and the figure images to a temp folder. I needed them for Figures 1 to 5 and the equations.
- The paper names no supplement and links no code.

**Counts**
- There are 38 claims: all have quotes and criteria, and 34 have statistics.
- None has `expected` values. The z and p values depend on hand-made artifact rejection, so criteria are judged on sign and significance.
- All claims use `data: dataset`.

**Details the paper leaves open, with the readings named**

| Detail | Readings |
|---|---|
| Length of a discarded ±100 µV "piece" | samples beyond the limit, or whole 6 s windows |
| Formula for 1/f-corrected alpha power | linear ratio to the aperiodic fit, fitted peaks only, or log difference |
| GLMM coding | treatment coding (fits the table's signs), or sum-to-zero |
| Rescaling to (0, 1) for the beta model | min-max with a standard squeeze, or min-max with a small constant |
| Bonferroni family | 4 comparisons per panel, or all panels of the metric; for wPLI, 2016 pairs, or 2016 × 4 |
| Pre against post test | rank-sum as written, or paired signed-rank |
| wPLI segments | uninterrupted pieces, or 6 s segments |
| Network threshold 0.20 to 0.45 | proportion of edges kept, or absolute wPLI |
| Weighted local efficiency | Equation 8, or the toolbox's other version |

- **wPLI edge test:** the Figure 4 legend does not name it, so I took it from Methods 2.6.
- **wPLI formula:** Equation 6 as printed always gives 1. The criteria use the formula from the reference it cites (Vinck et al. 2011), which I supplied from knowledge, not from that paper.

**Missing from the paper**
- The 11 excluded participants are not identified.
- There is no list or rule for the artifacts and ICA components removed by hand, so any automatic substitute is an assumption.
- The wPLI filter and the number of significant edges are not given.

**Where the paper contradicts itself (noted in the claims)**
- **Older adults' offset and middle high-alpha power:** the text says both decrease after the task, but Figure 3 draws higher means. Either direction counts, and the one found is to be reported.
- **"Parietal" offset result:** I read it as frontal, following Figure 3c and the Discussion.
- **Older adults' high-alpha efficiency:** the text calls the change significant, but Figure 5b marks it ns.
- **Exponent interaction:** the Discussion says older adults steepen less, against the sign in Table 1. This has its own claim.
- **High-alpha wPLI decrease:** the Discussion limits it to older adults, but the Results and Figure 4e show it in younger adults too.
- **Table 1 age effects:** offset and exponent have identical z values, probably a copying slip.
