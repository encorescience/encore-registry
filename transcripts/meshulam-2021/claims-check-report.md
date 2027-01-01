The claims file is **ready** for an attempt (`ready: true`) after a few corrections.

**Checker result:** `claims/meshulam-2021.yaml: 29 claims, 26 quotes, 31 statistical values, 0 problems`. I ran it before and after the edits, and it reported 0 problems both times.

I read the file against the full text, the supplement, the Reporting Summary, the Peer Review File and the paper's code at commit 318c793. All values and significance marks from Tables 2 and 3 and Supplementary Tables 1 and 2 match the paper. Each main finding has a claim, and every claim comes from this paper.

## Changes
- **M8, `fig2d-lectures-searchlight`, `fig3cd-class-expert-searchlight`:** the file gave n = 20 students (and 5 experts) for the lecture and recap maps, but the paper states no n for them. The searchlight code drops one student and one expert from every run, so both counts are now named as readings. Through M8 this also covers `fig2b-alignment-map`, `suppfig1a-prediction-index-map` and `fig6a-class-intersection`.
- **M5:** z-scoring over the whole exam run now applies to every exam claim, as in the code. Before, only the same-question claims mentioned it.
- **`fig2b-alignment-map`:**
  - The paper says "parts of the default mode" network, so one default mode region is now enough. The file had required both the angular gyrus and the precuneus.
  - The top 10% cut is now labelled as the reader's choice, not a standard one.
- **`table2-lectures-roi`:** added a note that the code prints a corrected p of 0.020 for the ACC, where Table 2 marks p < 0.01. This does not affect the outcome.
- **`table2-lectures-hippocampus-highest`:** added the missing dependency on `table2-lectures-amygdala`.
- **`table2-exam-nonsignificant-rois`:** the knowledge structure cells are now judged on the test as the Methods write it, with the code's version as a variant.

## Still open
All of these are recorded in the file.
- The paper names map regions only in words, so the one-voxel rule and the cuts for a partial match are the reader's, and they are lenient.
- The paper and code do not settle four details, and the criteria give readings for each:
  - whether z-scoring comes before or after filler removal
  - the number of experts in the recaps
  - the definition of answer length
  - the sign of the residual score
- The Results text and Table 2 disagree on the early visual ROI, so `same-question-class-visual` keeps both readings.
- I added no claim for the Discussion remark that same-question effects are stronger for alignment-to-class than for alignment-to-experts, because the paper reports no test of it.

Nothing was committed or pushed. A cleanup command was denied, so a copy of the paper's code and two small scripts remain in the session's temp directory, outside the repository.
