I gave the one paper the archive links to DANDI:001832 the verdict **primary**. I wrote it to `papers/match/001832.yaml`, and the file passes validation.

**doi:10.64898/2026.06.17.732978**, "Cholinergic interneuron control of GABAergic circuits targeting spiny projection neurons is disrupted in parkinsonian models"
- **Deciding evidence:** the paper's Data availability section names this dataset as its data: "Raw and primary-processed neurophysiology, imaging, and RNAscope data are available through DANDI (DANDI:001832)".
- **Archive metadata agrees:** it describes the dataset as "all raw and primary-processed data underlying the study". The subjects are mice, and the techniques are patch-clamp electrophysiology and two-photon imaging.
- **The other records the paper names don't change the verdict.** They are Zenodo records holding code, a key resource table and summary data. The summary data are processed from these same recordings, so they don't make this a `partial` match.
- **Simulation figures:** some figures come from simulations run by the archived code, not from recordings. Those findings can't be tested against the dataset itself.
