**doi:10.1101/2024.12.22.629963 is `partial`** (Mantas et al., bioRxiv preprint).

- **Deciding evidence:** the archive describes the dataset as "behavioral video and fiber photometry recordings from a study of Anxa1-expressing dopamine neurons". Its mouse lines, manipulations and tasks match the paper's Methods. It also refers to "the 37 motifs reported in the paper", the same number the paper gives. The paper itself does not name DANDI:001828.
- **What can be tested on it:** findings from the open field (speed and action motifs), the arrow maze, forelimb reaching, water-reward photometry, and optogenetic stimulation with dLight photometry.
- **What it does not describe:** RNA-seq, histology, patient-derived neurons, optogenetic self-stimulation, and the fixed and progressive ratio tests. The findings on Anxa1+ neuron vulnerability and on motivation rest largely on these, which is why the verdict is not `primary`.
- **Data elsewhere:** the paper puts the RNA-seq in GEO under GSE282753, which I recorded in `data_in`. I did not check whether that record is public.

**Unresolved:** the paper lists its data and materials in a Key Resource Table at Zenodo (10.5281/zenodo.14138011). That DOI returned a 404 today, so I could not see what it points to. The `reason` in the file says this.

`papers/match/001828.yaml` passes validation, and I checked each quote against its source text. I opened no data files and committed nothing.
