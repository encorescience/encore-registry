I made five corrections to `claims/rocha-2020.yaml`, and the file is ready for an attempt (`ready: true`).

**Checker result line:** `claims/rocha-2020.yaml: 26 claims, 19 quotes, 38 statistical values, 0 problems`. I ran it before and after my edits and got the same line both times.

**Changes, by claim**
- **total-45-or:** the statement said "VAT at or above 45 mm". The paper never says whether a woman at exactly 45 mm counts as positive (open point O2 in the file), so it now says "dichotomised at 45 mm".
- **table1-past-pregnancies:** the criterion asked only that the middle BMI group differ from at least one other group. Table 1's letters (a, b, a) and the claim's own statement say it differs from both, so both are now required.
- **fasting-glucose-by-bmi:** the criterion passed if either of two tests was significant. The paper reports both: non-obese against obese in the Results text, and the three-group test with letters a, ab, b in Table 1. Both tests are now required, plus a difference between the lowest and highest groups. If only some of these hold, it counts as partly reproduced.
- **c-section-by-bmi:** same fix. The two-group difference (Results) and the three-group p < 0.05 (Table 1) are both required, and one alone counts as partly reproduced.
- **table2-nonobese-performance:** added a note that the 47 mm row does not work out to whole numbers of women (75.0% of 81 is not a whole count). The file already notes this for the other 47 mm rows.

I left everything else as written. The statements, sources, statistics, tolerances, method notes and open points match the paper. The odds ratios and the 45 mm performance figures recompute from whole counts. Every main finding of the abstract and Results has a claim, and every claim comes from this paper only.

**Still open** (recorded in the `checks` entry)
- **roc-optimum-45:** the default 10% tolerance accepts any cut-off from 40.5 to 49.5 mm. That range includes 47 mm, the earlier threshold the paper compares 45 mm against. The paper gives no basis for a narrower tolerance, so the attempt should report the exact cut-off it finds.
- **Table 2 rows that don't add up:** the 47 mm rows and the non-obese positive predictive value at 45 mm (22.5% printed, 7 of 31 gives 22.6%) don't fit whole counts. The paper doesn't say why.

Nothing is committed or pushed.
