## 1. Outcomes

I agree with all 25 stated outcomes: 12 reproduced or not testable from the table (11 reproduced, 1 blocked), and 13 imaging claims (2 reproduced, 1 partially, 10 not).

| Claim | Agree | Basis (cell) |
|---|---|---|
| demographics-age-no-difference | yes, reproduced | 16: p = 0.298 |
| fig1-prog-higher-in-lp | yes, reproduced | 19: p = 0.048, both means match. Borderline. |
| fig1-e2-similar | yes, reproduced | 21: p = 0.233 |
| tab3-e2-prog-correlated | yes, reproduced | 24: r = 0.336, p = 0.018 |
| panas-no-difference | yes, blocked (data_missing) | 11: no affect column, no other table |
| tab2-bisbas-no-group-difference | yes, reproduced | 27: smallest p = 0.648 |
| tab3-subscale-intercorrelations | yes, reproduced | 30: all six r values match |
| tab3-prog-bas-drive-trend | yes, reproduced | 33: r = -0.267 and -0.269 |
| tab3-no-other-hormone-correlations | yes, reproduced | 35: smallest partial p = 0.229 |
| fig2-prog-moderates-e2-bis | yes, reproduced | 38: F = 4.494, p = 0.0396. Fragile, and this is stated. |
| fig2-conditional-e2-bis-tendencies | yes, reproduced | 41: 0.348 and -0.232, neither significant |
| no-other-bisbas-moderation | yes, reproduced | 44: smallest p = 0.390 |
| rsfc-no-group-difference | yes, reproduced, assumed | 49: smallest corrected p = 0.916 |
| tab4-prog-rsn-parietal-positive | yes, not reproduced, assumed | 52: T = 0.95 and 0.76, no cluster |
| tab4-e2-vta-ifg-negative | yes, reproduced, assumed | 55: k = 127 at the printed peak |
| tab4-e2-rsn-negative | yes, partially reproduced, assumed | 58: one of four clusters. Very fragile (see below). |
| tab4-opposite-hormone-parietal | yes, not reproduced, assumed | 64: no cluster for either hormone |
| tab5-bas-drive-vta-reward | yes, not reproduced | 67: 0 of 30 |
| tab5-bas-reward-rsn-negative | yes, not reproduced | 70: 0 of 30 |
| tab5-bis-rsn-dlpfc-positive | yes, not reproduced | 73: 0 of 30 |
| tab5-bis-rsn-thalamus-putamen | yes, not reproduced | 76: 0 of 30 |
| bas-vta-bis-sn-dissociation | yes, not reproduced | 79: both parent claims fail |
| fig3-prog-vta-ofc-negative | yes, not reproduced, assumed | 86: r = 0.000 and -0.069 |
| fig4-prog-moderates-e2-sn-dlpfc | yes, not reproduced | 89: smallest p of 30 is 0.089 |
| fig4-conditional-e2-sn-dlpfc | yes, not reproduced, assumed | 92: p = 0.508 and 0.972 |

**Assumptions.** Each `assumed: true` outcome lists its assumptions. All follow D1 of the claims file and are reasonable.
- **rsfc-no-group-difference:** the four dissenting readings need both p < 0.005 and normalisation (b) or (c). The conclusion in cell 50 names only the threshold as the assumption. The attempt record names both.
- **tab4-e2-rsn-negative:** keeping the cut runs is reasonable. They have signal at all six printed peaks (cell 47), and the claims file asks for all 49 women. The rule was adopted after results were seen, which is disclosed.

**Claims file.** I found no misreading that changes a criterion. The one slip from round 1 remains: it gives the zero-order p for PROG with BAS drive as about 0.064, and the data give 0.061.

## 2. Sentences against the outputs

The numbers in the "Result" conclusions, Summary, README and attempt notes match the outputs, apart from these points.

**Bearing on how a conclusion is worded**

1. **Cell 62:** "so some of the effect is local."
   - This rests on clusters of 20 voxels (p = 0.021) and 32 voxels, judged by the parametric correction.
   - Cell 95 shows that correction is too lenient for this regression. Permutation asks for 43 voxels, the parametric method for 21.
   - The permutation was not run for the two adjusted models, so local specificity is not established. The VTA note "one negative cluster is left, at the printed place (k = 20, p = 0.021)" needs the same caveat.

2. **Attempt record, tab4-prog-rsn-parietal-positive:** "with only the aligned ones it does not find it either."
   - This is true but misleading. In the n = 47 sample where it was tested, normalisation (c) with the same covariates already finds nothing with all recordings (cell 52).
   - The four readings that do find the cluster use n = 44, 45, 45 and 49. The check therefore does not show that misalignment produced them.

3. **Cell 59:** "The cluster is significant with 47 women and with all 49 files."
   - This holds only with age and PROG as covariates. With age alone, all 49 files give no cluster at p < 0.001 (cell 58).
   - The covariate dependence is not stated in the conclusion or the notes.

**Not bearing on a conclusion**

4. **Cell 71:** "No reading finds any of the four clusters."
   - Under normalisation (a) with the cut runs kept, the left inferior frontal cluster cannot be found. sub-238 has no signal there (0.0 in cell 47), so the region is outside the mask.
   - Such readings are counted as "not reproduced", while the VTA claim labels them "region cut away". "0 of 30" is slightly overstated.

5. **Cell 46:** "Every sample, up to all 49 files, is shown for every reading."
   - The tables print only the deciding sample and rows with a different outcome. For Table 5 the other samples appear only in the totals.

6. **README:** "about 55 minutes on 4 CPUs, most of it preprocessing."
   - Cell 98 prints 60 minutes, and cell 3 prints 55 for preprocessing alone. "About 50 minutes" for one pass (cell 83 and the deviations) is also low.

7. **Finding 2:** "as the files' internal names end in _defaced." No cell prints this.
   - The finding says "most likely by the defacing". Cell 97 and the README state it as fact.

**My round-1 reasons in the attempt record.** They are stated in my own words, shortened, with the related problems merged in. I found no distortion. `agrees: false` for tab4-e2-rsn-negative is right.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Sample decides tab4-e2-rsn-negative | Resolved. Outcome changed, dependence stated, five-sample and leave-one-out table added (58). |
| 2. n = 44 uninformative for fig4 | Resolved. Standard errors, intervals and leave-one-out added; the conclusion rests on the right rows (89, 90). |
| 3. E2 effect widespread | Resolved in the conclusion and Summary. The "local" remark is not (item 1 above). |
| 4. (b) and (c) poorly aligned | Mostly resolved. Counts are given and readings are split by normalisation. See the first remaining point below. |
| 5. Mask ignored the cut runs | Resolved for (a) and (b). Not for (c), see below. |
| 6. Wrong n in ROI rows | Resolved (86, 89). |
| 7. Correction conservative | Resolved, and my concern is reversed. On these data the parametric method is lenient at p < 0.001 (95). |
| 8. 28-voxel seed | Resolved with 27 voxels. No tested outcome changes. |
| 9. Statement without output | Resolved, removed. |
| 10. Lenient region matching | Resolved (peak or half the voxels). |
| 11. Claims-file note | Passed to a reader. |

From section C of round 1, these are now answered: seed placement for (a) (cell 6), whether the E2 effect is global, the loss of the occipital cluster at n = 44, sub-224, and fig4 leverage. Equivalence to SPM8 and DPABI is still untested.

**What remains that bears on a conclusion**

- **Normalisation (c) looks invalid for the cut runs.**
  - Its mask keeps 67,298 voxels with the cut runs in, against 53,327 under (a) (cell 5). The truncated brains appear to have been stretched to fill the template, because `warp_epi` does not mask the missing part. I infer this from the mask sizes and the code; no overlay shows it.
  - Frontal (c) readings with 47 or 49 files are therefore unreliable. They include the only reading that reproduces fig3 (r = -0.288), four of the eight "partial" VTA readings, and two of the four "partial" fig4-conditional readings.
  - No deciding outcome changes. The case against fig3 becomes slightly stronger.
- **tab4-e2-rsn-negative is barely partial.**
  - Its permutation p is 0.040, and 0.025 to 0.052 over five seeds.
  - It is lost without sub-224, without sub-121, without sub-238 (from the 47), or with control for mean connectivity or global signal.
  - All of this is disclosed except the covariate dependence (item 3).
- **The correction at voxel p < 0.005 was not checked by permutation.** The parametric method is already lenient at 0.001 for most regressions. "All 10 readings at 0.005" for the occipital cluster is therefore weak support.

## 4. Critical findings

One finding is rated `critical`.

**Finding 1 (sub-223 and sub-232 hold the same recording).**
- **Shown by its cell:** yes. It names `finding-duplicate-recording`, which is cell 9. The uncompressed BOLD files have the same MD5, as do the T1 images, and both comparisons print "identical: True". The two rows differ in age (20 and 24), PROG (452.56 and 20.05), E2 and scores.
- **Versions:** supported for both. Cell 9 shows that 1.0.0 and 1.0.1 differ only in `CHANGES` and `dataset_description.json`, so the same images are in each. No `fixed_in` is given, and none is claimed.
- **Not printed there:** "nothing in the files says whose the recording is." Cell 12 shows only that the two sidecars have the same acquisition time (20.88 h). I found in round 1 that they carry the same id. Printing the sidecar comparison would complete the evidence.
- **Rating:** `critical` is right. One recording is deposited as two women, nothing in the files flags it, and an analysis that takes it as given pairs at least one woman's hormones with the wrong brain. She ranks second in both PROG and E2, so the effect on the interaction is large (cell 89).

No other finding should be raised to `critical`. The cut runs (finding 2) are visible in the images, so `major` is right.
