Round 1 is answered: no outcome changed, because the verifier gave the same outcome as the attempt for all 12 claims. The entry re-ran cleanly in about 8 minutes with 0 errors. Every number from before is unchanged, and the new text matches the new outputs.

**Added to the notebook**
- **Normalization:** each participant's fit to the template, with a figure. The SPM-style fit worked in all 13 (brain outline overlap, Dice, at least 0.978). A variant using FLIRT's own cost finds the same 4 of 9 regions as the affine fit.
- **ROI coverage:** a map and voxel counts. No missing voxel is outside the field of view; the functional signal is low there. With full coverage, 7 of 9 Bayes factors are still above 3.
- **Table 1 match:** of nine ways to resample and recluster, only the adopted one gives all 11 sizes exactly. No other gives more than 2.
- **Table 2 regions:** the "partially reproduced" grade is fragile. Leaving out one participant gives 4 regions, not 5, in 10 of 13 cases, and the fifth region (right fusiform) is a weak hit. The conclusion now says so.
- **TPJ:** significant voxels near its usual location are listed for description only; the claim stays blocked.

**Corrected**
- The text now says that 13 participants give less power than the paper's 14, and that the "14 as deposited" variant is no support for a claim.
- Two points are now called inferences: that sub-04's images belong to sub-14, and that the T1 headers have left and right correct. Both findings stay rated `critical`, for review in round 2.
- The reason for the "joint" eigenvariate is stated, and the `hrf` docstring is fixed.

**Checked outside the notebook**

These tools can't be pinned in the entry, so no outcome rests on them.
- **`anovaBF`:** agrees with my Bayes factors within 2.5% on all 22 values compared.
- **FLIRT:** lands 1.3 mm from my affine fit on average, but 3.6 mm in sub-07 (8.3 mm at worst).

**Not done**
- SPM was not run, so agreement with it is untested.
- A small misalignment between functional and T1 images can't be ruled out as part of the signal loss.
- No question for a reader was added, since the verifier found no misreading in the claims file.
