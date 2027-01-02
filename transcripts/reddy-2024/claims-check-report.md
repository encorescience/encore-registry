**The claims file is ready for an attempt (`ready: true`).**

**Checker:** `claims/reddy-2024.yaml: 30 claims, 30 quotes, 17 statistical values, 1 problems`. The one problem is p < 0.0001 in `tsnr-improvement`. That value is only in the supplement PDF, which the checker does not read. I confirmed it in the legend of Supplementary Figure 3.

I read the article, the supplement with its figures, Figures 2 to 4 from PubMed Central, and both code repositories at the commits the file names. Every main finding has a claim, and no claim comes from outside the paper. No id, statement, quote, statistic or expected value needed changing.

**Changes, by claim**
- **Header:**
  - The brain extraction flags now match the code, which uses different ones for 3D images and 4D series.
  - The input to 3dFWHMx is marked as a standard choice, because the paper does not give it.
  - The shared library's script for orthogonalizing components is noted, with why it is not used.
- **`right-hand-fissure-cluster`:** overlap with the foot cluster no longer decides, because the paper does not report it. The 10 mm bound is marked as the registry's.
- **`insula-foot-only`:** the hands are now tested in the posterior insula, as the paper says, not the whole insula.
- **`paired-hands-whole-brain`:** seven regions now decide, not five. Supplementary Figure 2A also outlines M1 and S2 in both contrasts.
- **`subject-level-no-foot-brainstem`:** the region is now the right gracile nucleus. Under the old region, the paper's own sub-10 figure could have failed the claim.
- **`subject-level-overlap`:** resemblance to the group maps and variation between subjects are now reported, but do not decide.
- **`whole-brain-no-foot-brainstem`:** the medulla mask is added to its open details.
- **`brainstem-clusters-distinct`, `optimal-echo-time`, `subject-level-hand-lateralization`:** choices the paper does not make are now labelled as such.

**What remains open**
- **Thalamus:** the Results and the Discussion contradict each other on whether the hand or the foot is medial. The claim follows the Discussion, which Figure 3 supports.
- **Component labels:** the manual ICA labels are not in the paper or its code, and every activation map rests on them.
- **Region tests:** the paper sets no minimum extent, so one significant voxel is enough, which is a low bar.
- **`m1-somatotopy`:** the "anterior to S1" part holds almost by anatomy.
- **`optimal-echo-time`:** the paper does not name its "relevant regions", so the six used are a reading.

Only `claims/reddy-2024.yaml` was edited, and nothing was committed or pushed.
