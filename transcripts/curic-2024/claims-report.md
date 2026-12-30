`claims/curic-2024.yaml` is written with 50 claims, and the checker reports 0 problems. I did not commit it or look at the dataset's files.

## Text read
- **Paper:** the version of record (Europe PMC JATS, PMC11327335), main text and Methods.
- **Supplement:** Supplementary Information S1 to S10. I opened its PDF for values printed inside figures.
- **Code:** `davorcuricGit/anestheticsAnalysis` at `127ec91`, a one-recording demonstration. It has no code for the partial correlation, KS distances, group tests, AIC, heart rate, E/I balance or deconvolution.

## Counts

| Item | Claims |
|---|---|
| Total | 50 |
| With a quote | 49 (the log-normal comparison is `inferred` from Table 1) |
| With statistics | 3 (5 p-values) |
| With expected values | 23 |
| With a criterion | 50 |

## Main risk for the author
The archive describes this dataset as deconvolved calcium data. The paper's main results use the signal without deconvolution. It deconvolved only one hemisphere of the quiet wakefulness (QW) recordings (S7, Figure S12). Testing any other claim on deconvolved data rests on an assumption, and the file says so.

## Details left open, with the readings named
- **Fit domain:** "largest" is by Smax/Smin ratio or by number of avalanches. The KS p-value is Monte Carlo or analytic.
- **Threshold:** the mean and SD are taken with or without the zeroed movement frames.
- **Scaling relation:**
  - The error formula is the code's or Equation S2 as printed. S2 is the error of the inverse ratio, and only the code's formula fits the value in Figure S2b.
  - The error of the fitted gamma and the meaning of "within k sigma" also have two readings each.
- **KS distance:** the "common domain" is the samples' overlap or the QW fitting domain.
- **Holm correction:** the family is three or six comparisons.
- **Pentobarbital test (p = 0.004):** 80 mg/kg alone or both doses pooled.
- **Awake-like recordings:** classified by supplied labels or by the paper's visual rule; it gives no numerical one.
- **Initiation maps:** weighted by initiating points or by avalanches.
- **Deconvolution:** the hemisphere, how transients are extracted and the test used are all open.
- **Claims of similarity or absence:** several name no test. Their criteria use the paper's own measures, and any added threshold is marked as an assumption.

## Inconsistencies recorded
- The QW avalanche rate (13/s) does not fit the stated total per recording (7 × 10²).
- The 10/12 scaling count is given at one sigma in the text and two sigma in Table 1.
- The awake-like ketamine exponent has two different errors, 1.05(5) and 1.05(2).
- The Methods give a 256 × 256 grid and the README 128 × 128.
- The code computes pixel distances on the wrong grid size. When avalanches merge, it also does not take the earliest start time. Both are named as variants.

## Missing from the paper as supplied
- **Main-text figures:** no PDF or images, so the Figure 4 Gini values other than QW and the Figure 5 heart rates are not used as expected values.
- **Source Data files:** not supplied.
- **Avalanche data:** the cited DOI opens the code deposit. The README points to 10.5281/zenodo.12725849, whose description matches.

None of these stopped a claim from being written.
