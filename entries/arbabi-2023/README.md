# Arbabi et al. (2023) on the Allen Patch-seq dandisets

Tests the findings of [Arbabi et al. (2023)](https://doi.org/10.1016/j.isci.2023.107329), "Investigating
microglia-neuron crosstalk by characterizing microglial contamination in human and mouse patch-seq
datasets", on the dandisets the paper names for its electrophysiology:
[DANDI:000020](https://dandiarchive.org/dandiset/000020/0.210913.1639) (mouse visual cortex, Gouwens et
al.) and [DANDI:000209](https://dandiarchive.org/dandiset/000209/0.230522.1918) (human). None of the
paper's human cells are in DANDI:000209; all of them are in
[DANDI:000023](https://dandiarchive.org/dandiset/000023/0.210914.1900), which is read in its place.
The contamination scores, the Allen metadata and the donor histology come from the paper's code
repository, and the Scala et al. data from that study's repository.

| Claim | Outcome |
|---|---|
| The human cells are in the dandiset the paper names, with its features | Partially reproduced (in DANDI:000023, not 000209) |
| The mouse cells are in DANDI:000020, with the paper's features | Reproduced |
| Microglial markers are common and astrocyte markers rare in Patch-seq neurons | Blocked |
| Cells cluster in part by contamination (UMAP) | Blocked: not runnable |
| Mean scores, human 0.34 against mouse 0.19, 0.15 and 0.14 | Reproduced |
| Contamination differs between human donors (p = 4.3e-6) | Reproduced |
| Higher GFAP and IBA1 staining goes with higher contamination | Reproduced |
| Later recorded human cells are less contaminated (R = -0.33) | Reproduced |
| Higher seal resistance goes with less contamination (R = -0.15) | Reproduced |
| Mouse subclasses and t-types differ in contamination | Reproduced (two claims) |
| Mouse layers differ in contamination | Reproduced |
| Scala t-types, depth, matched types with Gouwens, variance partition | Reproduced (four claims) |
| Human variance partition (donor 20.3%, break-in time 9.25%, ...) | Partially reproduced |
| Mouse variance partition (animal 2.98%, t-type 2.05%) | Reproduced |
| Contamination signature genes, general signatures, enrichments (four claims) | Blocked: not runnable |
| Human example cells and FREM3 correlations (three claims) | Reproduced |
| Mouse Pvalb Sema3e correlations and example cells | Reproduced |
| Human mixed models of electrophysiology | Reproduced |
| Mouse mixed models of electrophysiology (two claims) | Reproduced |
| Scala mixed models of electrophysiology | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/arbabi-2023-02.yaml`](../../attempts/arbabi-2023-02.yaml).

Checks made on the data (each notebook's `sanity` cell): counts of files, subjects, donors and cells
against the metadata sheets; one donor or animal per DANDI subject; the session id in each file
against its file name; the session start time against IPFX's recording date; ranges and units of
every feature used; that input resistance is positive, which holds under F-a in 306 of 307 human
cells (minimum -18.75 MOhm) and in 4,172 of 4,175 mouse cells of the association analyses (minimum
-88.37 MOhm); the reading of the files with a faster reader, and of the seal sweep alone, against
IPFX's own reader; and the mixed-model fit against statsmodels.

- `berg_human.ipynb`: the human cells, DANDI:000209 and DANDI:000023. Four to five minutes, most of it
  streaming and extracting the 318 files.
- `gouwens_mouse.ipynb`: the mouse cells, DANDI:000020. About eight minutes: the seal sweep and
  session start time of all 4,435 files, and full features of the 176 Pvalb Sema3e cells.
- `gouwens_models.ipynb`: the mixed models of electrophysiology on the mouse cells, DANDI:000020.
  30 to 45 minutes, depending on the network, most of it streaming and extracting the 4,193 files of the cells analysed.
- `scores_scala.ipynb`: the score summaries and the Scala et al. claims. About a minute.
- `microglia.py`: loading the paper's tables, IPFX feature extraction from streamed files, and the
  mixed models and variance partitions. Other notebooks on these dandisets can import it.
