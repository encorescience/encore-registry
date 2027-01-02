**Verifier report, round 2: doi:10.1162/imag_a_00273, ds004926 v1.3.1**

Cells are 0-based. R is the reliability notebook and C is the combined-runs notebook. I read printed outputs, source and plots; I did not re-run anything. The claims file has 38 claims. The record has 38 outcomes: 21 reproduced, 13 partially_reproduced, 2 not_reproduced and 2 blocked.

## 1. Outcomes and assumptions

I agree with all 38 outcomes. These need comment:

- **fig3-average-response (reproduced, assumed, seed-sensitive): agree, with a reservation.**
  - The main reading gives t 4.50 and 63 voxels, both within tolerance (R48). The claims file names 3 SD as the main result.
  - Keeping the metrics' zeros follows the paper's code.
  - The match is fragile. One of five seeds gives 68 voxels, and the four variants give 71, 82, 99 and 6, all partial.
  - The notebook's own evidence points to 2 SD for the published maps (R37, R38), and 2 SD gives 82 voxels. The claim's note and R49 should say this. At present the note only calls the limit "open".
- **fig3-day1-more-caudal (blocked): I now accept this.** The criterion's "not reproduced otherwise" has no clause for a day without active voxels. With none on Day 1, nothing can be compared (R57).
- **combined-runs-overlap (partially_reproduced, assumed): agree.** The days share 80 voxels (76 to 80 over seeds), below the 84.6 limit (C11). The assumption is stated, and both alternatives are given (86 and 113 voxels).
- **mppca-raises-tsnr (reproduced, assumed): agree.** The assumption (detrending) is stated and reasonable. `-demed` also matches all four values; the default would give a partial outcome (R43).
- **supp-table4-normalization-none (not_reproduced): agree under the criterion.** It is correctly labelled as weak evidence.

**Claims file against the paper.** I found no misreading. Three points to report:
- Its header gives C6 as slices 819–849 and also lists the printed mask sizes as a check. Those slices fail the check: 519 and 744 voxels against 502 and 719 (R4).
- It still omits the printed outlier rate (2%, range 0.6–5.6%).
- The fig3-day1-more-caudal criterion does not cover an empty day.

## 2. Sentences against the outputs

The numbers in the "Result" cells and in the record's outcome notes match the outputs. These sentences are not fully supported:

- **R136, Summary:** "Only the extent of the average response in Figure 3 moves in and out of tolerance with them."
  - This is true of outcomes, not of values.
  - The C6 count goes from 591 (outside) to 642 and 682 (inside) (R61).
  - The C8 share goes from 64.3% to 54.8% (R67).
  - The Day 2 C6 count goes from 258 to 340 (R70).
- **R0:** "The second gives exactly the mask sizes the Methods print". One mask has 5889 voxels against 5888 printed (R4).
- **R38:** the printed rate "(2% on average, 0.6% to 5.6%) is matched by the 2 SD". The mean and maximum match. The minimum does not: 11 of 80 runs have no outlier (R37). The record's finding, "which is the rate of 2 SD", has the same gap.
- **R62 and R68:** "with 5000, as in the paper". The paper gives no number of permutations; 5000 is randomise's default.
- **R49:** "Every variant has … a count outside tolerance". The sub-18 pupil-order variant in R48 gives 61 voxels, which is inside. The sentence holds only for the four named variants.
- **C0:** the Reliability Run is analysed "as in the first notebook". The values differ slightly and this is not explained: t 4.56 and 66 voxels (C8) against 4.50 and 63 (R48), and top 10% beta ICC 0.185 (C14) against 0.214 (R81).
- **README:** "Recordings stored twice were looked for by file checksum. One pair was found among the runs". No cell prints this search. R128 only compares the known pair.
- **Record, finding 6:** the te55_None file is "a copy of its te55 file". R133 lists the file but does not compare it.
- **Record, finding 3:** see section 4 for sub-11.

**My round-1 reasons.** All 38 are in my own words, with the numbered problems appended in shortened form. Three things to fix:
- `agrees: true` refers to the first version of the notebooks. For fig3-average-response and combined-runs-overlap it now sits beside an outcome that differs from the recorded one, so it reads as agreement with the present outcome.
- "See B2" and "See B1 and B4" point to labels that the record does not define.
- Problem 10 (C6 range) appears in no claim's reason. Problem 5 (T2w version) appears only in the `reviewed` text.

## 3. Round-1 points

| point | status |
|---|---|
| 1. Outlier variants | Resolved. Both are run for every BOLD claim that depends on them, and the rates are compared with the paper's (R37, R126, C17). |
| 2. Unstable p < 0.001 counts | Resolved. One shared map of a million permutations is used, with all seeds and shares printed. |
| 3. Vertebral levels | Largely resolved. Discs agree between days to 4.4 mm at most. Cord area fits C5/C6 (r 0.974 against 0.693). The strips in R7 show the C5/C6 ticks starting at the first disc below the dens. The area fits C5/C6 better in 61 of 80 sessions, not in all. |
| 4. Normalization measure | Disclosed, not solved. No independent quality measure was added. |
| 5. T2w version | Resolved as far as possible. The 1.3.0 files return 404, and the face mask is at least 15 mm from the searched strip (R6). |
| 6. Smoothness option | Resolved. It is a 3D ACF with three options, and the assumption is stated. |
| 7. Runs per day | Resolved; now in the conclusion (C9). |
| 8. Denoised cylinder | Resolved (R37, R38). |
| 9. Low-pass filters | Resolved (R136). |
| 10. C6 range | Resolved; both readings are shown. |
| EPI left-right axes | Resolved (R6). |

**What remains and bears on a conclusion:**
- **Outlier limit.** It decides fig3-average-response. Whether the zeros enter decides both that claim and combined-runs-overlap. Only the authors can settle this.
- **sub-37 ses-02.** Two slices inside C6 (z 835 and 845) have cord outlines of 5 and 11 voxels (R8). In the image these outlines do not follow the cord. The session is kept, and no result without it is shown. This could move counts near a tolerance limit.
- **supp-table4-normalization-none.** It still tests this pipeline more than the paper's.
- **No step was compared with FSL or SCT.** This is stated.

## 4. Findings rated `critical`

Three findings are rated critical: numbers 1, 3 and 4. None gives `versions` or `fixed_in`.

- **Finding 1, duplicated physiology of sub-18 ses-02 (R128): shown, and `critical` is right.** The two files are byte-identical. They explain 24.4% of variance in the Reliability Run and 10.2% in te50, where unrelated files give about 10%.
- **Finding 3, `onset_scr` (R130): mostly shown; I would rate it `major`.**
  - The seven runs and the offsets of about −250 s are printed. The 180-sample step is printed for one run only.
  - For sub-11, the cell prints only a range (−9.4 to 5.4 s). "From trial 13 on" is not shown for `onset_scr`; R131 shows it for the physio marker.
  - The fault is visible in the values: 20 stimuli fall within about 20 s, and the `onset` column of the same file contradicts them.
  - The effect here is small: the SCR ICC is 0.766 as stored against 0.775 (R21).
- **Finding 4, event times (R131): shown, and `critical` is right.**
  - sub-03 is 6.78–6.79 s late, and its physiology fits the EPI as stored.
  - sub-08 differs by −3.56 to 3.81 s and follows the intervals of sub-06 ses-02 to within 0.011 s. Its physio and pupil files agree.
  - The extra marker of sub-11 is shown. The missing last marker is inferred.

**Finding 2** (sub-13 ses-02 te30, rated `major`) fits the definition of `critical` better. It is a recording that does not belong to its run, and nothing in the files shows it. R129 supports the statement, including the shifts of up to 60 s.

## 5. Plots

I opened every plot of the claims' cells and of the critical and major findings. None contradicts the printed numbers.

**Misleading or hard to read**
- **R117, R120, R123:** the y axes read "BOLD, beta" and "BOLD, z", but the values are absolute differences between days.
- **R64:** the markers are partly hidden by the grey mask dots. The result, right dorsal above left, cannot be read from it, and C5 is missing.
- **R76:** it shows the largest t over slices, not the active voxels. The 13 ventral voxels that decide the outcome are not marked.
- **R37:** the title "The paper's rate is that of 2 SD" ignores the 11 runs at zero, which lie outside the shaded range.
- **R70:** the legend covers the end of the Day 2 C7 bar.
- **R106:** the first bin mixes participants without overlap and one with a Dice of 0.023.
- **R130:** the lines of sub-13 and sub-15 lie on each other, the scale hides the 180-sample step, and sub-11 is absent.
- **C11:** the view is collapsed over x and the days are drawn over each other, so Day 1 voxels can be hidden.
- **R48, R51, R54, R103, C8:** the 0.05 limit is given only in the colour bar label, with no contour on the map.

**A plot would help**
- **R103:** the overlap itself is not drawn.
- **R93:** only the ICCs with the regressor are drawn, while the claim compares with and without.
- **C14:** the ICCs of both analyses side by side would show the rise of PDR that makes the outcome partial.
- **R67, R70:** the paper's values are not drawn.
- **R132 (major finding):** it shows the pupil response of one run. The differing stimulus order is not drawn for any of the five runs, and sub-22 is absent.
- **R133 (major finding):** it has no plot, and a list is enough.
