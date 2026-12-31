Round 1 is recorded. The verifier gave the same outcome as the attempt on all 30 claims, and I changed none: 16 reproduced, 4 partially reproduced, 9 not reproduced, 1 blocked. The entry re-ran cleanly in about 15 minutes with 0 check errors. The numbers behind the claims are the same as before.

## Corrected
- **Event clock:** the notebook said the clock check fitted impulses, but it fitted events of 3.5 s; the verifier did not report this.
    - With 3.5 s events, the images fit best with event times 4 s earlier. With impulses the best shift is 1 to 3 s earlier, and the fit is about as good.
    - The files' times are wrong either way, but the size of the offset is now stated as an assumption. I kept 4 s, because switching after seeing the outcomes would be choosing by result.
- **Assumptions:** `table3-recall-pp-ww` and `table3-recall-false-none` are now marked as resting on one.
- **Auditory score:** four outcomes now open by saying they rest on the summed score, which is very probably not the one the paper used. They are `table2-imagery-correct-none`, `table2-imagery-wp-pp`, `encoding-delusion-none` and `table4-imagery-wp-ww`. The dataset's own item descriptions are now cited.
- **Smaller points:** I also clarified the lateral occipital table, how sub-13 is treated, the circular choice of sub-23, the atlas origin and the 3.5 s durations.

## Added
- **Recall clock by run length:** with 3.5 s events, the response to all trials peaks at −4 s in both the 265- and 267-volume runs.
- **Sensitivity tables:** every image claim is shown at six shifts, with the paper's 263 volumes kept, and for every choice of left-out runs.
- **Normalisation and coverage:** the normalisation was tested on known deformations, with a median error of 2 to 3 mm. There are also overlays, and all 43 printed peaks lie inside the tested voxels.

## For round 2
- **Impulses at −2 s:** three encoding claims that now fail would be reproduced: `table1-false-memory-over-pp`, `table2-imagery-correct-none` and `encoding-delusion-none`.
- **`table3-recall-pp-pw`:** this is the least stable outcome. It drops from 1 of 5 regions to none when 263 volumes are kept.

## Not done
- **Median response times:** the archive has no single-trial times.
- **Validation sample:** its scores are not in the archive, so `imagery-lower-than-norm` stays blocked.
- **Reader question:** none added, because the verifier found no misreading in the claims file.
