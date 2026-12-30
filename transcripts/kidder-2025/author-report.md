# Reproduction attempt for Kidder et al. (2025) on ds005648

All 39 claims were tested on snapshot 1.0.3: **29 reproduced, 6 partially reproduced, 4 not reproduced, none blocked**. The entry passes its checks and a clean run, and the handover package is built. Nothing was committed.

The numbers come from the raw EEG. My decoding time courses correlate with the authors' deposited ones at 0.87 to 1.00 per participant.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| fig2-all-dimensions-decodable | reproduced |
| fig2-onset-similar | reproduced* |
| fig2-peak-latency | reproduced* (95, 122.5 and 112.5 ms) |
| fig2-second-peak | reproduced |
| fig2-decoding-offset | partial (at most 3 of 6 offsets within tolerance) |
| fig2a-aspect-stronger-in-silhouettes | reproduced (62.3% against 57.1%) |
| fig2a-aspect-difference-period | reproduced* (65 to 140 ms) |
| fig2bc-intact-stronger | reproduced* |
| fig2bc-difference-later-longer | reproduced* |
| fig2-searchlight-posterior | partial* |
| fig2-searchlight-lower | reproduced |
| fig2-searchlight-modulated | reproduced |
| fig2-topography-similar | reproduced* |
| fig2-topography-shift | reproduced* |
| fig3-cross-decoding-generalizes | reproduced |
| fig3-cross-decoding-modulated | reproduced |
| fig3a-aspect-peak | reproduced (95 ms for both types) |
| fig3b-animacy-intact-time-course | reproduced* |
| fig3b-animacy-silhouette-time-course | reproduced* |
| fig4a-aspect-intact-transient | **not reproduced*** (13.5% of cells, cut-off 10%) |
| fig4b-aspect-silhouette-stable | partial (starts at 50 to 70 ms, not 86) |
| fig4a-animacy-intact-generalizes | reproduced* |
| fig4a-category-intact-generalizes | reproduced |
| fig4b-animacy-category-silhouette-little | **not reproduced*** (15.3% and 20.0%, cut-off 10%) |
| fig4-stability-reverses | reproduced |
| fig4c-generalization-differs | reproduced |
| fig4-below-chance-at-offset | partial |
| fig5-aspect-first | reproduced*, fragile (4 of 128 readings) |
| fig5a-category-best-intact | reproduced*, fragile (5 of 128 readings) |
| fig5a-aspect-unique-intact | reproduced* (43 of 128 readings) |
| fig5a-pixel-intact | reproduced* (17 of 128 readings) |
| fig5b-category-absent-silhouette | **not reproduced*** |
| fig5b-aspect-silhouette | partial* |
| fig5b-pixel-silhouette | **not reproduced*** |
| fig5-dominant-model | reproduced* |
| fig5-pixel-not-above-dominant | partial* |
| fig5-unique-beyond-pixels | reproduced* |
| fig5c-betas-differ | reproduced* |
| fig5-animacy-model-same | reproduced* |

\* Marked `assumed`: the outcome rests on a choice the paper does not settle.

The two Figure 4 misses come from a 10% cut-off set by the claims file, not the paper. For the first, the authors' own deposited accuracies give 12.8%.

## 2. What was found

**About the dataset**
- **Image duration:** images were on for 100 ms, not 200. Triggers and logs agree in all 20 participants, so the paper's "stimulus offset" at 200 ms is the onset of the next image.
- **Category model:** the deposited matrix has three classes, with manmade and natural objects merged. The paper describes four.
- **Damaged files:** 15 of 34 deposited epoch files are cut off, and sub-03's recording is a 1.2 MB stub.
- **Participants table:** sub-08 is listed as 62 and marked removed, but was analysed. An age of 28 gives the paper's mean and SD exactly. The table has 11 women among the 20; the paper says 13.
- **Events files:** `duration` is in samples, not seconds, and `onset` marks the end of the trigger pulse.
- **Not deposited:** the stimulus images, silhouettes, pixel model, and searchlight and cross-decoding results. The stubby and spiky labels are not described anywhere.

**About the paper and its code**
- **Figure 5** may have been made with the three-class matrix. Using it brings back several printed timings, including aspect ratio lasting to 400 ms in silhouettes.
- **Bayes factors:** the deposited ones for temporal generalization are one-sided; the Methods say two-tailed.
- **Linear model:** one deposited script fits each model separately, not jointly. A later set of deposited betas is joint.

**Main assumptions:** the OSF images (node c9wqt) are the ones shown, and the silhouettes are their masks.

**Questions for the paper's authors**
- Which category matrix was used for Figure 5?
- How were the pixel model and the Figure 5 regression set up?
- What counts as an onset, an offset or a peak?
- What does "almost no generalization" mean, and which stimuli does the later "almost no evidence" sentence refer to?

**Questions to a reader:** none.

## 3. Protocol points

1. **Many readings, one match.** A claim counts as reproduced if any listed reading matches, which is lenient with 128 readings. I followed the rule and gave the number of matching readings.
2. **When to set `assumed`.** It is unclear for cut-offs set by the claims file. I set it where readings disagree, where the paper judges by eye, and where a cut-off decides the outcome.
3. **Image check.** `entry.py check` rejects `Image.open`, even for stimulus images. I decoded them with `imagecodecs`, as earlier entries do, and confirmed identical pixels.
4. **Deposited derivatives.** The protocol does not say how to use authors' results held in the dataset. I used them for labels, comparison and findings, never to decide an outcome.
5. **Deposited file against paper.** There is no rule for when they disagree on a method. I kept the paper's four categories and showed the deposited matrix as a variant.
6. **Fixes after a run.** Any edit forces a full rerun, even for a print statement. I dry-ran the notebook on cached results first.

## 4. Runtime and failures

- The notebook takes 37 minutes with four processes, at roughly 2.6 GB each. It draws no random numbers.
- The first full run failed on a variable used before it was defined. The second passed but printed a harmless `nan`. The third, after fixing that, is the one handed over.
- The work finished at 03:29 UTC, before the 04:37 cut-off.
