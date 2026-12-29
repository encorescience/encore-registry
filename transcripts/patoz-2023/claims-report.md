I wrote `claims/patoz-2023.yaml` with 23 claims. The quote checker passes with 0 problems.

**Text read**
- I read the full text as served by PubMed Central (PMC10160620): main text, Methods, Tables 1 to 5 and the figure legends.
- The stored text had lost Equation 1, the symmetry index. I took it from the same article's XML at Europe PMC, and the file's opening comment says so.
- That XML lists no supplement, and the paper links to no analysis code. I did not see the figure images or look at the dataset.

**Counts**

| Field | Claims |
|---|---|
| Quote | 22 |
| `inferred` note instead of a quote | 1 (double support and stance time in ms) |
| Statistics | 17 |
| Expected values | 21 |
| Criterion | 22 |

The one claim without a criterion, `table1-pd-severity`, is settled by its expected values.

**Details the paper leaves open, with the readings named**
- **Turn removal:** done by hand with no rule given. The readings remove only the disturbed strides, or also the stride on each side. This affects every gait claim, and the results are compared with the reported 73 ± 14 strides.
- **Filter:** zero-lag or a single pass.
- **Coefficient of variation:** per foot then averaged, or both feet pooled.
- **Symmetry index:** per pair of steps then averaged, or from each walk's means.
- **First and second force peaks:** first and last local maximum, or the largest value in each half of stance.
- **Total force peak:** over stance (Methods) or over double support (table legend).
- **Walking speed:** the supplied free-walk speed, or the mean over a participant's walks. The 1.0 and 1.3 m/s bounds are either both included or both excluded.
- **Claim-specific readings:**
  - printed p = 0.05, rounded or unrounded
  - Parkinson's rating scale, total or motor score
  - strides counted for one foot or both
  - cadence formula

**Missing from the paper**
- It gives no turn segments, peak-detection rule, source for walking speed or cadence formula.
- It does not give the number of points per curve for the statistical parametric mapping, so 101 is named as the standard choice.

**Points for the second reader**
- The reported cadence difference of 1.82 "step/min" matches strides per minute when computed from Table 2.
- The Discussion cites Table 2 for the total force peak, which is in Table 4.
- Tolerances for group means are the paper's printed standard deviations. These are wide, so the group tests in the criteria carry the comparisons.
