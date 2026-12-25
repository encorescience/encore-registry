# Verifier report, round 2: murris-2021-01

Counts from the claims file and attempt record: 37 claims and 37 outcomes. These are 32 reproduced, 1 partially reproduced, 1 not reproduced and 3 blocked. Cell indices are 0-based and belong to `reproduce_murris_2021.ipynb` unless another notebook is named. I read the code, the printed outputs and two of the figures. I did not re-run anything or open the dataset. `docs/protocol.md` is not in the directory, so I could not check the rules the record attributes to it.

## 1. Outcomes and assumptions

I agree with all 37 stated outcomes. Those that need comment are below.

| Claim | View |
|---|---|
| fig3b-dprime-snr2-rvf (reproduced, seed-sensitive) | I agree with the label as the result of the claim's own seed, and I withdraw my round-1 label. It is the rule I accepted for tables4-right-patches-more-affected. The evidence is still borderline. The bound excludes zero in 2 of 5 seeds. With 100,000 simulations the lower bounds are -0.0003, -0.003, 0.0, -0.0006 and 0.0008 (cell 65). The seed caveat must stay with the outcome. |
| tables4-right-patches-more-affected (partially reproduced, seed-sensitive) | I agree, under the parametric bootstrap that the criterion sets. See section 3, point 1. |
| tables4-no-categorical-change-in-patches (reproduced) | I agree, under the same parametric bootstrap. See section 3, point 1. |
| tables6-no-tsnr-asymmetry (not reproduced, assumed) | I agree. Both readings of the criterion were run and give the same answer, so "underspecified" no longer applies. The result rests on a substitute measure. See section 3, point 2. |
| fig4a (both claims), figs6a, fig6 | I agree, for the authors' own maps only. The record says so. |
| figs5-pixel-svm, figs5-alexnet-svm, figs5-monkeys-below-classifiers | I agree. The rebuilt images are now smooth (`classify_pixels` cell 3) and all readings pass 95%. |
| fig4b (both claims), threshold-snr-interference-m1 | I agree with blocked, data missing. |

**Outcomes with `assumed: true`.** There are four, and each assumption is stated.
- **fig4a-increased:** p < 0.005 is reasonable, because the Results state the finding under it. The alternative, which gives 5 of 6, is shown.
- **figs6a:** one-sided p is reasonable and follows the claims file. Two-sided gives 6 of 8, and this is shown.
- **fig6:** the joint p is reasonable. The smallest mask t values are 1.65 to 1.66.
- **tables6:** the definition of tSNR and the image states are reasonable as a first attempt. The absence of any drift removal is not stated.

**Claims file.** I found no new misreading of the paper. My two round-1 points, on the cue coding of Table S2 and the model of Table S3, have been passed to a reader. The record says neither changes an outcome, and the outputs support that.

## 2. Text against outputs

**Not supported by the outputs**

1. **Attempt record, deviations of fig2c-duration-effect, fig2c-no-cue-effect and fig2c-no-visual-field-effect:** "The folder holds seven more tests, shown as a variant."
   - Cell 10 lists 25 sessions, of which 4 are association sessions, leaving 21 tests. The main analysis uses 17, so the variant adds four tests: m1_20180713, m1_20181026, m2_20180629 and m2_20180706.
   - The run counts agree: 93 against 74 is 19 runs, which are 3 + 7 + 5 + 4. Seven is the number of extra files, and three of those are association sessions.
2. **`classify_pixels` cell 9:** "With the base images enlarged to fill the image the lowest value is 98.9%". The attempt record repeats it. Cell 7 prints 99.0 as the lowest value (bodies, Model I, identities).
3. **Peaks of the conjunction.**
   - Cell 82: "The peaks of Table 1 are the extremes of these same maps (last output of the next cell)".
   - Cell 90: "at peaks read from it".
   - Cell 111 and the README: the peaks "are extremes of" those maps.
   - Cell 83 tests only the nine group peaks, on the group map. The conjunction peaks were not tested, as the record's own figs6a deviation says. Fig6 is judged on masks and not on peaks.
4. **README running times.** The execution timestamps in the notebooks give longer times than the README states. If the README describes another machine, it should say so.

| Notebook | README | Timestamps |
|---|---|---|
| `reproduce_murris_2021` | about 10 min | about 13 min |
| `classify_pixels` | about 9 min | about 15 min |
| `classify_alexnet` | about 38 min | about 75 min |
| `tsnr` | about 20 min | about 32 min |

5. **Finding 5:** "The text is a history of shell commands". Cell 8 shows only that the file is printable text of 500 lines.
6. **Finding 7 and the fig4b notes:** no output shows that the maps of each monkey, the group localizer map, the realignment or the D99 transformations are missing. Cell 13 shows only that there are no per-run beta images.
7. **Finding 14:** "the scripts of the control and paired models add it". Cell 6 prints only the control script.

**True but incomplete**

8. **tSNR:** "at least one of the four tests" appears in `tsnr` cell 6, the README, finding 18 and the response to round 1. Cell 5 shows at least two in every combination, as the outcome's own notes say.
9. **`tsnr` cell 6, the "mildest case":** it names only the post phase of M1. The post phase of M2 also has p < 0.05 there (0.0498).
10. **Cell 98 and the notes of tables4-no-categorical-change:** "one interval excludes zero under one seed of five". Cell 97 shows that this is the claim's own seed, for both residual and case resampling. Under either bootstrap that seed would give not reproduced.

I found every other number I checked in the "**Result:" cells, the Summary, the README and the record's notes in the outputs.

**Round-1 reasons in the record.** They are faithful to my report and mostly in my words. Three things are missing or need a note:
- **figs5-alexnet-svm:** my result with 4 noise instances (93.0 to 95.7%) is left out.
- **tables3:** my reading that the printed table reports the post phase is left out.
- **Cell numbers:** the reasons cite cells of the round-1 notebook, which have since shifted (for example, 14 is now 16). A note should say so.

The note on fig3b-dprime-snr2-rvf, "The verifier would give partially reproduced", should be updated to match section 1.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, rebuilt images | Resolved. Samples agree at 0.996 or more, and the rebuilt images differ from them by at most 10 grey levels (`classify_pixels` cell 4). The order of faces and bodies now matches Figure S5A. |
| B2, criterion's model not run on the maps | Resolved as disclosure. The limit itself remains. |
| B3, trial results not shown | Resolved. tSNR was run, and the trial pipeline for Figure 4B is no longer cited. |
| B4, left patch count | Disclosed. The choice of bootstrap remains (point 1 below). |
| B5, AlexNet | Resolved. All readings pass, and the z-score check covers Model II with 2 instances. |
| B6, simulation noise | Resolved as disclosure. |
| B7, type of conjunction | Resolved. The p values fit a minimum statistic (cell 89). The explanation for t = 0 is given as a possibility. |
| B8 and B9, claims file | Passed to a reader. Neither bears on an outcome. |
| B10 and B11, run counts and dates | Resolved as disclosure. |

**What remains and bears on a conclusion**

1. **Bootstrap type for the two tables4 claims.** The claims file asks the author to record what the scripts settle, and it lists the type of bootstrap among those details. Cell 6 shows that the authors used `lm.boot`. The random effects were taken from the scripts, but the bootstrap was not. Under case resampling and the claim's own seed, both outcomes change:
   - tables4-right-patches-more-affected becomes reproduced (5 left patches in every seed, cell 109).
   - tables4-no-categorical-change becomes not reproduced (one interval, cell 97), though not in the other four seeds.

   The criteria name the parametric type, so the outcomes stand. Both notes should state this dependence, and a reader should be asked.
2. **The tSNR measure.**
   - `epi.py` removes neither slow drift nor the first volumes, and no text says so. Drift lowers tSNR and could affect the hemispheres unequally. One run with detrending would test this.
   - The raw whole-brain reading gives left minus right differences with the same signs as Table S6A: -0.10, 0.20, 0.43 and 0.29, against -0.56, 0.09, 0.39 and 0.29 (M1 pre, M2 pre, M1 post, M2 post). The disagreement is therefore mainly in the p values, which the text should say.
   - Table S6B gives tSNR from Murris et al. (2020), Supplement 3, at a similar level (22 to 33). That paper may define the measure. The record does not mention it.
   - Only one registration seed was run. This is disclosed.
3. **Whole-brain claims.** They confirm the deposited maps, not the analysis that made them. This is disclosed.

## 4. Critical findings

One finding is rated `critical`.

**Finding 2, duplicated patches in M1** (`finding-duplicated-patches`, cell 11).
- **Does the cell show it?** Yes. Left al and mf, and right object mf and ml, have the same betas in all 400 rows. The left masks are the same file (109 voxels, all shared). The right masks have 32 and 82 voxels and share none.
- **What comes from elsewhere:** cell 11 tests the categorical betas only. The visual betas agree in cell 109, with equal estimates of 1.090 and 1.090, and 1.454 and 1.454. The double entry in Table S4 comes from the paper, where I confirmed it (1.45 twice, M1 right object). The finding should cite cell 109 as well.
- **Versions:** it gives no `versions` or `fixed_in`, so there is nothing to check.
- **Rating:** I agree with `critical`. Data for one patch are deposited as two, and no label in the files says so. Taken as given, they change the count of right patches with an increase from 10 of 22 to 11 of 23, and the paired network estimate from 0.557 to 0.520 (cell 103). No outcome here changes.
