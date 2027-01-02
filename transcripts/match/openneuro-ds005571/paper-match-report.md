**doi:10.1038/s41467-024-54244-8 is `partial`** (by agent). `papers/match/openneuro-ds005571.yaml` passes validation.

- **Deciding evidence:** the paper's Data availability section says "The neuronal data generated in this study are available in a public repository on openNEURO (10.18112/openneuro.ds005571.v1.0.0)". The dataset's own metadata cites this paper in return.
- **What the dataset covers:** it lists 29 subjects with MRI and EEG, and the MSIT and Go-Nogo tasks. That matches the paper's fMRI experiment (26 subjects) and its TMS-EEG experiment (24 subjects).
- **Why not `primary`:** the behavioral modelling findings rest on separate samples of 30 and 57 subjects. The paper places its behavioral data at Zenodo:13919426, which I listed in `data_in`.

**Still uncertain:**
- **fMRI replication sample:** the paper does not say where the images of these 56 subjects are. This dataset has too few subjects to hold them.
- **Subject count:** the paper's numbers imply 32 distinct subjects across the fMRI and TMS-EEG experiments (26 + 24, with 18 in both), but the dataset lists 29. A few may be missing. This point is not in the match file.
