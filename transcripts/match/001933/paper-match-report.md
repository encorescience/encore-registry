**doi:10.1038/s41467-026-75194-3** (Leucine-rich repeat kinase 2 impairs the release sites of Parkinson's disease vulnerable dopamine axons): `partial`

- **Deciding evidence:** the archive description says the dandiset "holds the fiber photometry and optogenetics recordings behind Figure 6 and Supplementary Figures 7 and 8 of the paper, from the 27 mice kept for analysis".
- **Cross-check:** the subject names in the file paths match the paper's groups:

| Line | LRRK2 G2019S mice | Wild-type mice |
|---|---|---|
| Anxa1 | 8 | 7 |
| Calb1 | 7 | 5 |

- **What can be tested:** the findings on evoked and spontaneous dopamine release in the Anxa1 and Calb1 subtypes.
- **What cannot:** the proteomics, imaging and western blot findings. Their data are in PRIDE (PXD065003, PXD065006, PXD065125), the BioImage Archive (S-BIAD2070, 2071, 2072, 2074) and Zenodo:19930567, all listed in `data_in`.
- **Uncertainty:** the paper's data statement does not name DANDI:001933. The link rests on the archive description, the matching experiment and group sizes, and the shared title and authors.

The paper prints one PRIDE identifier as "PXD0651255", but its link and the archive metadata both give PXD065125, so I used that.

`papers/match/001933.yaml` passes validation, and the quotes match their sources. I opened no data files and committed nothing.
