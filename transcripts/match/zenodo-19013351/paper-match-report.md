**doi:10.1038/s41467-024-51399-2: `partial`**

**Deciding evidence:** the archive describes the dataset as "deconolved wide-field calcium data from the mouse cortex featured in supplementary material of" this paper. The paper's first author deposited it. The technique, the mouse cortex and the three anesthetics (isoflurane, ketamine, pentobarbital) at several doses all match the paper's.

**Why it is not `primary`:**
- The main figures rest on the filtered fluorescence signal without deconvolution. The paper used deconvolution only as a supplementary check (S7, Fig. S12), on one hemisphere of the quiet wakefulness recordings.
- The paper does not name this dataset, which was published in 2026, after the paper. Its data statement points to Zenodo:12690412 for the processed avalanches, which I listed in `data_in`.

**Uncertain points:**
- The metadata do not say whether every recording, or the heart rate data, is included. I did not open any file in the dataset, including its README.
- Zenodo:12690412 and 12690413 resolve to the same record, labelled as software: a 1.4 MB code archive. I did not check whether the avalanche data are inside it.

**For the claims reader:** exact values from the main figures may shift, because this signal was processed differently from the one the paper used.

The match file passes validation.
