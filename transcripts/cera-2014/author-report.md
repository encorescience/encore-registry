All 15 claims were tested and none is blocked. The paper's main finding, that modafinil increases connectivity of the right posterior insula (PIrh), was not reproduced, though that outcome depends on a slice order the files don't give. The entry passes its check and a clean-environment run, and the handover package is built. Nothing is committed.

## 1. Outcomes

| Claim | Outcome | Rests on an assumption |
|---|---|---|
| t0-no-group-difference | reproduced | yes |
| t0-anterior-insula-fc | not reproduced (12 of 28 region/map pairs) | yes |
| t0-posterior-insula-fc | not reproduced (8 of 28) | |
| anterior-posterior-patterns-differ | partially reproduced (6 of 8 comparisons) | |
| t1-anterior-insula-largely-similar | reproduced (12 of 12) | yes |
| t1-anterior-insula-adds-stg-dlpfc | partially reproduced (4 of 8) | yes |
| t1-posterior-insula-fc | not reproduced (8 of 28) | |
| no-drug-effect-other-seeds | reproduced | yes |
| drug-effect-pirh | not reproduced (smallest q 0.505) | yes |
| pirh-sfg-putamen-acc-bilateral | not reproduced | |
| pirh-right-mtg | not reproduced | |
| pirh-left-insula-temporal-pole | not reproduced | yes |
| pirh-mcc-increase | not reproduced | |
| pirh-table1-only-regions | not reproduced | yes |
| pirh-table1-clusters | not reproduced | |

Two cautions on reading these:
- **Drug effect:** with ascending slice order, one voxel passes FDR in two of four readings, which formally meets the "reproduced" criterion. I assumed descending before seeing any group map and kept it. At the Table 1 locations there is no increase with the drug even without a threshold.
- **The three region claims:** these outcomes reflect the strict Bonferroni threshold, not missing connections. At FDR q < 0.05, 28, 26 and 28 of the 28 pairs are found.

## 2. Dataset, assumptions and questions

**Findings about the data**
- **Major:**
  - The T1w and EPI headers disagree by about 7 mm in z, in the same direction in every session.
  - The sidecars give phase encoding as `i`, but the image ghosts run along `j` in 26 of 26 subjects.
  - There is no slice timing or slice order.
- **Minor:**
  - Runs have 145 volumes, where the original study reports 140.
  - sub-08 has no post-session T1w image.
  - Ages, dose and pill-to-scan delay are not given.

**Findings about the paper**
- The printed threshold (q < 0.02, t > 3.93) is hard to reconcile with the cluster sizes in Table 1.
- The tables' voxel counts cannot be in 3 mm voxels.

**Assumptions:** slices were read in descending order, and white-matter and CSF signals were taken from the smoothed data. I ran the alternative to each for every claim, and also a version using 140 volumes.

**Questions for the paper's authors**
- What was the slice order?
- Were correlations or regression weights taken to the group level?
- How were the three runs combined?
- Were the tissue signals taken before or after smoothing?
- Were 140 or 145 volumes used?
- Which voxels did the Bonferroni and FDR corrections cover?

I asked a reader no questions.

## 3. Protocol points

1. **Assumptions that flip an outcome.** Step 1.6 doesn't say how to choose when the data can't settle a detail and one option changes the outcome. I kept the choice made before seeing results and disclosed the other.
2. **Absence claims.** They are judged on the main reading only, yet "an outcome that differs between readings rests on an assumption". I marked both as assumed.
3. **Initial volumes.** The claims file says no volumes were removed, but its own count (140) doesn't match the files (145). I followed the instruction and ran 140 as a variant.
4. **Outside inputs.** A normalization template and an atlas are needed, but the rules only cover data the paper relies on. The atlas and template have no DOI or commit, so I pinned them by SHA-256 and listed them as inputs.
5. **`measured`.** There is no guidance for when no cluster exists to measure. I left it out and said so in the notes.
6. **Run stamp.** The README counts towards the stamp, so editing it after a run forces another 30-minute run. The protocol could say to write the README first.
7. **Severity of missing metadata.** The table doesn't clearly place a missing field that only sometimes matters. I rated slice timing major because it changes an outcome.

## 4. Runtime and failures

The notebook takes 29 minutes on four processes. The work finished at 03:10 UTC.

I found and fixed these problems along the way:
- **Registration:** the first template had no skull, so the fits were wrong. I switched to a full-head template.
- **Tissue segmentation:** it failed for sub-05 post. I replaced the method and reprocessed all sessions.
- **FDR cutoff:** rounding could drop the voxel exactly at the threshold. The fix matches a textbook calculation in 300 simulated maps, and it is what revealed the second ascending-order voxel.

An untracked `scripts` item in the repository root is a sandbox placeholder and should not be committed.
