**doi:10.3758/s13428-026-03099-6: `partial`**

- **Deciding evidence:** the paper says "All raw data by participant and the preprocessed databases are available in the public open-access online repository: https://osf.io/tfhea/". OSF:6gnr5 ("Database") is the data component of that project, whose title is the paper's own.
- **Subjects match:** the paper reports 123 participants in minimal-training and overtraining groups. The dataset's file names show 123 distinct subjects, in 1-day and 3-day training groups.
- **Why not `primary`:** one of the abstract's findings comes from reanalysing data from Pool et al. (2022) and Gera et al. (2023). The paper took those from two GitHub repositories, `evapool/MULTILAB_HABIT` and `ranigera/MultiModalMRI_Habits`, and this component's file list shows neither. Both are in `data_in`.
- **What can be tested here:** findings from the paper's own experiment, which is its main study. Claims about the Pool and Gera reanalyses cannot be tested on this dataset.

The match file passes validation. I read only metadata and file names, and opened no data files.
