**doi:10.1038/ncomms15808** ("Neural correlates of evidence accumulation during value-based decisions revealed via simultaneous EEG-fMRI"): `primary`.

- **Deciding evidence:** the dataset's own metadata tells users to "cite the paper:10.1038/ncomms15808". Its README also repeats the paper's fMRI methods almost word for word ("we used the remaining 307 volumes for the statistical analysis presented in this study").
- **Supporting evidence:** the dataset lists the paper's authors. Its file names show EEG, fMRI and anatomical scans with two runs per subject, matching the paper's two blocks of trials.
- **Uncertain points:**
  - The archive lists 22 subjects, but the paper recorded 24 and analysed 21. Neither source explains the difference, and I noted it in `reason`.
  - The paper does not name this dataset; it says the data are available from the corresponding author on request.

The match file passes validation. I read only metadata, the README and file names, and opened no data files. The README describes the variables in the EEG files, but I put none of that in the match file.
