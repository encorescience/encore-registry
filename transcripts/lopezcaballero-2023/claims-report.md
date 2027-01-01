I wrote `claims/lopezcaballero-2023.yaml` with 33 claims. The checker reports 0 problems, nothing is committed, and the file still needs its second-reader check.

**Text read**
- I read the full text as served by PubMed Central (PMC10837325), including the Method, Tables 1 to 4 and the figure legends. There was no PDF, so I did not see the figures.
- The paper links no code.
- **The supplement was not supplied** (Figure S1, Tables S1 to S4). I went on because only the two grey matter volume claims rest on it. The main text states their result, threshold and FDR correction, but not the test's name or the means.

**Counts**

| Item | Claims |
|---|---|
| Total | 33 |
| With a quote | 31 |
| With an `inferred` note (Table 3 means) | 2 |
| With statistics | 20 |
| With expected values | 8 |
| With a criterion | 33 |

**Details the paper leaves open, with the readings named**
- **Sensors in the inverse:** all 306 channels, or the 102 magnetometers.
- **Where the standard is subtracted:** at the sensors, or in source space.
- **Value at each vertex:** magnitude over the three orientations, or the signed normal component.
- **Order of the log10 transform:** on each window mean, or before averaging over the window. The paper does not say how values at or below zero were handled.
- **Members of the matched 26 and 26:** as the dataset marks them, subsets that reproduce Table 2, or everyone. The last is not the paper's sample.
- **Peak latency:** root mean square across magnetometers or the largest single sensor, over all participants or per group.
- **"Strongest" source:** peak vertex, or highest parcel mean.
- **Inferior frontal gyrus:** areas 44 and 45, or a wider set.
- **Table 3 scale:** original dSPM, or log10.
- **Overlap with controls:** share of patients inside the control range, or an overlap coefficient.
- **FDR family for the correlations:** 8, 16 or 32 tests.
- **Volume test:** t tests, or ANOVA.
- **No readings possible:** source regularisation, depth weighting, dSPM scaling and the Brainstorm version are not given, so the file says to use software defaults as an assumption. Bad segments and artefact components were chosen by eye with no rule.

My own measures for "sizable" MMN, "same location" and "no frontal sources" are marked as assumptions, because the paper reports no test for them.

**Inconsistencies in the paper, noted in the file**
- The dMMN t tests per hemisphere print 56 degrees of freedom; 52 participants give 50, which I used.
- The Discussion gives pMMN effect sizes of .03 and .04, where the Results give .33 and .43. I followed the Results.
- Table 3 repeats the right PBelt pMMN values for dMMN, so I left those two out of the expected values.
- Table 4 has a second significant clinical correlation (PANSS total with right A1 in the schizophrenia group, p = .033) that the text does not mention.

**Missing for a claim**
- Tables S1 to S4, for the two volume claims.
- The list of who was left out for matching.
- Results for the WASI, MCCB and social functioning correlations, which the Method lists but the paper never prints.
