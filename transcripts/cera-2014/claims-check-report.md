**Checker:** `claims/cera-2014.yaml: 15 claims, 13 quotes, 11 statistical values, 0 problems` (run after the edits)

I read the full text and both supplementary files, including the scanned Italian protocol. I also checked the header's acquisition details against the original study's text. All eleven Table 1 rows match the file. Every main finding has a claim, and none comes from another source.

**Changes in the header**
- **[S] seeds:** it said the seed sphere is smaller than one 3 mm voxel. Its volume is 65 mm³, about 2.4 voxels, so this is corrected.
- **[W], [B] tests:** two-sided testing, and in [B] the voxel set and per-map FDR, had no source. They are now marked as this file's choices.
- **[R] regions:** the paper gives no borders for the insula subdivisions, ACC, dorsal ACC, aMCC or MCC. Labels are now fixed and marked as this file's choice, as are all bounds for a partial outcome.
- **Conflicts:** I corrected the MCC entry, since only the Discussion names it as a drug effect. I added mismatches between the Results and Table 2, and between the article and its supplement on randomization and planned groups.

**Changes by claim**
- **`t0-no-group-difference`:** the ANOVA contrast named in the Figure 4 legend now decides. The two-sample t test, which decided before, is now a variant.
- **`t1-anterior-insula-adds-stg-dlpfc`:** it now notes that Table 2 lists no dlPFC cluster at T1 for the anterior seeds.
- **`t1-posterior-insula-fc`:** the wording is now "posterior/middle insula", as printed. It also notes that Table 2 lists no parahippocampus or MCC in these maps.
- **`pirh-right-mtg`:** "near the printed place" had no distance, so the second reading is now all of right BA 22.
- **`pirh-mcc-increase`:** the region is now fixed, a cut quotation is completed, and the paired t test is marked as this file's choice.
- **`pirh-table1-clusters`:** the statement now says only what Table 1 lists. The number of clusters found is reported but does not decide.

**Still open**
- The paper does not name the error term of the T0 contrast. The file uses the pooled error (48 df), and the outcome may depend on it.
- The value taken to the group level, how the three runs are combined, and how the FDR threshold carries over are open. Each has named readings.
- Cluster sizes in 1 mm voxels are inferred, and the right MTG y of "-407." is read as -40.7.
- I did not see images of Figures 2 to 5, so regions shown only there are unchecked.

**Ready:** yes, `ready: true` is recorded under `checks`. Nothing was committed or pushed.
