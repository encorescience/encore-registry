I finished steps 1 to 6 of the Author section for `mazor-2020`. All 38 claims were tested: 30 reproduced, 3 partially reproduced, 5 not reproduced, none blocked. The final clean run and `check` both passed (0 errors), the handover package is built, and nothing is committed.

## 1. Outcomes

| Claim | Outcome | Here (paper) |
|---|---|---|
| performance-matched | reproduced | t -0.90, -0.30 (same) |
| responses-balanced | reproduced | t -0.39, 0.22 (same) |
| highest-confidence-most-common | reproduced | all four responses |
| confidence-higher-for-yes | reproduced | t 4.82 (4.85) |
| maximum-confidence-share | reproduced | 45.5%, 26.2% (46%, 26%) |
| auroc2-yes-above-no | reproduced | t 8.29 (7.83) |
| auroc2-no-below-discrimination | **partial** | "no" t -5.63 (-4.89); "yes" t 4.03, significant (1.84, not significant) |
| auroc2-equal-for-orientations | reproduced | t 0.06 (same) |
| rt-correct-faster | reproduced | 850, 939 ms (849, 938) |
| rt-yes-faster | reproduced | 850, 896 ms (same) |
| button-presses-equal | reproduced | smallest p 0.14 |
| zroc-slopes | reproduced | 1.01 and about 0.70 |
| model-sdt | reproduced, seed-sensitive | one of five seeds would give partial |
| model-dynamic-criterion | reproduced | all five seeds |
| model-attention-monitoring | reproduced, seed-sensitive | linear part fails in two of five seeds |
| confidence-linear-rois | reproduced | all four regions |
| confidence-linear-no-interaction-rois | reproduced | smallest p 0.26 |
| confidence-linear-no-interaction-fpc | reproduced | nothing survives |
| wholebrain-no-task-by-confidence | reproduced | nothing survives |
| rtpj-confidence-by-response | **not reproduced** | 14 voxels, z 3.70, corrected p 0.62, same peak voxel (101 voxels, z 5.10) |
| rtpj-quadratic | reproduced | t 5.57, 2.11 (5.21, 2.06) |
| rtpj-linear-interaction-survives | **not reproduced** | t 0.81 (2.09) |
| prespecified-rois-no-quadratic | **partial** | ventral striatum p 0.025 |
| prespecified-rois-no-interaction-categorical | reproduced | smallest p 0.12 |
| fpc-positive-quadratic | reproduced | t 3.23, 2.24, 3.22 |
| fpc-quadratic-in-detection | reproduced | t 2.89, 4.35 (3.04, 3.90) |
| fpc-no-quadratic-in-discrimination | reproduced | t 0.02, 0.96 |
| fpm-linear-interactions | **partial** | task t -2.50 (-2.11); yes/no t 0.90 (2.10) |
| wholebrain-quadratic-detection-clusters | **not reproduced** | one cluster, holding no printed peak (three clusters) |
| wholebrain-no-quadratic-discrimination | reproduced | nothing survives |
| rba10-linear-by-task | reproduced | t -3.09 (-3.13) |
| quadratic-similar-for-yes-and-no | reproduced | smallest p 0.15 |
| metacognitive-efficiency-uncorrelated | reproduced | smallest p 0.07 |
| variance-ratio-uncorrelated | reproduced | largest correlation 0.24 |
| switch-against-repeat | reproduced, **assumed** | FPl t 1.99, p 0.055 (2.03, 0.05) |
| global-confidence-correct-trials | **not reproduced** | signs opposite in vmPFC and BA46 |
| no-main-effect-of-task | reproduced | smallest p 0.29 |
| cross-classification-visibility | **not reproduced** | no reading passes |

## 2. Findings, assumptions and questions

**Dataset**
- **Critical:** the onsets of MP02376 and MP02408 are on a clock 16.8 s off everyone else's.
- **Critical:** sub-MP02340's events are a copy of sub-MP02319's, with no images.
- **Major:** there are no physiological recordings. With the columns kept in the authors' design files, `rtpj-confidence-by-response` and `wholebrain-quadratic-detection-clusters` would become partially reproduced.
- **Minor:**
  - Slice times are all zero in 103 of 230 runs.
  - MP02523 has an extra events file, and which events belong to its run 5 is unsettled.
  - The events columns are not described.
  - The image header examined gives a wrong time step.

**Paper and code**
- The exclusion code tests only the last run. That gives the paper's 35 participants; the rule as written gives 39.
- The figure code leaves one participant's detection AUROC2 values at 0, which probably explains the "yes" difference.
- The Appendix 3 table seems to show the main effect of correct trials, not the effect of confidence.
- Two of the authors' NeuroVault maps are the same image.
- The authors' files show slice timing done first, against the Methods.

**Assumption:** only `switch-against-repeat` is marked as assumed. I took immediately successive trials, with one switch and one repeat regressor per task. The other three readings would give partial.

**Questions for the authors**
1. Which physiological measures were recorded, and how were they modelled?
2. How were switch and repeat trials paired and modelled?
3. How were the median split, correction and sidedness set for the cross-classification?
4. What thresholds were used for the atlas masks?

I asked a reader nothing.

## 3. Protocol points

1. **Handover can leak outcomes.** It only strips cells that open with "**Result:" and the summary. One of my finding cells stated two outcomes, so I reworded it and re-ran everything. A warning in the protocol would help.
2. **Any text edit forces a full re-run.** That one-sentence fix cost 54 minutes. The second run printed the same results.
3. **Clock note M5 in the claims file holds for only two participants.** I followed the data and recorded it, without a reader question, since it is not a misreading of the paper.
4. **Several readings, no stated judge.** `switch-against-repeat` does not say which reading decides. I used the first, as the file's opening comment suggests.
5. **Authors' derived files.** The protocol does not say whether they may stand in for missing data. I used the physiological columns only as a variant that decides nothing.
6. **Unsettled clocks.** For six runs the images could not confirm the clock. The protocol says to name them but not whether to drop them; I kept them.
7. **Severity of the partly zero slice times.** This was a judgement call; I chose minor because the other runs show the right values.

## 4. Runtime and failures

- **Runtime:** the behaviour notebook takes 6 minutes and the imaging notebook 48. The last full run ended at 17:03 UTC. It went past your 16:53 mark, but only as the re-run for the leak; no new analysis was done.
- **Failures:** neither clean run failed. Two cells failed in development and were fixed.
- **Corrected along the way:** I had first noted the slice times as zero in every run. The notebook's own check showed otherwise, and the text was corrected before the clean runs.
- **Main limit:** the imaging pipeline is a Python re-implementation of SPM12, so the imaging differences may come from this attempt and not the paper.

The record is `attempts/mazor-2020-01.yaml`, the entry is `entries/mazor-2020/`, and the verifier's package is `executed/mazor-2020/handover/`.
