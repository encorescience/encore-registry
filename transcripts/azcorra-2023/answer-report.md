There was one question, on `recording-counts-locomotion`. It is answered and dated 2026-12-28. The claim stands, but I corrected the opening comment of the claims file.

**Should the criterion use the stored running time and artifact flags?** No change.
- Neither the paper nor its code says whether to use stored or recomputed values, so recomputing them does not misread the paper.
- That choice was fixed before the analysis. The only new reason to change it is that the stored values give the paper's counts, which is a result and not a reading of the paper.
- The answer asks the author to keep the stored values as a variant and to say in the notes that they give the legend's counts.

**Should the first fiber's artifact flag judge the second fiber?** Yes, and the comment already implied it by following the code.
- `LocomotionAnalysis.m` line 68 tests `Bad405All(:,1)` after the fibers are swapped, and `flipRG.m` does not swap that flag.
- The flag is NaN when the first fiber's signal-to-noise ratio is not above 10, so the second fiber is then excluded too. The author should check that the notebook does this.

**What changed in the claims file:** only the opening comment. It called the selection the code's "with every criterion in the Methods", which is wrong in two places:
- **Noise threshold:** the Methods use "the maximum absolute value of this noise trace", while the code uses the 99.5th percentile.
- **Artifact flag:** the Methods judge each recording by its own 405 nm trace, while the code uses the first fiber's flag.

The comment now states both differences. The code's rule is still the one judged, because its selection is what the legends count, and the Methods' rule is named as a variant. Protocol step 2 normally puts the Methods first, so this is a judgement call a verifier may want to look at.

No statement, quote, expected value or criterion changed, so the attempt's partially reproduced outcome is not altered by this answer.

**Quote check:** `tools/claims_check.py` exits 1, with no quote problems. It could not find the p-value 5e-05 in `ed9c-snc-stimulus-responses` (reported twice), a claim I did not edit. The Extended Data Figure 9c legend prints it as "5 × 10 −05" for both reward and air puff, so the recorded value is right.

Nothing was committed or pushed.
