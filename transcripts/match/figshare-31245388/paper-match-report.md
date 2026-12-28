**doi:10.1101/2025.11.18.689032** (Linde, Yildiz et al., bioRxiv 2025): `partial`

- **Deciding evidence:** the figshare description names this paper by title and DOI. It says the repository contains "Neuropixels recordings from 4 mice that are either PV-Cre or conditional PV-specific Dnmt1 KO animals". That matches the Figure 1 legend, "n = 8 recordings from 2 mice per genotype". The file list agrees, with two animals per genotype and four recording folders each. All four dataset authors are authors of the paper.
- **What can be tested:** the naive-mouse electrophysiology in Figure 1, and probably Extended Data Figure 1.
- **Why not `primary`:** the paper's findings also rest on RNA sequencing, histology and behavioural tests, and on frontal cortex (ALM) recordings from trained mice. The dataset does not hold these. The paper has no data availability statement and names no dataset for them, so I left `data_in` out.

**For the claims and attempt steps:**
- The metadata does not say whether the somatosensory cortex (S1) recordings are included.
- The file list is uneven. Two of the 16 recording folders have no spiking file (`PV-Cre/animal_1/rec_3` and `PV-DNMT1/animal_2/rec_2`). Two have no LFP or CSD file (`PV-Cre/animal_1/rec_1` and `PV-Cre/animal_2/rec_3`). Two more have no CSD file. The paper's full counts of neurons or recordings may therefore not be reproducible.
- The page URL says "SOM-Cre", but the current title, description and file names all say PV.

The match file passes validation and its status is `matched`. I opened no data files and committed nothing.
