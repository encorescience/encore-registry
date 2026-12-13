I judged the one paper for DANDI:002042 as `partial`. `papers/match/002042.yaml` passes validation.

**doi:10.64898/2026.05.29.728524**, "Emergence of Task-Related Motor Cortical Dysfunction in Mice with Progressive Parkinsonism" (archive relation IsDescribedBy): **partial**, `by: agent`.
- **What decided it:** the paper's data statement names Zenodo, not DANDI, as where its data live: "The raw and analyzed data generated throughout this study, as well as the Matlab and R codes used for data analysis, have been deposited and are publicly available from: 10.5281/zenodo.18295485".
- **Why not `other_data`:** the dataset is clearly the paper's calcium imaging. It holds one-photon GCaMP6f videos of motor cortex in MitoPark mice (28 subjects, recorded weekly), its description links this paper, and its contributors (Chehade and Chu) are the paper's first and senior authors. Findings about calcium activity can be tested on it.
- **Why not `primary`:** the archive description lists only the calcium imaging videos. Other parts of the paper rest on data it does not describe: the behaviour videos scored for reaches and grasp onsets, which the reach-aligned analyses need, and the dopamine-loss (TH) histology. I list Zenodo:18295485 in `data_in`.

The cheap checks also recorded Zenodo:20213678. I could not find that ID anywhere in the paper text or its two supplement files, so I left the checks as they were.
