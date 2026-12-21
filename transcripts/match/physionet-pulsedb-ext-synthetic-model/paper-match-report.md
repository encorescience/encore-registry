I gave the one paper linked to this dataset the verdict `partial`, and the match file passes validation.

**doi:10.1038/s41467-026-72693-1**, "Cuffless hemodynamic monitoring with physics-informed machine learning models"

- **What decided it:** the Data availability section says "The synthetic datasets generated in this study have been made publicly available on PhysioNet." Those are the paper's two hybrid sets: radial blood-pressure periods taken from PulseDB, each paired with a modeled wrist bioimpedance signal. One set uses nominal parameter values and the other adds biological variability. The archive's description and file list (`BP_min2min.csv`, `ReZ_min2min.csv`, `Biolvar_*`) match them. The paper's validation of its physics-informed model on synthetic data (Fig. 4) can be tested on this dataset.
- **Why not `primary`:** the main findings come from smartwatch bioimpedance recordings in 75 healthy participants (Group 1) and 86 patients (Group 2). The paper says "the data are not publicly available." It also uses the Graphene-HGCPT dataset (its reference 34). I listed both in `data_in`.
