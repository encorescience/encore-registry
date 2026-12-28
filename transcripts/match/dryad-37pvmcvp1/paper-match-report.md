The paper is the source of this dataset's data: verdict `primary`, and `papers/match/dryad-37pvmcvp1.yaml` passes validation.

- **doi:10.1371/journal.pone.0270981** ("Molecular and electrophysiological features of GABAergic neurons in the dentate gyrus…")
  - **Deciding evidence:** the paper's Data Availability statement says "The data underlying the results presented in the study are available on Dryad" and links https://doi.org/10.5061/dryad.37pvmcvp1. That statement isn't in the stored full text, so I took it from the Europe PMC record (PMC9269967). The cheap checks had `names_this: false` for the same reason.
  - **Supporting evidence:** the dataset's files are `Input_Matrix_Hilus.xlsx`, `Input_Matrix_Cortex300.xlsx` and `CellCounts_Histology.xlsx`. These match the paper's comparison of hilar and cortical interneurons (patch-clamp with single-cell RT-PCR) and its histology cell counts.
