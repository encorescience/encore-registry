**10.3389/fnmol.2023.1148219: `primary`**

- **Deciding evidence:** the paper's data availability statement says "Source data with statistical evaluations for each figure are provided on the Dryad data repository ( https://doi.org/10.5061/dryad.v15dv420w )". The dataset's file list has one file for each of Figures 1 to 7, and its title and abstract match the paper's.
- **Why the checks left it open:** the paper also cites Zenodo:6712248. That record is the Dendritic Spine Counter software, not data.
- **Limit on what can be reproduced:** the raw sequencing reads behind the transcriptome analysis (Figure 4) are in GEO, GSE223096. I chose `primary` over `partial` because the dataset includes a source data file for Figure 4 too. I did not open it, so whether it covers every Figure 4 panel is unconfirmed. Claims that need the raw reads cannot be tested from this dataset.

`papers/match/dryad-v15dv420w.yaml` passes validation (exit 0). I opened no data files, including the dataset's README, and committed nothing.
