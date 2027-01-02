**doi:10.1093/pnasnexus/pgaf204, "Deconstructing neural predictors of risky choice": `partial`**

- **Deciding evidence:** the paper's Data Availability section says "Raw brain data from the original dataset have been deposited in the OpenNeuro repository" and links ds006105. The archive readme matches it: 75 adults, fMRI, Skewed Gambling Task.
- **Testable here:** findings on the original sample (n = 75), on which the paper fixed its models.
- **Why not `primary`:** the paper analyses four samples, and the other three are not in this dataset.
  - The two generalization samples are OpenNeuro ds000005 (n = 15) and ds001734 (n = 108).
  - The replication sample (n = 32, Leong et al.) has no repository named for its raw data.
  - The debt and assets findings pool the original and replication samples. The questionnaire data are on OSF (fvd69).

I listed ds000005, ds001734 and OSF fvd69 in `data_in`. The match file passes validation.

**Possible duplicate:** OpenNeuro ds006108 has the same title, authors, task and number of subjects, and almost the same size. Its readme also describes the original 75-person sample. It looks like a second upload of this dataset, not the replication sample, though I compared only metadata. Check this before queueing both, since an attempt on each could repeat the same work.
