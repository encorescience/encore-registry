I judged the one paper on this dataset as `partial`, and the match file passes validation.

- **doi:10.3389/fnagi.2021.668948** (Vitale et al. 2021, APPPS1 CA1 excitability): **partial**.
  - **Deciding evidence:** the paper says "we recorded CA1 pyramidal neurons of mice at 1, 3–4, and 9–10 months of age", but the archive metadata covers only "two age points", 3-4 and 9-10 months.
  - **What the dataset holds:** the file list agrees with that. It has APPPS1 and control folders for 3-4 and 9-10 months only (76 ABF recordings), so the paper's two 1-month groups (WT-1m, AD-1m) are missing.
  - **What can be tested:** findings at 3-4 and 9-10 months can be tested on this dataset. Comparisons that involve 1-month mice cannot.
  - **Where the rest is:** the paper's data statement points to the EBRAINS live paper page, which I put in `data_in`. No other target in the registry holds the 1-month recordings.
