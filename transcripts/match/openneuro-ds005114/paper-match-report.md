**doi:10.1007/s11682-019-00171-y (Cavanagh et al., mild TBI, frontal theta and white matter): `partial`**

- **Deciding evidence:** the dataset's README says "Published here: https://pubmed.ncbi.nlm.nih.gov/31368085/", and Europe PMC resolves that PubMed ID to this DOI. The task (DPX), the EEG, the three sessions and their timing also match the paper's Methods.
- **Why not `primary`:** the README says "MRI will be uploaded later", and the archive lists EEG as the only modality. The behavioral and theta synchrony findings can be tested on this dataset.
- **Uncertain:** the file list shows group-level fractional anisotropy and joint ICA files. I did not open them, so I can't say whether they are enough to test the white matter findings.
- **Other deposit:** the paper doesn't name OpenNeuro. It gives its data and code as PRED+CT accession d010, which I recorded in `data_in`. I did not check whether that deposit includes the MRI.

An attempt can go ahead with this paper. `papers/match/openneuro-ds005114.yaml` passes validation, and I committed nothing.
