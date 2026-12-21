I gave the one paper the archive links to this dataset a verdict of **partial**. I wrote it to `papers/match/ebrains-ywyk-mgf.yaml` and it passes validation.

**doi:10.64898/2026.01.08.698542** (Sicardi et al., HypoAtlas at 17.2 T). The full text in `paper/` is the Nature Communications version, which has a different title from the preprint's.
- **What decided it:** the dataset holds only the paper's resting-state fMRI. The archive describes "rs-fMRI volumes acquired from 13 adult mice (6 male, 7 female) at 17.2 T", and the Methods use the same cohort: "13 mice scanned with rs-fMRI". The paper's functional connectivity, network and lateralization findings can be tested on this dataset.
- **What it does not hold:** the paper's other findings rest on other data.
  - The atlas template and segmentation are in two other EBRAINS datasets, which the paper's Data availability section names: EBRAINS:BCZD-T18 and EBRAINS:2SN7-JH7. I listed both under `data_in`.
  - The ex vivo diffusion and in vivo spectroscopy data are not deposited. The paper says they are "available from the corresponding authors upon request".

I kept the `checks` the script wrote and did not commit.
