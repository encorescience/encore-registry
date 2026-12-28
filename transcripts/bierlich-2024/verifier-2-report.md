**Verifier report, round 2: bierlich-2024-01**

**1. Outcomes**

The claims file has 18 claims and the attempt record has 18 outcomes: 14 reproduced, 1 not_reproduced (dyad-composition-no-effect) and 3 blocked as data_missing (the two Table 1 claims and structural-no-group-difference).

- **Agreement:** I agree with all 18.
- **Assumptions:** No outcome now carries `assumed: true`. Removing it from the three ratings claims is justified. NB1 cell 33 reads the paper's deposited `mod_full_IDint.rds`, which has 59 random intercepts (IDs 4 to 62), including the 8 participants excluded from the fMRI sample. So reading i is the paper's own sample.
  - The regex reader for the .rds file is crude but adequate for counting the `r_ID[...]` names.
- **No other outcome rests on an untested reading:**
  - wb-no-association: every IPS column and design gives no cluster under all five seeds (NB2 cell 23).
  - The dyad outcome follows the criterion as written.

**2. Text against the printed outputs**

Almost every number in the conclusions, the Summary, the README and the record's notes matches the outputs. These are the exceptions:

- **README, run times:** "Each notebook takes 12 to 27 minutes" is wrong. The printed run times are 760 s, 1667 s, 1124 s and 675 s (NB1 cell 40, NB2 cell 25, NB3 cell 8, NB4 cell 7), which is about 11 to 28 minutes.
- **README and NB4 cell 8, t maps:** "The recomputed group t maps equal the paper's deposited randomise t maps to within 1e-6" says more than the outputs show.
  - Checked: the five maps in NB1 cell 6, the dyad one-sample map (NB3 cell 3) and the whole-brain IPS map again (NB4 cell 3).
  - Not checked: the whole-brain two-group maps (exp/sync/uptt cope1 and cope2) and the dyad two-group maps. For those only the extent is compared (NB2 cell 3, NB3 cell 3).
- **README, ratings:** "For the 51 analysed participants it holds … the naturalness ratings". The ratings file holds 59 participants (NB1 cells 3 and 8).
- **Record, finding 3:** "The deposited outputs cover exactly the first subject's (sub-04's) mask, 225763 voxels". Sub-04's mask has 227942 voxels. 225763 is that mask restricted to voxels non-zero in any subject (NB2 cells 3 and 4).
- **Record, roi-ips-modulation deviation:** "the sum of t matches them within Monte Carlo error" holds near p = 0.05, where differences are ≤ 0.004 (NB1 cell 30, NB2 cell 19).
  - At p 0.2 to 0.5 the differences reach 0.031, about 3 SD of Monte Carlo error. Example: 0.4842 against 0.4528 (NB2 cell 19, whole-brain TD−ASD).
  - The p here is higher than the deposited p for almost every such cluster.
  - Every cluster still falls on the same side of 0.05, so no conclusion is affected.
- **Record, table1-groups-matched-age-iq:** "no file of … the two companion studies' folders has these variables" goes beyond NB1 cell 9. That cell prints the columns of only three companion files.
- **Record, findings list (finding 6, `paper_inconsistency`, about both hemispheres):** this is weak. The same Results sentence (paper line 137) names "the right superior temporal area" explicitly. Otherwise the statement is supported: Table 2 and NB1 cell 17 have the superior temporal cluster in the right hemisphere only.

**My round-1 reasons in the record:** All 18 reasons, and my problems 1 to 7 and section C, are stated faithfully and attached to the right claims.

**3. Round-1 points**

| Point | Status |
|---|---|
| 2: ratings sample, 59 or 51 | Resolved by the deposited model (NB1 cell 33). |
| 3: corrected p against randomise | Resolved: per-cluster comparison over five tests; the sum of t fits, the sum of t − 3.1 does not (NB1 cell 30, NB2 cell 19). |
| 4: conv_brms.R and the IPS column | Resolved: the script lines are printed (NB2 cell 22) and every reading runs under five seeds (NB2 cell 23). |
| 5: p ≤ 0.05 against p < 0.05 | Resolved. |
| 6: helpers on synthetic data | Needed no change. |
| 7: notebook headers | Resolved; all four say "of 4". |
| Section C: companion files' columns | Resolved: they hold no demographics (NB1 cell 9). |

**What remains that bears on a conclusion:**

- **Point 1, dyad-composition-no-effect:**
  - Under cluster mass, the method the criterion names, there is a significant 535-voxel cluster: p 0.010 to 0.012 under all five seeds (NB3 cell 5).
  - Under TFCE, the method of the paper's scripts and of every deposited dyad output, the smallest p is 0.072. The deposited TFCE map gives 1 − p = 0.929 (NB3 cell 6).
  - In my view the claims file misreads the paper here: it follows the Methods over the code that produced the reported null.
  - The record leaves this to a reader question in questions/bierlich-2024.yaml. It is still open.
- **Second claims-file point, outcome not affected:** wb-no-association-with-produced-ips is filed as `data: elsewhere`. The produced IPS is in this OSF project, in the companion study's `data-for-analysis.csv`; the record says so in its inputs.

**4. Critical findings**

None of the record's findings is rated `critical`. Findings 1 and 8 are rated `minor`; the paper-side findings carry no severity. None meets the critical definition (data wrong in a way nothing in the files shows):

- The ratings file's extra 8 participants are evident from their IDs.
- The 4D-mask behaviour is a property of the code and is visible in the deposited output extents.

I would not re-rate any of them.
