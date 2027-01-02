I wrote `claims/fajardo-valdez-2024.yaml` with 36 claims. The quote checker reports 0 problems, and I did not commit anything.

**Text read**
- **Main text:** the PubMed Central full text (PMC10936866), including the Methods, Results, legends and Table 1.
- **Supplement:** the two files supplied under `paper/` are only the responses to reviewers. Figures 1 to 6 and S1 to S5 were not supplied, so I read them from the journal's public site.
- **Code:** `alffajardo/TLE2023_fMRI` at commit `d853302`. It holds result maps, the ROI template and plotting scripts, but no statistical, preprocessing or behavioural code, although the paper says the code for the statistical models is there.
- **Possible subject-level data:** the repository's `all_array.nii.gz` is sized like the 46 subjects' connectivity matrices. I saw only its shape, range and a generic cluster summary, and no claim uses it. I did not open the dataset.

**Counts**

| Field | Claims |
|---|---|
| Quote | 35 (the other one is `inferred`, from scatter plots) |
| Statistics | 21 |
| Expected values | 12 |
| Criterion | 36 |

**Details the paper leaves open, with the readings named**
- **Cognitive score test:** Student's t, Welch's t or Mann-Whitney.
- **Connectivity scale:** Fisher z or Pearson r.
- **Connectivity term in the score models:** tested first in sequence or adjusted for group. The printed F values suggest the first, which is my inference.
- **Network-Based Statistic:** component size by extent or intensity, and run on the whole matrix or by block.
- **Covariate models:** which onset measure is used, and what onset value controls get.
- **Overlap of score-related edges with group differences:** three ways of counting "most".
- **Task model:** the period each load regressor covers, and smoothing of 6 or 5 mm.
- **Task ROIs:** their coordinates, since Table 1 lists only the resting-state ROIs. The choice between t and Mann-Whitney is also open.
- **Behaviour:** the samples and the post hoc corrections. Missed trials count as incorrect, or as dropped.
- **Retention map:** whether "both groups" means pooled or each group separately.
- **Brain-score correlations:** voxelwise or ROI-based, and how the plotted value was taken.
- **Hippocampal seed:** contralateral in the text, ipsilateral in the figure.

**Missing or contradictory in the paper**
- **Cognitive group means:** none are printed, so 18 expected values were measured from Figure 2.
- **S1 Fig:** its "Included" and "Not included" labels appear swapped. Only the swapped reading gives the stated sample sizes.
- **Accuracy tests:** their degrees of freedom imply 69 participants, but 66 were recruited.
- **Frontal operculum:** the text says activity is greater in patients, and the next sentence contradicts it. The claim is tested as written.
- **Edge labels:** they disagree between Figures 3A, 3D, 3E and S3. This and the smaller inconsistencies are listed in the file's opening comment.
