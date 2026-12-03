I wrote `claims/alvarez-estevez-2022.yaml` and the quote checker passes with 0 problems.

**Text read:** the version of record (open access, PMC9522290 from Europe PMC, as flattened text): main text, Methods, Tables 1 to 4, figure legends and Discussion. There was no PDF; Figures 1 and 2 are bar plots of the Table 2 and 3 medians, so they weren't needed. The reference list is missing from the extracted text.

**Supplements:** none were supplied (S1 to S3 per-recording appendices, S4 selection correlation analyses, S5 annotation ZIP). The main results are the pooled numbers in Tables 2 to 4 of the main text, so I wrote claims for them. The per-recording results (including the Brown-Forsythe variance tests) and the S4 selection check have no claims.

**Code:** none read. The paper links only the Polyman software and automatic-scoring source (ref 33) and a Matlab ICC(A,1) function (ref 38). Neither is the analysis code, and their URLs are not in the text.

**Counts:**
- 21 claims.
- 20 have quotes; 1 is `inferred` (the Table 4 index medians, which only the table states).
- 64 statistical values: Wilcoxon p-values, ICC-versus-r0 p-values and 95% CIs.
- Every claim has expected values except 4; 12 have a criterion.
- All claims use the dataset.

**Details the paper leaves open, with the readings named:**
- **Cohen's D for paired data:** (a) d_z, the mean difference over the SD of the differences; (b) the mean difference over the pooled SD; (c) the mean difference over the manual SD.
- **"Altogether" scoring time (n = 60):** how each scorer's four task times are combined into one sum is not said. Readings: (a) pair recordings by their position in the dataset; (b) pair them by selection percentile.
- **Undefined kappa** (neither scorer marks an event in a recording): (a) count it as 1; (b) leave it out, so n falls below 330.
- **WASO:** wake (a) up to lights on or (b) up to the last sleep epoch.
- **Event indices** (AHI, AI, HI, ODI, ArI): events counted (a) over all time in bed or (b) during sleep only, per hour of TST from the clinical hypnogram.
- **PLMI:** respiratory-related leg movements (a) kept, as the Methods say, or (b) excluded, as the WASM2016 default.
- **ICC test against r0:** the paper names no test. I took the one-sided McGraw and Wong F test, because the printed SOL p = 0.5589 (with the lower semi-automatic ICC) fits a one-sided test.
- **Fixed as standard choices:** the mini-epoch grid starts at lights off; wake and sleep contexts come from the clinical hypnogram; apnea types are pooled.
- **Threshold fixed by me:** a difference of 0.05 or less counts as "similar" kappa between tasks, since the paper gives none.

**Inconsistencies in the paper, recorded in the criteria:**
- The ArI semi-automatic ICC is 0.77 in Table 4 and 0.76 in the Discussion.
- The Results cite "Table 3" for the r0 column, which is in Table 4.

**Missing from the paper:** S1 to S4, which the per-recording and selection results would need. Whether the PhysioNet dataset holds the scoring times and the clinical hypnograms is left for the author to check.
