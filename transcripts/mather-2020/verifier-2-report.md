**Verifier report, round 2: doi:10.1016/j.neuroimage.2020.116560 on ds002647 1.0.1**

I read the printed outputs, figures, helper code and paper text. I re-ran nothing.

## 1. Outcomes and assumptions

The claims file has 36 claims and the attempt record has 36 outcomes, one for each. The record has 30 reproduced, 3 partially reproduced, 0 not reproduced and 3 blocked. **I agree with all 36.**

- **Changed since round 1:** `fpn-responds-to-oddball-and-novel` is now partially reproduced, and `fig7a-lc-contrast-fpn-connectivity` is now blocked. Both match my round-1 outcomes.
- **`fig2-handgrip-pupil-divergence`:** I agree it is blocked. I had called the reason `data_missing`. The record uses `other`, explains why, and says in its notes that the data are missing. That is acceptable.

Ten outcomes carry `assumed: true`. All the assumptions are stated, and I find them reasonable:

| Outcomes | Assumption | View |
|---|---|---|
| tonic-pupil-overall-null, tonic-pupil-first-segment, fig5-phasic-tone-by-grip, phasic-grip-main-effect | Type III sums of squares | Well supported. It gives the printed F values to rounding. |
| fig7c-lc-contrast-pupil | Oddball minus standard | Well supported. The paper defines it this way in its next section, and it gives the printed r. |
| fig6a-component-matches-fpn, fpn-responds-to-oddball-and-novel, fpn-oddball-over-novel-over-standard, fig6b-handgrip-increases-fpn, fig6b-older-lower-fpn | No smoothing, and the component picked in the brain mask. The two task claims also assume the regressors, with motion averaged over participants. | Reasonable but partly circular, which is now said openly. The maps in cell 102 support the component without using the authors' loadings. |

- The three unmarked network claims (`fpn-younger-groups-similar`, `fpn-no-condition-by-group`, `fpn-older-handgrip-like-young-control`) do not need the mark. They hold for every choice shown.
- `seed_sensitive` on `fig6b-older-lower-fpn` is justified by the round-1 run.

I found no misreading of the paper in the claims file that changes a criterion.

## 2. Sentences the outputs do not support

**These bear on how a conclusion is worded. None changes an outcome.**

1. **The component picked over the whole image is described from the first seed only** (cells 104, 107 and 110, and the record's notes for the two task claims).
   - Cell 107: "The component picked over the whole image in reading b does not respond to the tones (z = -0.4, -0.4 and -0.2)."
   - Cell 104: "no effect of handgrip, group or task remains".
   - Cell 110: "There the claim would not be reproduced."
   - Cell 135 shows this for seeds +0, +2000 and +3000 only. For +1000 and +4000 that component gives oddball z = 2.29, oddball > novel 2.64 and oddball > standard 2.61. Under the criterion the order claim would then be partially reproduced.
   - Cell 110's "in no reading is the response to oddballs larger than to novel sounds" is therefore true only of the component picked in the brain mask.
2. **The same problem affects handgrip in reading a.** Cell 104 says "handgrip raises the loading in every choice except the whole image in reading b". In cell 135, reading a with the whole-image pick gives p = .480 and .445 for seeds +1000 and +3000. The statement holds for the first seed only, and cell 113's "FSL's default (a) gives it too" needs the same limit.
3. **Wrong cell size.** Cell 125 and the record say "The cells hold 14 to 16 women". The scan analysis has 13 postmenopausal handgrip women, because sub-331 has no files (cell 5). My round-1 report made the same mistake. The correct number makes the evidence of similarity slightly weaker.
4. **The 30 LC versions are not 30 different ones** (cells 126, 129, 130, 132 and 133, and the record).
   - The peak-mask rows at −18 and −19 mm are identical in all three preprocessing readings, so there are 27 distinct results.
   - One of the "5 of the 30" significant versions is counted twice (reading c, peak, p = .040).
   - The fifth version cannot be identified from the print. Two rows show .050, one for group and one for the interaction. The record's "The group effect is significant in 5" is therefore not verifiable.
   - The author should check that the identical masks are a coincidence. The claims stay blocked either way.
5. **Cell 136**, "no outcome of the adopted reading depends on the seed". For `fpn-responds-to-oddball-and-novel` the outcome rests on regressor set b, which is printed for the first seed only (cell 105). The record's "Under the five seeds" figures are for set a.

**Minor**

6. Cell 89 and the record: raw traces "r = .25 to .31". The lowest is .243 (cell 88), so .24.
7. Cell 68: the raw traces give "an effect as strong". Cell 67 prints only p = 0.0 for them, with no F.
8. Cell 80: ".71 for standard tones". The value is .7048 (cell 79), so .70.
9. Cell 51 and the record: "the longest lasts 453 s". Cell 53 covers run 1 only. The 58 run-2 traces were not opened.
10. Cell 51 says the table has a mean for "the grip and the rest period of each cycle", and the record says "one value per period of each cycle". The columns printed in cell 53 show five response blocks and one baseline, with no rest value per cycle.
11. Cell 137: tests on the authors' values "give its printed numbers". Exceptions are p = .33 for LC contrast, the "F < 1" sentence and the pair given p = .38. All three are reported elsewhere.
12. Cell 58 and the record: type III gives the printed F "in every ANOVA". The tonic F is 2.39 against 2.40, which is rounding.
13. README: the pupil trial table "gives back the authors' participant means". Cell 55 prints a comparison of exclusions only. The group means do match the printed ones.
14. Cell 136: that the .075 came from seed +3000, and that only the thread limit differed, cannot be checked from these outputs.
15. Cell 13: the claim stands under one reading, "which is what the protocol asks". The better reason is that reading (a) equals the authors' own accuracy column to 5e-10 (cell 10). `fpn-responds-to-oddball-and-novel` also holds under one reading but is graded partial, so the difference should be explained this way.

All other Result, Summary, README and record sentences agree with the outputs, apart from statements of cause that no output tests.

**My round-1 reasons** are given in my own words, shortened and with problem numbers merged in. The two `agrees: false` entries are right. One omission: problem 6 is not quoted. It said that −18 mm agreed slightly better with the raters and made the group effect significant in two of three readings. Its substance is now covered by the five slice heights.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Unequal treatment of the two LC claims | Resolved |
| 2. Choices made with the authors' loadings | Resolved as disclosure, except for items 1 and 2 above. The circularity itself remains. |
| 3. First-segment pupil effect | Resolved. The author's correction is right: three of the six are lost to cleaning, and three have no dark-screen maximum (cells 60 and 61). |
| 4. Averaged motion | Resolved (cell 106) |
| 5. ICA convergence | Resolved as disclosure. No run meets the tolerances. Readings b and c are stable and a is not (cell 98). |
| 6. Fitted slice height | Resolved, subject to item 4 above |
| 7. Reference region | Resolved. The code now centres it half a voxel towards the left LC, and the affine is printed (cell 95). |
| 8. Velocity threshold | Resolved (cell 61) |
| 9, 10, 11. Group F, excluded participants, p = .33 | Resolved |
| 12, 13, 14. sub-230, 86 women, claims file O2 | No action was needed |
| Checks I could not make | Registration, component maps, second workbook, run-1 trace times and FSE axis are now shown. I still have not run the MRI functions. |

**What remains that bears on a conclusion**
- The significance of the group effect on loadings depends on the preprocessing: p = .002 in b, .033 to .073 in a, and .078 in c.
- Results for the whole-image component need to be stated over all seeds (items 1 and 2).
- The duplicated LC masks need a check (item 4).
- The first-segment pupil effect depends on six participants. This is stated.
- The LC connectivity claims cannot be tested without the raters' positions.

## 4. Findings rated critical

One finding is rated `critical`: **number 3**, sub-108's second oddball run is a copy of the first.

- **Shown by the outputs:** yes. It names `finding-duplicate-run`, which is cell 6. Both runs have the same MD5 and size. Both image headers give 39598.3 s, while the sidecars give 39598.3 and 40028.2 s. It is the only duplicated image in the dataset.
- **Rating:** `critical` is right. One recording is deposited as two, and nothing warns the user. It shows only on comparing checksums or header times, so a run-2 analysis would silently use run-1 data. It does not affect this paper's claims, which use run 1.
- **Versions:** the finding gives no `versions` or `fixed_in`. The outputs cover 1.0.1 only, so they say nothing about 1.0.0.

I would not raise any other finding to `critical`. For number 1 (sub-230's condition), `major` is fair, because the files do not settle which label is wrong.

One pointer needs fixing. Finding 6 names cell 52, which shows the missing recordings but not the missing dark-screen maximum for sub-115, sub-121 and sub-319. That is in cell 60.
