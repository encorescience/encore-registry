# Verifier report, round 2: Poppenk & Norman (2017), ds002311 v1.1.0

I worked from the printed outputs, the two stored figures and the code, and re-ran nothing. `docs/protocol.md` was not in my directory. Cell numbers are notebook indices from 0.

## 1. Outcomes and assumptions

The claims file has 31 claims and the attempt record has 31 outcomes with matching ids: 13 reproduced, 5 partially reproduced, 2 not reproduced, 11 blocked. **I agree with all 31.**

| Claim(s) | Stated outcome | Agree | Basis |
|---|---|---|---|
| `staircase-dot-velocity`, `trials-to-criterion` | blocked | yes | Nothing from Phases 1 and 2 is in the archive [10] |
| Nine claims on visualization ratings | blocked | yes | No ratings in the events columns or in other files [10] |
| `fig2a-localizer-accuracy-at-goal` | reproduced | yes | BSR 0.83 [29] |
| `fig2b-phase5-accuracy-at-goal` | reproduced | yes | 1.64 on the main reading; 2.27 and 2.11 without no-response trials [32] |
| `fig2a-localizer-one-target-more-accurate` | reproduced | yes | 3.25 [35] |
| `fig2b-phase5-one-target-more-accurate` | reproduced (`assumed: true`) | yes | 6.35 with the mean of the two conditions; pooled gives only partial [38] |
| `phase5-one-target-faster` | partially reproduced | yes | −1.98 is the only criterion reading below −1.96, and it is outside tolerance [41] |
| `localizer-rt-load-no-difference` | reproduced | yes | −1.48 [44] |
| `fig2-cue-lure-accuracy-no-difference` | reproduced | yes | −0.29, 1.27, −0.30 [47] |
| `cue-lure-rt-no-difference` | reproduced | yes | 0.41, 0.67, −0.38 [50] |
| `classifier-above-chance` | partially reproduced | yes | Accuracy 0.645, BSR 6.57; no reading within tolerance [54] |
| `classifier-insensitive-to-load-on-lures` | reproduced | yes | −0.09; the onset-normalized variant gives 2.04 [57] |
| `fig3b-classifier-load` | not reproduced (`seed_sensitive`) | yes | Largest BSR 1.66 under the claim's seed; two of the five seeds give "reproduced" [62] |
| `fig3b-classifier-lures-lower` | partially reproduced | yes | Both below −1.96 in 24 of 24; never both within tolerance [65] |
| `classifier-trialwise-normality` | partially reproduced | yes | All BSRs above 4; no combination matches all four values [68] |
| `fig4b-accuracy-reactivated-not-lower` | reproduced | yes | −0.42, −0.67, both differences negative [72] |
| `fig4b-accuracy-load-no-difference` | reproduced | yes | 0.35 [75] |
| `fig4c-reactivated-slower` | reproduced | yes | 2.50, 2.60 [78] |
| `fig4c-rt-load-no-difference` | reproduced | yes | 0.37 [81] |
| `fig4d-classifier-five-targets-reduced` | not reproduced | yes | −1.58 to −0.16; no seed passes −1.96 [84] |
| `fig4d-classifier-other-no-difference` | reproduced | yes | −0.36, 0.26 [87] |
| `fig4-weakening-greatest-five-targets` | partially reproduced | yes | 2 of 3 measures under every seed [90] |

**The one assumption** is that 5-target accuracy in Phase 5 is the mean of the cue and lure conditions.
- It is stated in the record, in cells 37 and 39, and in the README table ("on an assumption").
- It is reasonable. The paper tests "condition means", and the same reading gives the paper's 1.51 and 0.70 to 1.00 range [32].
- The record says it was adopted after the pooled result had been seen. Cell 39 does not say so and should.

**Claims file:** I found no misreading of the paper that changes a test. It does not list "median within each run" as an open detail for `phase5-one-target-faster`. The paper leaves this open, and it decides that outcome.

## 2. Sentences checked against the outputs

Every number in the "**Result:**" conclusions, the Summary and the README agrees with the outputs. The points below are overstatements or omissions.

**Affects how a conclusion should be read**

1. **Cell 63 and the README omit two earlier runs.** The record says that "Two full runs made before verification, with the registration at 2 mm and its seed not fixed, gave reproduced for this claim". Neither the notebook nor the README mentions this. It belongs in the conclusion for `fig3b-classifier-load`. No output lets me check it, or the statement that both changes "were decided before their results were seen".

2. **The seed range understates the mask's uncertainty.**
   - Cell 19 says "Masks made under different seeds now overlap by a Dice of 0.65 to 0.95 (median 0.89)".
   - The Dice compares the first seed's mask with the other four, not all pairs.
   - For participants with a T1w image, one EPI-to-T1w alignment now serves the masks of all five seeds (`subject_series`). Error in that alignment is therefore no longer in the five-seed range.
   - The notebook, README and record should say so wherever they quote seed ranges.

3. **The contrast check in cell 19 is weaker than it reads.** The new alignment does beat the mean of the old two in 19 of 19. But grey minus white contrast is still negative in 6 of 19 (sub-01, 06, 10, 19, 20 and 23) [18], although the helper's docstring says grey matter should be brighter. Sub-06 also ends 10.1 mm from the header position and has the lowest Dice. The notebook does not mention the negative values.

**Affects no conclusion**

4. **"every byte 0x20 is gone"** (Summary [92], README) and **"The byte 0x20 does not occur in them"** (finding 1). Whole files were checked only for the 11 T1w and fieldmap files. For the 12 BOLD files, only the first 200 kB were searched [7].
   - "Their checksums are those the archive lists" is likewise shown only for those 11.
   - "More than a thousand in each file" is an extrapolation for the BOLD files.
   - The "1 in 340" rate is not printed anywhere.
5. **Record responses: "The alignment of the EPI to the T1w image, the main source of the instability".** The outputs show that the old alignments differ by 0.6 to 11.6 mm [18]. They do not separate this from the label-rule change or show which mattered more.
6. **Record: "Both changes were chosen on the quality of the alignment and the masks, before any result was computed with them"**, also in cell 16. No output can confirm this.
7. **BOLD grid "36 slices 3.9 mm apart"** (Summary, README, finding 7) is printed for sub-01 only [20].
8. **Finding 4, "so do the headers of those runs"**, is shown for four participants [14].
9. **Finding 8, "where the others and the paper have 335".** The Phase 6 runs of sub-11 and sub-12 are unreadable, and sub-17's was not opened [17].

**My round-1 reasons in the record:** all 31 are present, my own words are used, and the passages in quotation marks match my report. "As above" was expanded correctly for the blocked claims. My points B7 and B10 are not quoted, which is acceptable because they affect no conclusion.

## 3. Status of the round-1 points

| Point | Status |
|---|---|
| B1, reading of 5-target accuracy | Resolved. Cell 39 says pooling or cues only gives a partial result. |
| B2, RT reading | Resolved as far as the author can. The missing readings were run: −1.89 over the runs; −2.40 and −2.41 per run [41]. The criterion question remains. |
| B3, unstable masks | Largely resolved. Worst-case Dice for T1w-based masks rose from 0.36–0.67 to 0.65–0.95. See item 2 above. |
| B4, label filling | Resolved. The old rule lost 12 to 20% of the mask [18], and its effect is shown as a variant [62, 65, 84]. |
| B5, lost data | Disclosed, cannot be fixed. Variants are given and the lower power is stated [85, 88]. |
| B6, late answers | Resolved. Cell 91 states that the claim would be reproduced under all five seeds. |
| B7, distortion correction | Resolved. No further shift beats its neighbours in 12 and 14 of 14 participants [20], and the text says this is not proof. |
| B8, normality test | Resolved [69]. |
| B9, lure measure | Resolved [58]. |
| B10, timing of single runs | Resolved by disclosure [23]. |
| C1, C2, registration and mask tables | Provided [18, 24]. The overlays show no gross misplacement at the slices drawn. |
| C3, C4, RT readings and behaviour tables | Provided [41, 5]. |
| C5, damaged files | Resolved. Cell 8 says no repair was attempted and why. |

**What remains that bears on a conclusion**
- **`fig3b-classifier-load`:** the outcome depends on the seed. Two of five seeds, and by the record two earlier runs, give "reproduced". "Not reproduced" is correct under the rule but is weak evidence, as cell 63 says. The earlier runs should be added there.
- **`phase5-one-target-faster`:** it becomes "reproduced" if the criterion admits medians per run. That is for the claims file's reader to decide.
- **`fig4-weakening-greatest-five-targets`:** it becomes "reproduced" if late answers count as wrong. This is stated.
- **All classifier results:** they rest on a substitute mask, 21 or 20 participants, and an alignment whose error is not in the seed ranges.

## 4. Critical findings

**No finding is rated `critical`.** The eight data findings are five `major` and three `minor`; the four about the paper carry no severity. I would not raise any to `critical`: the outputs show no duplicated or misfiled recordings, all 184 image checksums are distinct [1], and labels and clocks are consistent [3, 22].

Two remarks on the other findings:
- **Finding 3 (RT units), rated `major`:** I would rate it `minor`. The thousandfold jump is evident from the values, with nothing between 2,496 and 2,535,566 [12], and it is easy to correct.
- **Finding 4 (RepetitionTime):** `major` is reasonable. It names versions 1.0.0 and 1.1.0, but cell 14 reads the sidecars of 1.1.0 only. For 1.0.0 the outputs support only the image headers, because the image files are identical [1].
