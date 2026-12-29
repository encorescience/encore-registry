**Verifier report, round 2: jernigan-2026-02 on DANDI:000578 v0.261027.1550**

I worked from the printed outputs, the figures, the paper text and the preprint tables. I did not re-run the notebook or open any NWB data. The `questions/` file that the record cites was not supplied. By my count, the claims file has 45 claims. The record has 45 outcomes: 11 reproduced, 10 partially reproduced, 9 not reproduced and 15 blocked.

## 1. Outcomes and assumptions

**I agree with 44 of the 45 outcomes.** This includes the five changed since round 1: data-s1-unit-link, figs5-tip-of-shank, figs3a, figs6b and scramble-mantel-null. The 15 blocks stand.

**I disagree on fig4d-scramble-si-declines (recorded: partially reproduced). I would now say reproduced, which changes my round-1 view.**
- The criterion asks for two things: scramble SI lower than both others with p < 0.05, and the scramble smooth "falls below both after its first peak bin".
- Cell 75 shows both. The p-values are below 1e-8. In the observed means and the 6 df fit, scramble is below both in every bin from 100 to 540 ms.
- The notebook grades on "below both throughout", which neither the criterion nor the paper says ("quickly dropped lower … particularly after the initial onset response").
- If partial is kept, that reading should be stated as an assumption and marked `assumed: true`.

**Assumptions**

| Claim | Marked | Assessment |
|---|---|---|
| fig2g, figs6b, lmm-face-population | yes | Stated and reasonable. |
| fig5e and the five Mantel claims | yes | Stated and reasonable. The segmentation figure (cell 102) shows aligned faces and clean colour classes. |
| wasp-cell-count | yes | **Not stated.** No deviation says what is assumed. It is the link rule: 33 cells pass, but 30 under the variant link fall below 31.5. |
| figs5-tip-of-shank | **no** | **Should be marked.** With depth 0 as the tip, as the claims file reads it, neither set holds and the outcome would be not reproduced. The assumption itself is reasonable: cells 18 and 46 put the mushroom bodies at small depth. |

**Claims file misreadings or tensions**
- figs5 reads depth 0 as the tip, but the paper's insertion route and the table's depths indicate the opposite. It also calls the bins "about 250 um", while cell 46 shows 200 µm.
- figs4 follows the Methods' "for one wasp cell", while the files hold head-only faces in four recordings (cell 37). The record reports this.

## 2. Sentences the outputs do not support

**Wrong or contradicted**
- **Cell 85:** "no draw has p < 0.05". Only the largest p per seed is printed. With df 32, |t| above about 2.04 is significant, and cell 84 prints t = -2.5, -2.42, -2.28, -2.17, -2.11 and -2.06. Those draws are significant with *body* CV higher. The outcome is unaffected.
- **README:** "with those labels the face over body result of Figure 5 reverses". The Table S2 finding says the same. The direction flips, but t = -1.852 and p = 0.073 (cell 78). "Is not found, and the direction flips" would be supported.
- **Cell 117:** "for each claim that rests on set 1 wasp cells". Cell 118 does not repeat fig4a-variance, face-cv-subsampled, fig5d or the per-cell mixed models.
- **Cell 119:** "no outcome above changes", and the record's wasp-cell-count response, "none changes outcome". These go too far for the same reason. The next sentence of cell 119 also says the fig2g counts fall below tolerance, which would change that outcome.
- **Record, mb-mantel-null response:** "the result is worded as conditional on the space". Cell 111 does not say so; only the Summary and README do.
- **Cell 76:** "but not later". In the observed means, scramble is below both in 16 bins, of which 12 lie in 100 to 540 ms, so 4 are later.

**Not shown by any printed output**
- **Cell 116 and the figs9 notes:** the 3 significant wasp 3 tests are "all with the brown raster, P(b) and the first 3 neural PCs". Cell 115 prints only the one with the smallest p.
- **Cell 44 and the wasp-cell-count notes:** the two missing table cells "did not link". Cell 43 prints only that they are absent. The table SI of 05May2022_237 is 0.3314, so it could have linked and fallen just below 0.33.
- **Mistyped-scramble finding:** "In the files of wasps 2, 3 and 4". Cell 108 pools the cells with a union and an intersection, so it shows this for at least one file. The Summary names only wasp 4's file. "Ten scrambles" is not printed.
- **Same finding:** "the files do not settle it" was not tested. The Methods build scrambles from each face's pigment pixel counts, so comparing colour counts with face_649 might settle it.

**Overstated**
- **Cell 91:** "the images are identical across the three files". Cell 90 compares 3 of the 30 faces. The README and the fig5c notes should also say it is a sample.
- **Summary and README:** electrode locations "do not match" or "disagree with" the published neuropils. Agreement is 38 to 93% (cell 18), so "only partly match" is accurate.
- **Paper finding on figs4:** the 53 units "match … the 55 units". They are near 55, not equal.
- **Cell 10 (method text):** onsets "shifted by 0.9 s". Cell 11 uses the window from -600 to 0 ms.

All other Result sentences, Summary rows, README rows and record notes match the outputs.

**My round-1 reasons** are given faithfully. For figs10 and set3-pigment, my "As above" was expanded with the example-unit reason. The more direct reason is that set 3 wasp cells cannot be identified.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 shank orientation | Resolved, apart from the missing `assumed` mark |
| B2 link rule | Mostly resolved, see below |
| B3 face space | Resolved: cited method, six spaces, 108 tests per population |
| B4 body CV | Resolved as far as the files allow. Labels match names in 17 of 17 files, and 27 of 33 cells exceed their shuffles; Table S2 has none |
| B5 F-test bias | Resolved, with a shuffle control and a finding |
| B6 peak windows for fig4b | Resolved |
| B7 fig4d model | Resolved; it leads to my changed view |
| B8 media-3, B9 set 2 correlation, B10 convergence, B11 scope | Resolved |
| B12 figs4 population | Resolved |
| B13 ordering claim | Resolved by removal |

**What remains that bears on a conclusion**
1. **fig4d:** the outcome depends on a "throughout" reading that is not in the criterion.
2. **figs5:** set 1 holds because of one animal. Wasp 3 gives 25 of the 32 units in the last quarter. Without it, that quarter has 7 units and the second quarter has 9 (derived from cell 46). The result should say so.
3. **The "stricter" link is not strict.** In set 1, 53.6% of units matched to the wrong session pass it, against 50.2% for the rule used (cell 13). Cell 14 and the record omit this.
4. **The strict link may drop the wrong cells.** It removes 281 and 343, whose face CVs match Table S2 within 0.01. It keeps 412, whose face CV is off by 0.17 and whose runner-up is almost tied (0.073 against 0.077, cell 78).
5. **fig5d is weak evidence.** No single cell discriminates faces (cell 93), and no cell's face CV exceeds its shuffles (cell 90). Noise alone could give different top faces and low correlations. The result should say this.
6. **fig4b per-stimulus readings are biased.** They compare single wasp trials with silhouettes averaged over about 16 presentations, which inflates the wasp CV. The headline t of -9.96 is one of these. The per-trial readings (-5.41 and -5.54) still support the outcome.
7. **figs4 silhouette population:** it was one of six alternatives tried after the fact. The result cell and notes should say so, as the response does.

Items 2 to 7 do not change an outcome.

## 4. Critical findings

**No finding is rated `critical`.** The record has 4 major, 5 minor and 6 unrated findings; the unrated ones are about the paper.

I would not raise any to critical:
- **Electrode locations (major):** this is the closest case, as it concerns area labels in seven files, including those of all 33 set 1 wasp cells. Cell 18 supports it. The scatter along the shank is visible in the files, and no unit is linked to a channel, so major is right.
- **Renumbered unit ids (major):** supported by cells 13 and 15. The files do not claim the ids are the paper's, so major is right.
- **Wasp 19 onsets (major):** supported by cell 8 and evident from the values.

Three minor findings name no cell. Cell 5 shows the 1.4 s spacing and cell 7 shows the missing trials. No output shows the `_sil` suffix or the three undescribed set 2 categories.
