The round-1 revision is finished. The final full run from the raw images passed in 38 minutes, the entry check gives 0 errors, and the conclusions match the executed numbers. Nothing is committed.

## Outcomes
There are now 13 reproduced, 7 partially reproduced and 9 not reproduced (before: 14, 7 and 8).

- **Changed:** `suppfig1b-hippocampus-accumulation` goes from reproduced to **not reproduced**. The verifier said that cutting the first 12 s of each video would do this.
    - The index is 17 with the cut, against 5 in the paper.
    - With the runs as deposited it is 5, and with 8 s cut it is 10.
- **Amygdala null (`table2-lectures-amygdala`):** still reproduced, and no longer borderline (r = -0.03, FDR p = 0.55).
- **Lecture ROIs (`table2-lectures-roi`):** still partially reproduced, but the outcome now depends on the random seed and is marked so. With 100,000 shuffles, the four significant regions hold.

The verifier's outcomes all matched the original record, so there is no disagreement to note.

## Added or corrected
- **First 12 s of each video:** the deposited runs still hold them, because visual and auditory cortex respond right at the start of the runs. The main lecture and recap results now leave them out, as the Methods say. The 8 s cut and the runs as deposited are shown as variants.
- **Exam timing:** the paper's published Source Data fit the 10 TR shift best. Maps with a 9 TR shift, with each student's own shift and with the nonlinear warp were added. With 9 TRs or own shifts, three map claims would be weaker, and the conclusions say so:
    - `fig4d-same-question-searchlight`
    - `suppfig2ab-same-question-length-control`
    - `fig6b-same-question-intersection`
- **Knowledge structure:** averaging without Fisher's z follows the authors' code and is now stated. With Fisher's z, `table2-knowledge-class` would be only partially reproduced.
- **Other outputs:**
    - 10,000 shuffles for `suppfig3-knowledge-experts-searchlight-null`
    - a recap variant that moves the four students who are off the common clock
    - registration tables and overlays
    - a comparison with the authors' own alignment values
- **New finding about the paper:** its recap analysis does not fit the deposited runs with 12 s removed. The published lecture and recap values fit an 8 s cut best.

## Not done
- **FSL comparison:** FSL cannot be installed from a locked Python environment. The match with the authors' published values stands in for it.
- **Claims file:** the verifier wanted the changed criterion for the experts' s.d. disclosed there. I left that file alone because it is not mine to edit. The change is in the questions file, the record and the notebook summary.
- **"One voxel counts as a region" rule:** kept, because the claims file sets it. Voxel counts are reported.
