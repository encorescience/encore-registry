The attempt on `dabbagh-2024` is finished. All 38 claims have an outcome, both notebooks pass a clean run, `entry.py check` gives 0 errors, and the handover is built. Nothing was committed.

- **Record:** `attempts/dabbagh-2024-01.yaml`
- **Entry:** `entries/dabbagh-2024/`
- **Handover:** `executed/dabbagh-2024/handover/`

## 1. Outcomes

There are 21 reproduced, 13 partially reproduced, 2 not reproduced and 2 blocked.

| claim | outcome | main numbers (paper in brackets) |
|---|---|---|
| ratings-painful | reproduced | mean 71.8, SD 11.3 (71.7, 12.1) |
| fig2-physiological-responses | reproduced | 4.9, 11.7 and 6.7 standard errors |
| fig2-responses-similar-across-days | reproduced | all p ≥ 0.23 |
| fig3-average-response | partial | t 4.72, 99 voxels (4.51, 61) |
| fig3-daywise-responses | partial | Day 1 not significant (t 2.87); Day 2 t 5.41, 102 voxels (4.50, 48) |
| fig3-no-overlap-across-days | blocked (`other`) | Day 1 has no significant voxel, so the criterion cannot decide |
| fig3-day1-more-caudal | blocked (`other`) | same reason |
| fig4-segment-order | partial | order holds; counts of C5, C7 and C8 are off |
| fig4-c6-c5-left-dorsal | **not reproduced** | C6 left dorsal 43.6%, right dorsal 49.6% (61.3, 38.4) |
| fig4-c7-c8-elsewhere | partial | right quadrants lead; percentages are off |
| supp-table1-daywise-c6 | partial | Day 2 matches; Day 1 has 9 voxels (65) |
| fig5a-gray-matter-horns | reproduced | 67% of C6 horn voxels are left dorsal, none ventral |
| fig5b-draining-veins | partial | peak at the left dorsal surface; 14 ventral voxels outside the cord |
| fig6a-heart-rate-increase | reproduced | t -2.21 (-2.15) |
| fig6bc-hrv-scf-no-difference | reproduced | p 0.23 and 0.62 |
| fig6d-motion-no-difference | reproduced | t 1.10 (1.1) |
| fig6e-tsnr-no-difference | reproduced | p 0.92 |
| mppca-raises-tsnr | reproduced, on an assumption | tSNR 12.1 to 20.0 (11.7 to 19.1) |
| table1-icc-ratings-scr-hpr | reproduced | 0.67, 0.78, 0.66 (0.72, 0.77, 0.77) |
| table1-icc-pdr-poor | reproduced | 0.34 (0.34) |
| table1-icc-dorsal-horn-poor | reproduced | top 10%: 0.20 (0.20) |
| table1-icc-dilated-dorsal-fair | reproduced | top 10%: 0.48 (0.59) |
| table1-icc-ventral-horn-poor | reproduced | top 10%: 0.21 (0.17) |
| table1-icc-dilated-ventral | partial | top 10%: 0.25 (0.45) |
| dice-group-level | partial | 0.000 and 0.273 (0.009, 0.26) |
| dice-individual-level | partial | 4 participants overlap (5) |
| combined-runs-stronger-response | partial | stronger in all three maps; 3 of 6 values are off |
| combined-runs-overlap | reproduced, seed-sensitive | 86 shared voxels (94); Dice 0.86 at uncorrected p < 0.05 (0.80) |
| combined-runs-no-icc-gain | partial | BOLD stays poor; pupil rises to 0.59 (0.19) |
| contralateral-regressor-no-icc-gain | reproduced | all six stay poor |
| within-run-odd-even-good | reproduced | top 10%: 0.67 (0.69) |
| within-run-early-late-poor | reproduced | top 10%: 0.23 (0.36) |
| within-run-physiology | reproduced | all six within tolerance |
| supp-table3-bold-scr-hpr | partial | 2 of 4 correlations significant |
| supp-table3-bold-ratings-pdr-none | reproduced | all r negative |
| supp-table4-angulation | partial | r 0.28 and 0.41 (0.41, 0.40) |
| supp-table4-normalization-none | **not reproduced** | r 0.34, p 0.016 (-0.25) |
| supp-table4-motion-none | reproduced | p 0.22 and 0.31 |

**The main caution is the method.** The paper's MATLAB, FSL and SCT pipeline had to be rewritten in Python. Vertebral levels and registration to the template are substitutes for the paper's own steps. This bears most on the normalization claim, which measures the quality of my registration and not the paper's.

## 2. Dataset, assumptions and questions

**Problems in the dataset** (each has its own notebook cell):
- **Critical:**
  - One physiology recording is stored under two runs of sub-18 ses-02.
  - `onset_scr` is wrong in all runs of sub-13 ses-01 and sub-15 ses-02, and one trial off from trial 13 in sub-11 ses-01.
  - Onsets in `events.tsv` are wrong for sub-03 ses-01 te35 (6.8 s late) and sub-08 ses-01 te50 (another participant's order). The same finding covers a faulty stimulus marker in the sub-11 ses-01 physiology file.
- **Major:**
  - The physiology file of sub-13 ses-02 te30 fits none of that participant's runs.
  - Five pupil files (sub-18 and sub-22, ses-01) follow a different stimulus order from `events.tsv`.
  - Several recordings are missing.
- **Minor:**
  - 17 participants have five and three runs per day, not four and four.
  - `physio.json` describes the wrong column names.

**Assumptions and choices:**
- **Smoothness:** I assumed the temporal mean was removed before smoothness was estimated. Without that, `mppca-raises-tsnr` would be partial.
- **C6 mask:** I used slices 819 to 848, which give the printed mask sizes. The code's 819 to 849 gives the same outcomes.
- **Stimulus times:** where files disagree, I used the times most files support.

**Questions for the paper's authors:**
1. Which C6 slices were used?
2. Was the outlier limit 2 SD (code) or 3 SD (Methods)?
3. Which `3dFWHMx` options were used?
4. Can the manual labels or warping fields be shared?
5. Which map gave the Dice of 0.80?
6. Which test is F(1,38)?

I asked a reader no questions.

## 3. Protocol points

1. **Undecidable claims:** no `blocked_by` value fits a claim its own criterion cannot decide. I used `other`.
2. **Claims file against the printed sizes:** its C6 slices do not give the mask sizes it offers as a check. I ran both.
3. **Dependent claims:** the protocol blocks claims that depend on a blocked one, but not those that depend on a partial one. I tested each on its own criterion.
4. **Editing conclusions:** any change to a notebook's text forces a full re-run. I previewed the results first and wrote the conclusions before the final run.
5. **Faulty stimulus times:** the protocol says to trust the data, but not what to do when two files disagree. I used the majority and, for most affected peripheral claims, show the stored version too. The Combined Runs and Supplementary Table 3 claims were not run with the stored times.
6. **Seeds:** C6 left and right dorsal counts are close. All five of the claim's seeds agree, but another claim's seed reverses them. The notes say so.
7. **Duplicate check:** I used file checksums and comparisons of the peripheral signals. EPI runs were not compared for near-duplicates.

## 4. Runtime and failures

- **Final run:** 18 minutes for the Reliability Run notebook and 44 for the Combined Runs. It ended at 04:40 UTC, four minutes past the time to stop analysing; the record was done by 04:44.
- **Time limit:** to fit it, denoising covers only voxels within 11 mm of the cord's centre.
- **Memory:** a preview of the Combined Runs ran out of memory and hung until its one-hour limit. I cut the memory use and finished the missing sessions.
- **Blocked command:** one command was refused because it began by deleting four of my own scratch files. I left them and used a new folder.
- **Not examined further:** seven sessions have a slice with a very small cord segmentation, and a few have large motion (up to 5.1 mm in the Reliability Run).
