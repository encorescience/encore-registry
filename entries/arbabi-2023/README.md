# Arbabi et al. (2023): microglial contamination in Patch-seq data

Tests the findings of [Arbabi et al. (2023)](https://doi.org/10.1016/j.isci.2023.107329) on
microglial contamination of human and mouse Patch-seq neurons. The electrophysiology is streamed
from the Allen Patch-seq recordings on DANDI: mouse visual cortex from
[DANDI:000020](https://dandiarchive.org/dandiset/000020/0.210913.1639), and human cortex from
[DANDI:000023](https://dandiarchive.org/dandiset/000023/0.210914.1900). The paper names
[DANDI:000209](https://dandiarchive.org/dandiset/000209/0.230522.1918) for its human traces, but that
dandiset holds none of the paper's 278 human cells; DANDI:000023 holds all of them. The per-cell
contamination scores, cell metadata and donor histology come from the paper's code repository
(github.com/keon-arbabi/patch-seq-microglia at bb5c0e2), and the Scala et al. data from
github.com/berenslab/mini-atlas at 3bf98a5.

| Claim | Outcome |
|---|---|
| Mean contamination scores, human above mouse (Figure 1E, 1H) | Reproduced |
| Donor, histology, break-in time and seal resistance associations in human cells (Figure 2A to 2C, S2B) | Reproduced |
| Subclass, t-type and layer differences in Gouwens cells (Figure 2D, 2E, S3) | Reproduced |
| Scala depth, t-type, matched t-types, variance partition and mixed models (Figure S5A, S5C to S5E, S7) | Reproduced |
| Variance partition in human cells (Figure 2F, top) | Partially reproduced |
| Human example cells, correlations, variance explained and mixed models (Figure 4A to 4C, 4G) | Reproduced |
| Mouse Pvalb Sema3e correlations and example cells (Figure 4D to 4F) | Reproduced |
| Links of the paper's cells to the dandisets | Mouse reproduced; human partially (cells in 000023, not 000209) |
| Gouwens variance partition and mixed models (Figure 2F bottom, 4G) | Blocked: too large |
| Transcriptome claims (Figure 1C, 1D, 1F, 1G, 3, S6) | Blocked: R software, outside data |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made on the data: every scored cell was matched to a file by session; donors and animals map
one to one to DANDI subjects; the IPFX features, seal resistances and recording dates computed from
the files were compared with the paper's per-cell table, and agree for nearly all cells; units and
ranges of each feature are printed in the `sanity` cells.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/arbabi-2023-01.yaml`](../../attempts/arbabi-2023-01.yaml).

- `reproduce_arbabi_2023_scores.ipynb`: claims on the scores and metadata alone (under a minute).
- `reproduce_arbabi_2023_human.ipynb`: human claims; streams 278 files, about 20 minutes.
- `reproduce_arbabi_2023_mouse.ipynb`: mouse claims; streams the 176 Pvalb Sema3e files, about 13
  minutes.
- `microglia.py`: loading the paper's tables and the files, IPFX features under the paper's
  settings, and the mixed models and variance partition of the paper's code.
