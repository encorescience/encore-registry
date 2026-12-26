The round 1 revision of `bayles-2018-01` is finished. One outcome changed, and the entry re-ran and passes its checks with 0 errors. The attempt now stands at 16 claims reproduced, 5 partially reproduced and 14 blocked. I did not commit or push anything.

## Outcome changed
**`gene-filter-counts`** goes from reproduced (assumed) to partially reproduced, as the verifier judged. The 48795 matches the Ensembl annotation. The 19638 is only the row count of a table that was already filtered, so it was never recomputed. The verifier agreed with the other 34 outcomes, and they stay as they were.

## Added or corrected
- **Filter:** I removed the circular 0.1 CPM line. The notebook now shows that the deposited table stops just above the paper's limit, at 0.2007 CPM. Library sizes could grow only 0.37% before a retained gene failed.
- **Right atrial ACh:** the result now says that the paper's significant difference depends on removing one value it does not disclose. The notebook adds each mouse's value and the p-value with each animal left out.
- **Combined atria:** still reproduced, but the text now calls the result weak and says why.
- **Fourth red cell:** it is the DHPG/NE ratio of male mouse 3, right atrium. That sample was already excluded, so the ratio test is unchanged.
- **Male mouse 3's NE:** the notebook had said Table 1 implies this value was left out. It now says only that it may have been: the SD fits, but the mean is 0.07 too low.
- **Matching samples:** the next closest pairs are now printed, and none is an exact multiple.
- **Sheet 2:** its "top 100" lists run to 101 and 102 genes. The first 100 of each share 94, as computed here.
- **Versions:** checksums are now compared for all nine files. Five are the same in all four versions. The subject sheet, sample sheet, file manifest and readme match no earlier version.
- **Reader question:** `questions/bayles-2018.yaml` asks whether note O6 ("all values present are used") should stand. Four outcomes depend on it, and the claims file is unchanged.

Round 1 is recorded under `verifications` for all 35 claims.

## Not done, and why
- **Aligning a subsample of the reads:** not tried. I estimate the smaller index needs about 12 GB, the most an attempt may use. STAR also cannot be pinned in the entry's lock file. The notes now say that the claim's first value fails if "raw reads" means the reads in SRA.
- **Reading the qPCR bars from the figures:** this would only repeat the published result.
- **The optional Panther test:** it could not decide the claim.
- **Requests that need data not deposited:** Sry reads per sample, the full gene counts and the SCG pool's counts.

`git status` also lists untracked files I did not create, such as `.bashrc`, `.mcp.json` and `scripts`. The workflow should commit only the attempt record, `entries/bayles-2018/` and the new questions file.
