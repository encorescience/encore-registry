The attempt is finished: of the 30 claims, 26 are reproduced, 1 partially and 3 not, with none blocked. The entry passes its checks, the final clean run passed, and the handover is in `executed/song-2023/handover/`. Nothing is committed.

## 1. Outcomes

(A) means the outcome rests on an assumption about something the paper leaves open; there are 12 of these. No outcome changes across the five seeds.

| Claim | Outcome |
|---|---|
| `fig4a-speed-by-context` | reproduced (1.721 and 2.439 dots/s) |
| `fig4a-day2-improvement` | reproduced |
| `fig4a-rotations-comparable` | reproduced (the paper's p-values to four digits) |
| `fig4a-mirror-faster` | reproduced (the paper's p-values to four digits) |
| `fig4a-performance-above-zero` | reproduced |
| `fig4b-trajectories-follow-direction` | reproduced |
| `fig5a-erasing-activation` | reproduced (A) |
| `fig5a-contexts-alike` | reproduced (A) |
| `fig5b-preparation-activation` | reproduced (A) |
| `fig5b-preparation-versus-erasing` | reproduced |
| `fig6-visual-direction-occipital` | reproduced |
| `fig7-movement-direction-regions` | reproduced (A) |
| `fig8-rotation-contexts-decoded` | reproduced (A) |
| `rotation-vs-mirror-no-whole-brain-result` | reproduced, close to threshold (smallest pFWE 0.0756) |
| `fig9-preparation-rotation-vs-mirror-op` | reproduced |
| `fig9-preparation-cerebellum-fdr` | reproduced, by only 7 voxels (1 to 49 over the seeds) |
| `preparation-rotations-not-decoded` | reproduced |
| `roi-op-rotation-vs-mirror-erasing` | reproduced (t 2.88, paper 2.74) |
| `roi-cerebellum-rotation-vs-mirror-erasing` | **partially reproduced** (A) (t 2.16, paper 3.98) |
| `fig10a-rotation-performance-negative-correlation` | reproduced |
| `fig10b-mirror-performance-negative-correlation` | reproduced (A) |
| `fig10-no-positive-correlations` | reproduced |
| `rotation-structure-regions` | **not reproduced** (A) |
| `ppa-distinguishes-angle-without-correlation` | **not reproduced** (A) |
| `rotation-decoding-regions-mostly-correlated` | reproduced (A) |
| `four-direction-decoding-not-correlated-rotation` | reproduced |
| `bold-not-correlated-rotation` | reproduced |
| `mirror-alternative-explanations-absent` | reproduced |
| `context-regions-overlap-visual-movement` | **not reproduced** (A) |
| `movement-regions-match-activated-regions` | reproduced (A) |

## 2. Findings, assumptions and questions

**Most important finding, about the paper.** Figure 10 correlates performance with accuracies whose training and test data come from the same blocks.
- **Accuracy:** it averages about 27 points above chance this way, against 3 to 4 points with held-out blocks.
- **Rotation correlation:** with held-out blocks, no voxel is significant.
- **Mirror correlation:** with held-out blocks it shrinks from 188,774 voxels to 1,216.
- **Limits:** signals specific to single blocks may carry much of the effect. The held-out maps are noisier, so this does not show the correlation is absent.

**Dataset, all minor:**
- The raw behavioural files have no subject identifier; they match the events tables in name order.
- The last block of sub-16 on day 2 lists 17 trials that were not done.
- Day 1 cursor coordinates imply a 1000 x 750 screen, where the paper says 800 x 600.
- Slices are 3.6 mm apart, where the paper says 3 mm voxels.
- Six trials run past the 3.5 s limit, up to 4.22 s.

**Paper's code against its text:**
- The outlier rule differs: the text removes 701 day 2 trials and the code 264. No outcome depends on it.
- One BOLD script uses rotation performance for the mirror context.

**Assumptions:**
- A region counts as found when it holds any significant voxel in the CONN atlas (8 outcomes).
- `rotation-structure-regions` and `rotation-decoding-regions-mostly-correlated` are compared by region, and `context-regions-overlap-visual-movement` by voxel. The other reading reverses each of these outcomes.
- The cerebellar ROI value comes from the smoothed map.

**Questions for the paper's authors:**
- Which atlas was used, and what rule decided that a region was found?
- Which TFCE program and parameters were used, and how were covariates permuted?
- How was the FDR computed, and how were the ROIs extracted?
- Were "areas" and "overlap" judged by region or by voxel?
- Does the Figure 10 correlation survive with held-out blocks?

**Questions for a reader:** none.

## 3. Protocol points that were unclear, wrong or missing

1. **Seeds for shared steps.** Seeds are defined per claim, but image registration serves all claims. I used a fixed seed of 1 and recorded it as a standard choice.
2. **Repeatability.** The protocol does not ask for a check that two runs agree. Mine did not at first, because antspyx ignores its own `random_seed` argument. I fixed it, and two full runs then gave identical results.
3. **Which readings make an outcome "assumed".** It is unclear whether a reading the claims file already ranks lower still counts. I marked the outcome as assumed whenever any named reading differed.
4. **Partial outcomes with several readings.** The cerebellar ROI criterion does not say what happens when only one reading is significant. I chose partial, and marked it assumed.
5. **Text edits force a full re-run.** Correcting a sentence in the notebook costs another 43 minutes, so I ran once for the numbers and once more for the final text.
6. **Seeds for variants.** It is not said whether side variants need 5000 permutations and five seeds. I used 1000 and one seed, and one for the second covariate reading.
7. **File and paper mismatches.** No finding kind fits a mismatch between files and paper that is not clearly an error. I used `other` with `about: data`.
8. **Unversioned inputs.** TemplateFlow is read from unversioned addresses. I recorded the object versions, which the notebook prints.

## 4. Runtime and failures

- **Runtime:** the final notebook run took 42.6 minutes, 13.6 for image processing and 28.5 for permutation tests. The limit is 60.
- **Failures:** no claim was left untested and no final run failed. An earlier full run was discarded because of the registration problem in point 2.
- **Known weak plot:** the heatmap for the raw-file finding shows median differences, which are near zero for many wrong pairs too, so it does not show the match clearly. The printed numbers do: all 5,865 trials per day agree to 1 ms. I left it because fixing it meant another full run past the 22:05 stop.
- **Not SPM12:** preprocessing, model fitting and decoding are Python re-implementations, so voxel counts will not match the paper's exactly.
