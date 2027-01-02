**Checker result:** `claims/song-2023.yaml: 30 claims, 30 quotes, 21 statistical values, 0 problems`. There were 29 claims before the check.

**Ready:** yes. I recorded `ready: true` in the `checks` entry.

I checked every claim against the paper text and the criteria against the authors' code at the cited commit. I did not open the participants' `.mat` files in that repository. No quote, p-value or expected value needed changing.

**Changes, by claim**
- **Header O (outlier trials):** added the screen centres the code uses. The day 1 centre does not fit the 800 x 600 pixels in the Methods.
- **Header T and `rotation-vs-mirror-no-whole-brain-result`:** the permutation readings were applied to a test of the constant, which reordering participants cannot change. Sign flips are now named for those tests.
- **Header R (regions):**
  - The AAL reading could not be run for occipital pole, lateral occipital cortex or frontal pole, so Harvard-Oxford now serves for those.
  - The region-to-atlas mapping is now marked as this file's own.
  - The temporal labels are now credited to the right figures, and the PMv label is noted.
- **`fig5b-preparation-activation`:** the criterion did not judge "largely coincided". It now does, with two readings and a cut-off marked as set here, and it depends on `fig5a-erasing-activation`.
- **`fig5b-preparation-versus-erasing`:** the Discussion's stronger wording is added, reported but not judged.
- **`fig6-visual-direction-occipital`:** the source now includes the Discussion paragraph that names both occipital regions.
- **`roi-op-rotation-vs-mirror-erasing`:** added 20 degrees of freedom. I confirmed this gives the printed p from the printed t, here and for the cerebellum.
- **`context-regions-overlap-visual-movement`:** the FDR voxels of Figure 9 are added as a variant.
- **`rotation-decoding-regions-mostly-correlated` (new):** the Discussion says most areas that distinguish the two rotations also show the negative correlation. The file had only the exception.

**Still open**
- Neither the paper nor the code gives the TFCE program and parameters, the FDR method, the atlas, the rule for calling a region "found", or the ROI extraction. The file names readings or standard choices for each.
- The cut-offs marked "set here" are the file's, because the paper gives none.
- The figure images were not available, so region labels were checked only against the legends.
- For Figure 10B, the Discussion also names the cerebellum, but the Results list does not. The claim follows the Results.
