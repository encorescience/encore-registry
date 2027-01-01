The attempt is finished: all 29 claims were tested and none is blocked. 14 are reproduced, 8 partially reproduced and 7 not reproduced. The clean run passed, `entry.py check` gives 0 errors, and the handover package is in `executed/meshulam-2021/handover/`. Nothing is committed.

**The most important result is about the files.** The students' exam runs start about 10 TRs later than `exam_timing.tsv` says. I moved their question times by 10 TRs. With the times as deposited, most exam correlations vanish or turn negative.

## 1. Outcomes

(A) marks an outcome that rests on a stated assumption, which for exam claims includes the 10-TR shift. (S) marks one that changes with the random seed.

| Claim | Outcome | Main numbers |
|---|---|---|
| fig1b-exam-gains | reproduced | median 53.1, t = -12.65 |
| exam-response-length | reproduced | 33.1 s, s.d. 26.5 |
| expert-exam-scores | partial | s.d. 16.35 against 14.2; the other four values match |
| fig2b-alignment-map | not reproduced | early auditory is below the map mean; visual and default mode parts hold |
| table2-lectures-roi | partial | 4 of 7 ROIs significant, 2 of 7 within tolerance |
| table2-lectures-amygdala (S) | reproduced | FDR p = 0.054, borderline |
| table2-lectures-hippocampus-highest | not reproduced | third, r = 0.54 |
| fig2d-lectures-searchlight | not reproduced | no voxel survives, smallest FDR p 0.102 |
| supptable1-shorter-bins | partial | all positive, 2 of 8 within tolerance |
| supptable1-temporal-isc | partial | 7 of 7 significant, 5 of 7 within tolerance |
| suppfig1b-hippocampus-accumulation (A, S) | reproduced | index 5 at p < 0.05, 11 at p < 0.01 |
| suppfig1a-prediction-index-map | reproduced | 70 early and 24 late voxels in the angular gyrus |
| table3-recaps-roi | partial | 7 of 8 significant with five experts, 8 of 8 with four |
| table3-exam-roi (A) | partial | 8 of 8 significant, 5 of 8 within tolerance |
| fig3cd-class-expert-searchlight | reproduced | 75% of cortex in recaps, 89% in the exam |
| supptable2-exam-length-control | not reproduced | all 8 ROIs hold, but the mean r is not higher (0.532 against 0.549) |
| table2-same-question-class (A) | partial | 3 of 4 significant; the hippocampus is not |
| same-question-class-visual | not reproduced | r = 0.07, p = 0.132; with the warp 0.106 and 0.049 |
| table2-same-question-experts (A) | partial | 3 of 3 significant, 2 of 3 within tolerance |
| table2-exam-nonsignificant-rois (A) | reproduced | 0 of 12 cells significant |
| fig4d-same-question-searchlight (A) | reproduced | few voxels for experts: 1 and 7 in the left and right ACC |
| suppfig2ab-same-question-length-control (A) | reproduced | with the residual as true minus predicted |
| table2-knowledge-class (A) | reproduced | 4 of 4 under the code's reading, 3 of 4 significant under the Methods' |
| table2-knowledge-experts-null (A) | not reproduced | 4 ROIs significant by the Methods' test, none by the code's |
| suppfig3-knowledge-experts-searchlight-null (A, S) | not reproduced | 1160 voxels; none under one of five seeds |
| fig5c-knowledge-class-searchlight (A) | reproduced | 10% of the cortex |
| suppfig2c-knowledge-length-control (A) | reproduced | 4.5% of the cortex |
| fig6a-class-intersection | not reproduced | empty, because fig2d is empty |
| fig6b-same-question-intersection (A) | reproduced | 575 voxels, 4 of them in the ACC |

Moving the times by 9 TRs instead of 10 weakens `table2-knowledge-class` to partial, and also makes `table2-exam-nonsignificant-rois` partial.

## 2. Dataset, assumptions and questions

**Dataset findings:**
- **Critical, in 1.2.0 and 1.2.1:** the exam timing offset. The evidence is the run lengths, the authors' printed 446 TRs for a run of 436, and the match to the experts' patterns. No exam score was used. That it is exactly 10 TRs is inferred from one student's run.
- **Minor:**
  - `response_onset_TR` is the start of the question, not of the answer.
  - Nothing says whether the first 12 s of each video are already cut.
  - s112 has no session 6 T1 image.
  - The T1 sidecar I checked carries functional slice times.
  - `sourcedata/.txt` duplicates the timing file.
  - There are no pretest scores.

**Findings about the paper:**
- The code's test for knowledge structure against experts differs from the Methods, and that decides the paper's null result.
- The code uses a nonlinear warp where the Methods say affine.
- The slice order in the code differs from the sidecars.
- The code averages bins without Fisher's z.
- The text and Table 2 disagree on early visual cortex.
- The table and the notebook disagree on the ACC p value.
- The index threshold is given two ways.

**Assumptions:**
- The students' exam times are moved by 10 TRs.
- The first 12 s are already cut where the paper cut them.
- The score residual is true minus predicted.
- The stable index uses p < 0.05.

**Questions for the paper's authors:**
- Were 10 TRs cut from the start of the students' exam runs?
- Were the first 12 s of each video cut before deposit?
- Was the z-score taken before or after the fillers were removed?
- How many students and experts are in the maps and in the recap average?
- How is answer length defined?
- What is the sign of the score residual?
- Which knowledge structure comparison was intended?
- Can the missing code be shared, above all for Figure 2d?

**Question for a reader:** should the experts' s.d. use n? That gives 14.16, which matches the paper. It is in `questions/meshulam-2021.yaml`.

## 3. Where the protocol was unclear

1. It says to pin the version the paper cites (1.2.0), while my instructions said 1.2.1. I pinned 1.2.1 and show that the images are identical.
2. It does not say what to do when a deposited file is wrong but can be corrected. I treated the correction as an assumption, marked the outcomes and showed the uncorrected result.
3. `expert-exam-scores` has no rule for a partial match. I called four of five values partial.
4. It is unclear whether `assumed` applies when the outcome is the same without the assumption. I set it only where the outcome depends on it.
5. `supptable2-exam-length-control` fails on a side statement ("somewhat higher") although its main point holds. I applied the criterion as written and said so.
6. The one-voxel rule for map regions is lenient. I followed it and reported the voxel counts.
7. The protocol has no format for the pinned id of files outside the dataset. I used S3 object versions and a repository commit.
8. `questions/README.md` does not show the file's top-level layout. I used a `questions:` list, which the site builder accepts.

## 4. Runtime and failures

- **Final run:** 2139 s (36 min), of which about 28 min is streaming and preprocessing. Its numbers match those of my development run.
- **Not possible here:** FSL and AFNI cannot be installed in the locked environment, so preprocessing is a Python substitute. This may explain some of the weaker lecture results.
- **Not run:** z-scoring before filler removal, because the deposited runs contain no fillers.
- **Motion fit:** it reached its step limit in 614 of 139,759 volumes. These were kept.
