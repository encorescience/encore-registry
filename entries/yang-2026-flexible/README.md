# Yang (2026) on DANDI:000020

Tests the findings of Zihan Yang (2026), "Flexible Cellular Phenotypes Retain a Shared Type-Level Organization across Response Regimes" (eNeuro, doi:10.1523/eneuro.0275-26.2026), on dandiset 000020 version 0.210913.1639, the Allen Institute Patch-seq recordings of mouse visual cortex interneurons that the paper reuses.

`reproduce_yang_2026.ipynb` streams all 4,435 NWB files into memory, extracts IPFX cell features for long squares, ramps and short squares (and split-half long-square features), and recomputes every analysis of the claims file from them. Labels come from the paper's metadata join and transcriptomic counts from the NeMO Patch-seq release; no phenotype score of the paper is used. `patchseq.py` holds the loading and the measures; its docstring says where each parameter comes from. The notebook runs in about 50 minutes on 4 CPUs, almost all of it the feature extraction.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Of 30 claims, 23 are reproduced, 6 partially reproduced (join-link, split-half-reliability, table2-alignment-ttype, ttype-beyond-cre, fig4ab-rna-tracks-shared-map, fig4-alternative-panels) and one blocked (wgcna-mobility-within-type, which needs the R package WGCNA). The partial outcomes are values outside the claims file's 10% tolerances while the effect the claim states holds.

Checks made on the data: the file list and sizes against the archive's metadata; subject, session and genotype in every file against the file name and the paper's join; sampling rates, voltage and current ranges; the clock of the stimulus epochs against the spike times stored in each file (IPFX's spikes on the hero sweep match the stored ones within 2 ms, and do not after a shift or on another sweep); files deposited twice (by blob, by session and by identical feature vectors). Problems found: one recording deposited twice under two subjects and genotypes; long-square sweeps stopped during the stimulus in 1,956 cells, with nothing in the files to mark them; four files whose sweep table gives sweep 1 two response series.
