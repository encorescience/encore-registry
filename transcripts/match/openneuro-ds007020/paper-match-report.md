**doi:10.1016/j.prdoa.2025.100409 ("Linear predictive coding electroencephalography algorithms predict mortality in Parkinson's disease"): `primary`**

- **Deciding evidence:** the archive README says the dataset "was originally used to evaluate whether resting-state EEG can help distinguish subjects who were later deceased from those who remained living (mortality classification)". That is the paper's own analysis.
- **Cohort:** the paper recruited 94 Parkinson's disease patients at the University of Iowa, and the dataset has 94 subjects, all with `PD` IDs. Both describe resting-state EEG at 500 Hz.
- **Authors and data statement:** all four dataset authors are on the paper. Its data statement promises the data on OpenNeuro, but gives no accession number.

**Limits for the claims**
- **Missing clinical data:** the README says only the living or deceased label is shared, with no age, cognition, UPDRS or disease duration. The mortality classification should be testable. The correlations with time to death and the clinical comparisons may not be. I noted this in `reason`.
- **README discrepancy:** it also mentions "age-matched healthy control subjects", but the subject count and IDs match the paper's patient-only cohort. I did not record this in the file.

`papers/match/openneuro-ds007020.yaml` passes validation. I opened no data files and committed nothing.
