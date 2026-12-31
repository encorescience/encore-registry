## 1. Outcomes

The claims file and the attempt record both have 32 claims. The record has 18 reproduced, 12 partially reproduced, 1 not reproduced and 1 blocked. **I agree with all 32 outcomes**, applying the claims file's criteria to the printed values. The README and Summary tables match the record, including the 15 "assumption" marks.

**Outcomes that changed since round 1**
- **inter-words-distance-to-group: reproduced.** I agree. 13.736 mm is inside the 13.7 limit, and all 24 readings and all 12 label-23 readings pass (cell 74). It is narrow: 56% of the choices of 45 subjects pass.
- **intra-peak-distance: not reproduced.** I agree under the adopted reading, with 8.57 and 7.43 mm (cell 88). It is the only one of 24 readings that gives this. 21 readings reproduce the claim. The 45 subjects with responses and the label-23 outline give partial.

**Agreed, but fragile**
- **group-ventral-objects-words-equal** (cell 49). It holds in 6 of 24 readings, all with the same Z of 2.71. At the printed peak Z is 4.56, which would fail.
- **inter-words-all-have-peak** (cell 65). It becomes partial (2.83) when Z is divided by its spread on noise.
- **fig3b-contiguous-highest-threshold** (cell 115). It becomes partial after the noise correction, both with the filter (0.126) and without it (0.162). The note gives only the first.
- **fig3a-overlap-highest-thresholds** (cell 103). It now passes only for objects. The region mean (0.401) and words (0.421) are outside the tolerance at Z > 4.
- **intra-peaks-same-place and intra-peaks-far-apart** (cells 91, 94). Readings span all three outcomes, and the label-23 outline gives not reproduced for both. The notes omit the label-23 result.

**Blocked: inter-words-peak-anatomy.** I agree. The approximation was run and failed its own check, with 30 of 48 subjects against the 80% asked (cell 71).

**Assumptions.** All 15 outcomes marked `assumed: true` state their assumption.
- *Rates of 0 and 1, M6(a), M7, p < 0.001, and the substitute atlas:* reasonable.
- *Filter, voxel size, outline and grey matter:* reasonable from the paper's text. The timing of the choice is undocumented, and the record says so.
- *Run 1 acquired first:* stated, but weakly supported. Cell 20 shows one fixed list per run number, where the paper describes counterbalancing. The three no-run-effect outcomes are conditional on it.

**Claims file.** I found no misreading of the paper. Its tolerance of 1.5 for the words distance is rounded from 1.52 under its own rule. This no longer affects an outcome.

## 2. Sentences the outputs do not support

Numbers quoted in the "Result" conclusions match the outputs, apart from the wording below.

**Contradicted or overstated**
1. **Cell 50:** "In most other places objects do exceed words." Cell 49 shows only 36% of mask voxels above 3.09, and Z = 0.22 at the words peak. "On average over the mask, and at the printed peak" would be supported. The record's response for this claim repeats the sentence.
2. **Record, finding 9:** "The outcomes of seven claims depend on them." Only six outcomes in the record carry the M1/M2/M4 assumption. The count looks left over from before inter-words-distance-to-group changed.
3. **Record, finding 11:** "The mean ratios at Z > 4 and Z > 5 match the paper under the second and not under the first." Under the adopted reading this holds for objects only. The region mean and words miss at Z > 4 (cell 103).
4. **Cell 0:** "For each imaging claim: the first level Z brought down …, the ventral outline with … (label 23) added, and every choice of 45 of the 49 subjects."
   - The choices of 45 are not printed for the group claims, the two all-have-peak claims, the two anatomy claims, fig4, fig3b-similar-to-fig3a or the active-voxel claims.
   - The label-23 outline is not printed for group-lateral-objects-over-words, words-over-consonants-group-only, the two anatomy claims or the active-voxel claims.
   - The `reviewed` text in the record makes the same statement.
5. **Record, deviation repeated on the imaging claims:** "The notebook shows each imaging claim with Z brought down for this." Cells 58, 71 and 80 print no corrected result. This affects group-lateral-objects-over-words, inter-words-peak-anatomy and inter-objects-peak-anatomy. Cell 8 has a similar sentence.
6. **Cell 89:** "Both are just outside", and **cell 126:** "Two outcomes turn on hundredths of a millimetre". This is true of objects (0.04 mm). Words are 0.43 mm outside. The hundredths decide between not reproduced and partial, not whether the claim is reproduced.

**Not shown by any output**
1. **Cells 75 and 89, and the matching notes:** "the difference is sub-43's events". This is plausible, but the notebook prints no before-and-after comparison.
2. **Cell 101 and its note:** "there is a rise at one step for one region". Cell 100 prints only outcomes and elementwise ranges for those 12 readings.
3. **Cell 70:** "these limits were set before the counts were seen" (the record's response says the same). There is no dated record. Cell 0 makes this caveat for the adopted reading, but it is missing here.
4. **Cell 126:** "the one adopted at the start". The same caveat applies.
5. **Cell 17:** the second pass starting at "336.0 s (run 1)" is not printed.
6. **README:** "about 9 GB of memory" is not printed.

**My round-1 reasons in the record.** They are fairly stated and mostly verbatim, with qualifiers kept as "Given as …". Three points:
- inter-words-distance-to-group repeats "It misses by 0.005 mm". It omits two of my reasons: the 1.52 rounding, and that all 12 box readings reproduced.
- froi-missing-at-highest-threshold omits my point on Z inflation (B4), although the response answers it.
- `agrees: true` for the two changed claims sits beside my round-1 outcomes, which differ from the current ones. It should be read as agreement with the round-1 record only.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 run order | Disclosed, cannot be resolved. The headers hold no times (cell 20), and the text now says three claims depend on it. |
| B2 words distance | Resolved. Label 23 was run, and all readings agree. |
| B3 M7 not declared | Resolved. It is declared in cell 0, and all eight readings agree. |
| B4 Z inflation | Resolved as disclosure. The effect is shown for most claims, except as in section 2. |
| B5 objects against words | Resolved as disclosure. The printed peak was added, with Z = 4.56. |
| B6 reason for the block | Resolved. |
| B7 sub-21 labels | Resolved. The template's labels are used, and this is stated. |
| B8 event timing | Resolved, and it exposed a real error. The replacement pass fits better in both runs (0.53 against 0.44, 0.52 against 0.36; cell 16). The closest run, sub-23 run 1 (margin 0.010), is now named. |
| B9 readings not independent | Resolved. |
| B10 FSL replaced | Disclosed. |
| B11 claims file | No action needed. |

Of what I could not check in round 1, the registration images, the choices of 45 and the header fields are now supplied. The brain outlines in cell 5 agree by eye in the four subjects shown.

**What remains that bears on a conclusion**
- Run order, for the three no-run-effect claims.
- The scale of first-level Z. It decides inter-words-all-have-peak, fig3b-contiguous-highest-threshold and froi-missing-at-highest-threshold.
- The choice of filter and voxel size, for group-ventral-objects-words-equal and intra-peak-distance.
- Which 45 subjects the paper used, chiefly for inter-words-distance-to-group.
- The wording in cell 50 and in findings 9 and 11, which should be corrected. No outcome changes.

## 4. Critical findings

Three findings are rated `critical`: numbers 1, 2 and 3. None gives `versions` or `fixed_in`, so there is nothing to check across versions.

**Finding 1, condition labels** (`finding-condition-labels`, cell 9)
- **Shown: yes.** The crosstab has no exceptions. "Objects" holds only vowel-less strings (9,200), "Scrambled objects" only names (9,203), and "Consonant strings" only `scram_*` (9,200). The hit rate for code 4 is 0.615.
- **Rating: `critical` is right, with a caveat.** An analysis that uses `trial_type` silently gets the wrong contrasts. The stimulus column does reveal the error to someone who reads it, but that column is undocumented (finding 8). The finding should say so, because "nothing in the files shows it" is not strictly true here.

**Finding 2, exchanged events in sub-42 and sub-49** (`finding-swapped-runs`, cell 11)
- **Shown: yes, for the two subjects.** The other run's events explain 0.51 to 0.59 of the variance, against 0.23 to 0.34. "About twice" is fair, as the ratios run from 1.6 to 2.4.
- **The sentence on the other 47 subjects is shown in cell 12, not in the named cell.** One of those runs, sub-23 run 1, is decided by only 0.010. The finding should cite cell 12 and mention this.
- **Rating: `critical` is right.** Only a comparison with the images reveals it.

**Finding 3, shared T1 in sub-16 and sub-21** (`finding-shared-t1`, cell 14)
- **Shown: yes.** The MD5 is identical. Mutual information against the mirror image is 0.240 to 0.135 for sub-16 and 0.109 to 0.102 for sub-21. The ratio is 1.07 for sub-21 and at least 1.33 for every other subject. That sub-21's own scan is missing is a sound inference.
- **Rating: `critical` is right.** One recording is deposited as two subjects, and nothing in the files flags it.
