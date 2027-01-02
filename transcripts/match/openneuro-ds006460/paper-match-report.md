**doi:10.1117/1.nph.12.3.035010: `partial`**

- **Deciding evidence:** the paper's Code and Data Availability section splits its recordings across two datasets: "for Sparse data: https://openneuro.org/datasets/ds006459 , for HD data: https://openneuro.org/datasets/ds006460".
- **What this dataset holds:** the high-density (HD) array recordings. The archive lists 17 subjects, one session and the `WordStroop` task, which matches the 17 subjects the paper analysed. The dataset is named "..._HD_Anderson_2025" and cites this paper.
- **What is missing:** the sparse array recordings of the same subjects, which are in OpenNeuro:ds006459 (recorded in `data_in`).
- **Effect on an attempt:** findings on the HD array alone can be tested here. The paper's main comparisons between the HD and sparse arrays need both datasets.

`papers/match/openneuro-ds006460.yaml` passes validation. I did not open or download any data files.
