I've written `claims/meshulam-2021.yaml`. It passes `tools/claims_check.py` with 0 problems; nothing is committed.

**Text read**
- The version of record from PubMed Central (PMC7997890), main text and Methods.
- The Supplementary Information PDF, the Reporting Summary and the Peer Review File, all in full, and the first rows of each Source Data sheet.
- The linked code, `me-sh/think_like_an_expert_paper` at commit 318c793.
- I opened no dataset file. The code's notebooks print their outputs, so I did see per-participant exam scores and the r and p values behind Tables 2 and 3. The file's opening comment says so.

**Claims**

| | Count |
|---|---|
| Claims | 29 |
| With a quote | 26 |
| Marked `inferred` | 3 |
| With statistics | 20 |
| With expected values | 14 |
| With a criterion | 29 |

**Details the paper leaves open, and the readings named**
- **Z-scoring:** it appears only in the code. Readings: before or after the filler clips are trimmed.
- **Experts in the recaps:** all five, or the four who finished the exam.
- **Response length:** students only, or students and experts; four definitions of when an answer starts.
- **Length-control residual:** the paper writes "predicted minus true", which flips the sign of the correlation. Readings: as written, or true minus predicted.
- **Knowledge structure class template:** correlations of the averaged patterns (Methods), or the mean of the other students' matrices (Fig. 5a legend and code).
- **Hippocampus prediction index:** the Methods give p < 0.01, but the figure's index of 5 seems to fit only p < 0.05. Both are named.
- **"Strongest" alignment (Fig. 2b):** region mean above the cortical mean, or voxels in the top 10% of the map.
- **Map regions:** the paper gives no voxel counts or cluster sizes. Readings: its own ROI masks, or those plus neighbouring atlas regions. One surviving voxel is enough to count, which is lenient, so counts are also reported.

**For the second reader**
- The Results text calls the visual ROI significant for same-question alignment-to-class, but Table 2 marks it n.s. It has its own claim.
- The Methods and the code disagree on three points: affine or nonlinear warp, Fisher averaging within a video, and the expert knowledge structure comparison. The Methods are the main result and the code is a variant.
- The cut-offs for "partially reproduced", and the index of 5 or less for "early" prediction, are mine, not the paper's.

**Missing from the paper and its code**
- **Code:** none for the lecture searchlight against exam score, the prediction index, the length control, the intersection maps or the filler trimming.
- **Definitions:** no definition of the attention networks, so they are not judged.
- **Measures:** none for "highly similar" maps, so those are judged by region.
