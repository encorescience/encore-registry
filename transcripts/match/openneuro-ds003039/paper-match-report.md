**doi:10.3389/fspor.2022.945341: `primary`.**

- **Deciding evidence:** its Data availability statement gives this exact dataset and version, `https://openneuro.org/datasets/ds003039/versions/1.0.2`, as the paper's data.
- **Study match:** the archive describes the same study, with 19 participants walking two outdoor routes, each with and without self-paced button pressing. Its author list includes Jacobsen, whose GitHub repository holds the paper's code.
- **OSF:a8qcm:** this is the other source the checks flagged. The paper cites it only for "Experimental files", so I did not count it as a second dataset.

The verdict is in `papers/match/openneuro-ds003039.yaml`, which passes validation. I opened no data files and committed nothing.

Two points for a person, neither written in the match file:

- **An earlier paper on the same data:** the archive's own reference is Jacobsen et al. 2020, "A walk in the park? Characterizing gait-related artifacts in mobile EEG recordings" (doi:10.1111/ejn.14965). The 2022 paper says the dataset was analysed in a previous publication, which appears to be this one. The target does not list it, so I gave it no verdict; it could be added through triage.
- **Possible duplicate subjects:** in the public file list, sub-005 and sub-007 have identical sizes for the `.fdt`, `.set` and `events.tsv` files, and so do sub-009 and sub-013. That may mean duplicated uploads, but I did not check the contents. Keep this from the claims reader, who must not learn what the data hold.
