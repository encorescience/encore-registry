**doi:10.1093/pnasnexus/pgaf204, "Deconstructing neural predictors of risky choice": `partial`**

- **Deciding evidence:** the dataset's README says it "includes original data reported in Mortazavi et al., PNAS Nexus, 2025", from 75 adults scanned on the Skewed Gambling Task. That matches the paper's original sample (n = 75).
- **Why not `primary`:** the paper also reports findings from three samples this dataset does not hold:
  - The two Mixed Gambles Task samples (n = 15 and n = 108) are in ds000005 and ds001734.
  - The replication sample (n = 32) comes from an earlier study. The data statement gives no separate raw-data deposit for it.
- **Likely duplicate:** the paper names ds006105, not ds006108, as the deposit of its original data. The two have the same title, authors, task and number of subjects. Their file counts and total sizes for the images and events also match. They look like the same data deposited twice, but I did not open or compare any data files.

ds006105 is also in the target list, names the same paper, and has no match file yet. Someone should decide whether both need an attempt, since running both would probably repeat the same work.

The verdict is in `papers/match/openneuro-ds006108.yaml`, with `data_in` listing ds006105, ds000005, ds001734 and OSF fvd69. The file passes validation.
