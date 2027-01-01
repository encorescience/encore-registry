**doi:10.1371/journal.pone.0216185: `primary`**

- **Deciding evidence:** the Data Availability statement on the PLOS ONE page says "All raw data EEG files are available from the openneuro.org database (accession number ds001849)." The stored text under `paper/` lacks this statement, which is why the cheap check recorded `names_this: false`.
- **Supporting evidence:** the archive asks that the data be cited under this paper, and the citation it gives has the same five authors as the dataset. The paper reports 20 volunteers given active and sham TMS at DLPFC, M1 and PPC. The dataset has 20 subjects, and its file names carry those same six conditions.

The file names I read in full were those of sub-01 and sub-02. The registry's count of 120 recordings fits six per subject for all 20. I opened no data files.

`papers/match/openneuro-ds001849.yaml` is written and passes validation.
