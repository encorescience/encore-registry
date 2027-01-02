I checked the claims file against the paper. **It is ready for an attempt** (`ready: true`).

**Checker:** `claims/cavanagh-2019-joint.yaml: 33 claims, 31 quotes, 39 statistical values, 3 problems`

All quotes match word for word. The 3 problems are p values (0.18, 0.33, 0.82) that Table 3 prints without the decimal point ("p=18"). I confirmed each by reading.

I also reread the authors' scripts at the paper's link, without opening any data file. They support the method details the file cites. Every main finding has a claim, and none comes from outside the paper.

**Changes by claim**
- **Shared methods (header):**
  - D: trials with no marked cue response stay in the code's selection, now listed as a variant.
  - E: the code's power baseline uses every epoch left after rejection.
  - J: added a rule for the sign of the ICA component, which the paper leaves open.
- **`table2-injury-characteristics`:** added the missing interquartile range for loss of consciousness (13.25 minutes).
- **`fig1-more-symptoms-in-mtbi`:** named the FrSBe variable the code uses.
- **`table3-only-nsi-converges`:** the Figure 1 legend says "NSI physical symptoms", but the Results, Table 3 and the code use the total. The total is the test, and the somatic sub-scale is a variant.
- **`suppfig8-no-fa-group-difference`:** the voxelwise t test is now marked as an open choice, because the paper does not name the test.
- **`suppfig8-no-subject-specific-abnormalities`:** the main analysis now states its participants, all those with FA.
- **`fig6b-left-synchrony-lower-in-mtbi`:** "equal" on the right side became "did not differ", and the criterion now uses the sign rule.
- **`topf-does-not-explain-synchrony`:** noted that the left-side model gives 57 degrees of freedom where the paper prints 56, and that the synchrony measure correlated with TOPF is not named.
- **`fig6d-fewer-voxels-in-mtbi`:** "|z| of 4 and above" is now marked as the registry's reading.

**Still open**
- **RT and accuracy:** the code swaps these labels in the file made for the mixed models, so those rows of Table 3 may be exchanged. This affects four behavioral claims.
- **Bilateral synchrony model:** its covariance structure is not given.
- **Blink components:** they were picked by hand from a list that is not available. This affects all EEG claims.
- **Joint ICA:** the algorithm, the number of runs and how the two synchrony time courses entered are not given.
- **Supplement:** it could not be obtained, so the posterior electrode sites and the numbers behind the supplemental results are unchecked.
