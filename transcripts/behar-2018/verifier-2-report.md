**Verifier report: Behar et al. 2018 on physiozoo 1.0.0, round 2**

The claims file has 24 claims and the attempt record has 24 outcomes: 7 reproduced, 6 partially reproduced, 7 not reproduced and 4 blocked.

### 1. Outcomes

| claim | agree? | comment |
|---|---|---|
| table1-animal-databases | yes | Cell 13. |
| table1-human-database | yes | Cell 16. |
| supp-window-counts | yes | Cells 4 and 19. |
| human-bands | yes, with a caveat | Cells 29–30. One combination of 48 (scipy/cubic/mean-removed/em/unweighted) gives 0.0414, 0.1428 and 0.5711 Hz. f_VLF-LF is exactly on the lower bound (0.04140 against 0.0414). Under the other seeds all three are within at 3–7 of the 9 thresholds. The assumption is stated: the claims file calls mean removal a variant, and the record argues it is the better-supported reading. I find that reasonable, since cell 25 shows that without mean removal 82% of the integral sits at 0 Hz. Still, the outcome depends entirely on that assumption. The same combination puts none of the dog or rabbit cutoffs within tolerance (cell 23, row 168). |
| dog-bands | yes | Cell 34. Two within (0.060, 0.233, 0.831 Hz), only with the class-C windows left out, under all 5 seeds (cell 42). |
| mouse-bands | yes | Cell 37 shows 41 evaluations with two within. The notes are wrong in one place; see section 2. |
| rabbit-bands | yes | Cells 40 and 42: two within under the claim's own seed, three under seeds +1000 to +3000. `seed_sensitive` is warranted. |
| table2-gaussian-parameters | not supported as tested | Cell 44 has a bug: `within(mu)+within(sd)` adds two numpy bools, which acts as a logical OR. So each component counts at most 1, a mammal scores at most 3, and the test `T2R[m] == 6` can never be true. The primary fit has 3 of 6 values within tolerance for both human (LF mean 0.0908, LF sd 0.0396, HF mean 0.2309; cell 26) and rabbit (LF mean 0.168, LF sd 0.0698, HF mean 0.589), but the table prints 2 for each. Not reproduced is likely but not shown. Fix the count and re-run. |
| table3-power-ratio | yes | Cell 47. |
| hrm-range | yes | Cell 50. |
| fig3a, fig3b, fig3c | yes, under the stated rule | Cell 53. The rule (judge on the primary combination) is stated and reasonable. However, fig3a, the G_VLF law in fig3d and the rat f_VLF-LF all rest on the primary's human and mouse VLF Gaussians. These sit on the first non-zero bin (the mean-removal pile), with their width set by the covariance floor (cells 25–26). The fig3a notes should say so. |
| fig3d-f-gaussian-means-hr | yes | Cell 56, with the same caveat for G_VLF. |
| figs2-hf-peak-hr | yes | Cell 59. |
| the 4 blocked claims | yes | `blocked_by: other` with the stated reason (the article is published but could not be read) is acceptable. I gave data_missing in round 1. |
| hf-mean-in-respiratory-range | yes | Cell 62. |
| mouse-lf-hf-separation | yes | Cell 65. |
| rat-band-prediction | yes | Cell 68, with the same VLF caveat. |
| mouse-window-length | yes | Cell 71. |
| figs4-hf-shift-with-size | yes | Cell 74. |

The claims file does not misread the paper. Its choice of "no detrending" as the main reading is its own choice, since the paper is silent; it is not a misreading.

### 2. Sentences the numbers do not support

The re-executed notebook gives 231 evaluations with fits for all four mammals, not 235. Every count derived from that number in the prose is stale. Primary-combination values all agree with the outputs.

- **Cell 48 and the table3 record:** "It holds in 502 of the 705 rows". Cell 47 prints 493 of 693.
- **Cell 54 and the fig3a–c records:** "470 rows", "29 the exponent alone" (fig3a) and "221 the exponent only" (fig3c). Cell 53 prints 462 rows, 25 and 217. The counts of 47 and 39 rows matching both values are correct.
- **Cell 57 and the fig3d record:** "G_VLF in 7, G_LF in 32 and G_HF in 144 of 235". Cell 56 prints 7, 30 and 142 of 231.
- **Cell 60, the figs2 record and its round-1 response:** "470 rows (235 evaluations)", "exponent ranges from -1.709 to 0.833" and "17 under (b)". Cell 59 prints 462 rows, -3.266 to 0.833, and 19.
- **Cell 63 and the hf-mean record:** "119 of the 235". Cell 62 prints 117 of 231.
- **Cell 66 and the mouse-lf-hf record:** "149 of the 235 … 154". Cell 65 prints 145 and 150 of 231.
- **Cell 69 and the rat record:** "7 of 235". Cell 68 prints 7 of 231.
- **Cell 72 and the mouse-window-length record:** "Two of 237". Cell 71 prints 2 of 233.
- **Cell 75 and the figs4 record:** "130 (reading a) and 136 (reading b) of the 235". Cell 74 prints 127 and 132 of 231.
- **Mouse-bands record:** "f_VLF-LF is within tolerance in none of the 41". Cell 37 shows 7 of the 41 with f_VLF-LF within tolerance: 0.156 (row 31) and 0.164–0.166 (rows 86, 92–94, 100, 101; tolerance 0.1368–0.1672).
- **Table2 record and cell 45:** "at most 3 of 6 for humans and 2 for the other mammals". This is an artefact of the cell 44 bug; the primary alone has 3 of 6 for rabbit.
- **Cell 51:** "…human-bands and mouse-bands, which are not reproduced". human-bands is now recorded as reproduced.

The Summary (cell 78) and the README agree with the outputs.

The record's statement of my round-1 reasons is faithful and in my own words. Problems 4 (the primary uses mean removal, a variant) and 5 (the per-bin normalisation was never run) are not attached to any claim's reason, though the deviations and responses address both.

### 3. Round-1 points

**Resolved:**
- **Point 1:** the covariance floor is now df²/12 (cell 26).
- **Point 2:** band power now integrates the interpolated PSD (cell 47).
- **Point 3:** the threshold grid runs from 1e-4 to 100 per Hz and no chosen threshold is at an edge (cell 22).
- **Point 4:** now stated as an assumption, and cell 25 shows the bin-1 pile comes from mean removal (3268 of 4620 human windows against 20 without).
- **Point 5:** the per-bin normalisation is now run.
- **Point 6:** leaving out the class-C windows is now run.
- **Point 7:** Figure S2 is run under every evaluation with per-mammal r, and the rule for the power-law claims is stated.
- **Point 8:** fragility is now handled with five seeds.
- **Section C:** every item is answered except the body masses, which remain blocked.

**Remaining, and bearing on a conclusion:**
1. The cell 44 counting bug: the Table 2 outcome is not established by its own test.
2. The stale counts throughout the conclusions and the record (section 2): the prose needs re-syncing to this run's outputs.
3. The false "none of the 41" sentence in the mouse-bands record.
4. Under the primary rule, the fig3a, G_VLF and rat-VLF outcomes are driven by the mean-removal bin-1 component, and the notes do not say so.
5. human-bands is reproduced only under the mean-removal assumption, with one cutoff exactly on the tolerance bound.

### 4. Critical findings

No finding in the record's `findings` is rated `critical`.

Findings 1 and 2 are rated `minor`, and the outputs show what they state:
- **Finding 1** (mouse names): cell 8 shows Mouse_01–08 matching Mouse_19–26 by length, one to one.
- **Finding 2** (quality class "C"): cells 9 and 11 show 19 records with class-C segments (11 dog, 24 rabbit and 16 mouse segments), and Dog_04's 25.8 s RR interval over a 25.7 s C segment.

`minor` is right for both. Findings 3–5 carry no severity; they are a methods_unavailable question and two notes about the paper.
