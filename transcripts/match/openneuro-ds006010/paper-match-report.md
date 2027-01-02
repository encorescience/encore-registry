**doi:10.7554/elife.106464, "A geometric shape regularity effect in the human brain": `partial`**

- **Deciding evidence:** the paper's Data availability section says "Raw fMRI data is provided at https://openneuro.org/datasets/ds006010/versions/1.0.1 and raw MEG data at https://openneuro.org/datasets/ds006012/versions/1.0.1".
- **What the dataset holds:** the fMRI data for both fMRI experiments, the category localizer and the geometric intruder task. The README lists 20 adults and 22 children. This fits the paper's 20 adults and 25 first graders, three of whom quit before any task began.
- **What it does not hold:** the MEG data are in OpenNeuro ds006012. The online behavioral data (n = 330) are in the authors' GitHub repository. Both are listed in `data_in`.
- **What can be attempted:** only the fMRI findings. The README notes small gaps in the children's data: `sub-316` has no geometry-task data, `sub-308` has no usable intruder-task data, and `sub-313` and `sub-316` each lack one localizer run. It also says the published analyses used non-defaced images, while the shared ones are defaced.

`papers/match/openneuro-ds006010.yaml` passes validation. I read only the archive's metadata and README and opened no data files.
