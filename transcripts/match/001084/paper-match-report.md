The dataset has one named paper, and I judged it `partial`. `papers/match/001084.yaml` passes validation, and its status is `matched`.

**doi:10.1016/j.neuron.2023.12.011 (Vu et al. 2024): `partial`**

- **Deciding evidence:** The paper's participant section lists three Drd1-cre mice, used for Figures 1C, 3A–B and 7. The archive lists one D1-Cre subject (842).
- **It is this paper's data:** The title and authors match. The archive's release notes say the sessions were re-converted after "a reproduction attempt of Vu et al. 2024".
- **What can be tested:**
  - The head-fixed dopamine findings. Seven DL mice have one session each, matching the paper's n = 7, and there is also the long DL15 series.
  - The dopamine release experiments with optogenetic stimulation. All four DAT-cre mice are present.
- **What appears to be missing:** The jaw movement experiment (Figure 7) and the freely moving recordings (Figure 3).
- **Where the rest is:** The paper names Zenodo:10272874 as holding all its original data, so I recorded that in `data_in`. The Zenodo record describes preprocessed data for each figure, including Figures 3 and 7.

**Uncertainty:** I read the missing parts from subject and session metadata, checking one session per subject, and opened no data files. All the session descriptions I read carry the same general treadmill text, so they are weak evidence about any single session. The mouse count is the stronger evidence.
