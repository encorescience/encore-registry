The round-1 revision is done. One outcome changed. The entry re-ran cleanly from a fresh environment in about 10 minutes, and `entry.py check` gives 0 errors. Nothing is committed.

## Outcomes
**`fig4-acute-sex-effect-actx` changes from not reproduced to partially reproduced.**
- **Result:** females have more plaques than males (coverage p = 0.009, density p = 0.016). The four groups differ in density (p = 0.046) but not coverage (p = 0.054), and a full reproduction needs all four tests to pass.
- **Cause:** the verifier was right that mouse 2013's cortical layers were counted from the wrong side. Checking every image showed the same error in mouse 1983, which the report had not caught.

The verifier agreed with all 34 outcomes as they stood, and the other 33 are unchanged. The totals are now 18 reproduced, 5 partially reproduced, 6 not reproduced and 5 blocked. The acute treatment claim, which the verifier called provisional, still holds (density p = 0.14).

## Corrected or added
- **Cortical layers:** the side of the pia is now set for each mouse and continued past the frame. All 69 cortical images are shown with their layers, along with a per-mouse table. One side image of mouse 1471, showing a torn, out-of-focus edge, is now left out.
- **Regions:** every image is placed on its overview, and all 105 pontine fields are displayed and checked for scale. The paper's own 200X images show where it looked in auditory cortex. Using that area gives the same outcomes.
- **Vessel-like shapes:** a variant without elongated objects is now shown.
- **"Cdh23 hom" mice:** the paper may have excluded these nine mice. Without them, four outcomes would differ. They are kept, the effect is stated, and a question for the paper's authors is added.
- **Wording:** the conclusions now state more clearly how much rests on leaving out mouse 1465, on missing mice, and on the "p120" session that was really at 124 days for 12 mice.

## Not done
- **Hand outlines:** I did not compare the plaque segmentation with hand outlines, because none are deposited. Close-ups of each mouse are shown instead.
- **Atlas borders:** they are not deposited either, so PRNc is still measured on whole fields.
- **Figure 2A:** the inset for mouse 1484 matches an image in the archive, but I found no confident match for 1403. This was checked outside the notebook, and the 1403 result is not in the record.
- **Body weight:** I searched one raw file per mouse and found none. The other raw files were not opened.
- **Questions for a reader:** none were added, as the verifier found no misreading that changes a criterion.
