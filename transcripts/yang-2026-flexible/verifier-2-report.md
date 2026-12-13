**Round-2 verification: Yang (2026) on DANDI:000020, attempt yang-2026-flexible-02**

**1. Outcomes**

The claims file has 30 claims. The attempt record has 30 outcomes: 25 reproduced, 4 partially reproduced and 1 blocked. I agree with all 30.

- **join-link** (partially reproduced): Long-pulse membership agrees for 0.9813 of rows, below the criterion's 99% (cell 29).
- **split-half-reliability** (now reproduced): I agree with the change. The criterion fixes the random candidate at "random (seed 0)". Under seed 0 every value is within tolerance (cell 51), and the record correctly sets `seed_sensitive`.
- **table2-alignment-ttype and ttype-beyond-cre** (partially reproduced): Every p is 0.0099, but the values are out of tolerance. The spread over the five seeds is wider than the tolerances (cells 59 and 62).
- **fig4ab-rna-tracks-shared-map** (partially reproduced): The rank-range correlation is 0.095 against 0.083 ± 0.0083 (cell 99).
- **fig4-alternative-panels** (reproduced): The criterion's "reproduced" condition holds as written (cell 102).
- **wgcna-mobility-within-type** (blocked): I agree with the outcome. On the code `not_runnable`, the author cites protocol author step 1.5. I cannot check that against docs/protocol.md here, so I withdraw my round-1 objection, which depends on that step.

**Assumptions.** The sweep-filter assumption (leave out long squares stopped during the stimulus) is stated in each outcome that rests on it, and it is reasonable. The literal filter fails in all 680 sampled cells. That leaves at most 3,746 long-pulse cells, and only 2,389 of the join's 4,344 long-pulse cells fall in that space (cell 26), so the literal reading cannot give the paper's cohort either. The `extract_ok` = any-regime rule and the rule of keeping the lower session id of the duplicate pair are also stated and reasonable.

One gap: **cohort-label-join** has no `assumed: true`, and its deviations do not mention the sweep assumption. Its per-regime counts are taken from the table1 spaces. Under the literal filter, the long-pulse t-typed count would fall far below 4,183 − 418, so this outcome rests on the assumption too. join-link's long-pulse membership also rests on it, but its outcome would stay partially reproduced either way.

**2. Sentences against the outputs**

Every "**Result:" paragraph (cells 27 to 116) and the Summary (cell 118) agree with the printed numbers. The exceptions:

- **README:** "The partial outcomes are values outside the claims file's 10% tolerances while the effect the claim states holds." This does not fit join-link, whose partial outcome comes from the 99% membership threshold (0.9813, cell 29), not from a 10% tolerance.
- **README:** "The notebook runs in about 61 minutes on 4 CPUs." Cell 117 prints 59.0 min, and cell 5 runs `workers=6`. No CPU count is printed anywhere.
- **Finding 2 (`finding-truncated-long-squares`):** "In 1,958 of 4,430 cells". Cell 25 gives 1,958 of 4,427 long-pulse cells, and cell 7 gives 1,960 over all processed files. This is a small difference in denominators.
- **ttype-beyond-cre (record and cell 63):** the brief-pulse residual eta² is 0.040, its null mean is 0.0153, and its null maximum is 0.1291 (cell 62). The text is correct under reading (b), which compares against the null mean, and reading (a) holds anyway. But the heavy null tail means the brief-pulse residual eta² would not be clearly "detectable" if tested as a p-value.

The round-1 reasons in `verifications` are fair restatements of my report in my own words for every claim. My round-1 problems 3, 4 and 9 do not appear there, because they were not tied to a claim. They are answered elsewhere: cells 17 and 19 and finding 1.

**3. Round-1 points**

Resolved:

- **Point 1, the literal filter:** now run on a fixed sample of 680 cells (cells 25 and 26).
- **Point 3, the reader check:** 12 of 12 files give identical features under both readers (cell 19).
- **Point 4, the error source:** both readers fail on the four files of subject 636828314 (cell 17).
- **Point 5, the three lost cells:** all 4,430 join files are now processed (cell 29).
- **Point 6, ties in A_t:** the stable-sort variant shows the spread comes from pair sampling (cell 59).
- **Point 7, the mislabelled variant:** removed (cell 62).
- **Point 8, the random split:** with seed 0 the split counts match the paper (cell 51).
- **Point 9, the duplicate recording:** one file is left out (cell 15).
- **Point 10:** the two cell counts are now computed (cell 115).
- **Could-not-check items:** the 11-component variant leaves every outcome unchanged (cell 67), the IPFX version is printed (cell 1), and the reasons the unsplit cells fail are printed (cell 51).

Remaining, bearing on a conclusion:

- **Point 2:** the 83 extra long-pulse cells are described (cell 31) but not explained, and the IPFX version of the Allen pipeline was not run. These bear on join-link (partially reproduced) and on long-pulse k80 (10 against 11) in table1.
- **The missing `assumed: true` on cohort-label-join** (section 1).
- **A new observation on split-half-reliability:** the exact match of 3,598 split cells comes from a different pool. This attempt's long-pulse pool includes the 83 cells the join excludes, and 97.6% of them split. Only about 81% of the join's own long-pulse cells split here (cell 31). The match is therefore not evidence that the same cells were split, though every value is within tolerance.

**4. Critical findings**

Finding **1** (duplicate recording) is the only one rated `critical`. It names cell 13 through the tag `finding-duplicate-recording`. Cell 13 shows that sub-673135474_ses-680563483 (Vip-IRES-Cre/wt;Ai14) and sub-673135516_ses-680897463 (Ndnf-IRES2-dgCre/wt;Slc32a1-IRES2-FlpO/wt;Ai65) have the same session start time, 2018-03-28T17:17:30.137Z. Each has 24 acquisition series, and all 24 are byte-identical between the two files.

The finding's other statements are shown in other cells, not cell 13:
- the identical IPFX features: cell 11;
- that the paper's join holds both files: cell 29, where both match join rows and neither is among the five files without one.

The finding lists only version 0.210913.1639, which is the dandiset's only version, and gives no `fixed_in`.

`critical` is the right rating. One recording is deposited as two, under two subjects and two Cre lines. Nothing marks this except a session timestamp that would have to be compared across files, so an analysis that takes the files as given counts one cell twice under two different labels.
