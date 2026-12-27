I judged the one paper `partial` for DANDI:000008. The verdict is written to `papers/match/000008.yaml`, and `python tools/paper_match.py validate` produced no output, so the file passed.

**doi:10.1038/s41586-020-2907-3**, Scala et al. 2020, "Phenotypic variation of transcriptomic cell types in mouse motor cortex": **partial** (`by: agent`)
- **Deciding evidence:** the paper's Data availability section says: "Electrophysiological recordings are available at https://dandiarchive.org/dandiset/000008 (main data set) and https://dandiarchive.org/dandiset/000035 (physiological temperature)". The archive's description agrees: "Contained in this dandiset are the intracellular electrophysiological recordings."
- **What the dataset holds:** the room-temperature patch-clamp recordings of the paper's Patch-seq neurons. That is 1,328 cells from 266 mice in the archive, against 1,329 cells from 266 mice in the paper. Its electrophysiological findings can be tested on this dataset.
- **What it does not hold:** the transcriptomes, the morphologies and the follow-up recordings at physiological temperature. The paper's cross-modal findings also rest on these, so `data_in` lists where they are:
  - DANDI:000035 (recordings at physiological temperature)
  - NeMO, http://data.nemoarchive.org/biccn/grant/zeng/tolias (sequencing data)
  - Brain Image Library, https://download.brainimagelibrary.org/3a/88/3a88a7687ab66069/ (morphological reconstructions)

The checks had marked that the paper also names DANDI:000035, and I kept the checks as written.
