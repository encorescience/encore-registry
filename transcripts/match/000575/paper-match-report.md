**DANDI:000575: one paper, judged `primary`**

- **doi:10.1016/j.neuroimage.2022.119123** ("Persistent neuronal firing in the medial temporal lobe…"): `primary`, `by: agent`.
  - **Deciding evidence:** the paper's data statement says "All data and code needed to evaluate the conclusions in the paper are available in G-Node: https://gin.g-node.org/USZ_NCH/Human_MTL_units_visual_WM/". The archive metadata lists that same G-Node dataset as `IsVariantFormOf` this dandiset.
  - **Supporting evidence:** the dandiset's description repeats the paper's abstract word for word: 13 epilepsy patients, 7 of them male, single neurons in the medial temporal lobe, and the same colored-squares change detection task. The authors are also the same.
  - **One gap:** the paper reports 16 sessions from 13 participants. The file paths show 15 different session timestamps across 13 subjects, so one session may be missing or merged with another. I noted this in `reason`.

The validator finished with no errors and printed nothing. Only `papers/match/000575.yaml` was changed, and nothing was committed.
