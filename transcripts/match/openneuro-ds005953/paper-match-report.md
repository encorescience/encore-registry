Both papers linked to OPENNEURO:ds005953 are `partial`. `papers/match/openneuro-ds005953.yaml` has both verdicts and passes validation.

- **doi:10.1093/cercor/bhu091 (Hermes et al. 2015): `partial`.** The dataset matches the paper's Experiment 1: "the subjects viewed static images of gratings and noise patterns for 500 ms each", with ECoG from 2 subjects. The archive README describes the same stimuli and says the data were used in this paper.
  - **Not in the dataset:** Experiment 2 (faces and houses) and the natural-image data provided by other researchers appear to be missing. I inferred this from the README and file list, without opening any data. The paper's Methods name no other repository, so there is no `data_in`.
- **doi:10.1371/journal.pbio.2001461 (Hermes et al. 2017): `partial`.** The paper re-analyses the same two-subject ECoG data.
  - **Not in the dataset:** its BOLD findings rest on fMRI from four other subjects, and the dataset is iEEG only. The paper's data statement puts both on OSF: "ECoG and fMRI data are available for download on https://osf.io/v22bm/". I recorded `data_in: OSF:v22bm`.

**Next attempt:** under the pipeline's rule, an attempt would use the 2015 paper, as the first `partial` one listed. Its Experiment 1 findings are the ones to test.

**Missing text:** `paper/` has no text for the 2015 paper, and PMC and the publisher blocked access. I read the copy on a co-author's [Stanford page](https://stanford.edu/~wandell/data/papers/2014-Hermes-ECoG-Gamma-CC.pdf). The claims step will need that text added to the paper store.
