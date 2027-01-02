# Verifier report, round 2

Cell numbers are those of `reproduce_epp_2025.ipynb`; "control [n]" is the control-study notebook. `docs/protocol.md` was not among my materials, so I applied its rules as the brief quotes them. I re-ran nothing. The claims file has 63 claims. The attempt record gives 38 reproduced, 20 partially reproduced, 5 not reproduced and 0 blocked, and the README agrees on every claim.

## 1. Outcomes and assumptions

**I agree with 62 of the 63 outcomes and disagree with one.**

- **fig2d-auditory-clusters-opposed: I would still give reproduced, depending on the seed.**
  - The stated reason is that the claim's own seed decides. At that same seed, the voxelwise baseline has both clusters rising: 5.57 to 13.71 and 2.66 to 8.87 [79].
  - Nine of the ten runs pass.
  - fig5c-external-qsm is recorded from the voxelwise baseline because the single baseline misses (P = 0.073) [211]. The two claims should follow one rule.

**I agree with these, with a reservation:**

- **fig2d-cmro2-in-clusters (partial).** The voxelwise baseline at the claim's seed gives 5 of 11 rises and 0 of 8 falls [76], which meets "reproduced". The notes give these numbers but not that consequence. Only two of five voxelwise seeds do this, so partial is fair.
- **fig4b-voxel-class-location (partial) and fig4b-mixed-voxels-cmro2-rises (partial).**
  - The first takes the one-direction reading because it is the better one. The second declines it, although with 40 CALC subjects it gives a ratio of 0.915 [181], within 10%.
  - The reason given, that the text "pools both kinds of mixed voxels", does not exclude that reading. The match of the voxel counts to both directions does.
- **fig5-baseline-regression-concordant (reproduced).**
  - It passes under counting (b) without limits, with 16,484 residual degrees of freedom. The reading that matches the paper's 21,809 (joined lists with limits, 21,802) misses on CBV, 0.488 [196].
  - At the claim's seed, no reading passes for both the concordant and the discordant model [196, 199]. The notes should say so.
- **fig3c-discordant-shares-calc (reproduced).** It passes by 0.14 points, and one added variant fails (section 2).

**Assumptions.** All 16 outcomes marked `assumed: true` state their assumption.

- **Reasonable:** the PET measures (figs3b, figs3c), the pCASL volume order (figs3e) and the reading of directions (fig4b-voxel-class-location, fig4c).
- **"The computed maps are the paper's" (11 claims):**
  - It is well supported for Figs. 3, 4a, 5a and S4, where the counts are 1,406 / 1,926 / 728 against the paper's 1,410 / 1,943 / 723 [234].
  - It is weak for the three Fig. 5d claims. The notebook's own evidence there points to the stored maps, and the record's justification cites only Figs. 4a and 5.
  - I accept those three outcomes because the criterion defines semi CMRO2 by equation 4, and one source is used throughout. Their assumption text should say that the evidence for Fig. 5d goes the other way.
  - The task-regression counts fit the computed classes, while the correlations fit the stored values. Computed classes with stored changes is an obvious reading, and it was not run.
  - The choice was made with both results in view. It raised seven outcomes and lowered four. This is disclosed.

**Claims file.** Every quote matches the paper, and I found no misreading.

## 2. Sentences the numbers do not support

Every note in the record repeats its "**Result:" cell word for word, so each point on a Result cell applies to both.

1. **[111], figs3e.** "With areas from the group masks … the largest difference is also 3.4%, and it is the same when only series that correlate … at 0.4 or more are used."
   - Without the restriction the largest is 3.17%. The 3.44% occurs only in the restricted set [110].
2. **Record, response on fig3c-discordant-shares-calc.** "Added a run that keeps the low-signal voxels; it gives the same outcome."
   - This is true for the single baseline only. With the voxelwise baseline the shares are 27.41% and 72.82% [115], both outside tolerance (27.9 to 34.1 and 59.4 to 72.6).
   - [116] gives the numbers without saying they are outside.
3. **[236], Summary.** "BOLD of sub-p067 is not in the dataset."
   - Its raw BOLD is in the dataset and is used in variants [4, 5]. It should read "preprocessed BOLD".
4. **[236], Summary.** "The baseline models of Fig. 5 match with limits on CMRO2 and OEF that are in the code."
   - For concordant voxels, the single baseline passes only without the limits [196].
5. **[236], Summary.** "The percent changes, n-ratios and baseline values of Fig. 2 and Table 1 come out as printed."
   - This is too broad. In CALC-negative areas BOLD is −0.415% in the main order, and OEF and T2* change significantly [52, 55].
6. **[235].** The three correlations of Fig. 5d "are within tolerance with the stored maps".
   - They are, but under different filters. CBF needs no filter or MEM only; OEF needs the filter on both tasks with 40 subjects. No printed reading passes both [234].
7. **[200], fig5-baseline-regression-discordant.**
   - "The OEF coefficient is 286 and that of CBV 0.72, outside." Only CBV is outside [199].
   - "With the stored maps that reading has only CBV outside." [234] prints "4 of 5" and does not name the value.
8. **fig5c-external-qsm [212].** The record says "With the stored maps the outcome would be not reproduced".
   - [234] shows this for the single baseline only, while the outcome rests on the voxelwise one. My round-1 range (P = 0.22 to 0.78) supports it, but the notebook no longer prints it.
   - For the same reason, the README's "shows every affected number under both" is not exact.
9. **README.** Discordant shares in "Figs. 3, 4a, 5a, S4 and S8 would fall short" with stored maps.
   - This is loose. The negative share in Fig. 3 stays in, and in Fig. 4a the concordant share is too high [234].
10. **[12] and finding 2.** "The CMRO2 files … are not affected."
    - No output tests this. For sub-r076 to r079 the OEF files also disagree with the OEF implied by CMRO2 and CBF (r = 0.13 to 0.76) [11], and no text mentions it.
11. **[15] and finding 3.** The corrected map "is right" is not shown in [14].

**Round-1 reasons.** All 63 are stated in my words with the correct outcomes. Problem numbers are appended, sometimes shortened, without changing the meaning. The three disagreements are marked correctly.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1 Signed comparison | Resolved [61] |
| 2 Own GLM for negative areas | Resolved as far as the data allow. nilearn agrees (median Dice 0.945) and the tests hold [47, 52, 55] |
| 3 T2* test in 23 subjects | Resolved; removed |
| 4 Venous density blur | Resolved; flirt's default, with variants [214] |
| 5 Control-study pipeline | Mostly resolved; distortion correction is still absent, and this is stated |
| 6 Semi CMRO2 | Resolved as to consistency; it opened the source question in section 1 |
| 7 Fusion list | Resolved [73, 74] |
| 8 sub-p067 | Resolved in the analysis; the Summary sentence is wrong |
| 9 Segmented grey matter | Resolved for Dice [4] |
| 10 Group masks for pCASL | Resolved, apart from the sentence above |
| 11 Low-signal voxels | Run, but the failing variant is not flagged |
| 12 Davis alpha, 13 tests over subjects | Resolved [148, 178] |
| 14 Gaps in the criteria | Stated for figs2c; no longer matters for fig5a |
| C5 Registration repeats | Resolved [152, 155, 158, 161] |

**What remains that bears on a conclusion:**

1. **Which semi-quantitative maps the paper used.** This decides 11 outcomes. Whether the stored maps come from smoothed or otherwise processed BOLD was not tested in the notebook.
2. **One rule for choosing between readings.** It affects auditory clusters, QSM, fig4b location and fig4b CMRO2 rises.
3. **Four subjects flagged twice.** sub-p030, p033, p048 and p064 have first-level maps that do not match their BOLD [20]. They are also among the five lowest for the semi maps (CALC r −0.02 to 0.11) [23]. The notebook does not connect the two. Their derived maps may share another BOLD source.
4. **sub-p067's BOLD change.** In the 40-subject analyses it is taken from its stored semi R2', the kind of map found unreliable in 38 of 39 subjects. The effect on a median of 40 should be small.
5. **Grey matter split.** Some negative-area tests differ by map type. The fall of T2* is absent in the 17 segmented subjects, and the fall of CBF in MEM-negative areas is significant only there [55, 70]. This is reported.

## 4. Findings rated critical

Findings 1, 2 and 3 are rated critical. None gives `versions` or `fixed_in`.

| No. | Does the named cell show it? | Rating |
|---|---|---|
| 1, replication R2' files hold CALC CBF | Yes [8]: identical in 10 of 10 subjects for both conditions; medians 19.5 to 40.9 against 4.75 to 9.17 implied | Critical is right, though values four to eight times too high are a clue |
| 2, OEF files of sub-r074 and r073 | Yes [11]: shared file identities, 3.892 against 0.568, and r = 0.477. Not shown: that CMRO2 is unaffected | Critical for sub-r073 CALC (plausible values, wrong subject). The sub-r074 CTRL file alone would be minor, as an OEF of 3.9 is impossible |
| 3, sub-p029 uncorrected CALC CMRO2 | Yes [14]: same identity in MNI and T1w space, different in T2 space; r = 1.0 with CTRL. Not shown: that the corrected map is right | Critical is right; it affects one subject and one uncorrected map |

Finding 26 (semi-quantitative maps, major) is shown in [23]. Major is right for now: the maps are not shown to be wrong, and they reproduce Fig. 5d.

## 5. Plots

I opened all 73 images.

**No plot**
- [130] abstract-forty-percent-discordant. The cell prints a stray "True" instead.
- [17] truncated files (major).
- [29] identical pCASL images of sub-p031 (major).

**Misleading, or not the reading the outcome rests on**
- [98]: lines labelled "paper's extremes" are the text's −9 and +27. The outcome rests on the legend's −10.5 and +29.5, so the points appear to miss.
- [169]: shows both directions without saying so, while the outcome rests on one direction.
- [211]: shows the single baseline, while the outcome rests on the voxelwise one. The two medians overlap and cannot be told apart.
- [234]: grey "stored maps" bars are drawn for CALC-REST, where none exist. Fig. 5d, where the stored maps do better, is not plotted.
- [26]: MEM is coloured absent for p058 to p068, where it does not apply; only the title says so.
- [43]: the right panel's medians over subjects (CMRO2 slightly below zero) differ from the printed +0.49%, which is a median over voxels. The panel does not explain this.

**Does not show the deciding result**
- [61]: no comparison with CTRL in negative areas, which is the part that fails.
- [73]: regions before fusion (13 and 8), not the fused 11 and 7.
- [82]: masks only, not the CBF change that fails.
- [88], [115], [133], [152], [218], [221], [224]: no paper value or tolerance.
- [192]: all voxels, not the limited set under which the outcome holds.

**Hard to read**
- [49], [52], [61], [64], [67], [70]: the shared −40 to 50% axis flattens T2* and OEF. [55] and [58] cover the main cases.
- [79]: very small clusters, and three of five slices are empty.
- [107]: the legend covers the right VIS bar.

The other plots agree with the printed numbers. The cut axes in [196], [199], [228] and [231] carry tolerance bands and do not mislead.
