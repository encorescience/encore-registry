## A. Outcomes

The claims file has 13 claims. I take 12 as tested and 1 as blocked.

| Claim id | My outcome | Reason |
|---|---|---|
| fig2-distractor-improves-recall | reproduced | Cell 13: 8.73 (1.75) against 7.94 (1.88), t(34) = 2.142, p = 0.039, n = 35. All three values are within tolerance. The notebook uses the paper's stated chance level (5⅓). The result is thin: Wilcoxon p = 0.056, and neither distractor block alone reaches 0.05. |
| vocabulary-accuracy-no-difference | reproduced | Cell 15: 7.41 against 7.16, t(34) = 0.729, p = 0.471, matching the paper. The paper's SDs (2.54, 2.68) are those over the 70 task occurrences, not over subjects. |
| vocabulary-rt-no-difference | blocked (data_missing) | I queried the archive. No file name, table column or README entry offers reaction times or single-trial responses. |
| fig3-encoding-clusters | partially_reproduced (fragile) | Cell 29: PrC and left DLPFC are found, 2 of 4, under both (2a) and (2b) with 34 recordings. Left MFG and right precentral have maximum t of 4.05 and 4.22 within 15 mm, against a threshold of 5.47. The outcome depends on accepting any local maximum as "a peak" (problem 1). |
| table1-encoding-peaks | not_reproduced | Cell 32: 1 of 4 t-values and 0 of 4 sizes are within tolerance under (2a), and 0 and 0 under (2b). The PrC match lies in a 4,933-voxel cluster, against 116 in the paper. |
| fig4-dlpfc-discriminates-vocabulary-tasks | not_reproduced | Cell 38: adopted reading d' = 0.177, Z = 0.45, p = 0.325. No reading gives p < 0.05; the two-fold readings span 0.313 to 0.466. |
| fig4-prc-discriminates-vocabulary-tasks | not_reproduced | Cell 40: d' = 0.194, Z = 1.40, p = 0.081. No reading at the Table 1 sphere is below 0.05. It is a near miss: p = 0.055 with 35 as deposited, and 0.031 at the peak found here (a variant). |
| fig4-mfg-marginal-discrimination | not_reproduced | Cell 42: Z = 0.34, p = 0.368. Every reading gives p ≥ 0.10. |
| fig4-precentral-no-discrimination | reproduced | Cell 44: d' = -0.119, p = 0.954, and p ≥ 0.05 under every reading. This is weak evidence, because the regions the paper calls positive are also null here. |
| hippocampus-no-discrimination | reproduced | Cell 46: p = 0.690 (left) and 0.827 (right), and p ≥ 0.05 under every reading with the deciding atlas mask. The same caveat applies. |
| fig4-dlpfc-encoding-classified-as-distractor | not_reproduced (reading-dependent, borderline) | Cell 51: adopted reading 52.84%, within tolerance, but Z = 1.61, p = 0.054. All own-mean readings have p ≥ 0.054. All training-mean readings have p < 0.001 but 64 to 77%, which would be "partially". |
| fig4-prc-encoding-not-above-chance | reproduced (reading-dependent) | Cell 53: adopted reading 48.93%, p = 0.899. All own-mean readings have p ≥ 0.36, but all training-mean readings have p ≤ 0.005. |
| no-temporal-proximity-effect | not_reproduced | Cell 55: under the deciding reading (a), r = +0.83, p ≈ 1e-12, and r is 0.79 to 0.93 in every row. The paper has r = -0.31. Reading (b) gives r = 0.27, p = 0.057 for the adopted row, and p < 0.05 in every other two-block row. |

## B. Problems

1. **[affects a conclusion] `match`, cell 29: what counts as a peak.**
   - The criterion's "has a peak within 15 mm" is read as any local maximum. PrC is matched only by a local maximum 10.8 mm away, inside a 4,933-voxel occipital cluster whose own peak is at (-24, -94, 1).
   - By highest peak alone the count is 0 of 4 (2a) or 1 of 4 (2b), which would be not_reproduced.
   - With 35 as deposited, (2a) falls to 1 of 4.
   - The notebook prints both counts. The conclusion must say the outcome rests on this choice.

2. **[affects a conclusion] Cells 48 and 49: mean removed from the encoding volumes.**
   - The own-mean or training-mean choice decides both encoding claims.
   - Subtracting each encoding block's own mean removes any constant pattern shared with the distractor vocabulary task. In my synthetic test, encoding data copied from a distractor block scored 100% with training-mean centering and 45% with own-mean centering.
   - The adopted reading is allowed by the criterion and plausible from the Methods. However, it is hardly a test of a shared mean pattern, and it must be labelled an assumption.

3. **[affects a conclusion] Cell 48: how the reading was justified.**
   - The own-mean choice is supported by comparing standard errors with the paper's Figure 4, which is a result.
   - Cell 33 says the discrimination reading was fixed before any result was seen. Cell 48 makes no such statement for the encoding reading.

4. **[affects a conclusion] `classify_encoding`: an own-mean sub-reading was not run.**
   - "On their own means" is implemented only per encoding block. A mean over both encoding blocks together also fits the wording.
   - With p = 0.054, small changes cross 0.05. Centering over 48 volumes and then dropping 4 gives 54.75%, p = 0.003. Using three blocks gives 52.5%, p = 0.024.
   - The DLPFC encoding outcome should be described as unstable, not as a clear null.

5. **[does not affect a conclusion] `discriminate`, cells 36 to 46: slow drift.**
   - No reading removes slow signal change. In my simulation, drift alone made (1b) with two folds assign every test volume to one class, giving d' exactly 0. It drove the four-fold readings strongly negative.
   - Medians of exactly 0.000 in five of the six regions (cells 38 to 46) suggest this happens in real recordings. `signed_rank` drops those zeros, so the effective n is below the printed 34.
   - The paper describes no detrending, so the choice is faithful, but power is reduced. The nulls should not be read as strong evidence of absence.
   - Cell 35 explains the four-fold case only.

6. **[does not affect a conclusion] Cell 34: the positive control is weak.** Encoding against vocabulary differs in stimuli, task and time, so it shows the classifier runs, not that it could detect a subtle difference between two identical tasks.

7. **[does not affect a conclusion] Cells 6, 24 and 25: duplicated recording.**
   - I confirmed in the archive that sub-07 and sub-11 have identical BOLD and T1 checksums.
   - Assigning the recording to sub-07 is reasonable: variance explained is 0.078 against 0.050.
   - The image analyses therefore have 34 recordings, not 35. The 35-as-deposited variant changes only the (2a) cluster count.

8. **[does not affect a conclusion] `normalize`: software substitution.**
   - ANTs replaces SPM8 unified segmentation, and this is disclosed. The mean T1 and EPI images look well aligned.
   - `template_r` is low for sub-30 (0.328), with no individual check shown.
   - This could shift peaks and cluster sizes, but it is unlikely to explain t ≈ 4 at MFG and precentral.

9. **[does not affect a conclusion] Cells 26 and 27: images apparently realigned before deposit.**
   - The archive's MRIQC table also shows very low motion in the rows I read (mean FD about 0.02 mm).
   - The original motion parameters are unavailable, so the six regressors cannot do what the paper's did. The inference is reasonable and is stated as one.

10. **[does not affect a conclusion] `local_maxima`:** it uses 26 neighbours, while SPM uses 18. This could matter for the PrC match in the 35-recording (2a) variant.

11. **[does not affect a conclusion] Cells 49 to 53: readings computed or named but not shown.** The hard-margin encoding results are computed but never printed or compared. The rank-sum variant is shown only for discrimination.

12. **[does not affect a conclusion] Cell 45:** the subject-specific hippocampus variant was not run. This is stated, and the atlas mask decides.

13. **[does not affect a conclusion] `encoding_table`:** reading (b) uses 33 degrees of freedom with 34 recordings. It follows the criterion's wording, but 32 would match the data.

**Checks that passed**
- `signed_rank` agrees with SciPy, including when zeros are present.
- `realign` and `resample` recover a known motion in the correct direction.
- `group` gave a 5% family-wise error rate in 40 null simulations.
- `discriminate` is near 0 on noise and about 3 on a planted signal.
- `label_events` and `block_volumes` select the right blocks and volumes.
- The argument that block centering leaves no classifier (w = 0) is correct.
- Training and test blocks are disjoint. Centering over all four blocks shares unlabelled means only, and the (1c) reading avoids even that.
- I found no hard-coded results. The paper's values appear only as comparisons.
- I found no place where the claims file misreads the paper's text.

**Blocked claim**
- The archive's 223 files are one BOLD run, one T1, one events table and one scans table per subject, plus top-level metadata, two `.datalad` files and MRIQC reports.
- The events tables hold only onset, duration and task. No part of the reaction-time claim can be tested.
- The notebook never mentions the MRIQC derivatives. The names and the one table I opened are image-quality measures, not behaviour.

## C. What I could not check

- **Recordings with d' exactly 0:** the count per region and the n entering each signed-rank test. A column for each in cells 38 to 46 would show this.
- **Drift as the cause of the zeros:** per-fold hit and false-alarm counts per recording would show it.
- **Joint own-mean centering:** a row in cell 51 centering encoding volumes over both blocks together would settle problem 4.
- **When the encoding reading was fixed:** this needs a statement in cell 48.
- **Individual normalization quality:** per-subject overlays, at least for sub-30, sub-02 and sub-38, would help.
- **Effect of replacing SPM8:** a second normalization, or a comparison with SPM output for a few subjects, would show it.
- **Hard-margin encoding results:** one line giving the largest difference from C = 1 would do.
- **Figure 4 readings (d' values, 50.5%, standard error about 1):** the figure image was not in my materials.
- **Protocol and archive notes:** `docs/protocol.md` and `docs/archives/` were not in the directory. I worked from your instructions and the claims file.
