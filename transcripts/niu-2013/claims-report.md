I've written `claims/niu-2013.yaml` with 41 claims. All quotes pass the checker, but run as you specified, on the main text only, it still exits non-zero. It reports two values as not found, both p = 0.14. They come from Table S2, which is only in the supplement `.doc`. With my extracted text of the supplement added, it reports 0 problems. Nothing is committed.

## Text read
- **Paper:** the version of record (PMC3767699), plus Supporting Information S1 (Figures S1 to S5, Tables S1 and S2).
- **Fetched from the publisher:** the article PDF, because `paper/` had none and the text lacks the equations and figures. I also read the 2012 methods paper this one defers to (its reference 12).
- **Code:** the paper links none and only names "an in-house GRETNA package". I read the public GRETNA (commit `65f43ed`, 2019), which is later than the paper and has no ICC code.

## Claims

| | Count |
|---|---|
| Claims | 41 |
| With a quote | 39 |
| With an `inferred` note | 2 |
| With statistics | 17 |
| With expected values | 23 |
| With a criterion | 41 |

There are 18 claims on the band-passed signals and 23 on the ICA-denoised ones. Most ICA claims are split into HbO and HbR/HbT, because the paper analysed each signal separately. The nodal means for Figures 9 and 11 and the HbO global efficiency ICC were read off bars, and two node counts from Figure S5A; these are marked.

## Details the paper leaves open
- **Filtering after ICA:** no further filter, or the 0.009 to 0.08 Hz band-pass as well.
- **Negative ICCs:** set to zero (Methods), or kept (as Figure S2 shows).
- **Path length in disconnected graphs:** harmonic mean, or mean over connected pairs.
- **Assortativity:** Newman's edge-wise form, or the node-wise form in the Methods.
- **Sparsities where a metric is undefined:** left out, or counted as zero.
- **Number of random networks:** 1000 (reference 12), or 100 (GRETNA default).
- **RSFC strength:** mean of both sessions, or each session alone.
- **The "41 of 46" nodes:** degree or efficiency, for HbO or HbR, or the mean of the four.
- **HbR's p = 0.03:** against HbT or HbO. The Figure 6 bars point to HbT.
- **Modularity algorithm:** not stated. I used the spectral method the paper cites, with GRETNA's greedy method as a variant.

## Missing from the paper
- **Correlation-matrix randomization:** no settings are given (three claims). The criteria send the author to reference 58, which I did not read.
- **Threshold-sensitivity and randomization claims:** the paper gives no test for these, so I set the counting rules and the criteria say the paper gives none.

## Inconsistencies in the paper
These are listed in the file's opening comment.
- Mean HbT ICC after ICA is 0.71 in the text and 0.65 in Figure S2. The criterion accepts either.
- The HbO and HbT columns of Table S2 are identical.
- The HbT standard deviation in Table S1 is printed as 0.23, but its values give 0.13.
- The HbR connection counts add to 905, not the stated 902.
- Table 2 shows a second significant HbR metric (r, p = 0.02) that the text does not mention.
- The printed ANOVA error degrees of freedom do not give the printed p-values; 18 and 90 do.

The match record says the dataset was converted from an ICA-denoised file and includes a `code/` folder with at least one ICC script. I did not open it. It may settle some of the open details.
