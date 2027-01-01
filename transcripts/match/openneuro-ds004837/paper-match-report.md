**doi:10.1111/ejn.16107: `primary`.** The dataset's README describes the paper's oddball paradigm and says "Extended description at: https://doi.org/10.1111/ejn.16107".

- **Supporting evidence:** The paper's data statement says its MEG and MRI data will be available on OpenNeuro, though it gives no accession number. The participant groups (controls, first-episode schizophrenia, first-episode affective psychosis) and the grants (MH108568, MH113533) also match.
- **Missing participants:** The archive lists 60 subjects, while the paper recruited 67 and used 52 in its main analysis. The metadata I read do not say who is missing, so the exact samples may not be fully recoverable.
- **Missing scans:** The archive lists T1 images but not the T2 or resting fMRI scans the paper used for its cortical parcellation. The source localisation may therefore need a T1-only route, which the paper itself used for one patient.

The verdict is in `papers/match/openneuro-ds004837.yaml`, and the file passes validation (exit 0). I opened no data files and committed nothing.
