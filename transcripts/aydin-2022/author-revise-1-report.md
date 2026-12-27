I've revised the attempt for round 1, and one outcome changed. There are now 17 claims reproduced, 6 partially reproduced, 3 not reproduced and none blocked, the same as the verifier's outcomes. The entry passes `check` and ran from a clean environment, and all earlier results came out the same. Nothing is committed or pushed.

## Outcome changed
**`figs1c-dip-in-inter-rbc`: reproduced → partially reproduced**, as the verifier said. I had assumed the stored traces were already cleaned, but they still hold 26 out-of-range points that the criterion says to remove.
- **Without those points:** the dip falls from 0.267 to 0.215 SD. It passes reading (b), but passes reading (a) under only 1 of 5 seeds, so the outcome is marked `seed_sensitive`.
- **Control the verifier asked for:** the same recomputation without removal returns the stored traces, so the whole change comes from those points.
- **Narrower removal:** taking out only the six largest jumps (the paper says six points were removed) keeps the dip significant.

## Added, outcomes unchanged
- **`fig1ef`:** with one baseline window for all sessions, both readings still fail at 6%. Reading (a) misses by the same 0.08, because changing the window shifts all bins equally.
- **`fig2b`:** the count of 7 holds for the stored traces but is less stable than it looked. With one baseline window for all sessions, reading (a) gives 8 or 6 mice. With both window ends counted, it gives 5 or 6.
- **`fig5b-awake-tissue-no-dip`:** now marked as resting on an assumption about how the baseline is pooled. The conclusion says that two other versions of the test find a dip, and that three of nine glomeruli have one of their own. A simulation shows those two versions often find dips in pure noise (16 to 35% of runs, against 7 to 9% for the test used).
- **`fig5b-calcium-unchanged-by-lesion`:** still not reproduced, but this is not evidence against the paper. Shuffling recordings between before and after gives a median R2 of 0.46 to 0.48, against 0.48 observed, and never reaches the 0.873 threshold.
- **`fig2d-flow-precedes-po2`:** the three missing pO2 fits are now shown and the two weak ones named.
- **`fig1a` and `fig2a`:** wording corrected as the verifier asked.

I also extended two dataset findings and added one question for the paper's authors. The helper now retries when Zenodo fails to open the file, because the first full run stopped on a gateway timeout.

## Not done
- **MATLAB comparison:** I couldn't compare the SciPy fits with MATLAB's `fit`, because MATLAB isn't available here.
- **Reader question:** I didn't add one. The verifier found no misreading of the paper, only that reading (b) counts for some claims and is a variant for others; the record says so.

## For round 2
Please look at whether "not reproduced" is the right label for the lesion calcium claim. I kept it because the criterion decides the outcome and the verifier agreed, but no result at this noise level could have passed.
