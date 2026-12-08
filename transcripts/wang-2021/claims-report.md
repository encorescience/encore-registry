I wrote `claims/wang-2021.yaml` with 23 claims, and the quote checker passes it: 23 claims, 23 quotes, 2 statistical values, 0 problems. Nothing was committed.

**Text read:** the version of record, the open-access full text from Europe PMC (PMC8749858), including Methods, Results, Discussion, Tables 1 to 8 and Appendix A (Tables A1 and A2). The paper has no supplement. No PDF was supplied, so I saw only the figure legends, not Figures 1 to 9 or A1 to A3. The paper links no code, and its Data Availability Statement reads "Not applicable", so I read no code. I did not open the dataset's files.

**Claims:**
- All 23 claims have quotes; none rests on an `inferred` note.
- One claim carries statistics: two Tukey HSD entries for the forehead against inner canthus comparison (p < 0.05 for forehead against canthus or whole face, p > 0.05 within each pair). No other test or interval is reported in the paper.
- 19 claims have expected values. 20 claims have criteria; the other three (subject counts, the Section 3.1 correlations, average repeatability) are decided by their expected values alone, with a note on readings.
- Two claims compare against NCIT results that the paper quotes from its ref. 45. They are marked `with_inputs`, and the NCIT values printed in the paper are the input.

**Details the paper leaves open, and the readings named:**
- **Train/test split:** random 60/40 with no seed or subject list. The main reading is the median over 100 random splits, drawn per IRT; a single seeded split is a variant.
- **Reference temperature:** the mean of the two oral readings, or the first reading.
- **A reference of exactly 37.5 °C:** the paper's definitions put it in neither group. Readings: leave it out, or count it as negative.
- **Constant offset:** the mean of reference minus facial temperature on the training set.
- **Weighted linear:** weight 1/density, with a Gaussian kernel and Scott's bandwidth; 1/density² is a variant.
- **Binning:** bin widths of 0.1, 0.2 or 0.5 °C, binned on the facial temperature; binning on the reference is a variant.
- **Segmented linear:** three segments with breakpoints fitted by least squares, three segments split at terciles, or two fitted segments.
- **Deming:** error variance ratio 1, or one derived from the stated reference SD of about 0.1 °C.
- **Repeatability:** over the test set or over all subjects.
- **Which subjects the Section 3.1 correlations use:** all subjects, or the training set.
- **What the Tukey HSD's "four sets" hold:** per-subject differences for IRT-1 with weighted linear calibration, the same pooled over both IRTs, or per-method biases.
- **Average cutoff difference:** over the three Figure 8 curves, or over all 24 cases.
- **"Closest to the ideal line":** slope nearest 1, or the smallest distance from the identity line.
- **"Worst" calibration in the NCIT comparison:** not defined. For "better than the NCITs", the readings are better than the NCIT mean, or better than every NCIT model.

Where the paper reports no test, I fixed a measure in the criterion and said so. That covers "similar" groups in Tables 3 and 4, the proportional-bias trends in Figures 7 and 9, the link between bias near the fever threshold and screening accuracy, and the absence of improvement from inverse regression. For bias near zero and for cutoff differences, I set tolerances in absolute °C instead of 10%, with the reasons in the file.

**Inconsistencies in the paper, recorded in the criteria:**
- The text gives IRT-1 Tmax weighted Se/Sp as 0.88/0.88; Table 7 gives 0.88/0.89. I used the table.
- The forehead dSeSp range is stated as 0.31 to 0.38, but Table A2 has 0.30. That value falls inside the range once widened by 10%.
- The Section 4.2 list of calibrations that meet the requirements does not match Tables 5 to 7 exactly. IRT-2 Tmax with constant offset has repeatability 0.22 °C, above the 0.2 limit, and IRT-2 TCEmax with binning meets all four requirements but is not listed.
- The IRT-1 weighted linear bias (0.22 °C) is larger than NCIT model C's (0.15 °C), which conflicts with the strict reading of "better than all six NCITs".

**Missing:** nothing that stops the claims. A few points could not be settled:
- Without the figures, I could not see Figure 3's segment breakpoints or the plotted values.
- Without code, all the method details above remain open.
- The NCIT measurements are not in this paper.
