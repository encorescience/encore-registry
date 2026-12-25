I've written `claims/howard-2022.yaml` with 28 claims. Every quote passes the checker, and the file fits the schema. The checker still exits non-zero: it flags three p-values (0.97, 0.86 and 0.35) because they are printed only inside the Figure 6 panels. I confirmed them by reading the figure.

**Text read**
- **Paper:** the version of record (PMC9664072), with main text, Methods, Table 1 and legends. No PDF was supplied, so I read the images of Figures 1 to 6 on PubMed Central.
- **Supplement:** it is only the submission history, reviewer reports and responses. I did not read it, and no result rests on it.
- **Code:** `derekhoward/nwb_conversion` at commit `4d96fd5`, plus the feature definitions in IPFX 1.0.3, the version it pins.
- **Data:** I opened no dandiset file and not the paper's per-cell metadata table. I did see the archive's file counts and the count summaries printed in one notebook. The file's opening comment says so, and neither set an expected value.

**Claims**

| | Count |
|---|---|
| Claims | 28 |
| With a quote | 22 |
| With an `inferred` note (Table 1, Figure 1, Figure 6) | 6 |
| With statistics | 16 |
| With expected values | 10 |
| With a criterion | 28 |

All 28 name their datasets. One, the NeuroMorpho reconstructions, is `data: elsewhere`.

**Details the paper leaves open, or where its sources disagree**
- **Input resistance current floor:** the Methods give none. The readings are the code's floors by recording group (main), -100 pA for all cells, or -500 pA for all cells.
- **Significance threshold:** it is not stated. I used 0.05, which fits the text and the figure stars.
- **Epileptogenic label:** the paper's sentence can cover standard-aCSF cells only or all human cells. Both readings are named.
- **132 recordings:** the same sentence gives 118 + 11 = 129 cells. The criterion reads this as some cells having more than one recording.
- **Figure 3D:** the legend says no species difference in spike width, but the text, p-value and star say there is one. I followed the text.
- **Figure 4:** the text says standard aCSF, but the legend, code and cell counts say synaptic blockers. I used the blocker cells.
- **Figure 5:** the committed code drops epileptogenic cells, which would remove every frontal and parietal cell. I kept them, and the filter is a variant for the sex comparisons.
- **Figure 6 cells:** the legend says L5 only, but the printed R and p values rule out 40 cells, and also the 66 left by the code's filter. I used all 81 standard-aCSF cells, with the other two as variants.
- **Figure 6 scale and panels:** input resistance is correlated on a log10 scale, as in the code, with raw values as a variant. The text and legend also swap panels B and C relative to the printed figure.

**Missing from the paper**
- No sentence states the Figure 6 correlations.
- The means behind the non-significant comparisons are not reported.
- The feature tables read by the R script are not in the repository.

No claim had to be dropped for these gaps.
