**Checker:** `claims/mascalchi-2018.yaml: 16 claims, 15 quotes, 8 statistical values, 0 problems`

**Ready:** yes (`ready: true`). I checked every claim against the full text, S1 Appendix, and Figures 1 to 3, whose images I took from the publisher's site. All expected values, tolerances and p-values match the paper, so none changed. The main findings each have a claim, and no claim comes from another source.

**Changes to the shared methods (opening comment)**
- **M1:** the paper names no FreeSurfer labels, so I now say where hippocampus, amygdala and ventral diencephalon go under each reading.
- **M2:**
  - The b0 image as motion-correction reference is now marked as a standard choice, because the paper does not name one.
  - An ordinary tensor fit is now only a variant, because the paper names RESTORE.
- **M3, M4:** I added the software used for the indices, and that gray and white matter are merged before registration.
- **M5:**
  - The file cited Figure 3b as support for counting all voxels for every index. The figure does not support that, since MD and RD are empty at 0 while FA and MO are not. I corrected this and added reading (c).
  - I explained the printed RD peak location of 0.63, which fits no inferred bin center.
- **M6 and tolerances:** p < 0.001 is after correction, and the 0.08 MO bin is now listed.

**Changes by claim**
- `rate-bc-md-median`: "tracks the disease" is now "can track the progression of the degeneration", with the Discussion added to the source.
- `baseline-bc-mo-peak-location-same`: a non-significant test with a median away from 0.92 had no outcome; it is now partially reproduced.
- `fig3b-mo-negative-values`: the partial rule is marked as not the paper's, and the remaining outcome is stated.
- `followup-same-pattern`: equal group medians count as no difference.
- `rate-clinical-no-correlation`: the two-sided p-value is marked as a standard choice.
- `srm-bc-md-median`, `srm-md-between-clinical-scales`: the "not reproduced" outcome is stated.
- Seven claims now say that the open method details are run.

**Still open**
- Which voxels are counted: the text supports (a), Figure 3b suggests (c).
- The bin centers are inferred from printed values and figures.
- The Holm-Bonferroni family is not stated, and it could decide `rate-bc-md-median` and the claims of absence.
- The manual edits of brainstem and cerebellum cannot be repeated.
- The paper gives no SRM formula.
- The paper prints no follow-up values or test, so that claim's direction rule and cut-off are the reader's.

One cleanup command was blocked, so my temporary scripts and figure images remain in `/tmp/claude-1001`, outside the repository. Nothing was committed or pushed.
