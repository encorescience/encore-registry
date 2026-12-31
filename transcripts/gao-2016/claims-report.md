I wrote `claims/gao-2016.yaml` with 25 claims. The quote and schema checker reports 0 problems, and nothing is committed.

**Text read:** the PubMed Central version (PMC5072594, flattened JATS) with its Methods, S1 File (path analysis) and S1 and S2 Tables (activated areas). There was no PDF, so I read the figure legends but not the figures. The paper links no analysis code. I looked at the dataset's title only.

**Counts:** of the 25 claims:

| Field | Claims |
|---|---|
| Quote | 24 |
| `inferred` (the BMI row of Table 1) | 1 |
| Reported statistics | 18 |
| Expected values | 6 |
| Criterion | 25 |

**Details the paper leaves open, with the readings named:**
- **Preprocessing** (slice timing, high-pass filter, motion regressors, serial correlation, response shape): only the steps the paper names, or those plus high-pass filtering and motion regressors. Two-sided maps are used.
- **How clusters got region names:** a significant voxel inside the ROI sphere, or one within 10 mm of the peak listed in S1 or S2 Table.
- **ROI size:** 10 mm as radius or as diameter.
- **Beta scaling:** percent signal change, with z-scores as a variant.
- **Simple effects:** within-group or pooled error term, and p < 0.003 or p < 0.025 as "corrected".
- **Path analysis:** BMI as a continuous variable or as group, and step 3 with both predictors or stepwise. The level is unstated, so 0.05 is used.
- **NPS-F correlations:** p < 0.003 (Figure 5) or p < 0.01 (Table 2).
- **PACS:** Table 1 (p = 0.07) or the sentence calling the group difference real.
- **Right DLPFC in the overweight Fat > Thin map:** the ROI sphere or the BA 46 peak.

The "no other correlations" claim is judged on one fixed set of choices (10 mm radius, named steps only), marked as an assumption. The "partially reproduced" thresholds are my grading, and the file says so.

**Where the paper disagrees with itself** (recorded in the file):
- The F values printed for BMI (35.84) and NPS-F (771.10) do not follow from the table's own means and SDs, which give about 121.9 and 22.9. They are reported but not judged.
- In Table 2, some significance stars do not fit the coefficients, and the step 3 R² matches a model with one predictor.
- Several whole-brain regions named in the text are missing from S1 or S2 Table for that contrast.

**Missing from the paper that claims needed:**
- analysis code
- the regression of NPS-F on BMI, which the mediation method requires
- a test for the overweight group's "trend"
- the name of the test in Table 1

None of these stopped a claim from being written. The stimulus ratings came from 15 separate raters, and the paper does not say where those data are.
