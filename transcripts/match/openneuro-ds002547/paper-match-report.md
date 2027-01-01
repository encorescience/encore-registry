**doi:10.1093/scan/nsx037** (Oosterwijk et al. 2017, "Shared states"): `primary`

- **Deciding evidence:** the dataset's README says "This 3T fMRI dataset belongs to the article 'Shared states: using MVPA to test neural overlap between self-focused emotion imagery and other-focused emotion understanding'".
- **Supporting evidence:** the paper does not name the dataset, but its Methods match. Both describe 3T fMRI, one other-focused run and two self-focused runs per session, and 13 subjects scanned twice. The dataset's authors include Oosterwijk, and it asks to be cited by this paper.
- **Subject count differs:** the archive holds 26 subjects, while the paper tested 22 and excluded two from its validation set. The extra four are single-session subjects. The metadata I read does not say which subjects the paper used, and the `reason` field says so. An attempt will need to settle this.
- **Incomplete sessions:** by file name, `sub-14` has no other-task run and `sub-21` session 1 has only one self-task run. This is not in the match file.

`papers/match/openneuro-ds002547.yaml` passes validation. I read only the archive's metadata and file names, and opened no data files.
